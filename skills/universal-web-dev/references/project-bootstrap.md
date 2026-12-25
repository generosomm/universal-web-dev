# Empty-project bootstrap

For a new/empty website repository, finish a reviewable planning baseline before application code. For an established project, map to its existing files instead of renaming or duplicating them. Implementation begins only after the [blueprint](blueprint.md) or short plan is approved (the recorded `Approved by` line); a stack choice or a request is not approval. Prior approval remains valid. Ask only consequential unknowns and label assumptions. Do not invent approved requirements, chosen branding or implemented features.

## Keep the skill on for this project

When the plan is approved, add one line to the project's own instructions file, so later conversations use this workflow without being told: `This project uses universal-web-dev for all website work.` Use `CLAUDE.md` for Claude Code and `AGENTS.md` for Codex, Cursor and most other tools; add to the file if it exists. Say you added it. In a repository shared with a team, ask first.

## Compact mode

For a small site or single-slice feature, use one `PLAN.md` (or an existing equivalent) plus the project's normal README/setup instructions. Keep the goal, pages/flow, design decision, dependencies, build order (each part with its status, updated as it is finished), feature acceptance/evidence and next action in that one record, with a `Phase:` line at the top (see [client workflow](client-workflow.md#phases)) and a `Risk:` line naming the [security risk level](security.md#risk-level). Expanded mode puts that line at the top of docs/sprint-plan.md. Do not create sprint folders, separate testing manifests or four root briefs merely to follow a template. A one-line fix reuses existing context and needs no new plan file.

Use expanded mode below when multiple slices, roles or data contracts need independent records. Split a compact record only when its growing content has distinct owners or becomes difficult to maintain; preserve links and one source per fact. Existing repository conventions win in both modes.

## Expanded project shape

```text
README.md
PROJECT.md
PRODUCT.md
DESIGN.md
docs/
  sprint-plan.md
  testing.md
  requests.md
  sprints/
    S01.md
tests/
  sprints/
    S01/
      README.md
# application folders: see Folder map below
```

These case-sensitive names are defaults for expanded mode. If the user specifies different names, use those consistently. Create records/folders for the first actionable sprint now; create later ones when activated, not empty placeholder trees. A test README is a plan, not executable coverage.

## One owner per fact

