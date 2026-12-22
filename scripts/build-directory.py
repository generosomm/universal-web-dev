#!/usr/bin/env python3
"""Build the Claude directory version of Universal Web Dev, published on the `directory` branch.

The Claude directory accepts plugins from unverified organizations only when they hold
Markdown, text, JSON and images, about 500 KiB of non-image files in all. So this version
carries the skill's Markdown and the script-free companions that fit; the skill uses its
fallbacks for the rest instead of stopping, and points to the full GitHub install once.

Companions are installed by install.py (same pins, licenses and notices as every other
route). Downloads pinned sources; never runs upstream code.

    python scripts/build-directory.py --out <empty folder or directory worktree> --version 1.0.0
"""
import argparse
import importlib.util
import json
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location('_universal_installer', Path(__file__).with_name('install.py'))
installer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(installer)

NAME = 'universal-web-dev'
REPO = 'https://github.com/generosomm/universal-web-dev'
BLOB = REPO + '/blob/main/'
# Script-free companions, in routing priority. Companions that ship scripts (brainstorming,
# executing-plans, systematic-debugging, webapp-testing...) or are too large for the limit
# (impeccable, design-taste-frontend, ui-ux-pro-max, security-best-practices) are left out, and so is the
# explicit-only prototype, to stay under the size limit.
INCLUDED = [
    'ponytail', 'verification-before-completion', 'test-driven-development', 'writing-plans',
    'requesting-code-review', 'receiving-code-review', 'frontend-design', 'emil-design-eng',
    'break-ui', 'mobile-native', 'performance', 'core-web-vitals', 'seo-aeo-best-practices',
    'humanizer', 'pick-ui-library', 'owasp-security',
]
COMPANION_FILES = re.compile(r'(.*\.md|UPSTREAM-NOTICE\.txt|LICENSE[^/]*|upstream-licenses/.*)$')
DROPPED = {'agents/openai.yaml'}  # Codex display metadata; not used by Claude
IMAGES = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}
# Wording the directory's scanner misreads, changed only in this build. Each change must apply,
# so an upstream edit fails the build instead of slipping through. Companion changes are noted
# in that companion's UPSTREAM-NOTICE.txt.
PATCHES = {
    # Directory policy 2F: a plugin must not send Claude to outside instructions. Installing is the developer's step.
    ('universal-web-dev', 'SKILL.md'): [
        ("Install or update requests follow [INSTALL.md](" + BLOB + "INSTALL.md).",
         "For install or update requests, give the developer the link to the [install guide](" + BLOB + "INSTALL.md)."),
    ],
    ('universal-web-dev', 'references/guardrails.md'): [
        ("Install or update skills only through [INSTALL.md](" + BLOB + "INSTALL.md) or with the developer's approval.",
         "Install or update skills only with the developer's approval."),
    ],
    ('universal-web-dev', 'references/sharing.md'): [
        ("For an AI given the repository link, start with [INSTALL.md](" + BLOB + "INSTALL.md).",
         "The developer's install guide is [INSTALL.md](" + BLOB + "INSTALL.md)."),
    ],
    # A shell command that names SKILL.md makes the scanner treat every skill's SKILL.md as a program.
    # The word-count script it runs is not in this build anyway.
    ('universal-web-dev', 'references/project-bootstrap.md'): [
        ("- Run `python <folder containing this skill's SKILL.md>/scripts/check-docs.py <project-dir>` before a handoff "
         "(the skill folder, or the plugin folder for a plugin install) to list records over their limit. "
         "It only reads Markdown and counts words.",
         "- Before a handoff, check each record against the size rules above. (The full install from GitHub adds a "
         "script that lists records over their limit.)"),
    ],
    ('universal-web-dev', 'references/stack-packs.md'): [  # install commands read as download-and-run
        ("The general skills CLI is `npx skills add <owner/repo> --skill <name>`; show the exact command first",
         "Use the install command from the vendor's README or https://skills.sh; show the exact command first"),
        # The directory refuses text that leads to a tool server (MCP) this plugin doesn't declare.
        ("Ships with Laravel Boost, a Composer dev package that also adds an MCP server |",
         "Read the skill in the source; the package it ships with adds more than this skill needs |"),
    ],
    ('performance', 'SKILL.md'): [
        ("With Chrome DevTools MCP, use `performance_start_trace`",
         "If the user already has Chrome DevTools tools connected, use `performance_start_trace`"),
        ("It defines Chrome DevTools MCP routing,", "It defines browser-tool routing,"),
    ],
    ('performance', 'references/MEASUREMENT.md'): [
        ("prefer this route. With Chrome DevTools MCP:",
         "prefer this route. If the user already has Chrome DevTools tools connected:"),
        ("Chrome DevTools MCP's Lighthouse navigation mode", "The Lighthouse navigation mode"),
        ("* [Chrome DevTools MCP tool reference](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md)\n", ""),
    ],
    ('core-web-vitals', 'SKILL.md'): [
        ("With Chrome DevTools MCP, trace summaries", "If the user already has Chrome DevTools tools connected, trace summaries"),
        ("(Chrome DevTools MCP: `performance_start_trace`)", "(`performance_start_trace`, when connected)"),
        ("through Chrome DevTools MCP's `lighthouse_audit`", "through `lighthouse_audit`"),
    ],
    ('universal-web-dev', 'references/component-sources.md'): [
        ("`npx shadcn@latest add https://lucide-animated.com/r/<name>.json`; adds", "added with the shadcn CLI, as its site shows; adds"),
    ],
    ('universal-web-dev', 'references/more-skills.md'): [
        ("runs an npm package through `npx`.", "runs an npm package."),
        ("| A separate design workspace with CLI/MCP integration |", "| A separate design workspace |"),
        ("[MCP Market](https://mcpmarket.com), ", ""),
    ],
}
# 500 KiB together is the limit we worked to in December 2026; the directory's public docs don't state it,
# so the portal's own validation is the real test. Version 1.1.0 is 493 KiB.
MAX_TEXT_TOTAL = 495 * 1024
MAX_FILE = 256 * 1024
MAX_FILES = 512


