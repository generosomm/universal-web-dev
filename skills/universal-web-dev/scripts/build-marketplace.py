#!/usr/bin/env python3
"""Build the plugin's companion entries from dependencies.lock.json.

Every companion skill becomes one marketplace entry pinned to the locked commit,
and plugin.json and the universal-web-dev entry both list them all as dependencies, so installing or
updating the plugin brings the whole kit. Each entry installs only the skill's own folder, never the upstream
plugin's hooks or MCP servers.

    python scripts/build-marketplace.py          # rewrite both files
    python scripts/build-marketplace.py --check  # exit 1 if they are out of date
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / 'dependencies.lock.json'
MARKET = ROOT / '.claude-plugin' / 'marketplace.json'
PLUGIN = ROOT / '.claude-plugin' / 'plugin.json'
SELF = 'universal-web-dev'
# Former companions. The marketplace's `renames` map tells Claude Code they were removed, so an update
# switches them off instead of showing "not found in marketplace". Append only: never delete an entry.
REMOVED = ('caveman', 'security-best-practices', 'writing-skills', 'api-design-principles', 'using-superpowers',
           'dispatching-parallel-agents')


def companion_entries(lock):
    entries = []
    for package in lock['packages']:
        repo, ref = package['repo'], package['ref']
        for skill in package['skills']:
            # Set when the installer's folder would load a second copy as a plugin (a `skills/` folder is always scanned).
            path = skill.get('plugin_path', skill['path'])
            if path in ('', '.'):
                # The repo root is the skill: a plain pinned GitHub source.
                source = {'source': 'github', 'repo': repo, 'sha': ref}
            else:
                source = {'source': 'git-subdir', 'url': 'https://github.com/{}.git'.format(repo),
                          'path': path, 'sha': ref}
            entries.append({
                'name': skill['name'],
                'source': source,
                'description': 'Companion skill for universal-web-dev, pinned from {}.'.format(repo),
                'homepage': 'https://github.com/{}'.format(repo),
                'license': package['license'],
                'category': 'development',
            })
    names = [e['name'] for e in entries]
    if len(names) != len(set(names)) or SELF in names:
        raise ValueError('Companion skill names must be unique and differ from {}'.format(SELF))
    return entries


def build():
    lock = json.loads(LOCK.read_text(encoding='utf-8'))
    market = json.loads(MARKET.read_text(encoding='utf-8'))
    plugin = json.loads(PLUGIN.read_text(encoding='utf-8'))
    own = [p for p in market['plugins'] if p['name'] == SELF]
    if len(own) != 1:
        raise ValueError('marketplace.json must list {} once'.format(SELF))
    companions = companion_entries(lock)
    names = [e['name'] for e in companions]
    back = sorted(set(REMOVED) & set(names))
    if back:
        raise ValueError('Listed as removed but in the lock: {}'.format(back))
    # `claude plugin update` installs new dependencies only when plugin.json lists them. The cost: the
    # folder no longer loads by itself (--plugin-dir), so scripts/run-evals.py tests a copy without the list.
    own[0]['dependencies'] = names
    plugin['dependencies'] = names
    market['plugins'] = own + companions
    market['renames'] = {name: None for name in REMOVED}
    return market, plugin


def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--check', action='store_true', help='report drift instead of writing')
    args = parser.parse_args()
    market, plugin = build()
    stale = [path.name for path, data in ((MARKET, market), (PLUGIN, plugin))
             if path.read_text(encoding='utf-8').replace('\r\n', '\n') != dump(data)]
    if args.check:
        if stale:
            print('Out of date: {}. Run python scripts/build-marketplace.py'.format(', '.join(stale)))
            return 1
        print('Plugin dependencies match dependencies.lock.json ({} companions).'.format(len(market['plugins']) - 1))
        return 0
    for path, data in ((MARKET, market), (PLUGIN, plugin)):
        path.write_text(dump(data), encoding='utf-8', newline='\n')
    print('Wrote {} companion entries and dependencies.'.format(len(market['plugins']) - 1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
