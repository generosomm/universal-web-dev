import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r'^[0-9a-f]{40}$')
# Keys claude.ai uploads and the Skills API accept; anything else breaks sharing.
PORTABLE_FRONTMATTER = {'name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'}


def skill_text():
    return (ROOT / 'SKILL.md').read_text(encoding='utf-8')


def frontmatter_keys():
    block = skill_text().split('---', 2)[1]
    return {m.group(1) for m in re.finditer(r'^([A-Za-z][\w-]*):', block, re.M)}


def lock_skills():
    lock = json.loads((ROOT / 'dependencies.lock.json').read_text(encoding='utf-8'))
    return [(package, skill) for package in lock['packages'] for skill in package['skills']]


class PluginManifestTests(unittest.TestCase):
    def setUp(self):
        self.plugin = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        self.market = json.loads((ROOT / '.claude-plugin' / 'marketplace.json').read_text(encoding='utf-8'))
        self.own = self.market['plugins'][0]
        self.companions = self.market['plugins'][1:]

    def test_plugin_name_matches_skill(self):
        self.assertEqual(self.plugin['name'], re.search(r'^name:\s*(\S+)\s*$', skill_text(), re.M).group(1))

    def test_frontmatter_stays_portable(self):
        self.assertLessEqual(frontmatter_keys(), PORTABLE_FRONTMATTER)

    def test_every_companion_has_a_job(self):
        """Being on the required list isn't a job: the workflow must say when each one is used."""
        body = '\n'.join(l for l in skill_text().splitlines()
                         if not l.startswith('This skill works together with these companion skills'))
        unused = {skill['name'] for _, skill in lock_skills() if '`{}`'.format(skill['name']) not in body}
        self.assertEqual(unused, set())

    def test_marketplace_required_fields(self):
        self.assertTrue(self.market['name'])
        self.assertTrue(self.market['owner']['name'])

    def test_first_entry_points_at_this_plugin(self):
        self.assertEqual(self.own['name'], self.plugin['name'])
        self.assertEqual(self.own['source'], './')
        self.assertTrue((ROOT / 'SKILL.md').is_file())

    def test_every_companion_is_a_pinned_dependency(self):
        expected = [(skill['name'], package['repo'], skill.get('plugin_path', skill['path']), package['ref']) for package, skill in lock_skills()]
        found = []
        for entry in self.companions:
            source = entry['source']
            self.assertRegex(source['sha'], SHA)
            repo = source['repo'] if source['source'] == 'github' else source['url'][len('https://github.com/'):-len('.git')]
            found.append((entry['name'], repo, source.get('path', '.'), source['sha']))
        self.assertEqual(sorted(found), sorted(expected))
        self.assertEqual(self.own['dependencies'], [e['name'] for e in self.companions])

    def test_plugin_json_lists_every_dependency(self):
        # `claude plugin update` installs newly added companions only from plugin.json.
        self.assertEqual(self.plugin['dependencies'], self.own['dependencies'])

    def test_removed_companions_are_retired_in_the_marketplace(self):
        # Without this, people who had them see "not found in marketplace" after updating.
        listed = {p['name'] for p in self.market['plugins']}
        for name in ('caveman', 'security-best-practices', 'writing-skills', 'api-design-principles'):
            self.assertIn(name, self.market['renames'])
            self.assertIsNone(self.market['renames'][name])
            self.assertNotIn(name, listed)

    def test_evals_run_on_a_copy_without_dependencies(self):
        spec = importlib.util.spec_from_file_location('run_evals', ROOT / 'scripts' / 'run-evals.py')
        runner = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(runner)
        with tempfile.TemporaryDirectory() as tmp:
            copy = runner.copy_without_dependencies(Path(tmp) / 'copy')
            plugin = json.loads((copy / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
            expected = {k: v for k, v in self.plugin.items() if k != 'dependencies'}
            self.assertEqual(plugin, expected)
            self.assertEqual((copy / 'SKILL.md').read_bytes(), (ROOT / 'SKILL.md').read_bytes())
            self.assertTrue((copy / 'evals' / 'blueprint-waits' / 'prompt.md').is_file())
            self.assertFalse((copy / 'evals' / 'results').exists())
        self.assertEqual(runner.command('claude', 'x', ['--output-dir', 'y']), ['claude', 'plugin', 'eval', 'x', '--output-dir', 'y'])
        self.assertIn('--output-dir', runner.command('claude', 'x', ['--runs', '1']))

    def test_no_upstream_hooks_or_servers_anywhere(self):
        for entry in [self.plugin] + self.market['plugins']:
            for key in ('hooks', 'mcpServers', 'lspServers', 'skills', 'commands'):
                self.assertNotIn(key, entry)
        for folder in ('skills', 'commands'):
            self.assertFalse((ROOT / folder).exists(), folder)
        self.assertFalse((ROOT / '.mcp.json').exists())

    def test_the_only_hook_is_the_automatic_check(self):
        self.assertEqual(sorted(p.name for p in (ROOT / 'hooks').iterdir()), ['frontend-gate.mjs', 'hooks.json'])
        hooks = json.loads((ROOT / 'hooks' / 'hooks.json').read_text(encoding='utf-8'))['hooks']
        self.assertEqual(sorted(hooks), ['PreToolUse', 'SessionStart', 'Stop', 'UserPromptSubmit'])
        self.assertEqual([group['matcher'] for group in hooks['SessionStart']], ['compact|resume|clear'])
        self.assertEqual([group['matcher'] for group in hooks['PreToolUse']], ['Write'])
        for groups in hooks.values():
            for group in groups:
                for hook in group['hooks']:
                    self.assertEqual(hook['command'], 'node "${CLAUDE_PLUGIN_ROOT}/hooks/frontend-gate.mjs"')
        code = (ROOT / 'hooks' / 'frontend-gate.mjs').read_text(encoding='utf-8')
        # It may only read: no network, no other programs, no writing.
        self.assertEqual(sorted(set(re.findall(r"from '([^']+)'", code))), ['node:fs', 'node:path'])
        self.assertRegex(code, r"import \{ existsSync, readFileSync, readdirSync, realpathSync \} from 'node:fs'")
        self.assertNotRegex(code, r'\bfetch\b|WebSocket|XMLHttp|\bimport\(|\brequire\(|\beval\b')

    def test_generated_files_are_current(self):
        result = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'build-marketplace.py'), '--check'],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_no_contact_details_beyond_handle(self):
        for owner in (self.plugin['author'], self.market['owner']):
            self.assertNotIn('email', owner)


