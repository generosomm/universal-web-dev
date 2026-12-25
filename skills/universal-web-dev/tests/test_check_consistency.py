import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'check-consistency.py'
COPIED = ['README.md', 'INSTALL.md', 'CREDITS.md', 'SKILL.md', 'dependencies.lock.json', '.claude-plugin',
          'scripts/build-bundle.py', 'scripts/build-marketplace.py', '.github/assets']


def load():
    spec = importlib.util.spec_from_file_location('check_consistency', SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ConsistencyTests(unittest.TestCase):
    def setUp(self):
        self.mod = load()
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.copy = Path(self.temp.name)
        for item in COPIED:
            source, target = ROOT / item, self.copy / item
            target.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if source.is_dir() else shutil.copyfile)(source, target)

    def edit(self, name, old, new):
        path = self.copy / name
        text = path.read_text(encoding='utf-8')
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding='utf-8')

    def test_current_repo_is_consistent(self):
        self.assertEqual(self.mod.check_consistency(ROOT), [])

    def test_wrong_count_is_reported(self):
        self.edit('README.md', '39%20pinned', '34%20pinned')
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('README.md' in p and '34' in p for p in problems), problems)

    def test_wrong_banner_count_is_reported(self):
        self.edit('.github/assets/banner-dark.svg', '39 skills', '34 skills')
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('banner-dark.svg' in p and '34' in p for p in problems), problems)

    def test_removed_skill_named_in_readme_table_is_reported(self):
        self.edit('README.md', '| 1 | `brainstorming` |', '| 1 | `caveman` |')
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('README.md' in p and 'caveman' in p for p in problems), problems)

    def test_count_with_a_word_between_is_reported(self):
        self.edit('README.md', '## Included skills', '## Included skills\n\nIt decides which of its 34 web skills to load.')
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('README.md' in p and '34' in p for p in problems), problems)

    def test_table_numbering_gap_is_reported(self):
        self.edit('README.md', '| 2 | `writing-plans` |', '| 3 | `writing-plans` |')
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('numbering' in p for p in problems), problems)

    def test_wrong_credit_commit_is_reported(self):
        self.edit('CREDITS.md', 'marketingskills/tree/52e78c716af775e50b80f72025413872aa0b09b5',
                  'marketingskills/tree/' + '1' * 40)
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('CREDITS.md' in p and 'copywriting' in p for p in problems), problems)

    def test_missing_credit_is_reported(self):
        text = (self.copy / 'CREDITS.md').read_text(encoding='utf-8')
        line = next(l for l in text.splitlines() if l.startswith('| copywriting |'))
        (self.copy / 'CREDITS.md').write_text(text.replace(line + '\n', ''), encoding='utf-8')
        problems = self.mod.check_consistency(self.copy)
        self.assertTrue(any('CREDITS.md' in p and 'copywriting' in p for p in problems), problems)


if __name__ == '__main__':
    unittest.main()
