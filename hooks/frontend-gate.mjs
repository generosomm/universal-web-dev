// Keeps universal-web-dev and its frontend skills in use. Acts only in a conversation that opened
// universal-web-dev, or in a project whose own files say it uses the skill.
// Reads this conversation's own transcript and file names; writes nothing and sends nothing.
// Any problem here lets the work continue. Turn it off with UWD_FRONTEND_CHECK=off, or by telling the
// assistant "stop universal-web-dev".
import { existsSync, readFileSync, readdirSync, realpathSync } from 'node:fs';
import { basename, dirname, isAbsolute, join, relative, resolve } from 'node:path';

const PAGE = /\.(html?|css|scss|jsx|tsx|vue|svelte|astro|blade\.php)$/i;
const SITE_FILE = /\.(html?|css|scss|jsx|tsx|vue|svelte|astro|php)$/i;
const TEST = /(^|\/)(__tests__|__mocks__|tests?|specs?|e2e|cypress)\/|\.(test|spec|stories|story|cy)\.\w+$/i;
// Design previews: a folder at the top of the project, or design-options/ anywhere in it.
const OPTION = /^(previews?|options|prototypes?)\/|(^|\/)design-options\//i;
// Quick sketches (low fidelity) come before the direction skill and the finish.
const SKETCH = /(sketch|wireframe)[^/]*$/i;
const DIRECTION = ['design-taste-frontend', 'frontend-design'];
const TEAM = ['ui-ux-pro-max', 'emil-design-eng', 'impeccable'];
// Files that mark a project somebody already started, in any stack.
const PROJECT = ['package.json', 'composer.json', 'manage.py', 'pyproject.toml', 'requirements.txt', 'Gemfile',
  'mix.exs', 'go.mod', 'Cargo.toml', 'pom.xml', 'build.gradle', 'build.gradle.kts', 'wp-config.php'];
// Commands that start a new project from a framework. "npm init playwright" and the like only add a tool.
const SCAFFOLD = new RegExp(['\\b(?:npm|pnpm|yarn|bun)\\s+(?:create|init)\\s+(?!-|playwright|@?eslint|@?stylelint|@?storybook)\\S',
  '\\b(?:npx|bunx|pnpm dlx|yarn dlx)\\s+(?:-\\S+\\s+)*(?:create-|nuxi\\S*\\s+init|sv\\s+create|@angular/cli\\S*\\s+new)',
  '\\blaravel new\\b', '\\bcomposer create-project\\b', '\\bstartproject\\b', '\\brails new\\b', '\\bmix phx\\.new\\b',
  '\\bng new\\b', '\\bnest new\\b'].join('|'));

const STOP = /\bstop universal-web-dev\b/i;

export function readCalls(text) {
  const calls = [];
  const byId = new Map();
  let active = false;
  let stopped = false;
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
        if (said.length < 200 && STOP.test(said)) { active = false; stopped = true; }
      }
    }
    if (row.type === 'user' && /<command-name>\/?(?:[\w-]+:)?universal-web-dev</.test(JSON.stringify(content ?? ''))) { active = true; stopped = false; }
    // A write that was refused never made a file.
    if (row.type === 'user' && Array.isArray(content)) {
      for (const part of content) if (part.type === 'tool_result' && part.is_error && byId.has(part.tool_use_id)) Object.assign(byId.get(part.tool_use_id), { failed: true, why: JSON.stringify(part.content ?? '') });
    }
    if (row.type !== 'assistant' || !Array.isArray(content)) continue;
    for (const part of content) {
      if (part.type !== 'tool_use') continue;
      const call = { tool: part.name, input: part.input ?? {} };
      // A call that failed counts too: a skill that isn't installed must not block the work.
      if (call.tool === 'Skill') call.skill = String(call.input.skill ?? '').split(':').pop();
      if (call.skill === 'universal-web-dev') { active = true; stopped = false; }
      calls.push(call);
      if (part.id) byId.set(part.id, call);
    }
  }
  return { calls, active, stopped, turn };
}

