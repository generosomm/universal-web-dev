import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / 'hooks' / 'frontend-gate.mjs'
TEAM = ['ui-ux-pro-max', 'emil-design-eng', 'impeccable']


def said(text, **extra):
    return {'type': 'user', 'message': {'role': 'user', 'content': text}, **extra}


def used(tool, **tool_input):
    return {'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'name': tool, 'input': tool_input}]}}


def opened(*names):
    return [used('Skill', skill=name) for name in names]


@unittest.skipUnless(GATE.is_file() and shutil.which('node'), 'needs the plugin package and Node')
class FrontendGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.site = Path(self.tmp.name) / 'work' / 'site'
        self.site.mkdir(parents=True)
        self.start = [said('Make a site'), *opened('universal-web-dev:universal-web-dev')]

    def run_gate(self, rows, event, env=None, **extra):
        transcript = Path(self.tmp.name) / 'transcript.jsonl'
        transcript.write_text('\n'.join(json.dumps(row) for row in rows) + '\nnot json\n', encoding='utf-8')
        payload = {'hook_event_name': event, 'transcript_path': str(transcript), 'cwd': str(self.site), **extra}
        result = subprocess.run(['node', str(GATE)], input=json.dumps(payload), capture_output=True, text=True,
                                encoding='utf-8', env={**os.environ, **(env or {})})
        self.assertEqual((result.returncode, result.stderr), (0, ''))
        return json.loads(result.stdout) if result.stdout.strip() else None

    def write(self, rows, name='index.html', **extra):
        answer = self.run_gate(rows, 'PreToolUse', tool_name='Write', tool_input={'file_path': str(self.site / name)}, **extra)
        if answer is None:
            return None
        self.assertEqual(answer['hookSpecificOutput']['permissionDecision'], 'deny')
        return answer['hookSpecificOutput']['permissionDecisionReason']

    def stop(self, rows, **extra):
        answer = self.run_gate(rows, 'Stop', **extra)
        return answer and answer['reason']

    def picked(self):
        (self.site / 'DESIGN.md').write_text('# Design\n', encoding='utf-8')

    def test_other_work_is_never_touched(self):
        self.assertIsNone(self.write([said('Make a page')]))
        self.assertIsNone(self.write(self.start, 'app.py'))
        self.assertIsNone(self.stop([said('hi'), used('Write', file_path=str(self.site / 'index.html'))]))

    def test_new_site_needs_a_picked_design(self):
        self.assertIn('3 design options', self.write(self.start + opened(*TEAM, 'design-taste-frontend')))
        self.assertIn('direction skill', self.write(self.start, 'design-options/a.html'))
        self.assertIsNone(self.write(self.start + opened('x:design-taste-frontend'), 'design-options/a.html'))

    def test_files_above_the_project_do_not_count(self):
        (self.site.parent / 'package.json').write_text('{}', encoding='utf-8')
        self.assertIn('3 design options', self.write(self.start + opened(*TEAM)))

    def test_existing_projects_skip_the_design_options(self):
        for marker in ('manage.py', 'composer.json', 'mix.exs', 'Gemfile'):
            with self.subTest(marker):
                (self.site / marker).write_text('', encoding='utf-8')
                self.assertIsNone(self.write(self.start + opened(*TEAM), 'templates/orders/list.html'))
                (self.site / marker).unlink()

    def test_every_frontend_skill_is_opened_first(self):
        self.picked()
        reason = self.write(self.start + opened('impeccable:impeccable'))
        self.assertIn('ui-ux-pro-max', reason)
        self.assertNotIn('`impeccable`', reason)
        self.assertIsNone(self.write(self.start + opened(*TEAM)))

    def test_finishing_checks_are_asked_for_once(self):
        page = used('Write', file_path=str(self.site / 'index.html'))
        rows = self.start + opened('design-taste-frontend', *TEAM) + [page]
        self.assertIn('inspect.mjs', self.stop(rows))
        self.assertIn('impeccable', self.stop(rows))
        self.assertIsNone(self.stop(rows, stop_hook_active=True))
        self.assertIsNone(self.stop(rows + [said('Thanks, what does it cost?')]))
        self.assertIsNotNone(self.stop(rows + [said('Stop hook feedback:\nBefore you finish', isMeta=True)]))
        self.assertIn('search.py', self.stop(rows))
        done = [used('Bash', command='node "a b/inspect.mjs" index.html'), used('Bash', command='sh "x/scripts/impeccable" detect index.html')]
        self.assertIn('search.py', self.stop(rows + done))
        search = used('Bash', command='python "x/ui-ux-pro-max/scripts/search.py" "form errors" --domain ux')
        self.assertIsNone(self.stop(self.start + [search] + rows[len(self.start):] + done))

    def test_the_developer_can_turn_it_off(self):
        self.assertIsNone(self.write(self.start + [said('stop universal-web-dev')]))
        self.assertIsNone(self.write(self.start, env={'UWD_FRONTEND_CHECK': 'off'}))
        loaded = said('Base directory for this skill: x\n... stop on "stop universal-web-dev"', isMeta=True)
        self.assertIsNotNone(self.write(self.start + [loaded]))

    def test_a_missing_transcript_lets_work_continue(self):
        result = subprocess.run(['node', str(GATE)], input='{"hook_event_name":"PreToolUse","transcript_path":"nope"}',
                                capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stdout), (0, ''))


if __name__ == '__main__':
    unittest.main()