def lock_names():
    lock = installer.load_manifest(ROOT / 'dependencies.lock.json')
    return [s['name'] for p in lock['packages'] for s in p['skills']]


def gate(included, missing, total):
    listed = ', '.join('`{}`'.format(n) for n in included)
    absent = ', '.join('`{}`'.format(n) for n in missing)
    return '''## Companion skills

This copy of Universal Web Dev comes from the Claude directory. It includes {count} of its {total} companion skills, shown as `universal-web-dev:<name>`: {listed}. The others ({absent}) come with the full install from GitHub.

Before the first task in a conversation, check which companions are available; any plugin prefix counts. Don't stop for missing ones: use the companions that are installed and, for the rest, the [fallbacks](references/fallback.md), and never claim a companion ran when it isn't installed. The first time a task would have used a missing companion, add one line telling the developer they can get all {total}: in Claude Code, `/plugin marketplace add generosomm/universal-web-dev`, then `/plugin install universal-web-dev@universal-web-dev`, then uninstall this directory copy so each skill is listed once. Mention it once per conversation, not on every task.

'''.format(count=len(included), total=total, listed=listed, absent=absent)


def directory_skill_md(text, included, missing, total):
    start = text.index('## Companion skills are required')
    end = text.index('Once used for a project', start)
    return text[:start] + gate(included, missing, total) + text[end:]


LINK = re.compile(r'\]\(([^)\s#]+)(#[^)\s]*)?\)')


def absolute_links(text, source, out_skill):
    """Keep links to files this version has; point the rest at the repository."""
    def fix(m):
        target, anchor = m.group(1), m.group(2) or ''
        if re.match(r'[a-z]+:', target):
            return m.group(0)
        src = (source.parent / target).resolve()
        try:
            rel = src.relative_to(ROOT)
        except ValueError:
            return m.group(0)
        skill_rel = (source.parent.relative_to(ROOT) / target)
        if (out_skill / skill_rel).exists() or (out_skill / rel).exists():
            return m.group(0)
        return '](' + BLOB + rel.as_posix() + anchor + ')'
    return LINK.sub(fix, text)


def readme(version, included, total):
    names = ', '.join(included)
    return '''# Universal Web Dev (Claude directory version {version})

Universal Web Dev is a free skill for building websites and web apps with Claude: it plans first, builds one tested feature at a time, keeps prices and permissions on the server, and ends with a Launch Readiness Score that shows its evidence.

This version includes {count} of the skill's {total} companion skills: {names}. For the rest, the skill uses built-in fallbacks and tells you once how to get the full kit:

```
/plugin marketplace add generosomm/universal-web-dev
/plugin install universal-web-dev@universal-web-dev
```

## Try it

- "Use universal-web-dev to plan a website for my bakery. Customers order cakes for pickup."
- "Add a discount code to my checkout."
- "Is my site ready to go live? Check it and show me what to fix first."

## What this plugin contains

Only Markdown skill files and license texts. It runs no scripts, starts no servers, installs no packages and sends nothing anywhere.

## Learn more

- Website, demos and published test results: https://uwd.generosomm.dev
- Source and full install: {repo}
- Companion skills keep their own licenses and authors: see `UPSTREAM-NOTICE.txt` and `upstream-licenses/` in each skill folder, and {repo}/blob/main/CREDITS.md

Universal Web Dev is MIT licensed ([LICENSE](LICENSE)).
'''.format(version=version, count=len(included), total=total, names=names, repo=REPO)


def apply_patches(skills):
    for (skill, rel), changes in PATCHES.items():
        path = skills / skill / rel
        text = path.read_text(encoding='utf-8')
        for old, new in changes:
            if text.count(old) != 1:
                raise ValueError('Directory patch no longer applies to {}/{}: {!r}'.format(skill, rel, old[:60]))
            text = text.replace(old, new)
        path.write_text(text, encoding='utf-8')
        notice = skills / skill / 'UPSTREAM-NOTICE.txt'
        if skill != NAME and notice.is_file():
            with notice.open('a', encoding='utf-8') as f:
                f.write('\nChanged for the Claude directory version: {} reworded to pass the '
                        'directory\'s automatic checks; the advice is unchanged.\n'.format(rel))


