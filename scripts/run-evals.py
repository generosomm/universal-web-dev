#!/usr/bin/env python3
"""Run the behaviour evals on a temporary copy of this plugin, without its dependency list.

plugin.json lists every companion as a dependency, and Claude Code won't load a plugin folder whose
dependencies aren't installed, so `claude plugin eval .` can't test this folder directly. The copy
differs only in that list. Every argument goes to `claude plugin eval`; results land in
evals/results/<time>/ unless --output-dir says otherwise. It uses your plan's usage or API credit.

    python scripts/run-evals.py --model haiku --runs 1 --max-cost-usd 5
"""
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = shutil.ignore_patterns('.git', '__pycache__', 'results', '.superpowers', '.venv', '.env', '.env.*')


def copy_without_dependencies(target):
    shutil.copytree(ROOT, target, ignore=SKIP)
    manifest = target / '.claude-plugin' / 'plugin.json'
    data = json.loads(manifest.read_text(encoding='utf-8'))
    data.pop('dependencies', None)
    manifest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return target


def command(claude, target, args):
    chosen = any(a == '--output-dir' or a.startswith('--output-dir=') for a in args)
    output = [] if chosen else ['--output-dir', str(ROOT / 'evals' / 'results' / time.strftime('%Y%m%d-%H%M%S'))]
    return [claude, 'plugin', 'eval', str(target)] + list(args) + output


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if args in (['-h'], ['--help']):
        print(__doc__)
        return 0
    claude = shutil.which('claude')
    if not claude:
        print('Claude Code (claude) is not on the PATH.', file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory(prefix='uwd-evals-') as scratch:
        target = copy_without_dependencies(Path(scratch) / 'universal-web-dev')
        return subprocess.run(command(claude, target, args)).returncode


if __name__ == '__main__':
    raise SystemExit(main())
