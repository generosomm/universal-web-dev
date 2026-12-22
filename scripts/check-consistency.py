#!/usr/bin/env python3
"""Check that the docs and manifests agree with dependencies.lock.json.

Usage: python scripts/check-consistency.py

Fails (exit 1) with one "OUT OF SYNC:" line per problem when:
- a companion count in README.md, its banners, INSTALL.md, the plugin manifests or the bundle and
  marketplace scripts differs from the lock;
- README's numbered skill tables don't list exactly the lock's skills;
- CREDITS.md's package table doesn't list exactly the lock's packages.
Former companions may still be named in references/more-skills.md and release notes.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTED = ['README.md', 'INSTALL.md', '.claude-plugin/plugin.json', '.claude-plugin/marketplace.json',
           'scripts/build-bundle.py', 'scripts/build-marketplace.py',
           '.github/assets/banner-dark.svg', '.github/assets/banner-light.svg']
# A companion count: a two-digit number before "pinned", "companion(s)" or "skills", with at most one word between
# ("34 web skills"). "skill descriptions" is not a companion count, so docs say that count in words.
COUNT = re.compile(r'\b([2-9]\d)(?: |%20|-)(?:[a-z]+ )?(?:pinned|required companion|companion|skills\b)')


def lock(root):
    data = json.loads((root / 'dependencies.lock.json').read_text(encoding='utf-8'))
    packages = {p['id']: p for p in data['packages']}
    skills = [s['name'] for p in data['packages'] for s in p['skills']]
    return packages, skills


def check_consistency(root):
    root = Path(root)
    packages, skills = lock(root)
    problems = []
    for name in COUNTED:
        path = root / name
        if not path.exists():
            continue
        for number in sorted(set(COUNT.findall(path.read_text(encoding='utf-8')))):
            if int(number) != len(skills):
                problems.append('{} says {} companions; the lock has {}'.format(name, number, len(skills)))
    readme = (root / 'README.md').read_text(encoding='utf-8')
    numbered = re.findall(r'^\| (\d+) \| `([\w-]+)` \|', readme, re.M)
    listed = [name for _, name in numbered]
    if [int(n) for n, _ in numbered] != list(range(1, len(numbered) + 1)):
        problems.append('README.md skill table numbering is not 1 to {} in order'.format(len(numbered)))
    for name in sorted(set(listed) - set(skills)):
        problems.append('README.md skill table lists {}, which is not in the lock'.format(name))
    for name in sorted(set(skills) - set(listed)):
        problems.append('README.md skill table is missing {}'.format(name))
    credits = (root / 'CREDITS.md').read_text(encoding='utf-8')
    table = credits.split('| Package |', 1)[1].split('\n\n', 1)[0] if '| Package |' in credits else ''
    credited = re.findall(r'^\| ([a-z0-9][\w-]*) \|', table, re.M)
    for name in sorted(set(credited) - set(packages)):
        problems.append('CREDITS.md credits package {}, which is not in the lock'.format(name))
    for name in sorted(set(packages) - set(credited)):
        problems.append('CREDITS.md is missing package {}'.format(name))
    for line in table.splitlines():
        match = re.match(r'^\| ([a-z0-9][\w-]*) \|', line)
        if match and match.group(1) in packages:
            package = packages[match.group(1)]
            if '{}/tree/{}'.format(package['repo'], package['ref']) not in line:
                problems.append('CREDITS.md row for {} does not link {} at the locked commit'.format(match.group(1), package['repo']))
    return problems


def main():
    problems = check_consistency(ROOT)
    for problem in problems:
        print('OUT OF SYNC:', problem)
    if not problems:
        print('In sync: {} companions'.format(len(lock(ROOT)[1])))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