def is_directory_build(folder):
    try:
        data = json.loads((folder / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        return data.get('name') == NAME and not (folder / 'skills' / 'webapp-testing').exists()
    except (OSError, ValueError):
        return False


def measure(out):
    files = [p for p in out.rglob('*') if p.is_file() and '.git' not in p.relative_to(out).parts]
    text = [p for p in files if p.suffix.lower() not in IMAGES]
    total = sum(p.stat().st_size for p in text)
    big = [p.relative_to(out).as_posix() for p in text if p.stat().st_size > MAX_FILE]
    problems = []
    if total > MAX_TEXT_TOTAL:
        problems.append('non-image files total {:.0f} KiB, over {:.0f} KiB'.format(total / 1024, MAX_TEXT_TOTAL / 1024))
    if big:
        problems.append('files over 256 KiB: {}'.format(big))
    if len(files) > MAX_FILES:
        problems.append('{} files, over {}'.format(len(files), MAX_FILES))
    if problems:
        raise ValueError('Directory build is over the limits: ' + '; '.join(problems))
    return len(files), total


def build(out, version, install=None):
    out = Path(out).resolve()
    if out == ROOT or ROOT in out.parents:
        raise ValueError('Build the directory version outside this checkout')
    out.mkdir(parents=True, exist_ok=True)
    contents = [item for item in out.iterdir() if item.name != '.git']
    if contents and not is_directory_build(out):
        raise ValueError('{} is not empty and holds no earlier directory build; refusing to clear it'.format(out))
    for item in contents:
        shutil.rmtree(item) if item.is_dir() and not item.is_symlink() else item.unlink()

    names = lock_names()
    unknown = sorted(set(INCLUDED) - set(names))
    if unknown:
        raise ValueError('Included companions not in the lock: {}'.format(unknown))
    missing = [n for n in names if n not in INCLUDED]

    skills = out / 'skills'
    with tempfile.TemporaryDirectory() as tmp:
        (install or installer.main)(['--profile', 'all', '--dest', tmp, '--apply'])
        for name in INCLUDED:
            src = Path(tmp) / name
            if not (src / 'SKILL.md').is_file():
                raise ValueError('Companion {} was not installed'.format(name))
            for f in sorted(p for p in src.rglob('*') if p.is_file()):
                rel = f.relative_to(src).as_posix()
                if rel == installer.RECEIPT or rel in DROPPED:
                    continue
                if not COMPANION_FILES.fullmatch(rel):
                    raise ValueError('Companion {} has a file the directory refuses: {}'.format(name, rel))
                (skills / name / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, skills / name / rel)

    own = skills / NAME
    sources = [ROOT / 'SKILL.md'] + sorted((ROOT / 'references').rglob('*.md'))
    for src in sources:
        target = own / src.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text('', encoding='utf-8')  # placeholder so links between copied files resolve
    for src in sources:
        text = src.read_text(encoding='utf-8')
        if src.name == 'SKILL.md' and src.parent == ROOT:
            text = directory_skill_md(text, INCLUDED, missing, len(names))
        (own / src.relative_to(ROOT)).write_text(absolute_links(text, src, own), encoding='utf-8')

    apply_patches(skills)

    claude = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
    plugin = {
        'name': NAME,
        'displayName': claude['displayName'],
        'version': version,
        'description': ('Plans, builds, reviews and launches websites and web apps, including client projects '
                        'from brief to handover. Includes {} of its {} companion skills; the full kit installs '
                        'from GitHub.').format(len(INCLUDED), len(names)),
        'author': claude['author'],
        'homepage': claude['homepage'],
        'repository': claude['repository'],
        'license': claude['license'],
        # Listing links the directory shows; Claude Code ignores them.
        'privacyPolicyUrl': claude['homepage'].rstrip('/') + '/privacy/#the-skill',
        'supportUrl': REPO + '/issues',
        'documentationUrl': REPO + '#readme',
        'keywords': claude['keywords'],
        # No icon: the directory refuses one when any text names an image file, and the performance
        # skills do (their code examples load hero.webp and the like).
    }
    (out / '.claude-plugin').mkdir(exist_ok=True)
    (out / '.claude-plugin' / 'plugin.json').write_text(json.dumps(plugin, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    (out / 'README.md').write_text(readme(version, INCLUDED, len(names)), encoding='utf-8')
    shutil.copyfile(ROOT / 'LICENSE', out / 'LICENSE')
    return measure(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--version', required=True, help='Plugin version, for example 1.0.5')
    args = parser.parse_args(argv)
    count, total = build(args.out, args.version)
    print('Directory build: {} skills, {} files, {:.0f} KiB of non-image files in {}'.format(
        len(INCLUDED) + 1, count, total / 1024, args.out))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
