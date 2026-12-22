import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

SPEC = importlib.util.spec_from_file_location('check_docs', Path(__file__).parents[1] / 'scripts/check-docs.py')
check_docs = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_docs)


class CheckDocsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name)

    def write(self, name, text):
        path = self.project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def by_record(self):
        return {r['record']: r for r in check_docs.check(self.project)}

    def test_counts_words_and_ignores_table_rules(self):
        self.assertEqual(check_docs.words('| a | b |\n| --- | :-: |\n\n## one two'), 4)

    def test_brief_over_limit_is_reported(self):
        self.write('PROJECT.md', 'word ' * 401)
        self.write('PRODUCT.md', 'word ' * 400)
        results = self.by_record()
        self.assertEqual(results['PROJECT.md']['status'], 'over')
        self.assertEqual(results['PRODUCT.md']['status'], 'ok')

    def test_plan_with_the_whole_blueprint_has_its_own_limit(self):
        template = (Path(__file__).parents[1] / 'references' / 'templates' / 'blueprint.md').read_text(encoding='utf-8')
        self.write('PLAN.md', template + ' answer' * 600)
        self.assertEqual(self.by_record()['PLAN.md']['status'], 'ok')

    def test_handoff_section_measured_until_next_same_level_heading(self):
        self.write('docs/sprint-plan.md', '# Plan\n## Current handoff\n' + 'now ' * 151
                   + '\n### Detail\nstill handoff\n## Later\n' + 'other ' * 500)
        handoff = self.by_record()['docs/sprint-plan.md (Current handoff)']
        self.assertEqual(handoff['words'], 151 + 3)
        self.assertEqual(handoff['status'], 'over')

    def test_sprint_records_and_missing_files(self):
        self.write('docs/sprints/S01.md', 'a ' * 10)
        results = self.by_record()
        self.assertIn('docs/sprints/S01.md', results)
        self.assertNotIn('DESIGN.md', results)

    def test_exit_code_and_output_never_include_contents(self):
        self.write('PLAN.md', 'secret-value ' * 1001)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = check_docs.main([str(self.project)])
        self.assertEqual(code, 1)
        self.assertNotIn('secret-value', output.getvalue())

    def test_clean_project_passes(self):
        self.write('PLAN.md', 'Phase: 1 Brief\n## Current handoff\nNext: ask about pages.')
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check_docs.main([str(self.project)]), 0)


if __name__ == '__main__':
    unittest.main()
