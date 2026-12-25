#!/usr/bin/env python3
"""Plan by default; install pinned skills only with --apply. Python stdlib only."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import tempfile
import urllib.request
import uuid
import zipfile

SOURCE_ROOT = Path(__file__).resolve().parents[1]
PROFILES = {'core', 'backend', 'postgres'}
# Profiles that existed in earlier releases. Accepted so old commands keep working; they select nothing.
RETIRED_PROFILES = {'lean'}
# Personal skills folder of each named tool, relative to the home folder, and the
# environment variable that moves it. Sources: each tool's docs and the skills.sh
# agent list (github.com/vercel-labs/skills, docs/agents.md); review date in
# docs/review-dates.md. Any other tool: pass --dest <its skills folder>.
HOSTS = {
    'claude': ('.claude/skills', 'CLAUDE_CONFIG_DIR'),
    'codex': ('.agents/skills', None),
    'agents': ('.agents/skills', None),
    'cursor': ('.cursor/skills', None),
    'gemini-cli': ('.gemini/skills', None),
    'github-copilot': ('.copilot/skills', None),
    'opencode': ('.config/opencode/skills', None),
    'windsurf': ('.codeium/windsurf/skills', None),
}
MAX_DOWNLOAD = 64 * 1024 * 1024
MAX_EXPANDED = 256 * 1024 * 1024
MAX_FILES = 20000
RECEIPT = '.universal-web-dev-install.json'
WRAPPER_FILES = ('SKILL.md', 'agents', 'references', 'LICENSE', 'CREDITS.md', 'README.md',
                 'INSTALL.md', 'dependencies.lock.json', 'scripts', 'docs', 'tests')


def package_document_errors(package):
    """Validate wrapper-owned document links before installation and in doctor."""
    package = Path(package).resolve()
    errors = []
    files = [package / 'SKILL.md'] + sorted((package / 'references').rglob('*.md'))
    files += [p for p in [package / 'README.md', package / 'CREDITS.md', package / 'INSTALL.md'] if p.exists()]
    for file in files:
        try:
            text = file.read_text(encoding='utf-8')
        except (OSError, UnicodeError):
            errors.append('Unreadable package document: ' + file.name)
            continue
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if link.startswith(('https:', 'http:', 'mailto:', '#')):
                continue
            target = link.split('#', 1)[0].strip('<>')
            resolved = (file.parent / target).resolve()
            if not resolved.is_relative_to(package) or not resolved.is_file():
                errors.append('Invalid local link in ' + file.name + ': ' + target)
    return errors


def content_digest(root, selected=None):
    """Hash paths and bytes without following links or including generated caches."""
    digest = hashlib.sha256()

    def visit(path):
        if path.name in {RECEIPT, '__pycache__'} or path.suffix == '.pyc':
            return
        if path.is_symlink():
            raise ValueError('Refusing content symlink: ' + str(path))
        relative = path.relative_to(root).as_posix().encode('utf-8')
        if path.is_dir():
            digest.update(b'd' + len(relative).to_bytes(8, 'big') + relative)
            for child in sorted(path.iterdir(), key=lambda p: p.name):
                visit(child)
        elif path.is_file():
            content = path.read_bytes()
            digest.update(b'f' + len(relative).to_bytes(8, 'big') + relative)
            digest.update(len(content).to_bytes(8, 'big') + content)
        else:
            raise ValueError('Unsafe content: ' + str(path))

    paths = [root / name for name in selected] if selected is not None else list(root.iterdir())
    for path in sorted(paths, key=lambda p: p.name):
        if path.exists() or path.is_symlink():
            visit(path)
    return digest.hexdigest()


def desired_identity(name, package, skill):
    if package is None:
        return {'kind': 'wrapper', 'name': name, 'content': content_digest(SOURCE_ROOT, WRAPPER_FILES)}
    identity = {'kind': 'dependency', 'name': name, 'repo': package['repo'], 'ref': package['ref'],
                'package': package['id'], 'path': skill['path'], 'support': skill.get('support', []),
                'license': package['license'], 'license_files': package['license_files']}
    if skill.get('exclude'):
        # Only present when used, so receipts written before this key stay managed.
        identity['exclude'] = skill['exclude']
    return identity


def managed_status(target, desired):
    """A receipt authorizes only this module's unchanged installed content."""
    try:
        path = target / RECEIPT
        if path.is_symlink():
            return 'unmanaged'
        receipt = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(receipt, dict) or type(receipt.get('version')) is not int or receipt['version'] != 1:
            return 'unmanaged'
        identity = receipt.get('identity')
        optional = {'exclude'} if desired['kind'] == 'dependency' else set()
        if not isinstance(identity, dict) or set(identity) - optional != set(desired) - optional:
            return 'unmanaged'
        stable = ('kind', 'name', 'repo', 'package', 'path') if desired['kind'] == 'dependency' else ('kind', 'name')
        if any(identity.get(key) != desired.get(key) for key in stable):
            return 'unmanaged'
        hex_digest = lambda value: isinstance(value, str) and re.fullmatch(r'[0-9a-f]{64}', value)
        if desired['kind'] == 'dependency':
            if not isinstance(identity['ref'], str) or not re.fullmatch(r'[0-9a-fA-F]{40}', identity['ref']):
                return 'unmanaged'
            if not isinstance(identity['license'], str) or not identity['license'].strip():
                return 'unmanaged'
            licenses, support = identity['license_files'], identity['support']
            if not isinstance(licenses, list) or not licenses or not isinstance(support, list):
                return 'unmanaged'
            for item in licenses:
                safe_path(item)
            for item in support:
                if not isinstance(item, dict) or set(item) != {'source', 'target'}:
                    return 'unmanaged'
                safe_path(item['source'], root_ok=True)
                safe_path(item['target'])
            if 'exclude' in identity:
                if not isinstance(identity['exclude'], list) or not identity['exclude']:
                    return 'unmanaged'
                for item in identity['exclude']:
                    safe_path(item)
            # Attribution must agree with the receipt's claimed installed pin.
            notice_path = target / 'UPSTREAM-NOTICE.txt'
            if notice_path.is_symlink():
                return 'unmanaged'
            notice = notice_path.read_text(encoding='utf-8')
            if not notice.startswith('{}\nCommit: {}\n'.format(identity['repo'], identity['ref'])):
                return 'unmanaged'
        elif not hex_digest(identity['content']) or identity['content'] != receipt.get('digest'):
            return 'unmanaged'
        if not hex_digest(receipt.get('digest')):
            return 'unmanaged'
        if content_digest(target) != receipt['digest']:
            return 'modified'
        return 'unchanged' if identity == desired else 'update'
    except (ValueError, OSError, UnicodeError):
        return 'unmanaged'


