import contextlib
import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('doctor', Path(__file__).parents[1] / 'scripts/doctor.py')
doctor = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(doctor)


class DoctorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.package = self.root / 'package'
        self.package.mkdir()
        self.entry = '---\nname: universal-web-dev\ndescription: Test\n---\n# Example\n'
        (self.package / 'SKILL.md').write_text(self.entry, encoding='utf-8')
        self.manifest = {'schema_version': 1, 'packages': [{'id': 'example', 'repo': 'owner/repo', 'ref': 'a' * 40, 'profiles': ['core'], 'license': 'MIT', 'license_files': ['LICENSE'], 'skills': [{'name': 'example', 'path': 'skills/example'}]}]}
        self.save_manifest()

    def save_manifest(self):
        (self.package / 'dependencies.lock.json').write_text(json.dumps(self.manifest), encoding='utf-8')

    def check(self, roots=None, package_only=True):
        return doctor.check(self.package, roots or [], ['core'], package_only)

    def test_package_only_needs_no_installed_dependencies(self):
        self.assertEqual(self.check()['errors'], [])

    def test_missing_entrypoint_is_reported(self):
        (self.package / 'SKILL.md').unlink()
        self.assertTrue(self.check()['errors'])

    def test_broken_reference_is_reported(self):
        (self.package / 'SKILL.md').write_text(self.entry + '[broken](references/missing.md)', encoding='utf-8')
        self.assertTrue(self.check()['errors'])

    def test_reference_cannot_escape_package(self):
        (self.root / 'private.md').write_text('private', encoding='utf-8')
        (self.package / 'SKILL.md').write_text(self.entry + '[outside](../private.md)', encoding='utf-8')
        self.assertTrue(self.check()['errors'])

    def test_doctor_reports_no_longer_required(self):
        skills = self.root / 'skills'
        for name in ['example', 'universal-web-dev', 'caveman']:
            (skills / name).mkdir(parents=True)
            (skills / name / 'SKILL.md').write_text('---\nname: ' + name + '\ndescription: Test\n---\n', encoding='utf-8')
        receipt = {'version': 1, 'identity': {'kind': 'dependency', 'name': 'caveman'}, 'digest': '0' * 64}
        (skills / 'caveman' / '.universal-web-dev-install.json').write_text(json.dumps(receipt), encoding='utf-8')
        result = self.check([skills], package_only=False)
        self.assertEqual(result['dependencies']['caveman'], 'no longer required')
        self.assertEqual(result['errors'], [])

    def test_missing_new_companion_names_update_step(self):
        skills = self.root / 'skills'
        for name in ['universal-web-dev']:
            (skills / name).mkdir(parents=True)
            (skills / name / 'SKILL.md').write_text('---\nname: ' + name + '\ndescription: Test\n---\n', encoding='utf-8')
        self.manifest['packages'][0]['skills'][0]['name'] = 'copywriting'
        self.save_manifest()
        result = self.check([skills], package_only=False)
        self.assertEqual(result['dependencies']['copywriting'], 'missing')
        text = (Path(__file__).parents[1] / 'SKILL.md').read_text(encoding='utf-8')
        section = text.split('## Companion skills are required', 1)[1].split('\n## ', 1)[0]
        self.assertIn('updated from an earlier version', section)
        self.assertIn('/reload-plugins', section)
        self.assertIn('scripts/install.py --profile all --sync --dest', section)
        self.assertIn('reinstall or update that plugin', section)

    def test_lean_profile_accepted_with_notice(self):
        with patch.object(doctor, 'check', return_value={'errors': [], 'dependencies': {}, 'limits': ''}), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            code = doctor.main(['--package-only', '--profile', 'lean'])
        self.assertEqual(code, 0)
        self.assertIn("Profile 'lean' is no longer needed", out.getvalue())

    def test_missing_dependency_cannot_pass(self):
        result = self.check(package_only=False)
        self.assertEqual(result['dependencies']['example'], 'missing')
        self.assertTrue(result['errors'])

    def test_compatible_skills_in_another_root(self):
        skills = self.root / 'skills'
        for name in ['example', 'universal-web-dev']:
            target = skills / name
            target.mkdir(parents=True)
            (target / 'SKILL.md').write_text('---\nname: ' + name + '\ndescription: Test\n---\n', encoding='utf-8')
        result = self.check([skills], False)
        self.assertEqual(result['errors'], [])
        self.assertEqual(result['dependencies']['example'], 'present')

    def test_incomplete_manifest_cannot_pass_package_only(self):
        for value in [None, []]:
            if value is None:
                self.manifest['packages'][0].pop('skills', None)
            else:
                self.manifest['packages'][0]['skills'] = value
            self.save_manifest()
            self.assertTrue(self.check()['errors'])

    def test_guidance_only_install_cannot_satisfy_required_launcher(self):
        self.manifest['packages'][0]['skills'][0]['required_files'] = ['scripts/launcher']
        self.save_manifest()
        skills = self.root / 'skills'
        for name in ['example', 'universal-web-dev']:
            folder = skills / name
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text('---\nname: ' + name + '\n---\n')
        result = self.check([skills], False)
        self.assertEqual(result['dependencies']['example'], 'incomplete (required files missing)')
        self.assertTrue(result['errors'])
        launcher = skills / 'example/scripts/launcher'
        launcher.parent.mkdir()
        launcher.write_text('not executed')
        self.assertEqual(self.check([skills], False)['errors'], [])

    def test_canonical_family_cannot_be_split_or_aliased(self):
        self.manifest['packages'][0]['canonical_folders'] = True
        self.save_manifest()
        skills = self.root / 'skills'
        for folder, name in [('old-example', 'example'), ('universal-web-dev', 'universal-web-dev')]:
            path = skills / folder
            path.mkdir(parents=True)
            (path / 'SKILL.md').write_text('---\nname: ' + name + '\n---\n', encoding='utf-8')
        self.assertTrue(self.check([skills], False)['errors'])

    def test_installed_wrapper_files_pass_package_check(self):
        # Regression: README linked a file the installer never copies, so every install failed its own check.
        repo, installed = Path(__file__).resolve().parents[1], self.root / 'installed'
        for item in doctor._installer.WRAPPER_FILES:
            if (repo / item).exists():
                doctor._installer.copy_safe(repo / item, installed / item)
        self.assertEqual(doctor.check(installed, [], ['core'], True)['errors'], [])

    def test_default_roots_include_claude_skills(self):
        with patch.dict(os.environ, {'CLAUDE_CONFIG_DIR': str(self.root)}):
            self.assertIn(self.root / 'skills', doctor.default_roots())

    def test_host_checks_only_that_tools_folder(self):
        seen = []
        with patch.object(doctor, 'check', side_effect=lambda package, roots, *rest: seen.append(roots) or {'errors': [], 'dependencies': {}, 'limits': ''}), \
                contextlib.redirect_stdout(io.StringIO()):
            doctor.main(['--host', 'cursor'])
        self.assertEqual(seen, [[Path.home() / '.cursor' / 'skills']])

    def test_manual_dependency_is_not_verified(self):
        self.manifest['packages'][0]['manual_reason'] = 'Requires supported tool'
        self.save_manifest()
        self.assertTrue(self.check(package_only=False)['errors'])


if __name__ == '__main__':
    unittest.main()
