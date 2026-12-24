import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('build_directory', ROOT / 'scripts' / 'build-directory.py')
directory = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(directory)


class BuildDirectoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / 'directory'
        self.names = directory.lock_names()
        # These tests check how the copy is made, with empty stand-ins for the companions, so they can't judge its real
        # size. The full skill has outgrown the directory's limit: a real build refuses until the copy is trimmed
        # (docs/release-checklist.md).
        limit = patch.object(directory, 'MAX_TEXT_TOTAL', 1024 * 1024)
        limit.start()
        self.addCleanup(limit.stop)
        self.extra = {}  # companion name -> {relative path: text}

    def fake_install(self, argv):
        # Stands in for install.py --apply: every companion, with a license, a notice and a receipt.
        dest = Path(argv[argv.index('--dest') + 1])
        for name in self.names:
            folder = dest / name
            (folder / 'upstream-licenses').mkdir(parents=True)
            (folder / 'SKILL.md').write_text('---\nname: {}\ndescription: test\n---\n'.format(name))
            (folder / 'upstream-licenses' / 'LICENSE').write_text('MIT')
            (folder / 'UPSTREAM-NOTICE.txt').write_text('notice')
            (folder / directory.installer.RECEIPT).write_text('{}')
            for (skill, rel), changes in directory.PATCHES.items():
                if skill == name:
                    (folder / rel).parent.mkdir(parents=True, exist_ok=True)
                    (folder / rel).write_text('\n'.join(old for old, _ in changes))
            for rel, text in self.extra.get(name, {}).items():
                (folder / rel).parent.mkdir(parents=True, exist_ok=True)
                (folder / rel).write_text(text)
        return 0

    def test_builds_only_allowed_files(self):
        directory.build(self.out, '1.2.3', install=self.fake_install)
        skills = sorted(p.name for p in (self.out / 'skills').iterdir())
        self.assertEqual(skills, sorted(directory.INCLUDED + ['universal-web-dev']))
        self.assertFalse(list(self.out.glob('skills/*/' + directory.installer.RECEIPT)))
        for p in self.out.rglob('*'):
            if p.is_file():
                self.assertRegex(p.name, r'(\.md|\.txt|\.json|LICENSE)$', p)  # images are refused
        plugin = json.loads((self.out / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        self.assertEqual(plugin['version'], '1.2.3')
        self.assertNotIn('icon', plugin)
        self.assertNotIn('dependencies', plugin)
        self.assertTrue((self.out / 'LICENSE').is_file())
        self.assertIn('{} of the skill\'s {}'.format(len(directory.INCLUDED), len(self.names)),
                      (self.out / 'README.md').read_text(encoding='utf-8'))

    def test_skill_continues_without_missing_companions(self):
        directory.build(self.out, '1.0.0', install=self.fake_install)
        text = (self.out / 'skills/universal-web-dev/SKILL.md').read_text(encoding='utf-8')
        self.assertNotIn('Companion skills are required', text)
        self.assertNotIn('stop before working', text)
        self.assertIn("Don't stop for missing ones", text)
        self.assertIn('https://uwd.generosomm.dev', text)
        self.assertIn('Once used, this skill stays on', text)  # the rest of SKILL.md is kept
        self.assertNotIn('requests follow [INSTALL.md]', text)
        self.assertGreaterEqual((self.out / 'README.md').read_text(encoding='utf-8').count('\n- "'), 3)  # policy 3E

    def test_links_to_files_outside_the_build_point_at_the_repo(self):
        directory.build(self.out, '1.0.0', install=self.fake_install)
        skill = (self.out / 'skills/universal-web-dev/SKILL.md').read_text(encoding='utf-8')
        packs = (self.out / 'skills/universal-web-dev/references/stack-packs.md').read_text(encoding='utf-8')
        self.assertIn('](https://github.com/generosomm/universal-web-dev/blob/main/docs/review-dates.md)', packs)
        self.assertIn('](references/fallback.md)', skill)  # files the build has stay relative
        for md in (self.out / 'skills/universal-web-dev').rglob('*.md'):
            text = md.read_text(encoding='utf-8')
            for target, anchor in directory.LINK.findall(text):
                if not target.startswith('http'):
                    self.assertTrue((md.parent / target).exists(), '{} -> {}'.format(md, target))
                    if anchor:
                        heads = [re.sub(r'[^\w -]', '', h.lower()).strip().replace(' ', '-') for h in
                                 re.findall(r'(?m)^#+ (.+)$', (md.parent / target).read_text(encoding='utf-8'))]
                        self.assertIn(anchor[1:], heads, '{} -> {}'.format(md, target))

    def test_nothing_tells_anyone_to_install_another_plugin_or_skill(self):
        directory.build(self.out, '1.0.0', install=self.fake_install)
        for rel in directory.OWN_DROPPED:
            self.assertFalse((self.out / 'skills/universal-web-dev' / rel).exists(), rel)
        own = [self.out / 'README.md'] + sorted((self.out / 'skills/universal-web-dev').rglob('*.md'))
        for path in own:
            text = path.read_text(encoding='utf-8')
            self.assertNotRegex(text, r'/plugin (marketplace|install)|INSTALL\.md|install\.py|skills CLI|npx skills|skills\.sh|launcher|'
                                      r'sharing\.md|impeccable-runtime|required companion|[Cc]ompanions are required', path)
            # Words the directory's check refuses in any file.
            self.assertNotRegex(text, r'(?i)\b(install|npm|npx|pnpm|yarn|pip|composer|sudo|curl|wget)\b|git checkout', path)

    def test_scanner_rewordings_apply_and_are_noted(self):
        directory.build(self.out, '1.0.0', install=self.fake_install)
        for (skill, rel), changes in directory.PATCHES.items():
            text = (self.out / 'skills' / skill / rel).read_text(encoding='utf-8')
            for old, new in changes:
                self.assertNotIn(old, text)
                self.assertIn(new, text)
            self.assertNotIn('DevTools MCP', text)
            self.assertNotIn('adds an MCP server', text)
        for skill, _ in directory.PATCHES:
            if skill != 'universal-web-dev':
                self.assertIn('Changed for the Claude directory', (self.out / 'skills' / skill / 'UPSTREAM-NOTICE.txt').read_text())
        refs = (self.out / 'skills/universal-web-dev/references/stack-packs.md').read_text(encoding='utf-8')
        self.assertNotIn('npx', refs)
        for path in (self.out / 'skills').rglob('*.md'):
            self.assertNotRegex(path.read_text(encoding='utf-8'), r'`(python|node|bash|sh) [^`]*SKILL\.md', path)

    def test_plugin_json_has_listing_links(self):
        directory.build(self.out, '1.0.0', install=self.fake_install)
        plugin = json.loads((self.out / '.claude-plugin/plugin.json').read_text(encoding='utf-8'))
        self.assertTrue(plugin['privacyPolicyUrl'].startswith('https://uwd.generosomm.dev/privacy/'))
        self.assertEqual(plugin['supportUrl'], 'https://github.com/generosomm/universal-web-dev/issues')
        self.assertIn('documentationUrl', plugin)

    def test_refuses_a_companion_that_ships_a_script(self):
        self.extra = {'ponytail': {'scripts/run.sh': 'echo hi'}}
        with self.assertRaisesRegex(ValueError, 'refuses: scripts/run.sh'):
            directory.build(self.out, '1.0.0', install=self.fake_install)

    def test_fails_over_the_size_limit(self):
        self.extra = {'ponytail': {'big.md': 'x' * (directory.MAX_TEXT_TOTAL + 1)}}
        with self.assertRaisesRegex(ValueError, 'over the limits'):
            directory.build(self.out, '1.0.0', install=self.fake_install)

    def test_refuses_to_clear_an_unrelated_folder(self):
        self.out.mkdir()
        (self.out / 'notes.txt').write_text('keep me')
        with self.assertRaises(ValueError):
            directory.build(self.out, '1.0.0', install=self.fake_install)
        self.assertTrue((self.out / 'notes.txt').exists())


if __name__ == '__main__':
    unittest.main()