def skill_files(root):
    """Every file of an installed or staged skill, without our own records and caches."""
    files = {}
    for path in root.rglob('*'):
        relative = path.relative_to(root)
        if path.is_symlink():
            raise ValueError('Refusing content symlink: ' + str(path))
        if (not path.is_file() or path.suffix == '.pyc' or '__pycache__' in relative.parts
                or relative.parts[0] in {RECEIPT, 'UPSTREAM-NOTICE.txt', 'upstream-licenses'}):
            continue
        files[relative.as_posix()] = path.read_bytes().replace(b'\r\n', b'\n')
    return files


def same_skill(installed, staged):
    """True only when nothing was added, removed or edited. Line endings don't count."""
    try:
        return skill_files(installed) == skill_files(staged)
    except (ValueError, OSError):
        return False


def safe_path(value, root_ok=False):
    if not isinstance(value, str) or not value or '\\' in value or ':' in value:
        raise ValueError('Unsafe relative path: ' + repr(value))
    path = PurePosixPath(value)
    if path.is_absolute() or '..' in path.parts or (value == '.' and not root_ok):
        raise ValueError('Unsafe relative path: ' + value)
    for part in path.parts:
        if (part.endswith(('.', ' ')) or re.search(r'[<>"|?*\x00-\x1f]', part)
                or re.fullmatch(r'(?i:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?', part)):
            raise ValueError('Unsafe Windows path: ' + value)
    return path


