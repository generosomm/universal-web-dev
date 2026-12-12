import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('build_bundle', ROOT / 'scripts' / 'build-bundle.py')
bundle = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bundle)


class BuildBundleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / 'dist'
        lock = bundle.installer.load_manifest(ROOT / 'dependencies.lock.json')
        self.names = ['universal-web-dev'] + [s['name'] for p in lock['packages'] for s in p['skills']]

    def fake_install(self, argv):
        # Stands in for install.py --apply: one folder per skill, with a receipt to strip.
        dest = Path(argv[argv.index('--dest') + 1])
        for name in self.names:
            (dest / name).mkdir(parents=True)
            (dest / name / 'SKILL.md').write_text('---\nname: {}\n---\n'.format(name))
            (dest / name / bundle.installer.RECEIPT).write_text('{}')
        return 0

    def test_builds_skills_and_one_manifest_per_tool(self):
        names = bundle.build(self.out, '1.2.3', install=self.fake_install)
        self.assertEqual(len(names), 35)
        self.assertFalse(list(self.out.glob('skills/*/' + bundle.installer.RECEIPT)))
        plugin = json.loads((self.out / 'plugin.json').read_text(encoding='utf-8'))
        self.assertEqual((plugin['name'], plugin['version']), ('universal-web-dev', '1.2.3'))
        self.assertEqual(plugin['$schema'], 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json')
        self.assertNotIn('displayName', plugin)  # not allowed by the 1.0.0 schema
        codex = json.loads((self.out / '.codex-plugin/plugin.json').read_text(encoding='utf-8'))
        self.assertEqual((codex['skills'], codex['version']), ('./skills/', '1.2.3'))
        self.assertEqual(plugin['extensions']['com.openai']['interface']['displayName'], 'Universal Web Dev')
        market = json.loads((self.out / '.agents/plugins/marketplace.json').read_text(encoding='utf-8'))
        self.assertEqual(market['plugins'][0]['source'], {'source': 'local', 'path': './'})
        gemini = json.loads((self.out / 'gemini-extension.json').read_text(encoding='utf-8'))
        self.assertEqual(gemini['version'], '1.2.3')
        self.assertTrue((self.out / 'LICENSE').is_file())
        self.assertIn('--ref dist', (self.out / 'README.md').read_text(encoding='utf-8'))

    def test_skill_readme_images_point_at_the_repo(self):
        # .github/ isn't copied into the bundle, so relative image paths in the skill's README would break.
        def install(argv):
            self.fake_install(argv)
            dest = Path(argv[argv.index('--dest') + 1])
            (dest / 'universal-web-dev' / 'README.md').write_text(
                '<source srcset=".github/assets/banner-dark.svg"><img src=".github/assets/banner-light.svg">\n'
                '![shot](.github/assets/shot.jpg) [Install](INSTALL.md)\n', encoding='utf-8')
            return 0
        bundle.build(self.out, '1.0.0', install=install)
        text = (self.out / 'skills/universal-web-dev/README.md').read_text(encoding='utf-8')
        base = 'https://raw.githubusercontent.com/generosomm/universal-web-dev/main/.github/assets/'
        self.assertNotIn('".github/', text)
        self.assertNotIn('(.github/', text)
        for name in ('banner-dark.svg', 'banner-light.svg', 'shot.jpg'):
            self.assertIn(base + name, text)
        self.assertIn('[Install](INSTALL.md)', text)  # links to files the bundle has stay relative

    def test_rebuild_replaces_an_earlier_bundle_but_keeps_git(self):
        bundle.build(self.out, '1.0.0', install=self.fake_install)
        (self.out / '.git').write_text('gitdir: elsewhere')
        (self.out / 'stale.txt').write_text('old')
        bundle.build(self.out, '1.0.1', install=self.fake_install)
        self.assertTrue((self.out / '.git').exists())
        self.assertFalse((self.out / 'stale.txt').exists())

    def test_refuses_to_clear_an_unrelated_folder(self):
        self.out.mkdir()
        (self.out / 'notes.txt').write_text('keep me')
        with self.assertRaisesRegex(ValueError, 'refusing'):
            bundle.build(self.out, '1.0.0', install=self.fake_install)
        self.assertTrue((self.out / 'notes.txt').exists())

    def test_missing_companion_fails_the_build(self):
        self.names.remove('owasp-security')
        with self.assertRaisesRegex(ValueError, 'owasp-security'):
            bundle.build(self.out, '1.0.0', install=self.fake_install)

    def test_refuses_to_build_inside_the_checkout(self):
        with self.assertRaisesRegex(ValueError, 'outside'):
            bundle.build(ROOT / 'dist-test', '1.0.0', install=self.fake_install)


if __name__ == '__main__':
    unittest.main()