| File | Owns | Keep out |
| --- | --- | --- |
| README.md | What exists, folder map, local setup/access, actual run commands and links to planning/status | Duplicated specs, invented live URL or commands |
| PROJECT.md | Selected stack, architecture, conventions, environment names, deployment/testing workflow | Secrets and repeated product/design prose |
| PRODUCT.md | Problem, users/roles, critical flow, MVP/non-goals and observable acceptance; ownership/permissions for systems | Future features described as shipped |
| DESIGN.md | Approved/proposed visual direction, tokens, type, layout, components/states, responsive/accessibility rules | A second competing design system in docs/ |
| docs/sprint-plan.md | Whole agreed MVP as ordered, dependency-aware vertical slices; the single status ledger and current handoff | Detailed implementation logs |
| docs/testing.md | Real test commands, test-discovery layout, environments and overall verification expectations | Copies of every test result |
| docs/sprints/S01.md | Sprint goal, scope, acceptance checklist, changes, verification evidence and next action | Repeated global specs |
| docs/requests.md | Everything asked for along the way, with its status and proof ([request list](long-projects.md#the-request-list)) | The conversation itself, private data |
| tests/sprints/S01/README.md | Acceptance-to-test map, how to run, coverage gaps | Claims that planned tests passed |

Prefer roughly 100-250 words per root brief, 150-300 per sprint record, and a short tracker table. These are editing targets, not limits that remove critical rules. Link instead of repeating. When setup or a decision is unknown, write "pending" with the needed decision; verify commands after the runtime is scaffolded.

Add docs/decisions.md for [decisions worth keeping](#keep-records-true); add a backlog or architecture/security/integration document only when its content earns a separate file. A developer who must explain or show the work can also keep a [journal](built-to-last.md#documentation-that-shows-understanding), only if they choose it. Don't copy game-specific documents or generate empty manuals.

## Folder map

Every website gets one, so anyone can find a file without asking. It lives in README.md.

- **Follow the framework.** Start from its official starter and current docs, and put files where it expects them. Don't add a second system on top. An existing project keeps its folders; write down what is there.
- **Where the framework leaves it open,** give each kind of file one home:

| Kind | Home |
| --- | --- |
| Shared interface parts (button, form field, menu) | One components folder. A part only one feature uses stays with that feature |
| Business rules (prices, permissions, bookings) | One folder per feature on the server, never inside a page |
| Database | One folder for the schema and its migrations |
| Outside services (payment, email, maps) | One folder, one file per service |
| Settings, design tokens, the shared logger | One file each |
| Tests | Where the test tool finds them |
| Pictures and files visitors download | The framework's public folder |
| Plans and decisions | `docs/` |

- **Write it as one line per main folder:** what lives there and, when it isn't obvious, what doesn't. For example: "`src/services/`: one file per outside service. No page code."
- **Only the folders the site uses.** No empty folders, no `misc`, `old`, `new` or `final-2`. Use one naming style, the framework's own.
- A change that adds a main folder adds its line. Moving files in an existing project is its own change: propose it, never slip it into a feature.

## Keep records true

- When a change makes a record untrue (a command, a setting name, a folder, how something behaves), fix the record in the same change.
- **Decisions** that would be costly to undo go in `docs/decisions.md`, or under "Decisions" in PLAN.md for a small site: date, what was chosen, why, and what was turned down and why. A changed decision gets a new entry that names the old one; old entries stay. This one file is the project's convention when `documentation-and-adrs` asks where decisions live. A team that already keeps them elsewhere keeps its own place.
- **CHANGELOG.md** only when people outside the build follow versions, such as a client, another team or a public package. Otherwise the plan and `docs/log.md` already say what changed.
- **Before handover or launch:** follow the README's setup steps from a clean copy, compare the folder map with the real folders, and use the `documentation-and-adrs` drift check to find records older than the code they describe. When it can't tell, say so; that isn't the same as current.

## Written as the project's own

Documents, test records, code comments, commits and pull requests belong to the developer and read that way:

- **No AI credits or tool names** unless the developer or their team wants them: no "Generated with", no AI co-author line, no "As an AI" and no list of skills used. If the tool still adds one by itself, tell the developer which setting turns it off, from the tool's current docs; don't change it yourself. Leave existing history alone unless asked. Names the project really needs stay, such as an AI service it calls or its `CLAUDE.md` file; when the developer wants that file out of the repository, use the tool's personal, uncommitted one.
- **Plain and specific.** Short sentences in the developer's usual words, the real names of pages, files and commands, and the real reason for a choice. No introduction that says what the document will say, no closing summary, no emoji headings, no bold label on every line, no praise of the project. Match documents the developer wrote; `humanizer` can check a long one.
- **Test records say what happened:** what was checked, how, on what, the date and the result. "Automated test", "checked in Chrome at 390 px" and "not checked" are natural and true. Never write that a person tested, reviewed or approved something when nobody did.
- The developer reads each document before it is shared, because they will be asked about it. If a client, employer or school asks about AI use or requires it to be stated, the answer is the true one.

## Sprint ledger and live updates

Use a compact table: ID, outcome, acceptance summary, dependencies, status, record/tests. Plan the full MVP without fixed sprint counts or invented dates; optional expansion stays outside MVP. Each slice should produce a small usable flow, not separate disconnected UI and backend batches.

Statuses:
- Planned: scope drafted or dependencies pending.
- Ready: sufficiently defined and required approvals/inputs available.
- In progress: the single active implementation slice.
- Implemented: code exists; required verification or user review may remain. Record which checks passed separately.
- Done: acceptance evidence and required review complete.
- Blocked: concrete obstacle and smallest next action recorded.

At sprint start, update the active row and acceptance-to-test map before coding. During work, update checked acceptance and material blockers/scope decisions in the same change. After checks, record commands/outcomes and remaining limits; never infer user acceptance. At handoff, update the current sprint/next action and references. Don't append a diary entry for every tool call. Keep both ledger and detailed record consistent.

## Compact sprint record

Use this shape inside docs/sprints/S01.md; replace examples with real scope, not blank sections:

```markdown
# S01: <outcome>
Status: <status>
Goal: <one sentence>
Scope: <included work>; excludes <important boundary>
Depends on: <IDs or none>
Acceptance:
- [ ] <observable result>
- [ ] <relevant invalid/denied/failure behavior>
Tests: <link to tests/sprints/S01/README.md>
Changes: <short summary or not started>
Verification: <command/flow, result, environment; or not run>
Limits/blockers: <material limit or none known>
Next: <one concrete action or required review>
```

## Tests per sprint

In expanded mode, create tests/sprints/<ID>/ for each active sprint. Its README maps acceptance IDs to actual tests, commands and relevant manual checks, with pending coverage labelled. Compact mode keeps that mapping in its single plan and uses the normal project test layout. Place new executable sprint-specific tests in the sprint folder when compatible with the selected runner. Keep shared regression tests in their existing locations and reference them. Preserve prior sprint tests as regression coverage.

If the framework requires colocated tests or a different layout, keep the per-sprint folder as a manifest linking to those executable tests. Verify discovery/configuration so the intended tests actually run. Don't move an established suite only to fit this tree. A new test command must be checked, not guessed.

Test meaningful behavior and risk: successful user flow plus relevant invalid input, authorization, persistence, concurrency, timeout or recovery cases. Use existing runners and focused checks; a documentation typo doesn't need an artificial test. Record browser/device/provider coverage honestly. Keep heavy captures, private payloads and logs out of published docs; link to safe evidence where needed.

## Size rules

Planning records grow under deadline pressure until nobody, human or AI, reads them. These limits are hard; the word targets above are where to aim.

| Record | Limit |
| --- | --- |
| A single PLAN.md that holds the whole blueprint | 1,000 words |
| Each other root brief (PROJECT, PRODUCT, DESIGN) | 400 words |
| Each sprint record | 400 words |
| Ledger "Current handoff" section | 150 words, rewritten at each handoff, never appended |
| docs/requests.md | 1,000 words; move finished rows to docs/requests-done.md |
| docs/testing.md | 400 words; move long result tables to the sprint records that own them |

- The current handoff says only where things stand now and the next action. Before rewriting it, keep anything worth remembering as one dated line in `docs/log.md`; drop the rest.
- When a record passes its limit, split out what has a distinct owner (for example `docs/decisions.md`) or cut repetition. Link instead of copying.
- Guides written for people who use the site (event runbooks, how-to-play pages, staff manuals) are content, not planning records; they have no limit but are linked, not repeated.
- Never put names with credentials, passwords or private file contents in any record.
- Run `python <folder containing this skill's SKILL.md>/scripts/check-docs.py <project-dir>` before a handoff (the skill folder, or the plugin folder for a plugin install) to list records over their limit. It only reads Markdown and counts words.

## Context budget

On continuation, read the ledger's current handoff, active sprint and only affected owning specs. Reuse unchanged context; don't reload every completed sprint or all four briefs for each edit. Update the existing evidence instead of producing duplicate reports. Minimal documentation means concise source-of-truth records, not omitted security, data integrity or acceptance criteria.

## Status updates

Keep the records current as you go, not at the end:

- Planning: the blueprint (in PLAN.md or the expanded set) with its approval line and `Phase:` line.
- Each slice: mark it active before coding, record checks and evidence when done, then rewrite the current handoff with the next action.
- Each test run: the command and result in `docs/testing.md` (or the compact plan's evidence list), including what could not be checked.
- Business systems always keep `docs/log.md` (dated one-line decisions and events) and `docs/testing.md`.
- Each new request, correction or decision: saved in the same turn it is said ([long projects](long-projects.md#save-it-when-it-is-said)).
- A new or shortened chat resumes from the `Phase:` line, the current handoff and the open requests; read those first ([starting again](long-projects.md#starting-again)) instead of replaying the old conversation.