def skill_name(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError('Missing or unsafe SKILL.md: ' + str(path))
    text = path.read_text(encoding='utf-8-sig')
    match = re.match(r'\A---\s*\n(.*?)\n---(?:\s*\n|\s*\Z)', text, re.S)
    name = re.search(r'''^name:[ \t]*(["']?)([\w-]+)\1[ \t]*$''', match[1], re.M) if match else None
    if not name:
        raise ValueError('Missing simple frontmatter name: ' + str(path))
    return name[2]


def load_manifest(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('schema_version') != 1 or not isinstance(data.get('packages'), list):
        raise ValueError('Unsupported dependency manifest')
    ids, names = set(), {'universal-web-dev'}
    for package in data['packages']:
        ident = package.get('id')
        if not isinstance(ident, str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]*', ident) or ident in ids:
            raise ValueError('Invalid or duplicate package id')
        ids.add(ident)
        if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', package.get('repo', '')):
            raise ValueError('Expected GitHub owner/repo')
        if not re.fullmatch(r'[0-9a-fA-F]{40}', package.get('ref', '')):
            raise ValueError('Dependency must be pinned to a full commit SHA')
        profiles = package.get('profiles')
        if not isinstance(profiles, list) or not profiles or not set(profiles) <= PROFILES:
            raise ValueError('Invalid dependency profiles')
        if not isinstance(package.get('license'), str) or not package['license'].strip():
            raise ValueError('Missing license label')
        licenses = package.get('license_files')
        if not isinstance(licenses, list) or not licenses:
            raise ValueError('Missing license files')
        for item in licenses:
            safe_path(item)
        if not isinstance(package.get('skills'), list):
            raise ValueError('Missing skills list')
        for skill in package['skills']:
            name = skill.get('name', '')
            if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name) or name in names:
                raise ValueError('Invalid or duplicate skill name')
            names.add(name)
            safe_path(skill.get('path'), root_ok=True)
            support = skill.get('support', [])
            if not isinstance(support, list):
                raise ValueError('Invalid support list')
            exclude = skill.get('exclude', [])
            if not isinstance(exclude, list):
                raise ValueError('Invalid exclude list')
            required = skill.get('required_files', [])
            if not isinstance(required, list):
                raise ValueError('Invalid required_files list')
            for item in required:
                required_path = safe_path(item)
                if any(required_path.is_relative_to(safe_path(e)) for e in exclude):
                    raise ValueError('Required file must not be excluded')
            for item in exclude:
                if safe_path(item).parts[0] in {'SKILL.md', 'UPSTREAM-NOTICE.txt', 'upstream-licenses'}:
                    raise ValueError('Exclude must not remove entrypoint or attribution')
            for item in support:
                safe_path(item.get('source'), root_ok=True)
                target = safe_path(item.get('target'))
                if target.parts[0] in {'SKILL.md', 'UPSTREAM-NOTICE.txt', 'upstream-licenses'}:
                    raise ValueError('Support must not replace entrypoint or attribution')
        if not package['skills'] and not package.get('manual_reason'):
            raise ValueError('Empty package requires manual_reason')
    return data


def default_dest(host='codex'):
    folder, variable = HOSTS[host]
    if variable and os.environ.get(variable):
        return Path(os.environ[variable]) / 'skills'
    return Path.home().joinpath(*folder.split('/'))


def download(package):
    url = 'https://codeload.github.com/{}/zip/{}'.format(package['repo'], package['ref'])
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read(MAX_DOWNLOAD + 1)
    if len(data) > MAX_DOWNLOAD:
        raise ValueError('Archive exceeds download limit')
    return data


def unpack(data, target, selected_paths=None, excluded_paths=()):
    if len(data) > MAX_DOWNLOAD:
        raise ValueError('Archive exceeds download limit')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        items = archive.infolist()
        if len(items) > MAX_FILES or sum(item.file_size for item in items) > MAX_EXPANDED:
            raise ValueError('Archive exceeds extraction limits')
        roots, seen, selected_items = set(), set(), []
        selections = [safe_path(p, root_ok=True) for p in selected_paths] if selected_paths is not None else None
        exclusions = [safe_path(p) for p in excluded_paths]
        for item in items:
            path = safe_path(item.filename.rstrip('/'))
            mode = item.external_attr >> 16
            folded = str(path).casefold()
            if folded in seen:
                raise ValueError('Duplicate archive path')
            seen.add(folded)
            roots.add(path.parts[0])
            relative = PurePosixPath(*path.parts[1:])
            selected = selections is None or any(relative.is_relative_to(p) or p.is_relative_to(relative) for p in selections)
            # Excluded paths are never extracted, so their file types are never trusted or written.
            selected = selected and not any(relative.is_relative_to(p) for p in exclusions)
            if selected:
                if stat.S_ISLNK(mode) or (stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR)):
                    raise ValueError('Selected archive path is a symlink or special file: ' + str(relative))
                selected_items.append(item)
        if len(roots) != 1:
            raise ValueError('Expected one archive root')
        for item in selected_items:
            path = target.joinpath(*PurePosixPath(item.filename).parts)
            if item.is_dir():
                path.mkdir(parents=True, exist_ok=True)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(item) as source, path.open('xb') as output:
                    shutil.copyfileobj(source, output, length=65536)
                permissions = (item.external_attr >> 16) & 0o777
                if permissions:
                    os.chmod(path, permissions)
        return target / roots.pop()


