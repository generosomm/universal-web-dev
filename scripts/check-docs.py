#!/usr/bin/env python3
"""Report a website project's planning records that pass the bootstrap size rules.

Read-only. Counts words in Markdown planning records and never prints their contents.
Usage: python check-docs.py <project-dir> [--json]. Python stdlib only.
"""
import argparse
import json
import re
from pathlib import Path

PLAN_LIMIT = 1000  # one file for the whole blueprint; the empty template is already about 300 words
BRIEF_LIMIT = 400
SPRINT_LIMIT = 400
TESTING_LIMIT = 400
REQUESTS_LIMIT = 1000
HANDOFF_LIMIT = 150
BRIEFS = ('PROJECT.md', 'PRODUCT.md', 'DESIGN.md')
LEDGERS = ('docs/sprint-plan.md', 'PLAN.md')
TABLE_RULE = re.compile(r'^\s*\|?[\s:|-]+\|?\s*$')
HEADING = re.compile(r'^(#{1,6})\s+(.*)$')


def words(text):
    """Count tokens with a letter or digit, so table pipes, rules and heading marks don't count."""
    return sum(1 for line in text.splitlines() if not TABLE_RULE.match(line)
               for token in line.split() if any(ch.isalnum() for ch in token))


def handoff_section(text):
    """Text under the first heading whose title contains 'current handoff', up to the next heading of the same or higher level."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = HEADING.match(line)
        if match and 'current handoff' in match.group(2).lower():
            level = len(match.group(1))
            body = []
            for following in lines[index + 1:]:
                next_heading = HEADING.match(following)
                if next_heading and len(next_heading.group(1)) <= level:
                    break
                body.append(following)
            return '\n'.join(body)
    return None


def read(path):
    try:
        return path.read_text(encoding='utf-8')
    except (OSError, UnicodeError):
        return None


def check(project):
    project = Path(project)
    targets = [('PLAN.md', PLAN_LIMIT)] + [(name, BRIEF_LIMIT) for name in BRIEFS]
    targets.append(('docs/testing.md', TESTING_LIMIT))
    targets.append(('docs/requests.md', REQUESTS_LIMIT))
    sprints = project / 'docs' / 'sprints'
    if sprints.is_dir():
        targets += [(path.relative_to(project).as_posix(), SPRINT_LIMIT) for path in sorted(sprints.glob('*.md'))]
    results = []
    for name, limit in targets:
        text = read(project / name)
        if text is not None:
            results.append({'record': name, 'words': words(text), 'limit': limit})
    for name in LEDGERS:
        text = read(project / name)
        section = handoff_section(text) if text is not None else None
        if section is not None:
            results.append({'record': name + ' (Current handoff)', 'words': words(section), 'limit': HANDOFF_LIMIT})
    for result in results:
        result['status'] = 'over' if result['words'] > result['limit'] else 'ok'
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('project', type=Path)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    if not args.project.is_dir():
        parser.error('not a directory: ' + str(args.project))
    results = check(args.project)
    over = [r for r in results if r['status'] == 'over']
    if args.json:
        print(json.dumps(results, indent=2))
    elif not results:
        print('No planning records found.')
    else:
        for r in results:
            print('{:<5} {:>6} / {:<4} {}'.format(r['status'].upper(), r['words'], r['limit'], r['record']))
        print('{} of {} records over their limit.'.format(len(over), len(results)))
    return 1 if over else 0


if __name__ == '__main__':
    raise SystemExit(main())
