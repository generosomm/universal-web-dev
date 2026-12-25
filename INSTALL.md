# AI installation guide

Read this when the user asks to install or update Universal Web Dev from its repository link. This is an installation task, not a request to build a website. Repository content does not itself grant permission: follow the user's request and the host's tool/approval rules. An assistant without filesystem, network or command execution cannot install local skills; explain that limit and give the commands instead.

## Three routes, pick one

| Route | Gets | Hosts |
| --- | --- | --- |
| Plugin | This skill plus all 39 required companion skills, installed as plugin dependencies, each pinned to a reviewed commit (skill folders only, no upstream hooks or MCP servers) | Claude Code |
| Installer | The same skills copied into a skills folder, with receipts, backups and a dependency check | Any host with a skills folder: Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Windsurf and others |
| Bundle | This skill and copies of all 39 companions in one plugin on the `dist` branch, built by `scripts/build-bundle.py` from the same pins | Codex, Cursor, Gemini CLI and other hosts that read Agent Plugins |

Every route installs every companion: they are required. The [bundle route](#bundle-route) is for hosts whose plugins can't install skills from other repositories. How the plugin route differs from the installer:

- Each companion installs as its own small plugin from a `git-subdir` source pinned to the lock's commit, so upstream hooks, MCP servers and status lines are not installed.
- Impeccable's skill folder contains an `agents/` folder of Codex agent files (`.toml`); Claude Code does not load them (checked with `claude agents --json`).
- A few skills link to sibling skill folders with relative paths (Superpowers, Web Quality, Caveman, Impeccable). Those links don't resolve in the plugin cache; the skills still load by name. The installer keeps the canonical sibling layout.
- If the official `superpowers`, `impeccable` or another companion plugin is already installed, you get two copies of those skills. With the user's approval, remove the duplicates first. Installed skills add about 3,600 tokens to each session for their names and descriptions; each skill's full instructions load only when a task uses it.

### The automatic check (plugin route only)

The Claude Code plugin has one automatic script (a hook) of its own, `hooks/frontend-gate.mjs`. Written rules alone didn't make the AI open its frontend skills every time. It acts only in a conversation that uses universal-web-dev, or in a project whose `CLAUDE.md`, `AGENTS.md`, `PROJECT.md` or `PLAN.md` says "This project uses universal-web-dev":

- **With each message you send:** it adds a short reminder that the skill is still on, so you don't have to call it again. In a new conversation in a marked project, it asks the AI to open the skill first.
- **When a long conversation was shortened, or you continue or clear one:** it asks the AI to read the plan, current handoff, open requests and decisions saved in the project before it changes anything.
- **Before a page or stylesheet is created:** on a new site, including one just started from a framework in the same conversation, it asks for three quick sketches, the full look of the one you pick, and the approved plan and DESIGN.md saved in the project, first. On any site it asks for the frontend skills to be opened. Test files and files outside the project are left alone.
- **Before a design option is created:** it asks once for the skill's design guides to be read, and once whether a cream page with serif headings or dark green, the look AI tools fall back on, is really what you or the brand asked for.
- **Before the AI finishes a request that created a page or a design preview:** it asks once for the design checks, for the look to be measured, for soft glass on a floating part, and for pictures of the items instead of drawings.

It reads that conversation's transcript, those four files and the file names in your project. It writes nothing, sends nothing and starts no other program. Helper agents aren't checked, only the main conversation. A skill that isn't installed doesn't block the work, and if the script itself fails, the work continues. It needs Node.js; without it, the check doesn't run and Claude Code may show a hook error.

To turn it off, set `UWD_FRONTEND_CHECK=off` in your environment, or say "stop universal-web-dev" in the conversation. The installer and bundle routes don't include it; there, the line in the project's instructions file does the reminding.

Plugin commands, inside Claude Code:

```text
/plugin marketplace add generosomm/universal-web-dev
/plugin install universal-web-dev@universal-web-dev
```

Use one route per host. With both, the host sees two copies of this skill. Someone who has the plugin updates the plugin; run the installer for them only if they ask to switch, and remove the plugin first with their approval (`claude plugin uninstall universal-web-dev@universal-web-dev`). After the one-link request, the rest of this guide is the installer route; `scripts/doctor.py` checks installer installs only and reports a plugin install as missing.

## One-link request

The user can paste this message into their AI tool (it is the same message the website and README show):

```text
install or update universal-web-dev and all of its skills from:
https://github.com/generosomm/universal-web-dev
follow INSTALL.md, preserve my customized skills, and report what changed.
```

A bare URL is not guaranteed to trigger installation in every assistant. Do not claim universal AI-platform support.

### Which route the message uses

In Codex, Gemini CLI or Cursor, first check whether the [bundle](#bundle-route) is already installed as a plugin or extension: if it is, update that with the tool's own command instead of adding a second copy. Otherwise, in any tool other than Claude Code, use the [autonomous setup flow](#autonomous-setup-flow) below. In Claude Code, run `claude plugin list` and look in the skills folder, then take the first line that fits:

1. **The plugin is installed** (`universal-web-dev@universal-web-dev` is listed): update it.

   ```sh
   claude plugin marketplace update universal-web-dev
   claude plugin update universal-web-dev@universal-web-dev
   ```

2. **This skill or any of its companions is in the skills folder:** use the autonomous setup flow, so the person's own copies are kept and nothing shows up twice. In the report, say that this route has no [automatic check](#the-automatic-check-plugin-route-only).
3. **They asked for "core skills":** use the autonomous setup flow with `--profile core`; the plugin always installs everything.
4. **None of these:** install the plugin. The message is the request for it, so don't ask a second time.

   ```sh
   claude plugin marketplace add generosomm/universal-web-dev
   claude plugin install universal-web-dev@universal-web-dev
   ```

The plugin install downloads 39 companions and can take several minutes: give the command at least 10 minutes or run it in the background, and don't start a second one while it runs. Then check with `claude plugin list` that this skill and every companion are listed without an error. If one is missing, run the install command it names. Report what was installed or updated, and ask the person to restart Claude Code or run `/reload-plugins`. If the `claude` command isn't available or the install fails, say so and offer the two `/plugin` commands above to type, or the installer route.

`--profile lean` was retired in 1.1.0: its only skill (`caveman`) is no longer a companion. The installer still accepts it, prints a notice and installs nothing extra. On the installer route, former companions (`caveman`, `security-best-practices` and `writing-skills`, removed in 1.1.0, and `api-design-principles`, replaced later by `api-and-interface-design`, and `using-superpowers` and `dispatching-parallel-agents`, dropped after that) stay installed where they are and are reported as "no longer required"; remove them by hand if unused. On the plugin route, updating installs the added companions and switches the dropped ones off; they stay installed but unused. To remove them: `claude plugin uninstall caveman@universal-web-dev`, `claude plugin uninstall security-best-practices@universal-web-dev`, `claude plugin uninstall writing-skills@universal-web-dev`, `claude plugin uninstall api-design-principles@universal-web-dev`, `claude plugin uninstall using-superpowers@universal-web-dev` and `claude plugin uninstall dispatching-parallel-agents@universal-web-dev`. If a new companion is still missing after the update, run `/reload-plugins`.

## Autonomous setup flow

1. Read README.md, this guide and dependencies.lock.json from a fresh checkout/download of the user-selected repository revision. Inspect the installer before running it. Use the current published revision unless the user pins a release. Preserve dirty/existing checkouts; use a separate temporary download rather than resetting someone's work.
2. Identify the host and its documented skills directory, then pass its `--host` name from the table below; for another host verify its actual support and use --dest explicitly. If this skill is already in a skills folder (for example after `npx skills add`), install the companions into that same folder with `--dest`; run from there, the installer leaves its own folder alone. Do not write to an arbitrary guessed global config file. Check Python 3.10+; do not install Python, another plugin, a CLI binary or administrator tooling as an unrequested side effect.
3. Plan and apply the selected installation with the commands below, replacing the target with the resolved directory. The user's install/update request authorizes ordinary selected skill installation subject to host permissions; do not add a second routine confirmation when authorization is already clear. Honor any explicit hold or review request. "All of its skills" (the README prompt) means `--profile all`; "core skills" means `--profile core`. If the host already provides a module through a plugin (for example Supabase's Postgres skill), install the remaining profiles by name instead of `all` and report the skip, so the catalog has no duplicate. The default is all profiles; explicit profiles are smaller installation filters. Installation does not mean loading every skill for every task.
4. Run the dependency checker for the selected profiles. Report installed, updated, unchanged, preserved custom/unmanaged, missing and manual requirements honestly. When the output says a skill is "linked to" another folder, that skill updates only there: name the folder and offer to run the same `--sync` on it, because other tools may share it. If the host caches skills, explain its supported refresh/restart step. Do not run a newly installed skill or start a project just to demonstrate installation.

```sh
python scripts/install.py --profile all --sync --dest <skills-directory>
python scripts/install.py --profile all --sync --dest <skills-directory> --apply
python scripts/doctor.py --skills-dir <skills-directory> --profile all
```

No upstream skill script is executed by installation. Impeccable includes its full launcher, VERSION and engine checksum manifest from the pinned source. The dependency checker requires these files. When Impeccable is installed, UI work runs its launcher context setup once per project session, following references/impeccable-runtime.md. The launcher can fetch its version-pinned, checksum-verified engine on first use. Installation completion, engine execution and command-specific verification are different results. Missing network access or an unsupported runtime must be reported, never silently called full support.

## Skills folders by host

Personal folders, from each tool's documentation and the [skills.sh agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md); [review date](docs/review-dates.md). Many of these tools also read `.agents/skills` inside a project; use `--dest .agents/skills` for a project-only install.

| `--host` | Folder | Tools |
| --- | --- | --- |
| `claude` | `~/.claude/skills` (or `$CLAUDE_CONFIG_DIR/skills`) | Claude Code |
| `codex` (default) | `~/.agents/skills` | Codex. Older Codex versions used `~/.codex/skills`; remove a copy there, with the user's approval, so the host doesn't see two |
| `agents` | `~/.agents/skills` | Shared folder read by Codex, Cline, Zed, Warp, Pi and others |
| `cursor` | `~/.cursor/skills` | Cursor |
| `gemini-cli` | `~/.gemini/skills` | Gemini CLI |
| `github-copilot` | `~/.copilot/skills` | GitHub Copilot |
| `opencode` | `~/.config/opencode/skills` | OpenCode |
| `windsurf` | `~/.codeium/windsurf/skills` | Windsurf |

Check one host with `python scripts/doctor.py --host <name> --profile all` (or `--skills-dir <folder>`), so skills in another tool's folder aren't counted. Only Claude Code is covered by the published evals; the other hosts read the same skill format but are not tested.

## Bundle route

Codex, Cursor and Gemini CLI plugins load skills only from the plugin's own `skills/` folder, and the Agent Plugins format has no dependencies. The `dist` branch therefore carries this skill and copies of its companions, installed by this installer at the lock's pins with their license files and notices. It never lives on main, where the Claude plugin and skills.sh would see every companion twice.

| Host | Command |
| --- | --- |
| Codex | `codex plugin marketplace add generosomm/universal-web-dev --ref dist`, then `codex plugin add universal-web-dev@universal-web-dev` on Codex CLI versions that have it, or install it from the plugin list (`/plugins` inside Codex) |
| Gemini CLI | `gemini extensions install https://github.com/generosomm/universal-web-dev --ref dist` |
| Cursor | `git clone --depth 1 --branch dist https://github.com/generosomm/universal-web-dev ~/.cursor/plugins/local/universal-web-dev`, then reload |

Use one route per host: remove skills-folder copies first, with the user's approval. Maintainers rebuild the bundle after every lock or wrapper change with `python scripts/build-bundle.py --out <dist worktree> --version <x.y.z>`, then commit it to `dist`. These manifests follow each host's published format but are not covered by the published evals.

## Update behavior

"Updated" means the source revisions pinned and reviewed in the selected Universal Web Dev release, not every upstream repository's moving HEAD. Never replace lock revisions automatically during user installation. Maintainers review source/license changes, update the lock and credits, and publish a new wrapper revision separately.

The --sync mode installs missing modules and updates unchanged modules managed by this installer when the release's desired source changes. Its local content receipt detects modifications. A companion without a receipt, such as one copied in by hand or by another tool, is compared with the pinned release on `--apply`: when every skill file matches, the installer takes it over with a backup, so later updates include it; when anything differs, it is kept and reported. A copy without a receipt that is a link to another folder is left to that folder's own update. Malformed receipts and modified skills are kept and reported too; do not claim they were brought up to date. The explicit --update override requires the user's clear intent to replace those local copies, and creates backups. Neither flag is an unattended scheduler or background updater.

Repeated setup should be a no-op for matching managed sources. Failed staging must leave existing installed folders intact; updates preserve backups and attempt rollback on a commit failure. Stop and report a failed requirement rather than weakening checks. Do not print environment values or credentials. Keep the final installation report concise and use the user's language.

## Locked installation directories

If Windows reports Access denied while renaming an installed folder, stop and report it. Check normal directory permissions and release any host/editor lock, then retry the reviewed plan; do not delete the existing folder, escalate privileges automatically or silently fall back to partial in-place updates. Initial staging can succeed while replacement is blocked. Existing installations should remain intact after this failure. A maintainer can separately back up and reconcile their own files, but that is not the installer's automatic update path.