def copy_safe(source, target):
    if source.is_symlink():
        raise ValueError('Refusing source symlink: ' + str(source))
    if source.is_dir():
        target.mkdir(parents=True, exist_ok=True)
        for child in source.iterdir():
            if child.name == '__pycache__' or child.suffix == '.pyc':
                continue
            copy_safe(child, target / child.name)
    elif source.is_file():
        if target.exists():
            raise ValueError('Copy collision: ' + str(target))
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        os.chmod(target, stat.S_IMODE(source.stat().st_mode) & 0o777)
    else:
        raise ValueError('Missing source: ' + str(source))


def locate_existing(dest, name):
    preferred = dest / name
    if preferred.is_symlink():
        raise ValueError('Refusing destination symlink: ' + str(preferred))
    matches = []
    if dest.exists():
        for folder in dest.iterdir():
            if folder.is_symlink() or not folder.is_dir():
                continue
            try:
                declared = skill_name(folder / 'SKILL.md')
            except (ValueError, UnicodeError):
                continue
            if declared == name:
                matches.append(folder)
    if preferred.exists() and preferred not in matches:
        raise ValueError('Destination has unrelated content: ' + str(preferred))
    if len(matches) > 1:
        raise ValueError('Multiple installed folders declare name: ' + name)
    return matches[0] if matches else preferred


def commit(staged, destinations, dest):
    # All writes and renames stay under these resolved, verified roots.
    dest = dest.resolve()
    backup_root = dest.parent / (dest.name + '-backups')
    if backup_root.is_symlink():
        raise ValueError('Refusing backup symlink')
    backup = backup_root / uuid.uuid4().hex
    changes = []
    dest.mkdir(parents=True, exist_ok=True)
    try:
        for name, target in destinations.items():
            if target.parent.resolve() != dest:
                raise ValueError('Destination escaped skills directory')
            old = None
            if target.exists():
                backup.mkdir(parents=True, exist_ok=True)
                old = backup / target.name
                os.replace(target, old)
            changes.append((target, old, False))
            os.replace(staged / name, target)
            changes[-1] = (target, old, True)
    except BaseException:
        for target, old, installed in reversed(changes):
            if installed:
                # Move our installed folder back to owned staging; never delete user folders.
                os.replace(target, staged / target.name)
            if old:
                os.replace(old, target)
        raise
    if backup.exists():
        print('Backups: ' + str(backup))


