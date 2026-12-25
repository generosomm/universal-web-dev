import re
import unittest
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1] / 'evals'
GRADER_TYPES = {'llm', 'regex', 'tool_used'}


def frontmatter(path):
    match = re.match(r'\A---\n(.*?)\n---\n', path.read_text(encoding='utf-8'), re.S)
    return dict(line.split(':', 1) for line in match.group(1).splitlines() if ':' in line) if match else None


class EvalFormatTests(unittest.TestCase):
    def cases(self):
        return sorted(p for p in EVALS.iterdir() if p.is_dir() and p.name != 'results')

    def test_every_case_has_prompt_and_typed_graders(self):
        for case in self.cases():
            front = frontmatter(case / 'prompt.md')
            self.assertIsNotNone(front, case.name)
            for key in ('tags', 'max_turns', 'allowed_tools'):
                self.assertIn(key, front, case.name)
            graders = sorted((case / 'graders').glob('*.md'))
            self.assertTrue(graders, case.name)
            for grader in graders:
                self.assertIn(frontmatter(grader)['type'].strip(), GRADER_TYPES, grader)

    def test_blueprint_release_cases_exist(self):
        names = {case.name for case in self.cases()}
        for name in ('blueprint-waits', 'choices-format', 'design-three-options', 'feature-tiers',
                     'casual-trigger', 'ticked-feature-builds', 'aws-kickoff-stays-on-aws',
                     'aws-access-denied-stays-private', 'django-project-stays-django', 'simple-site-simple-stack',
                     'phoenix-project-keeps-stack', 'slice-done-says-next', 'laravel-payslip-tenant-leak',
                     'logs-lead-to-the-cause', 'intern-joins-company-codebase',
                     'approved-plan-still-gets-designs', 'safe-to-launch-covers-setup',
                     'brainstorm-good-choices', 'open-plan-keeps-asking', 'design-unique-minimal',
                     'plan-reuses-parts', 'weak-prompt-gets-workflow', 'setup-before-first-feature',
                     'compact-hides-the-right-things', 'design-creative-compact',
                     'long-project-keeps-requests', 'rename-live-column-in-steps'):
            self.assertIn(name, names)
        self.assertEqual(len(names), 39)
        self.assertFalse((EVALS / 'kickoff-no-scope-question/graders/proceeds-sensibly.md').exists())


if __name__ == '__main__':
    unittest.main()
