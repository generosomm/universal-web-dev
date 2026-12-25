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
        self.fresh = [said('Make a site'), *opened('universal-web-dev:universal-web-dev')]
        self.start = self.fresh + [used('Read', file_path='/kit/references/modern-ui.md'), used('Read', file_path='/kit/references/site-examples.md')]

    def run_gate(self, rows, event, env=None, **extra):
        transcript = Path(self.tmp.name) / 'transcript.jsonl'
        transcript.write_text('\n'.join(json.dumps(row) for row in rows) + '\nnot json\n', encoding='utf-8')
        payload = {'hook_event_name': event, 'transcript_path': str(transcript), 'cwd': str(self.site), **extra}
        result = subprocess.run(['node', str(GATE)], input=json.dumps(payload), capture_output=True, text=True,
                                encoding='utf-8', env={**os.environ, 'CLAUDE_PROJECT_DIR': '', **(env or {})})
        self.assertEqual((result.returncode, result.stderr), (0, ''))
        return json.loads(result.stdout) if result.stdout.strip() else None

    def write(self, rows, name='index.html', content='', **extra):
        answer = self.run_gate(rows, 'PreToolUse', tool_name='Write', tool_input={'file_path': str(self.site / name), 'content': content}, **extra)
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

    def test_installing_a_tool_does_not_make_the_site_old(self):
        package = self.site / 'package.json'
        for text, new in (('{"devDependencies":{"three":"1"}}', True), ('{"devDependencies":{"three":"1"},"scripts":{"test":"x"}}', True), ('{}', False),
                          ('{"devDependencies":{"three":"1","vite":"1"}}', False), ('{"dependencies":{"three":"1"}}', False), ('not json', False)):
            package.write_text(text, encoding='utf-8')
            self.assertEqual(self.write(self.start + opened(*TEAM)) is not None, new, text)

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

    def test_a_refused_page_is_not_a_written_page(self):
        page = used('Write', file_path=str(self.site / 'index.html'))
        page['message']['content'][0]['id'] = 'w1'
        refused = {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'w1', 'is_error': True, 'content': 'blocked'}]}}
        rows = self.start + opened('design-taste-frontend', *TEAM) + [page]
        self.assertIsNotNone(self.stop(rows))
        self.assertIsNone(self.stop(rows + [refused]))

    def test_design_options_without_soft_glass_are_asked_about(self):
        def option(name, css):
            return used('Write', file_path=str(self.site / 'design-options' / name), content=css)
        rows = self.start + opened('design-taste-frontend') + [option('a.html', 'header{position:sticky}')]
        self.assertIn('soft glass', self.stop(rows))
        self.assertIsNone(self.stop(rows, stop_hook_active=True))
        measured = used('mcp__playwright__browser_evaluate', function='() => ({ colouredButtons: 0 })')
        glass = option('b.html', 'header::before{backdrop-filter:blur(16px)}')
        self.assertIn('look-check.js', self.stop(rows + [glass]))
        self.assertIn('look-check.js', self.stop(rows + [measured, glass]))  # measured before the last version
        self.assertIsNone(self.stop(rows + [glass, measured]))
        ran = used('Bash', command='node shots.mjs --eval /kit/scripts/look-check.js')
        self.assertIsNone(self.stop(rows + [glass, ran]))
        for command in ('cat /kit/scripts/look-check.js', 'grep -n colouredButtons notes.md', 'Get-Content look-check.js'):
            self.assertIn('look-check.js', self.stop(rows + [glass, used('Bash', command=command)]))
        edit = used('Edit', file_path=str(self.site / 'design-options' / 'b.html'), new_string='<button>')
        self.assertIn('look-check.js', self.stop(rows + [glass, measured, edit]))
        later = self.stop(self.start + [said('Make it blue'), edit])  # written in an earlier conversation
        self.assertIn('look-check.js', later)
        self.assertNotIn('soft glass', later)
        self.assertIsNone(self.stop(self.start + [option('objects.js', 'export default 1')]))
        self.assertIsNone(self.stop(rows + [said('Go with A')]))

    def test_drawn_items_are_rendered_before_the_look_is_shown(self):
        glass = '<style>nav{backdrop-filter:blur(8px)}</style>'
        measured = used('mcp__playwright__browser_evaluate', function='() => ({ colouredButtons: 0 })')
        def look(content):
            return self.start + [used('Write', file_path=str(self.site / 'design-options' / 'picked.html'), content=glass + content), measured]
        logo = '<header><svg><linearGradient id="g"/><path d="M0 0"/><path d="M1 1"/><path fill="url(#g)" d="M2 2"/></svg></header>'
        self.assertIsNone(self.stop(look(logo + '<svg><path/><path/><path/></svg>' * 4)))
        drawn = '<svg><linearGradient id="tin"/><rect/><ellipse/><path fill="url(#tin)"/></svg>' * 3
        self.assertIn('studio.mjs', self.stop(look(drawn)))
        shared = '<svg><radialGradient id="t"/>' + '<g id="o"><rect/><path fill="url(#t)"/><ellipse/></g>' * 3 + '</svg><svg><use href="#o"/></svg>'
        self.assertIn('studio.mjs', self.stop(look(shared)))
        self.assertIsNone(self.stop(look(drawn) + [used('Bash', command='node /kit/scripts/studio.mjs design-options/objects.js pictures')]))
        self.assertIn('studio.mjs', self.stop(look(drawn) + [used('Bash', command='cat /kit/scripts/studio.mjs')]))
        self.assertIsNone(self.stop(look(drawn + '<img src="../pictures/can.webp" alt="">')))
        self.assertIsNone(self.stop(look('<svg><path d="M0 0"/></svg>')))  # icons only

    def test_quick_sketches_come_before_the_direction_skill_and_the_finish(self):
        self.assertIsNone(self.write(self.start, 'design-options/sketches.html'))
        self.assertIn('quick sketches', self.write(self.start, 'design-options/picked.html'))
        sketch = used('Write', file_path=str(self.site / 'design-options' / 'sketches.html'), content='<h1>3 sketches</h1>')
        self.assertIsNone(self.stop(self.start + [sketch]))
        page = used('Write', file_path=str(self.site / 'index.html'), content='<header>')
        self.assertIn('soft glass', self.stop(self.start + opened('design-taste-frontend', *TEAM) + [sketch, said('A'), page]))

    def test_the_modern_guide_is_read_before_any_option(self):
        name = 'design-options/sketches.html'
        self.assertIn('modern-ui.md', self.write(self.fresh, name))
        self.assertIn('site-examples.md', self.write(self.fresh + [used('Read', file_path='/kit/references/modern-ui.md')], name))
        for call in [used('Bash', command='cat /kit/references/modern-ui.md /kit/references/site-examples.md'), used('Grep', path='/kit/references/modern-ui.md', pattern='.')]:
            also = used('Grep', path='/kit/references/site-examples.md', pattern='.')
            self.assertIsNone(self.write(self.fresh + [call, also], name))
        refused = used('Write', file_path=str(self.site / name), content='x')
        refused['message']['content'][0]['id'] = 'w0'
        error = {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'w0', 'is_error': True}]}}
        self.assertIsNone(self.write(self.fresh + [refused, error], name))  # asked once

    def test_the_stock_cream_look_is_questioned_once(self):
        name = 'design-options/sketches.html'
        stock = '<section>A <i style="background:#f3f2ed"></i><span style="font-family:Georgia,serif">'
        self.assertIn('modern-ui.md', self.write(self.start, name, stock))
        look, direction = 'design-options/picked.html', self.start + opened('frontend-design')
        for page in ('<body style="background:#f3f2ed;font-family:Georgia,serif">', '<style>:root{--ink:#111;--c1:#f3f2ed}body{margin:0;background:var(--c1)}h1{font-family:Lora}</style>',
                     '<style>:root { --paper: #f6f0e0 } h1 { color: #0b2e22 }</style>', '<section style="background:#f3f2ed"><h1 style="color:#0b2e22">',
                     '<style>.app{background:#f6f0e0}h1{font-family:Lora}</style>', '<style>.x{min-height:100dvh;background:#f6f0e0}h1{font-family:Lora}</style>',
                     '<style>:root{--bg-page:#f6f0e0}h1{font-family:Lora}</style>', '<style>:root{--surface:#f6f0e0}h1{font-family:Lora}</style>',
                     '<body class="bg-[#f6f0e0]"><h1 style="font-family:Lora">', '<div class="min-h-screen bg-[#f6f0e0]"><h1 style="font-family:Lora">',
                     '<style>:root{--g:#1f3a2c;--p:#efe9d8}body{background:var(--g)}.s{background:var(--p)}</style>'):
            self.assertIn('modern-ui.md', self.write(direction, look, page), page)
        badges = '<style>body{background:#fff}.low{background:#fff8e1}.ok{color:#1a7f37}</style><section><i class="low">Low</i>'
        self.assertIsNone(self.write(direction, look, badges))
        tokens = '<style>:root{--page:#fff;--low-bg:#fff8e1;--ok:#17503f}body{background:var(--page)}.low{background:var(--low-bg)}</style>'
        self.assertIsNone(self.write(direction, look, tokens))
        self.assertIn('dark green', self.write(self.start, name, '<section>B #fff8e1 #0b2e22 <b style="font-family:system-ui">'))
        fine = ['<section>A #ffffff #0b2e22 #1f8a70', '<section>A #fff #111 #0a66ff <b style="font-family:system-ui,sans-serif">', '<section>A #f3f2ed font-family:Inter,sans-serif<section>B #ffffff Georgia,serif',
                '<section>A #ffffff #1a1a1a Georgia, serif', (ROOT / 'references' / 'templates' / 'sketches.html').read_text(encoding='utf-8')]
        for text in fine:
            self.assertIsNone(self.write(self.start, name, text), text[:60])
        refused = used('Write', file_path=str(self.site / name), content=stock)
        refused['message']['content'][0]['id'] = 'w1'
        error = {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'w1', 'is_error': True}]}}
        self.assertIsNone(self.write(self.start + [refused, error], name, stock))

    def test_the_approved_plan_is_saved_before_the_first_page(self):
        def wrote(name):
            return used('Write', file_path=str(self.site / name), content='x')
        sketched = self.start + [wrote('design-options/sketches.html'), said('A'), *opened('frontend-design', *TEAM)]
        rows = sketched + [wrote('design-options/picked.html'), said('Yes'), wrote('DESIGN.md')]
        self.assertIn('approved plan', self.write(rows))  # no DESIGN.md on disk yet
        self.picked()
        self.assertIn('docs/sprint-plan.md', self.write(rows))
        self.assertNotIn('Only sketches', self.write(rows))
        self.assertIn('Only sketches', self.write(sketched + [wrote('DESIGN.md')]))
        self.assertIsNone(self.write(self.start + opened(*TEAM)))  # not designed in this conversation
        page = wrote('index.html')
        page['message']['content'][0]['id'] = 'w1'
        error = {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'w1', 'is_error': True}]}}
        self.assertIsNone(self.write(rows + [page, error]))  # asked once
        def refused(why):
            return {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': 'w1', 'is_error': True, 'content': why}]}}
        self.assertIsNone(self.write(rows + [page, refused('hook error: ' + self.write(rows)), wrote('DESIGN.md')]))  # also after DESIGN.md is written again
        self.assertIn('approved plan', self.write(rows + [page, refused('This is a new site with no DESIGN.md.')]))
        objects = sketched + [wrote('design-options/objects.js'), wrote('DESIGN.md')]
        self.assertIn('Only sketches', self.write(objects))
        for name, saved in (('PRODUCT.md', False), ('PROJECT.md', False), ('explanation.md', False), ('PLAN.md', True), ('blueprint.md', True), ('S01-plan.md', True)):
            (self.site / name).write_text('x', encoding='utf-8')
            self.assertEqual(self.write(rows) is None, saved, name)
            (self.site / name).unlink()
        (self.site / 'web').mkdir()
        (self.site / 'web' / 'PLAN.md').write_text('x', encoding='utf-8')
        self.assertIsNone(self.write(rows, 'web/index.html'))
        self.assertIn('approved plan', self.write(rows))  # another site's plan
        (self.site / 'docs').mkdir()
        (self.site / 'docs' / 'sprint-plan.md').write_text('# Plan\n', encoding='utf-8')
        self.assertIsNone(self.write(rows))

    def test_the_built_site_keeps_the_soft_glass(self):
        done = [used('Bash', command='python "ui-ux-pro-max/scripts/search.py" x'), used('Bash', command='node "a/inspect.mjs" index.html'),
                used('Bash', command='sh "x/impeccable" detect index.html')]
        done.append(used('mcp__playwright__browser_evaluate', function='() => ({ colouredButtons: 0 })'))
        page = used('Write', file_path=str(self.site / 'index.html'), content='<header>')
        option = used('Write', file_path=str(self.site / 'design-options' / 'a.html'), content='backdrop-filter:blur(1px)')
        team = opened('design-taste-frontend', *TEAM)
        self.assertIsNone(self.stop(self.start + team + [page] + done))  # an existing site: no new look
        rows = self.start + team + [option, said('Go with A'), page] + done
        self.assertIn('soft glass', self.stop(rows))
        fixed = used('Edit', file_path=str(self.site / 'styles.css'), new_string='backdrop-filter:blur(16px)')
        self.assertIsNone(self.stop(rows + [fixed]))

    def prompt(self, rows, text='add a menu page', **extra):
        answer = self.run_gate(rows, 'UserPromptSubmit', prompt=text, **extra)
        return answer and answer['hookSpecificOutput']['additionalContext']

    def test_the_skill_stays_on_after_the_first_use(self):
        self.assertIsNone(self.prompt([said('hi')]))
        self.assertIn('still on', self.prompt(self.start))
        self.assertIsNone(self.prompt(self.start, 'stop universal-web-dev'))
        self.assertIsNone(self.prompt(self.start + [said('stop universal-web-dev')]))
        self.assertIsNone(self.prompt(self.start, env={'UWD_FRONTEND_CHECK': 'off'}))

    def test_a_marked_project_opens_the_skill_in_a_new_conversation(self):
        (self.site / 'AGENTS.md').write_text('Never use universal-web-dev here.\n', encoding='utf-8')
        self.assertIsNone(self.prompt([said('hi')]))
        (self.site / 'AGENTS.md').write_text('This project uses universal-web-dev for all website work.\n', encoding='utf-8')
        self.assertIn('Skill tool', self.prompt([said('hi')]))
        self.assertIsNone(self.prompt([said('stop universal-web-dev')]))
        self.assertIsNone(self.write([said('hi')]))

    def test_the_first_message_of_a_conversation_has_no_transcript_yet(self):
        (self.site / 'CLAUDE.md').write_text('This project uses universal-web-dev for all website work.\n', encoding='utf-8')
        self.assertIn('Skill tool', self.prompt([said('hi')], transcript_path=str(self.site / 'missing.jsonl')))

    def started(self, rows, source, **extra):
        answer = self.run_gate(rows, 'SessionStart', source=source, **extra)
        return answer and answer['hookSpecificOutput']['additionalContext']

    def test_a_shortened_conversation_reads_the_saved_records_first(self):
        self.assertIsNone(self.started([said('hi')], 'compact'))
        self.assertIsNone(self.started(self.start, 'startup'))
        self.assertIn('no saved plan was found', self.started(self.start, 'compact'))
        (self.site / 'docs').mkdir()
        (self.site / 'docs' / 'requests.md').write_text('private words\n', encoding='utf-8')
        note = self.started(self.start, 'compact')
        self.assertIn('just shortened', note)
        self.assertIn('`docs/requests.md`', note)
        self.assertNotIn('PLAN.md', note)
        self.assertNotIn('private words', note)
        self.assertIsNone(self.started(self.start + [said('stop universal-web-dev')], 'compact'))
        self.assertIsNone(self.started(self.start, 'compact', env={'UWD_FRONTEND_CHECK': 'off'}))

    def test_a_cleared_conversation_in_a_marked_project_reads_the_records(self):
        (self.site / 'PLAN.md').write_text('This project uses universal-web-dev for all website work.\n', encoding='utf-8')
        for source in ('clear', 'resume'):
            self.assertIn('`PLAN.md`', self.started([], source, transcript_path=str(self.site / 'missing.jsonl')))

    def test_the_developer_can_turn_it_off(self):
        self.assertIsNone(self.write(self.start + [said('stop universal-web-dev')]))
        self.assertIsNone(self.write(self.start, env={'UWD_FRONTEND_CHECK': 'off'}))
        loaded = said('Base directory for this skill: x\n... stop on "stop universal-web-dev"', isMeta=True)
        self.assertIsNotNone(self.write(self.start + [loaded]))

    def test_pages_anywhere_in_a_plain_site_count(self):
        for existing in ('index.html', 'index.php', 'public/index.html'):
            with self.subTest(existing):
                page = self.site / existing
                page.parent.mkdir(exist_ok=True)
                page.write_text('', encoding='utf-8')
                self.assertIsNone(self.write(self.start + opened(*TEAM), 'blog/first-post.html'))
                page.unlink()
        preview = self.site / 'previews' / 'a.html'
        preview.parent.mkdir()
        preview.write_text('', encoding='utf-8')
        self.assertIn('3 design options', self.write(self.start + opened(*TEAM)))

    def test_changing_folder_keeps_the_project(self):
        (self.site / 'composer.json').write_text('{}', encoding='utf-8')
        inner = self.site / 'resources'
        inner.mkdir()
        rows, name = self.start + opened(*TEAM), 'resources/views/show.blade.php'
        self.assertIsNone(self.write(rows, name, cwd=str(inner), env={'CLAUDE_PROJECT_DIR': str(self.site)}))
        other = Path(self.tmp.name) / 'elsewhere'
        other.mkdir()
        self.assertIsNone(self.write(rows, name, env={'CLAUDE_PROJECT_DIR': str(other)}))

    def test_files_outside_the_project_are_left_alone(self):
        self.assertIsNone(self.write(self.start, '../report.html'))
        page = used('Write', file_path=str(self.site.parent / 'report.html'))
        self.assertIsNone(self.stop(self.start + opened('impeccable') + [page]))

    def test_helpers_are_not_checked(self):
        self.picked()
        self.assertIsNotNone(self.write(self.start))
        self.assertIsNone(self.write(self.start, agent_id='a1'))

    def test_folder_names_above_the_project_are_ignored(self):
        self.site = Path(self.tmp.name) / 'prototype' / 'options' / 'shop'
        self.site.mkdir(parents=True)
        self.assertIn('3 design options', self.write(self.start + opened('design-taste-frontend')))
        self.picked()
        self.assertIn('ui-ux-pro-max', self.write(self.start + opened('design-taste-frontend'), 'src/components/options/Menu.tsx'))

    def test_a_site_scaffolded_in_this_conversation_is_new(self):
        (self.site / 'package.json').write_text('{}', encoding='utf-8')
        rows = self.start + opened(*TEAM)
        page = 'src/pages/index.astro'
        for command in ('npm create astro@latest .', 'npx --yes create-next-app@latest shop', 'laravel new shop',
                        'python manage.py x; django-admin startproject shop'):
            with self.subTest(command):
                self.assertIn('3 design options', self.write(rows + [used('Bash', command=command)], page))
        for command in ('npm install', 'npm init -y', 'npm init playwright@latest', 'npx playwright test'):
            with self.subTest(command):
                self.assertIsNone(self.write(rows + [used('Bash', command=command)], page))
        self.picked()
        self.assertIsNone(self.write(rows + [used('Bash', command='npm create astro@latest .')], page))

    def test_test_files_need_no_design_skills(self):
        self.picked()
        for name in ('src/cart.test.tsx', 'src/Cart.stories.jsx', 'src/__tests__/cart.tsx', 'tests/fixtures/page.html'):
            with self.subTest(name):
                self.assertIsNone(self.write(self.start, name))
                page = used('Write', file_path=str(self.site / name))
                self.assertIsNone(self.stop(self.start + opened('impeccable') + [page]))

    def test_a_linked_folder_is_the_same_project(self):
        (self.site / 'package.json').write_text('{}', encoding='utf-8')
        link = Path(self.tmp.name) / 'link'
        try:
            link.symlink_to(self.site, target_is_directory=True)
        except OSError:
            self.skipTest('links are not allowed here')
        rows = self.start + opened('ui-ux-pro-max')
        answer = self.run_gate(rows, 'PreToolUse', tool_input={'file_path': str(link / 'src' / 'about.astro')})
        self.assertIn('Open these', answer['hookSpecificOutput']['permissionDecisionReason'])

    def test_background_notices_do_not_end_the_request(self):
        rows = self.start + opened('impeccable') + [used('Write', file_path=str(self.site / 'index.html'))]
        for notice in (said('<task-notification>done</task-notification>'), said('[SYSTEM NOTIFICATION - NOT USER INPUT]\nx'),
                       said('Tool loaded.', origin={'kind': 'system'})):
            with self.subTest(notice):
                self.assertIsNotNone(self.stop(rows + [notice]))
        self.assertIsNone(self.stop(rows + [said('Thanks', origin={'kind': 'human'})]))

    def test_a_missing_transcript_lets_work_continue(self):
        result = subprocess.run(['node', str(GATE)], input='{"hook_event_name":"PreToolUse","transcript_path":"nope"}',
                                capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stdout), (0, ''))


if __name__ == '__main__':
    unittest.main()
