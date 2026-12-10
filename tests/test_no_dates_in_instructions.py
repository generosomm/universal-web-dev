import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATE = re.compile(r'\b20\d\d-\d\d-\d\d\b')
# Example values that show a format, not a fact that can go stale.
ALLOWED = {('references/client-workflow.md', 'Phase: 5 Build, scope approved 2026-12-01')}


class NoDatesInInstructionsTests(unittest.TestCase):
    def test_skill_and_references_hold_no_review_dates(self):
        files = [ROOT / 'SKILL.md'] + sorted((ROOT / 'references').rglob('*.md'))
        found = []
        for path in files:
            name = path.relative_to(ROOT).as_posix()
            for line in path.read_text(encoding='utf-8').splitlines():
                if DATE.search(line) and not any(name == f and example in line for f, example in ALLOWED):
                    found.append(name + ': ' + line.strip()[:80])
        self.assertEqual(found, [], 'Move dates to docs/review-dates.md')


if __name__ == '__main__':
    unittest.main()