class SkillSizeTests(unittest.TestCase):
    def test_skill_survives_a_shortened_conversation(self):
        """Claude Code keeps only the first 5,000 tokens of a skill after compaction. At about 3.2 characters
        a token, 15,000 characters stay under it. Put detail in references/ instead of raising this."""
        self.assertLessEqual(len(skill_text()), 15000)


class CompanionRoutingTests(unittest.TestCase):
    def test_required_list_matches_lock(self):
        text = skill_text()
        section = text.split('## Companion skills are required', 1)[1].split('\n\n', 2)[1]
        listed = re.findall(r'`([\w-]+)`', section)
        self.assertEqual(listed, [skill['name'] for _, skill in lock_skills()])

    def test_every_companion_is_routed(self):
        # Each companion must be named outside the required list, so a task can reach it.
        text = skill_text()
        required = text.split('## Companion skills are required', 1)[1].split('\n\n', 2)[1]
        routing = text.replace(required, '') + ''.join(
            p.read_text(encoding='utf-8') for p in (ROOT / 'references').glob('*.md'))
        missing = [skill['name'] for _, skill in lock_skills() if '`{}`'.format(skill['name']) not in routing]
        self.assertEqual(missing, [])


class HelperAgentTests(unittest.TestCase):
    def agent(self, name):
        text = (ROOT / 'agents' / (name + '.md')).read_text(encoding='utf-8')
        front = re.match(r'\A---\n(.*?)\n---\n', text, re.S).group(1)
        fields = dict(line.split(':', 1) for line in front.splitlines() if ':' in line)
        return {k.strip(): v.strip() for k, v in fields.items()}, text

    def test_helper_agents_are_narrow(self):
        names = sorted(p.stem for p in (ROOT / 'agents').glob('uwd-*.md'))
        self.assertEqual(names, ['uwd-browser-checker', 'uwd-docs-updater', 'uwd-researcher'])
        for name in names:
            fields, text = self.agent(name)
            for key in ('name', 'description', 'tools', 'model'):
                self.assertIn(key, fields, name)
            self.assertEqual(fields['name'], name)
            self.assertIn('agreed', fields['description'], name)
            self.assertNotRegex(text.lower(), r'\bhooks?\b|mcp server', name)
        tools = lambda n: {t.strip() for t in self.agent(n)[0]['tools'].split(',')}
        self.assertLessEqual(tools('uwd-researcher'), {'Read', 'Grep', 'Glob', 'WebFetch', 'WebSearch'})
        self.assertFalse({'Write', 'Edit'} & tools('uwd-browser-checker'))


if __name__ == '__main__':
    unittest.main()
