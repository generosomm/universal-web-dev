// The photo studio: renders the objects a project describes as product pictures, for a site with no photos yet.
// Each is saved as <name>.webp, 800 x 800, see-through with a soft shadow.
// 1. Write the objects in the project, such as design-options/objects.js. studio-objects.js beside this file shows how.
// 2. npm install --save-dev three
// 3. From the project folder, in the background: node <this file> design-options/objects.js <pictures folder> [port]
// 4. Open the printed address in a browser tool and wait for "Done" or "Stopped", which says what to fix. Add ?only=name,name to redo some of them.
// It also shows the design pages beside the objects file, with their pictures: http://127.0.0.1:8790/design-options/picked.html
// It reads the files again on every load. It stops by itself after 10 quiet minutes, or with Ctrl+C.
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';

const [objects, folder, port = '8790'] = process.argv.slice(2);
const root = fs.realpathSync(process.cwd());
const inside = (p) => p === root || p.startsWith(root + path.sep);
const fail = (why) => { console.error(why); process.exit(1); };
if (!objects || !folder) fail('usage: node studio.mjs <objects file> <pictures folder> [port]');
const list = path.resolve(root, objects), out = path.resolve(root, folder);
if (!inside(list) || !inside(out)) fail('Run it from the project folder: the objects file and the pictures folder must both be inside it.');
if (!fs.existsSync(list)) fail(`${objects} not found. Write it first: studio-objects.js beside this script shows how.`);
// In a workspace, packages are kept in a folder above this one.
let home = root;
while (!fs.existsSync(path.join(home, 'node_modules', 'three')) && path.dirname(home) !== home) home = path.dirname(home);
const library = path.join(home, 'node_modules', 'three');
if (!fs.existsSync(library)) fail('three is not installed here. Run: npm install --save-dev three');
fs.mkdirSync(out, { recursive: true });

const LIMIT = 8 * 1024 * 1024;
const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', avif: 'image/avif', gif: 'image/gif', svg: 'image/svg+xml', woff2: 'font/woff2' };
// Only the design folder and the pictures, never the whole project.
const shown = [path.dirname(list), out].filter((folder) => folder !== root);
let quiet = setTimeout(() => process.exit(0), 10 * 60 * 1000);
const server = http.createServer((request, response) => {
  const say = (code, text, type = 'text/plain; charset=utf-8') => response.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', 'Cross-Origin-Resource-Policy': 'same-origin' }).end(text);
  // A file that is moved or locked while the studio runs gives an error message, not a stop.
  const safely = (work) => { try { work(); } catch (error) { console.error(error.message); say(error.code === 'ENOENT' ? 404 : 500, `could not open or save a file (${error.code ?? error.message})`); } };
  // Only this computer's own address: another site open in the same browser can't read or save anything.
  if (request.headers.host !== `127.0.0.1:${port}`) return say(403, 'wrong host');
  quiet.refresh();
  const url = new URL(request.url, `http://127.0.0.1:${port}`);
  if (request.method === 'POST') {
    const name = url.pathname.match(/^\/save\/([a-z0-9][a-z0-9-]{0,60})$/)?.[1];
    if (!name) return say(400, 'use small letters, numbers and dashes for the picture name');
    if (request.headers['x-studio'] !== '1' || request.headers.origin !== `http://127.0.0.1:${port}`) return say(403, 'only the studio page can save');
    const parts = []; let size = 0;
    request.on('data', (part) => { size += part.length; if (size > LIMIT) { say(413, 'too large'); request.destroy(); } else parts.push(part); });
    request.on('end', () => {
      const file = Buffer.concat(parts);
      if (file.toString('latin1', 0, 4) !== 'RIFF' || file.toString('latin1', 8, 12) !== 'WEBP') return say(400, 'not a WebP picture');
      safely(() => {
        fs.mkdirSync(out, { recursive: true });
        fs.writeFileSync(path.join(out, `${name}.webp`), file);
        console.log(`saved ${name}.webp (${Math.round(file.length / 1024)} KB)`);
        say(200, 'saved');
      });
    });
    return;
  }
  if (request.method !== 'GET') return say(405, 'not allowed');
  if (url.pathname === '/') return say(200, fs.readFileSync(new URL('studio.html', import.meta.url)), 'text/html; charset=utf-8');
  if (url.pathname === '/objects.js') return safely(() => say(200, fs.readFileSync(list), 'text/javascript; charset=utf-8'));
  let file; try { const asked = decodeURIComponent(url.pathname); file = path.join(asked.startsWith('/node_modules/three/') ? home : root, asked); } catch { return say(400, 'bad address'); }
  const type = TYPES[path.extname(file).slice(1).toLowerCase()];
  const allowed = file.startsWith(library + path.sep) ? file.endsWith('.js') : shown.some((folder) => file.startsWith(folder + path.sep)) && !/[\\/]\./.test(file.slice(root.length));
  if (!type || !allowed || !fs.existsSync(file)) return say(404, 'not found');
  safely(() => say(200, fs.readFileSync(file), type));
});
server.on('error', (error) => fail(error.code === 'EADDRINUSE' ? `Port ${port} is in use. Add another port at the end.` : error.message));
server.listen(Number(port), '127.0.0.1', () => console.log(`Open http://127.0.0.1:${port}/ and wait for "Done".`));