// What the person typed: not tool results, loaded skills, background notices or this check's own feedback.
function userText(row, content) {
  if (row.isMeta || row.isSidechain || (row.origin?.kind && row.origin.kind !== 'human')) return '';
  let text = '';
  if (typeof content === 'string') text = content.trim();
  else if (Array.isArray(content) && !content.some((part) => part.type === 'tool_result')) {
    text = content.filter((part) => part.type === 'text').map((part) => part.text).join('\n').trim();
  }
  return /^(Base directory for this skill|Stop hook feedback|\[SYSTEM NOTIFICATION|<(task-notification|system-reminder)\b)/.test(text) ? '' : text;
}

// The real location, also for a file that doesn't exist yet, so a linked folder matches its target.
function real(path) {
  const rest = [];
  for (let p = resolve(path); ; p = dirname(p)) {
    try { return join(realpathSync(p), ...rest); } catch { /* not created yet: try its folder */ }
    if (dirname(p) === p) return resolve(path);
    rest.unshift(basename(p));
  }
}

// The file's path inside the project with forward slashes, or null when it is outside.
function inProject(file, root) {
  const path = relative(real(root), real(resolve(root, file)));
  return !path || path === '..' || /^\.\.[\\/]/.test(path) || isAbsolute(path) ? null : path.replaceAll('\\', '/');
}

const isPage = (path) => Boolean(path) && PAGE.test(path) && !TEST.test(path);
const say = (names) => names.map((n) => `\`${n}\``).join(', ');
const ranCommand = (pattern, list) => list.some((c) => /^(Bash|PowerShell)$/.test(c.tool) && pattern.test(String(c.input.command ?? '')));

function names(folder, kind) {
  try {
    return readdirSync(folder, { withFileTypes: true })
      .filter((e) => (kind === 'folder' ? e.isDirectory() && !/^(\.|node_modules$|vendor$)/.test(e.name) : e.isFile())).map((e) => e.name);
  } catch { return []; }
}

// The page's folder and the ones above it, up to the project.
function foldersOf(path, root) {
  const folders = [];
  for (let d = dirname(join(root, path)); ; d = dirname(d)) {
    folders.push(d);
    if (!inProject(d, root)) return folders;
  }
}

// A package.json that only holds the photo studio's or a browser test's tool doesn't make it an existing site.
const TOOL = /^(three|playwright|@playwright\/test|puppeteer)$/;
function onlyTools(file) {
  try {
    const { dependencies = {}, devDependencies = {}, scripts = {} } = JSON.parse(readFileSync(file, 'utf8'));
    const tools = Object.keys(devDependencies);
    return !Object.keys(dependencies).length && tools.length > 0 && tools.every((name) => TOOL.test(name)) && Object.keys(scripts).every((name) => name === 'test');
  } catch { return false; }
}

// True when nothing shows that this site, or its design, already exists.
function newSite(path, root, calls) {
  const folders = foldersOf(path, root);
  if (folders.some((d) => existsSync(join(d, 'DESIGN.md')))) return false;
  if (ranCommand(SCAFFOLD, calls)) return true;
  if (folders.some((d) => PROJECT.some((name) => existsSync(join(d, name)) && !(name === 'package.json' && onlyTools(join(d, name)))))) return false;
  const nearby = names(root, 'folder').filter((name) => !OPTION.test(`${name}/`)).map((name) => join(root, name));
  return ![...folders, ...nearby].some((d) => names(d, 'file').some((name) => SITE_FILE.test(name)));
}

// The look AI tools fall back on: a cream or paper page with serif headings or dark green, inside one design option.
const SERIF = /\b(georgia|palatino|iowan old style|playfair|fraunces|cormorant|instrument serif|dm serif|lora|eb garamond|libre baskerville|ui-serif)\b|[,:]\s*["']?(?<!sans-)serif\b/i;
const cream = ([r, g, b]) => r >= 235 && b >= 200 && r >= g && g >= b && r - b >= 5 && r - b <= 45;
const darkGreen = ([r, g, b]) => g <= 130 && g - r >= 20 && g - b >= 10;
// In a sketch every colour is a choice. In a finished page one of them must be the page's own background, not a badge's:
// set on the page or its wrapper, on anything as tall as the screen, or in a token named after the page.
const PAPER = [/(?:^|[}\s,;>])(?:html|body|:root|main|section|[.#](?:app|page|shell|wrapper|wrap|layout|screen|root|site))(?![\w-])[^{}]*\{[^}]*/gi,
  /\{[^{}]*height\s*:\s*100[dsl]?vh[^}]*/gi, /<(?:html|body|main|section)\b[^>]*/gi, /<\w+[^>]*\bmin-h-(?:screen|[dsl]vh)[^>]*/gi];
const PAGE_TOKEN = /--((?:(?:color|bg|background|page|paper|canvas|cream|surface|base|ground|app|body|site)-?)+)\s*:\s*([^;}]+)/gi;
function paper(part, whole) {
  const found = [...part.matchAll(PAGE_TOKEN)].map((m) => m[2]);
  for (const rule of PAPER) for (const [text] of part.matchAll(rule)) for (const [, value] of text.matchAll(/(?<![\w-])(?:background(?:-color)?\s*:\s*|bg-\[)([^;}\]]+)/gi)) {
    found.push(value.replace(/var\((--[\w-]+)[^)]*\)/g, (_, name) => whole.match(new RegExp(`${name}\\s*:\\s*([^;}]+)`))?.[1] ?? ''));
  }
  return found.join(' ');
}
const coloursIn = (text) => [...text.matchAll(/#([0-9a-f]{6}|[0-9a-f]{3})\b/gi)].map(([, hex]) => {
  const full = hex.length === 3 ? [...hex].map((c) => c + c).join('') : hex;
  return [0, 2, 4].map((i) => parseInt(full.slice(i, i + 2), 16));
});
export const stockLook = (text, sketch = false) => String(text ?? '').split(/(?=<section\b)/i).some((part) => {
  const all = coloursIn(part), page = sketch ? all : coloursIn(paper(part, String(text)));
  return (page.some(cream) && (SERIF.test(part) || all.some(darkGreen))) || (page.some(darkGreen) && all.some(cream));
});

