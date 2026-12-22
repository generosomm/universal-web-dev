// Keeps the frontend skills in use. Acts only in a conversation that opened universal-web-dev.
// Reads this conversation's own transcript and file names; writes nothing and sends nothing.
// Any problem here lets the work continue. Turn it off with UWD_FRONTEND_CHECK=off, or by telling the
// assistant "stop universal-web-dev".
import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { dirname, join, relative, isAbsolute, resolve } from 'node:path';

const PAGE = /\.(html?|css|scss|jsx|tsx|vue|svelte|astro|blade\.php)$/i;
const OPTION = /[\\/](design-options|previews?|options|prototypes?)[\\/]/i;
const DIRECTION = ['design-taste-frontend', 'frontend-design'];
// Files that mark a project somebody already started, in any stack.
const PROJECT = ['DESIGN.md', 'package.json', 'composer.json', 'manage.py', 'pyproject.toml', 'requirements.txt', 'Gemfile',
  'mix.exs', 'go.mod', 'Cargo.toml', 'pom.xml', 'build.gradle', 'build.gradle.kts', 'wp-config.php'];
const TEAM = ['ui-ux-pro-max', 'emil-design-eng', 'impeccable'];

export function readCalls(text) {
  const calls = [];
  let active = false;
  let turn = 0; // where the calls of the current request start
  for (const line of text.split('\n')) {
    if (!line.trim()) continue;
    let row;
    try { row = JSON.parse(line); } catch { continue; }
    const content = row.message?.content;
    if (row.type === 'user') {
      const said = userText(row, content);
      if (said) {
        turn = calls.length;
        if (said.length < 200 && /\bstop universal-web-dev\b/i.test(said)) active = false;
      }
    }
    if (row.type === 'user' && /<command-name>\/?(?:[\w-]+:)?universal-web-dev</.test(JSON.stringify(content ?? ''))) active = true;
    if (row.type !== 'assistant' || !Array.isArray(content)) continue;
    for (const part of content) {
      if (part.type !== 'tool_use') continue;
      const call = { tool: part.name, input: part.input ?? {} };
      // A call that failed counts too: a skill that isn't installed must not block the work.
      if (call.tool === 'Skill') call.skill = String(call.input.skill ?? '').split(':').pop();
      if (call.skill === 'universal-web-dev') active = true;
      calls.push(call);
    }
  }
  return { calls, active, turn };
}

// What the person typed: not tool results, loaded skills or this check's own feedback.
function userText(row, content) {
  if (row.isMeta || row.isSidechain) return '';
  if (typeof content === 'string') return content.trim();
  if (!Array.isArray(content) || content.some((part) => part.type === 'tool_result')) return '';
  const text = content.filter((part) => part.type === 'text').map((part) => part.text).join('\n').trim();
  return /^(Base directory for this skill|Stop hook feedback)/.test(text) ? '' : text;
}

const isPage = (path) => PAGE.test(path ?? '') && !OPTION.test(path);
const say = (names) => names.map((n) => `\`${n}\``).join(', ');

// Looks from the page's folder up to the folder the session works in, never above it.
function newSite(file, root) {
  const dir = dirname(resolve(root, file));
  const inside = (d) => { const r = relative(root, d); return !r.startsWith('..') && !isAbsolute(r); };
  for (let d = dir; ; d = dirname(d)) {
    if (PROJECT.some((name) => existsSync(join(d, name)))) return false;
    if (!inside(dirname(d)) || dirname(d) === d) break;
  }
  try { return !readdirSync(dir).some((n) => PAGE.test(n)); } catch { return true; }
}

export function beforeWrite(file, { calls, active }, root = dirname(file)) {
  if (!active || !PAGE.test(file)) return null;
  const opened = new Set(calls.map((c) => c.skill).filter(Boolean));
  const direction = DIRECTION.some((s) => opened.has(s));
  if (OPTION.test(file)) {
    return direction ? null : `Open the direction skill first: ${say(DIRECTION)} (public page or app screen), then make the design options.`;
  }
  if (newSite(file, root)) {
    return 'This is a new site with no DESIGN.md. If the developer already picked a design option, write DESIGN.md first (the pick, its tokens and the frontend checklist), then this page. If not, make 3 design options in design-options/, ask them to pick one or mix parts, and stop there. "Just build it" is not a pick.';
  }
  const missing = TEAM.filter((s) => !opened.has(s));
  if (missing.length) return `Open these with the Skill tool before writing the page: ${say(missing)}. If one can't be opened, try it once, then continue and say so in the report.`;
  return null;
}

export function beforeStop({ calls, active, turn = 0 }) {
  if (!active) return null;
  const last = calls.map((c) => c.tool === 'Write' && isPage(c.input.file_path)).lastIndexOf(true);
  if (last < turn) return null; // no page was written in this request
  if (last < 0) return null;
  const after = calls.slice(last + 1);
  const ran = (pattern, list = after) => list.some((c) => /^(Bash|PowerShell)$/.test(c.tool) && pattern.test(String(c.input.command ?? '')));
  const todo = [];
  // Once per conversation is enough: the rules it returns don't change from page to page.
  if (calls.some((c) => c.skill === 'ui-ux-pro-max') && !ran(/ui-ux-pro-max.*search\.py/, calls)) todo.push("ui-ux-pro-max's scripts/search.py for the main thing on the page, such as its form");
  if (calls.some((c) => c.skill === 'design-taste-frontend') && !ran(/inspect\.mjs/)) todo.push("Taste's inspect.mjs on each new page, fixing every FAIL");
  if (calls.some((c) => c.skill === 'impeccable') && !ran(/impeccable(\.cmd)?["']?\s+detect/)) todo.push("impeccable's context, its polish reference, then detect on each new page");
  if (!todo.length) return null;
  return `Before you finish, these frontend checks haven't run since the last page was written: ${todo.join('; ')}. Run them, fix what they show inside the picked design, look at phone and desktop screenshots, and fill in the checklist in DESIGN.md. If one is refused or fails, say so in the report.`;
}

if (process.argv[1]?.endsWith('frontend-gate.mjs')) {
  try {
    if (/^(off|0|false)$/i.test(process.env.UWD_FRONTEND_CHECK ?? '')) process.exit(0);
    const input = JSON.parse(readFileSync(0, 'utf8'));
    const state = readCalls(readFileSync(input.transcript_path, 'utf8'));
    if (input.hook_event_name === 'PreToolUse') {
      const reason = beforeWrite(String(input.tool_input?.file_path ?? ''), state, input.cwd || undefined);
      if (reason) console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: 'deny', permissionDecisionReason: reason } }));
    } else if (input.hook_event_name === 'Stop' && !input.stop_hook_active) {
      const reason = beforeStop(state);
      if (reason) console.log(JSON.stringify({ decision: 'block', reason }));
    }
  } catch { /* let the work continue */ }
}