def no_longer_required(dest, manifest):
    """Folders this installer put in dest for a companion the lock no longer lists. Never touched."""
    wanted = {skill['name'] for package in manifest['packages'] for skill in package['skills']}
    found = []
    if not dest.is_dir():
        return found
    for folder in sorted(dest.iterdir(), key=lambda p: p.name):
        receipt = folder / RECEIPT
        if folder.is_symlink() or not folder.is_dir() or receipt.is_symlink() or not receipt.is_file():
            continue
        try:
            identity = json.loads(receipt.read_text(encoding='utf-8')).get('identity', {})
        except (ValueError, OSError, UnicodeError, AttributeError):
            continue
        name = identity.get('name') if isinstance(identity, dict) else None
        if isinstance(identity, dict) and identity.get('kind') == 'dependency' and isinstance(name, str) and name not in wanted:
            found.append((name, folder))
    return found


def report_no_longer_required(dest, manifest):
    for name, folder in no_longer_required(dest, manifest):
        print('no longer required {} -> {} (kept; remove it yourself if you no longer use it)'.format(name, folder))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', action='append', choices=sorted(PROFILES | RETIRED_PROFILES | {'all'}))
    parser.add_argument('--host', choices=sorted(HOSTS), default='codex', help='Default skills directory when --dest is omitted')
    parser.add_argument('--dest', type=Path)
    parser.add_argument('--manifest', type=Path, default=SOURCE_ROOT / 'dependencies.lock.json')
    parser.add_argument('--apply', action='store_true')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--update', action='store_true', help='Explicitly replace existing skills, retaining backups')
    mode.add_argument('--sync', action='store_true', help='Update unchanged receipt-managed skills to the lock pins')
    args = parser.parse_args(argv)
    manifest = load_manifest(args.manifest)
    for retired in sorted(set(args.profile or []) & RETIRED_PROFILES):
        print("Profile '{}' is no longer needed: its only skill was removed in 1.1.0.".format(retired))
    profiles = set(args.profile or ['all']) - RETIRED_PROFILES
    selected = [p for p in manifest['packages'] if 'all' in profiles or profiles.intersection(p['profiles'])]
    dest = (args.dest or default_dest(args.host)).expanduser().absolute()
    if dest.is_symlink():
        raise ValueError('Refusing destination symlink')
    dest = dest.resolve()
    entries = [('universal-web-dev', None, None)]
    for package in selected:
        if package.get('manual_reason'):
            print('Manual: {}: {}'.format(package['id'], package['manual_reason']))
        entries.extend((s['name'], package, s) for s in package['skills'])
    pending, compare = [], set()
    for name, package, skill in entries:
        link = dest / name
        if package is None and link.is_symlink() and link.resolve() == SOURCE_ROOT:
            # skills.sh links each tool's folder to one main copy; this is that copy.
            print('skip (this copy is running the installer) {} -> {}'.format(name, link))
            continue
        target = locate_existing(dest, name)
        if package and package.get('canonical_folders') and target.name != name:
            raise ValueError('canonical folder required for {}: found {}; review and manually relocate it to {} before retrying, because this package uses sibling references'.format(name, target, dest / name))
        action = 'install'
        if target.exists():
            if args.update:
                action = 'update'
            elif args.sync:
                status = managed_status(target, desired_identity(name, package, skill))
                action = 'update' if status == 'update' else 'skip (' + status + ')'
                if status == 'unmanaged' and package and not os.path.lexists(target / RECEIPT):
                    if target.resolve() != target:
                        action = 'skip (linked to {})'.format(target.resolve())
                    else:
                        action = 'compare'
                        compare.add(name)
            else:
                action = 'skip'
            if package is None and target.resolve() == SOURCE_ROOT:
                # Installed by copying the whole skill folder (for example `npx skills add`)
                # and run from that copy: never replace the folder this script runs from.
                action = 'skip (this copy is running the installer)'
        note = ' (no install record; taken over with a backup if it matches this release, otherwise kept)' if action == 'compare' else ''
        print('{} {} -> {}{}'.format(action, name, target, note))
        if action in {'install', 'update', 'compare'}:
            pending.append((name, package, skill, target))
    report_no_longer_required(dest, manifest)
    if not args.apply or not pending:
        return 0
    # Stage on the destination filesystem; installation starts only after all checks pass.
    ancestor = dest.parent
    while not ancestor.exists():
        ancestor = ancestor.parent
    with tempfile.TemporaryDirectory(prefix='skill-install-', dir=ancestor) as scratch:
        scratch = Path(scratch)
        staged = scratch / 'staged'
        staged.mkdir()
        repositories, unreachable, kept = {}, set(), set()
        needed = {(p['repo'], p['ref']) for n, p, _, _ in pending if p and n not in compare}
        for name, package, skill, target in pending:
            output = staged / name
            if package is None:
                output.mkdir()
                for item in WRAPPER_FILES:
                    source = SOURCE_ROOT / item
                    if source.exists():
                        copy_safe(source, output / item)
                errors = package_document_errors(output)
                if errors:
                    raise ValueError('; '.join(errors))
            else:
                key = (package['repo'], package['ref'])
                if key in unreachable:
                    kept.add(name)
                    print('kept {} (its source could not be reached, so it was not compared)'.format(name))
                    continue
                if key not in repositories:
                    paths, excluded = set(), set()
                    for _, candidate, candidate_skill, _ in pending:
                        if candidate and (candidate['repo'], candidate['ref']) == key:
                            paths.add(candidate_skill['path'])
                            excluded.update(str(PurePosixPath(candidate_skill['path'], e)) for e in candidate_skill.get('exclude', []))
                            paths.update(s['source'] for s in candidate_skill.get('support', []))
                            paths.update(candidate['license_files'])
                    print('Source: {} @ {}'.format(*key), flush=True)
                    try:
                        data = download(package)
                    except OSError:
                        if key in needed:
                            raise
                        unreachable.add(key)
                        kept.add(name)
                        print('kept {} (its source could not be reached, so it was not compared)'.format(name))
                        continue
                    repositories[key] = unpack(data, scratch / ('archive-' + str(len(repositories))),
                                               selected_paths=sorted(paths), excluded_paths=sorted(excluded))
                repository = repositories[key]
                copy_safe(repository.joinpath(*safe_path(skill['path'], True).parts), output)
                for support in skill.get('support', []):
                    copy_safe(repository.joinpath(*safe_path(support['source'], True).parts), output.joinpath(*safe_path(support['target']).parts))
                for license_file in package['license_files']:
                    copy_safe(repository.joinpath(*safe_path(license_file).parts), output / 'upstream-licenses' / license_file)
                notice = '{}\nCommit: {}\nLicense: {}\nUpstream content retains its original license.\n'.format(package['repo'], package['ref'], package['license'])
                if skill.get('exclude'):
                    notice += 'Not installed: {}\n'.format(', '.join(skill['exclude']))
                (output / 'UPSTREAM-NOTICE.txt').write_text(notice, encoding='utf-8')
            if skill_name(output / 'SKILL.md') != name:
                raise ValueError('SKILL.md name does not match manifest: ' + name)
            for required in (skill or {}).get('required_files', []):
                if not output.joinpath(*safe_path(required).parts).is_file():
                    raise ValueError('Missing required file for {}: {}'.format(name, required))
            if (output / RECEIPT).exists():
                raise ValueError('Source contains reserved install receipt: ' + name)
            receipt = {'version': 1, 'identity': desired_identity(name, package, skill),
                       'digest': content_digest(output)}
            (output / RECEIPT).write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
            if name in compare and not same_skill(target, output):
                kept.add(name)
                print('kept {} (it differs from this release, so it may be customized; not updated)'.format(name))
        commit(staged, {name: target for name, _, _, target in pending if name not in kept}, dest)
        for name in sorted(compare - kept):
            print('taken over {} (it matches this release; later updates include it)'.format(name))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError, zipfile.BadZipFile) as error:
        raise SystemExit('Install failed: ' + str(error))
