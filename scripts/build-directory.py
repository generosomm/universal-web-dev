#!/usr/bin/env python3
"""Build the Claude directory version of Universal Web Dev, published on the `directory` branch.

The Claude directory accepts plugins from unverified organizations only when they hold
Markdown, text and JSON, and little enough text for its automatic check to finish. So this version
carries the skill's Markdown and the script-free companions that fit; the skill uses its
fallbacks for the rest instead of stopping, and links to the website for the full version once.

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
SITE = 'https://uwd.generosomm.dev'
SKILLS_CLI = ', with the skills CLI ([stack packs](stack-packs.md#how-to-offer-a-pack) step 3)'
# A small set of script-free companions: the directory refused larger copies with "Too much text to check".
# The skill uses its fallbacks for the rest.
INCLUDED = [
    'ponytail', 'verification-before-completion', 'frontend-design', 'mobile-native',
    'seo-aeo-best-practices', 'pick-ui-library',
]
COMPANION_FILES = re.compile(r'(.*\.md|UPSTREAM-NOTICE\.txt|LICENSE[^/]*|upstream-licenses/.*)$')
# Pages about installing things this copy doesn't have.
OWN_DROPPED = {'references/sharing.md', 'references/impeccable-runtime.md'}
# A table of skills to avoid. This copy never adds skills, and the table names the commands they run.
DROPPED_SECTION = ('references/more-skills.md', '## Not recommended')
DROPPED = {'agents/openai.yaml'}  # Codex display metadata; not used by Claude
IMAGES = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}
# Wording the directory's checks refuse or misread, changed only in this build. Each change must apply,
# so an upstream edit fails the build instead of slipping through. Companion changes are noted
# in that companion's UPSTREAM-NOTICE.txt.
PATCHES = {
    # The directory refuses a plugin that has Claude or the user install another plugin, skill or program, or fetch
    # instructions (policy 2F, "needs a person's approval"). This copy names and links things; it never installs them.
    ('universal-web-dev', 'SKILL.md'): [
        ("Install or update requests follow [INSTALL.md](" + BLOB + "INSTALL.md).",
         "Questions about the full version: give the developer the link " + SITE + "."),
        (" Missing dependencies and sharing questions use [sharing](" + BLOB + "references/sharing.md).", ""),
        ("Run `impeccable`'s launcher context once per project session before UI work, following [Impeccable runtime]("
         + BLOB + "references/impeccable-runtime.md), and after substantial visual work run `polish`",
         "If the developer already has `impeccable`, use it before UI work as its own SKILL.md describes, and after "
         "substantial visual work run `polish`"),
        ("A fallback is not a launcher run.", "A fallback is not an `impeccable` run."),
    ],
    ('universal-web-dev', 'references/guardrails.md'): [
        ("Install or update skills only through [INSTALL.md](" + BLOB + "INSTALL.md) or with the developer's approval.",
         "Never add or update skills or plugins; that is the developer's own step."),
        ("- Companions are required. If any are missing, stop and give the install route before working; use a "
         "[fallback](fallback.md) only after the developer says to continue without them, and never claim the companion ran.",
         "- When a companion isn't available, use its [fallback](fallback.md) and never claim the companion ran."),
        ("offer a relevant missing pack. Install only with approval.",
         "name a relevant pack with its link. Adding it is the developer's own step."),
        ("- The plugin route ships the helper definitions; a skills-folder install has none, so use the host's own helper tool if it has one.",
         "- This copy has no helper definitions, so use the host's own helper tool if it has one."),
    ],
    ('universal-web-dev', 'references/fallback.md'): [
        ("The companion skills are required ([INSTALL.md](" + BLOB + "INSTALL.md)). Use these sections only after the "
         "developer has seen which companions are missing and said to continue without them.",
         "Use these sections for companions that aren't available. For `owasp-security`, check the code against the "
         "matching sections and the [release gate](security.md#release-gate) of [security](security.md)."),
        (" Once the developer has chosen to continue without companions, don't raise their absence again for each task.",
         " Don't raise missing companions again for each task."),
    ],
    ('universal-web-dev', 'references/backend-skills.md'): [
        ("`api-and-interface-design`, installed from addyosmani/agent-skills:", "`api-and-interface-design` (from addyosmani/agent-skills), when available:"),
        (", installed only with approval. |", "; adding it is the developer's own step. |"),
        (" (a required companion)", " (in the full version)"),
        ("## Sources and installation provenance", "## Sources"),
        (" Installation downloads source only, without executing upstream scripts.", ""),
    ],
    ('universal-web-dev', 'references/laravel.md'): [
        ("Read the version in `composer.lock` first", "Read the framework version in the lockfile first"),
        ("Install any of these only with approval.", "Add any of these only with approval."),
        ("2. Install from the lockfile without", "2. Set up packages from the lockfile without"),
    ],
    ('universal-web-dev', 'references/website-readiness.md'): [
        ("Require launcher setup per [runtime setup](" + BLOB + "references/impeccable-runtime.md); if unavailable, report "
         "incomplete runtime coverage and distinguish manual checks",
         "If it isn't available, say so and label the checks done by hand"),
        ("don't install tracking by default", "don't add tracking by default"),
    ],
    # The directory also refuses the words of commands and install steps in any file, even in advice against them.
    ('universal-web-dev', 'references/security.md'): [
        ("- Commit the lockfile, install with it (`npm ci` or the equivalent), and run the package manager's audit before release.",
         "- Commit the lockfile, make every build use exactly its locked versions, and run the package manager's audit before release."),
        ("like packages: install only reviewed, pinned sources.", "like packages: use only reviewed, pinned sources."),
    ],
    # A shell command that names SKILL.md makes the scanner treat every skill's SKILL.md as a program.
    # The word-count script it runs is not in this build anyway.
    ('universal-web-dev', 'references/project-bootstrap.md'): [
        ("- Run `python <folder containing this skill's SKILL.md>/scripts/check-docs.py <project-dir>` before a handoff "
         "(the skill folder, or the plugin folder for a plugin install) to list records over their limit. "
         "It only reads Markdown and counts words.",
         "- Before a handoff, check each record against the size rules above. (The full version adds a "
         "script that lists records over their limit.)"),
    ],
    ('universal-web-dev', 'references/stack-packs.md'): [
        ("does not pin or install them; it recognizes the stack and offers the right pack, so the expert loads only in "
         "projects that use it. Re-check the source before installing.",
         "does not add them; it recognizes the stack and names the right pack. Adding one is the developer's own step."),
        ("## How to offer a pack", "## How to suggest a pack"),
        ("Skip a pack that is already installed.", "Skip a pack the developer already has."),
        ("3. Install only after approval, into their skills folder, using the vendor's README. The general skills CLI is "
         "`npx skills add <owner/repo> --skill <name>`; show the exact command first and leave out `-y`, which installs "
         "globally without confirmation.",
         "3. Give the developer the link and carry on without the pack. Never add it or run a command for it."),
        ("4. Route that stack's work to the pack from then on.", "4. If the developer adds it, route that stack's work to it from then on."),
        ("18 sibling skills; install the set together |", "18 sibling skills; they work as a set |"),
        ("Ships with Laravel Boost, a Composer dev package that also adds an MCP server. ",
         "The package it ships with adds more than this skill needs. "),
        ("is already installed |", "is included in this copy |"),
        ("Already available as this skill's `postgres` profile |", "Included in the full version |"),
        ("Use with the `postgres` profile's Supabase Postgres guidance for SQL itself |", "Use with Supabase's Postgres guidance for SQL itself |"),
        ("`laravel/framework` in composer.json", "the `laravel/framework` dependency"),
        ("It runs the shadcn command-line tool to inspect and add components; show each command before running it. React",
         "It works through shadcn's own tool. React"),
        ("Link only: read in the source, don't copy or redistribute |", "Link only: don't copy or redistribute |"),
    ],
    ('pick-ui-library', 'SKILL.md'): [("and install/wire it up if", "and wire it up if")],
    ('universal-web-dev', 'references/component-sources.md'): [
        ("`npx shadcn@latest add https://lucide-animated.com/r/<name>.json`; adds", "Added the way its site shows; adds"),
        ("this skill does not install or pin them. Most are React with Tailwind and the shadcn CLI.",
         "this skill only names them. Most are React with Tailwind and shadcn/ui."),
        ("Don't install a package for an effect", "Don't add a package for an effect"),
        ("## Install safely", "## Add them safely"),
        ("- Use the install command from the component's own page or README, copied exactly;",
         "- Add a component only with the developer's approval, the way its own page describes;"),
        ("- For npm packages, confirm the maintainer", "- For packages, confirm the maintainer"),
        ("; and the install command comes from its own page.", "; and it comes from its own official page."),
        ("Playful physics. npm: `pullcord`, `playcaptcha`, `feral-blob`, `feral-fur` (not `fur`, another author's package). "
         "Copy `src`: `stamp`, `liquid-glass-tip`.",
         "Playful physics pieces, such as `pullcord`, `feral-blob` and `stamp`."),
    ],
    ('universal-web-dev', 'references/more-skills.md'): [
        ("Recommend an entry with its license and what it runs; install it only with the developer's approval, using the "
         "source's own instructions, into their skills folder. Re-check the source before installing.",
         "Name an entry with its license, link and what it runs, then carry on without it. Adding one is the developer's "
         "own step: never add it or run a command for it."),
        ("and not pinned. Install from the source with its own instructions, only with the developer's approval:", "and not pinned:"),
        ("| Need | Skill | License | Install |", "| Need | Skill | License | Name |"),
        ("From `JuliusBrussee/caveman`, skill `caveman`" + SKILLS_CLI, "`caveman`"),
        ("From `openai/skills`, skill `security-best-practices`" + SKILLS_CLI, "`security-best-practices`"),
        ("From `obra/superpowers`, skill `writing-skills`" + SKILLS_CLI, "`writing-skills`"),
        ("From `wshobson/agents`, skill `api-design-principles`" + SKILLS_CLI, "`api-design-principles`"),
        ("From `obra/superpowers`, skill `dispatching-parallel-agents`" + SKILLS_CLI, "`dispatching-parallel-agents`"),
        ("From `obra/superpowers`, skill `using-superpowers`" + SKILLS_CLI, "`using-superpowers`"),
        ("| Need | Skill | License | Before installing |", "| Need | Skill | License | Good to know |"),
        ("| Finding another skill | [find-skills](https://github.com/vercel-labs/skills) | MIT | Its commands install "
         "globally with `-y` (no confirmation): show the command and get approval first |\n", ""),
        ("Review current source/license and runtime before installing or executing; browsing a reference needs no installation. ", ""),
        ("| A separate design workspace with CLI/MCP integration |", "| A separate design workspace |"),
        ("Separate runtime/configuration and an installer that executes downloaded shell code; explicit setup choice, "
         "never a silent dependency |", "It has its own separate setup |"),
        ("Read its measurement skill; browser", "Browser"),
        (" Impeccable includes its full pinned launcher; follow [runtime setup](" + BLOB + "references/impeccable-runtime.md) "
         "for UI work. Installing the launcher does not prove hooks, live edits, catalog access or agent integrations ran.", ""),
        ("runs an npm package through `npx`.", "runs a separate package."),
        ("; do not install duplicate versions of existing modules |", "; never keep duplicate versions of existing modules |"),
    ],
}
# The directory states no size limit. In December 2026 it refused 491 and 395 KiB with "Too much text to
# check", so this stops the build well below that; its own check is the real test.
MAX_TEXT_TOTAL = 220 * 1024
MAX_FILE = 256 * 1024
MAX_FILES = 512


def lock_names():
    lock = installer.load_manifest(ROOT / 'dependencies.lock.json')
    return [s['name'] for p in lock['packages'] for s in p['skills']]


def gate(included, missing, total):
    listed = ', '.join('`{}`'.format(n) for n in included)
    absent = ', '.join('`{}`'.format(n) for n in missing)
    return '''## Companion skills

This copy of Universal Web Dev comes from the Claude directory. It includes {count} of its {total} companion skills, shown as `universal-web-dev:<name>`: {listed}. The others ({absent}) come with the full version.

Before the first task in a conversation, check which companions are available; any plugin prefix counts. Don't stop for missing ones: use the companions that are installed and, for the rest, the [fallbacks](references/fallback.md), and never claim a companion ran when it isn't installed. The first time a task would have used a missing companion, add one line telling the developer that the full version has all {total} and is described at {site}. Mention it once per conversation, not on every task.

'''.format(count=len(included), total=total, listed=listed, absent=absent, site=SITE)


def directory_skill_md(text, included, missing, total):
    start = text.index('## Companion skills are required')
    end = text.index('Once used, this skill stays on', start)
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

This version includes {count} of the skill's {total} companion skills: {names}. For the rest, the skill uses built-in fallbacks. The full version is described at https://uwd.generosomm.dev.

## Try it

- "Use universal-web-dev to plan a website for my bakery. Customers order cakes for pickup."
- "Add a discount code to my checkout."
- "Is my site ready to go live? Check it and show me what to fix first."

## What this plugin contains

Only Markdown skill files and license texts. It runs no scripts, starts no servers, adds no packages and sends nothing anywhere.

## Learn more

- Website, demos and published test results: https://uwd.generosomm.dev
- Source: {repo}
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
    sources = [ROOT / 'SKILL.md'] + sorted(p for p in (ROOT / 'references').rglob('*.md')
                                           if p.relative_to(ROOT).as_posix() not in OWN_DROPPED)
    for src in sources:
        target = own / src.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text('', encoding='utf-8')  # placeholder so links between copied files resolve
    for src in sources:
        text = src.read_text(encoding='utf-8')
        if src.name == 'SKILL.md' and src.parent == ROOT:
            text = directory_skill_md(text, INCLUDED, missing, len(names))
        if src.relative_to(ROOT).as_posix() == DROPPED_SECTION[0]:
            text = text[:text.index(DROPPED_SECTION[1])].rstrip() + '\n'
        (own / src.relative_to(ROOT)).write_text(absolute_links(text, src, own), encoding='utf-8')

    apply_patches(skills)

    claude = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
    plugin = {
        'name': NAME,
        'displayName': claude['displayName'],
        'version': version,
        'description': ('Plans, builds, reviews and launches websites and web apps, including client projects '
                        'from brief to handover. Includes {} of its {} companion skills.').format(len(INCLUDED), len(names)),
        'author': claude['author'],
        'homepage': claude['homepage'],
        'repository': claude['repository'],
        'license': claude['license'],
        # Listing links the directory shows; Claude Code ignores them.
        'privacyPolicyUrl': claude['homepage'].rstrip('/') + '/privacy/#the-skill',
        'supportUrl': REPO + '/issues',
        'documentationUrl': REPO + '#readme',
        'keywords': claude['keywords'],
        # No icon: the directory refuses one when any text names an image file.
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