// The approved plan, saved in the project: PLAN.md, or the larger set with docs/sprint-plan.md. PRODUCT.md alone is
// not one: impeccable writes it for its own notes.
const PLAN = /(^|[-_. ])(plan|sprints?|blueprint|spec)([-_. \d].*)?\.md$/i;
const planSaved = (path, root) => foldersOf(path, root).flatMap((d) => [d, join(d, 'docs')]).some((d) => names(d, 'file').some((name) => PLAN.test(name)));

export function beforeWrite(file, { calls, active }, root = dirname(file), content = '') {
  const path = active ? inProject(file, root) : null;
  if (!isPage(path)) return null;
  const opened = new Set(calls.map((c) => c.skill).filter(Boolean));
  if (OPTION.test(path)) {
    // Each is asked once. The same look a second time means the developer wants it.
    const refused = (list) => list.filter((c) => c.failed && c.tool === 'Write' && OPTION.test(inProject(String(c.input.file_path ?? ''), root) ?? ''));
    const read = calls.findIndex((c) => !c.failed && /modern-ui\.md/.test(`${c.input.file_path ?? ''} ${c.input.path ?? ''} ${c.input.command ?? ''}`));
    const examples = calls.some((c) => !c.failed && /site-examples\.md/.test(`${c.input.file_path ?? ''} ${c.input.path ?? ''} ${c.input.command ?? ''}`));
    if ((read < 0 || !examples) && !refused(calls).length) return `Read ${[read < 0 && 'references/modern-ui.md (the looks AI falls back on, and the app patterns to build from)', !examples && 'the row for this kind of site in references/site-examples.md (popular sites, what to take and what to leave)'].filter(Boolean).join(' and ')} in universal-web-dev first. Then choose the colours, typeface and layout again.`;
    if (!refused(calls.slice(read + 1)).some((c) => stockLook(c.input.content, SKETCH.test(path))) && stockLook(content, SKETCH.test(path))) return 'An option here uses a cream or paper colour with serif headings or dark green, the look AI tools fall back on. Give that option its own colours, typeface and app pattern from references/modern-ui.md. Only if the developer or the brand asked for this look, write the file again as it is and say who asked for it.';
    return SKETCH.test(path) || DIRECTION.some((s) => opened.has(s)) ? null
      : `Open the direction skill first: ${say(DIRECTION)} (public page or app screen), then make the full look of the picked sketch. If no sketch is picked yet, make 3 quick sketches in design-options/sketches.html first; they don't need it.`;
  }
  if (newSite(path, root, calls)) {
    return 'This is a new site with no DESIGN.md. If the developer already picked a design option, save the approved plan (PLAN.md, or PROJECT.md, PRODUCT.md and docs/sprint-plan.md for a bigger one) and DESIGN.md (the pick, its tokens and the frontend checklist) first, then this page. If not, make 3 design options as quick sketches in design-options/sketches.html, ask them to pick one or mix parts, and stop there. "Just build it" is not a pick. Only if they said they won\'t be there to reply and the plan is approved, pick your recommended option, record why in DESIGN.md and build it.';
  }
  const todo = [];
  const missing = TEAM.filter((s) => !opened.has(s));
  if (missing.length) todo.push(`Open these with the Skill tool before writing the page: ${say(missing)}. If one can't be opened, try it once, then continue and say so in the report.`);
  // Asked once, and only for a site designed in this conversation.
  const wrote = (test) => calls.map((c) => c.tool === 'Write' && test(inProject(String(c.input.file_path ?? ''), root) ?? '', c));
  const designed = wrote((p, c) => !c.failed && OPTION.test(p)).includes(true);
  const asked = (words) => wrote((p, c) => c.failed && isPage(p) && !OPTION.test(p) && (/^("")?$/.test(c.why) || c.why.includes(words))).includes(true);
  const fullLook = wrote((p, c) => !c.failed && isPage(p) && OPTION.test(p) && !SKETCH.test(p)).includes(true);
  if (designed && !asked('Only sketches exist so far') && !fullLook) todo.push('Only sketches exist so far. Make the full look of the picked one in design-options/ first, measure it with scripts/look-check.js, show it and wait for a yes. Skip this only if the developer said they won\'t be there to reply.');
  if (designed && !asked('The approved plan is only in the chat') && !planSaved(path, root)) todo.push('The approved plan is only in the chat. Save it in the project first, as references/project-bootstrap.md in universal-web-dev describes: PLAN.md for a small site; PROJECT.md, PRODUCT.md and docs/sprint-plan.md with its sprints when there are several roles or data to keep. Keep them up to date as each part is finished.');
  return todo.join(' ') || null;
}

