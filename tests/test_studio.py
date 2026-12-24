"""The photo studio script saves only what its own page sends, and only inside the project."""
import http.client
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'studio.mjs'
PICTURE = b'RIFF\x04\x00\x00\x00WEBPtest'


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class StudioTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.site = Path(folder.name)
        library = self.site / 'node_modules' / 'three' / 'build'
        library.mkdir(parents=True)
        (library / 'three.module.js').write_text('export {}')
        (self.site / 'objects.js').write_text('export default () => ({})')
        (self.site / 'design-options').mkdir()
        (self.site / 'design-options' / 'objects.js').write_text('export default () => ({})')
        (self.site / 'design-options' / 'picked.html').write_text('<h1>Look</h1>')
        (self.site / 'design-options' / '.env').write_text('private')
        (self.site / 'index.html').write_text('<h1>Site</h1>')
        (self.site / 'secret.js').write_text('private')
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            self.port = s.getsockname()[1]

    def command(self, *args):
        return ['node', str(SCRIPT), *args, str(self.port)]

    def start(self, objects='objects.js'):
        server = subprocess.Popen(self.command(objects, 'pictures'), cwd=self.site, stdout=subprocess.PIPE, text=True)
        self.addCleanup(server.stdout.close)
        self.addCleanup(server.wait)
        self.addCleanup(server.kill)
        self.assertIn('Open http://127.0.0.1', server.stdout.readline())

    def ask(self, method, path, body=None, **headers):
        link = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        self.addCleanup(link.close)
        link.request(method, path, body, {k.replace('_', '-'): v for k, v in headers.items()})
        answer = link.getresponse()
        self.assertEqual(answer.getheader('Cross-Origin-Resource-Policy'), 'same-origin')
        return answer.status

    def test_saves_only_from_its_own_page(self):
        self.start()
        own = {'Origin': f'http://127.0.0.1:{self.port}', 'X_Studio': '1'}
        self.assertEqual(self.ask('GET', '/'), 200)
        self.assertEqual(self.ask('GET', '/objects.js'), 200)
        self.assertEqual(self.ask('GET', '/node_modules/three/build/three.module.js'), 200)
        self.assertEqual(self.ask('POST', '/save/paint-can', PICTURE, **own), 200)
        self.assertEqual((self.site / 'pictures' / 'paint-can.webp').read_bytes(), PICTURE)
        self.assertEqual(self.ask('POST', '/save/other', PICTURE, Origin='http://other.test', X_Studio='1'), 403)
        self.assertEqual(self.ask('POST', '/save/other', PICTURE), 403)
        self.assertEqual(self.ask('POST', '/save/other', b'<script>', **own), 400)
        self.assertEqual(self.ask('POST', '/save/..%2Fother', PICTURE, **own), 400)
        self.assertEqual(self.ask('GET', '/', Host='other.test'), 403)
        self.assertEqual(self.ask('GET', '/secret.js'), 404)
        self.assertEqual(self.ask('GET', '/node_modules/three/..%2f..%2fsecret.js'), 404)
        self.assertEqual([p.name for p in (self.site / 'pictures').iterdir()], ['paint-can.webp'])

    def test_shows_the_design_pages_and_their_pictures_only(self):
        self.start('design-options/objects.js')
        (self.site / 'pictures' / 'can.webp').write_bytes(PICTURE)
        for path in ('/design-options/picked.html', '/pictures/can.webp'):
            self.assertEqual(self.ask('GET', path), 200, path)
        for path in ('/index.html', '/secret.js', '/design-options/.env', '/design-options/..%2fsecret.js', '/pictures/', '/%zz'):
            self.assertIn(self.ask('GET', path), (400, 404), path)

    def test_stays_inside_the_project(self):
        for args in (['../objects.js', 'pictures'], ['objects.js', '../pictures'], ['missing.js', 'pictures']):
            self.assertEqual(subprocess.run(self.command(*args), cwd=self.site, capture_output=True, timeout=20).returncode, 1, args)


if __name__ == '__main__':
    unittest.main()