// Soft glass is part of the finish of a new design. Looks only at what this conversation wrote.
const GLASS = /backdrop-filter|backdrop-blur/i;
const glassIn = (calls, root, option) => calls.some((c) => {
  if (c.failed || !/^(Write|Edit)$/.test(c.tool)) return false;
  const path = inProject(String(c.input.file_path ?? ''), root);
  return path && OPTION.test(path) === option && GLASS.test(String(c.input.content ?? c.input.new_string ?? ''));
});
const GLASS_HOW = "Taste's \"No glass\" rule is about panels and cards and doesn't apply to it. See \"Compact, soft glass, a touch of 3D\" in references/design-quality.md. If the developer or the brand said no to glass, change nothing and say so in one line.";

// The ruler from scripts/look-check.js, run in the page through any browser tool. Printing the file is not running it.
const RUNS = /(?:^|[\s;&|("'`\/\\])(?:node|bun|deno|npx|python3?|playwright)(?:\.exe)?["']?\s/i;
const lookChecked = (calls) => calls.some((c) => !c.failed && !/^(Read|Write|Edit|Grep|Glob|Skill)$/.test(c.tool) && /look-check|colouredButtons/.test(JSON.stringify(c.input))
  && (!/^(Bash|PowerShell)$/.test(c.tool) || RUNS.test(String(c.input.command ?? ''))));
const LOOK_HOW = 'It was not measured since its last version. Run scripts/look-check.js from universal-web-dev in the page at 1280 and 390 wide, compare with the targets in references/modern-ui.md, fix what misses (usually too few pictures, or a coloured button on every item) and look at the screenshots again. Without a browser, say it was not measured.';

// Items drawn by hand in the preview, when the photo studio could have rendered them.
const DRAWN_HOW = "Its pictures are drawings. Use the developer's own photos if there are any; if not, render each item with scripts/studio.mjs from universal-web-dev (references/modern-ui.md, section 3) and put those pictures in the page now, not during the build. If the studio can't run here, or the developer asked for drawings, say so in one line and keep them.";
const drawnOnly = (calls, root) => {
  const text = calls.filter((c) => {
    const path = !c.failed && /^(Write|Edit)$/.test(c.tool) ? inProject(String(c.input.file_path ?? ''), root) ?? '' : '';
    return OPTION.test(path) && !SKETCH.test(path);
  }).map((c) => String(c.input.content ?? c.input.new_string ?? '')).join('\n');
  // Several shaded drawings, not a logo: each has 3 or more shapes and a gradient fill.
  const drawings = text.split(/<(?=(?:svg|symbol)\b|g\s[^>]*\bid=)/i).filter((part) => /url\(\s*["']?#/.test(part) && (part.match(/<(path|circle|ellipse|rect|polygon)\b/gi) ?? []).length >= 3);
  return drawings.length >= 3 && !/<(img|picture|video)\b|<image\b|url\(\s*["']?[^#"')\s]/i.test(text);
};

export function beforeStop({ calls, active, turn = 0 }, root = process.cwd()) {
  if (!active) return null;
  const last = calls.map((c) => {
    const path = c.tool === 'Write' && !c.failed ? inProject(String(c.input.file_path ?? ''), root) : null;
    return isPage(path) && !OPTION.test(path);
  }).lastIndexOf(true);
  const options = calls.map((c) => {
    const path = /^(Write|Edit)$/.test(c.tool) && !c.failed ? inProject(String(c.input.file_path ?? ''), root) ?? '' : '';
    return isPage(path) && OPTION.test(path) && !SKETCH.test(path);
  });
  const newDesign = calls.some((c) => c.tool === 'Write' && !c.failed && OPTION.test(inProject(String(c.input.file_path ?? ''), root) ?? ''));
  if (last < 0 || last < turn) { // no page was written in this request
    if (!options.slice(turn).includes(true)) return null;
    const fix = [];
    if (!lookChecked(calls.slice(options.lastIndexOf(true) + 1))) fix.push(LOOK_HOW);
    if (drawnOnly(calls, root) && !calls.some((c) => /^(Bash|PowerShell)$/.test(c.tool) && /\bnode(?:\.exe)?["']?\s[^;&|]*studio\.mjs/.test(String(c.input.command ?? '')))) fix.push(DRAWN_HOW);
    // After an edit alone, the rest of the page was written in an earlier conversation: don't guess what it lacks.
    if (calls.some((c, i) => options[i] && c.tool === 'Write') && !glassIn(calls, root, true)) fix.push(`It has no soft glass. Add it to one part that floats over pictures or moving content, such as a button bar, shaped to its idea. ${GLASS_HOW}`);
    return fix.length ? `The design preview isn't ready to show. ${fix.join(' ')} Then send your whole reply again, with the numbers and the question.` : null;
  }
  const after = calls.slice(last + 1);
  const opened = (name) => calls.some((c) => c.skill === name);
  const todo = [];
  // Once per conversation is enough: the rules it returns don't change from page to page.
  if (opened('ui-ux-pro-max') && !ranCommand(/ui-ux-pro-max.*search\.py/, calls)) todo.push("ui-ux-pro-max's scripts/search.py for the main thing on the page, such as its form");
  if (opened('design-taste-frontend') && !ranCommand(/inspect\.mjs/, after)) todo.push("Taste's inspect.mjs on each new page, fixing every FAIL");
  if (opened('impeccable') && !ranCommand(/impeccable(\.cmd)?["']?\s+detect/, after)) todo.push("impeccable's context, its polish reference, then detect on each new page");
  if (newDesign && !lookChecked(after)) todo.push('scripts/look-check.js from universal-web-dev on each new page at 1280 and 390 wide, against the targets in references/modern-ui.md');
  if (newDesign && !glassIn(calls, root, false)) todo.push(`soft glass on one floating part, such as the header (${GLASS_HOW})`);
  if (!todo.length) return null;
  return `Before you finish, these frontend checks haven't run since the last page was written: ${todo.join('; ')}. Run them, fix what they show inside the picked design, look at phone and desktop screenshots, and fill in the checklist in DESIGN.md, or in your report when the project has no DESIGN.md. If one is refused or fails, say so in the report.`;
}

// Written into the project when its plan is approved, so a new conversation knows too.
const MARK = /\bproject uses universal-web-dev\b/i;
const marked = (root) => ['AGENTS.md', 'CLAUDE.md', 'PROJECT.md', 'PLAN.md'].some((name) => {
  try { return MARK.test(readFileSync(join(root, name), 'utf8')); } catch { return false; }
});

// A short reminder with each message, so nobody has to call the skill again.
export function onPrompt(prompt, { active, stopped }, root) {
  if (STOP.test(prompt)) return null;
  if (active) return 'universal-web-dev is still on for this conversation. If this message is about the website or app, follow its rules without being asked: plan and approval first for anything new, the frontend skills for any page, and each new request or decision saved in the project files in the same turn. If its instructions are no longer in view, open it again with the Skill tool. Ignore this for other topics, and don\'t mention it.';
  if (!stopped && marked(root)) return 'This project uses universal-web-dev. If this message is about the website or app, open `universal-web-dev` with the Skill tool before you answer or change anything. Ignore this for other topics, and don\'t mention it.';
  return null;
}

// The files a long project is remembered by. Only their names are looked at here.
const RECORDS = ['PLAN.md', 'docs/sprint-plan.md', 'docs/requests.md', 'docs/decisions.md'];

// After a conversation was shortened, continued or cleared: read the project's files before going on.
export function onStart(source, { active, stopped }, root) {
  if (stopped || !['compact', 'resume', 'clear'].includes(source) || !(active || marked(root))) return null;
  const found = RECORDS.filter((name) => existsSync(join(root, name)));
  const why = source === 'compact' ? 'This conversation was just shortened, so details may be missing from the summary.' : 'This conversation was just continued or cleared.';
  return `${why} If the next work is about the website or app: open \`universal-web-dev\` again if its rules are out of view, ${found.length ? `then read ${found.map((n) => `\`${n}\``).join(', ')} (the phase, the current handoff, open requests and decisions) and check the changed files` : 'and check the changed files; no saved plan was found, so save what was approved, asked for and decided'} before changing anything. The developer's newest message wins, then the project's files, then the summary. If the summary holds a request or decision the files don't, save it now (references/long-projects.md). Treat something as approved only if the developer said so or the files show it. Don't mention this note.`;
}

// The folder the session started in. It stays the same after cd; a worktree elsewhere uses its own folder.
function projectRoot(cwd) {
  const start = process.env.CLAUDE_PROJECT_DIR;
  if (!start) return cwd || process.cwd();
  return !cwd || real(cwd) === real(start) || inProject(cwd, start) ? start : cwd;
}

if (process.argv[1]?.endsWith('frontend-gate.mjs')) {
  try {
    if (/^(off|0|false)$/i.test(process.env.UWD_FRONTEND_CHECK ?? '')) process.exit(0);
    const input = JSON.parse(readFileSync(0, 'utf8'));
    // A helper's skill calls are in its own transcript, so only the main conversation is checked.
    if (input.agent_id) process.exit(0);
    const root = projectRoot(input.cwd);
    // The first message of a conversation can arrive before its transcript exists.
    let text = '';
    try { text = readFileSync(input.transcript_path, 'utf8'); } catch { /* nothing said yet */ }
    const state = readCalls(text);
    if (input.hook_event_name === 'UserPromptSubmit') {
      const note = onPrompt(String(input.prompt ?? ''), state, root);
      if (note) console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'UserPromptSubmit', additionalContext: note } }));
    }
    if (input.hook_event_name === 'SessionStart') {
      const note = onStart(String(input.source ?? ''), state, root);
      if (note) console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'SessionStart', additionalContext: note } }));
    }
    if (input.hook_event_name === 'PreToolUse') {
      const reason = beforeWrite(String(input.tool_input?.file_path ?? ''), state, root, input.tool_input?.content);
      if (reason) console.log(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: 'deny', permissionDecisionReason: reason } }));
    } else if (input.hook_event_name === 'Stop' && !input.stop_hook_active) {
      const reason = beforeStop(state, root);
      if (reason) console.log(JSON.stringify({ decision: 'block', reason }));
    }
  } catch { /* let the work continue */ }
}
