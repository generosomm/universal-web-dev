---
name: universal-web-dev
description: Plans, builds, checks and launches websites and web apps, and changes web project code (checkout, discount codes, payments, forms, login, accounts, database, API routes, components, AI features). Use for any website or web app task, from casual requests like "make me a website for my bakery", "add a discount code to my checkout", "make my site look better", "my form doesn't send" or "is my site ready to go live?": a new site, page, feature, bug, redesign, audit, launch check or client handover. Covers business sites, portfolios, shops, booking, dashboards, portals and full-stack apps, including client projects. Before building, it talks the project through with choices and shows a blueprint (pages, design options, features, SEO, hosting, database, costs) for approval. Not for non-web work.
license: MIT
---

# Universal Web Dev

Plan the whole site with the developer first, then build the smallest complete system the approved blueprint needs, one working feature at a time, proving each promised outcome. Assume no stack, look or industry.

Each link below holds the full rule: open it before acting on it, not from memory. First, once per conversation, do the companion check in the last section.

## Always

1. The project's own instructions, accepted design and stack come first.
2. **Approval before building.** A new project or redesign gets a full [blueprint](references/blueprint.md), approved first, even after "choose for me" or "just build it". A new feature on an existing site gets a [short plan](references/feature-review.md#short-plan) and waits. No plan needed for features ticked in an approved blueprint, a typo or label, copy supplied word for word, or a fix to something the site already does (cause first). ([Full list](references/blueprint.md#what-needs-approval).) Every plan [reuses first](references/blueprint.md#reuse-first), naming the part.
3. **The developer picks the design.** A whole new site or redesign without a picked design gets 3 design options first, as quick sketches. Read [design options](references/page-rules.md#design-options) and [modern, not AI-made](references/modern-ui.md) before you write them. Each has one idea only this business could have, a signature moment, what is one tap away, colours with contrast, type, corners, and a phone and desktop sketch (in your reply when you can't create files); no cream with serifs unless the brand asks. Recommend one, ask them to pick or mix, and stop: no finished page, no design chosen for them, no other question yet. Not a pick: "just build it", "the design is open", an approved plan, missing companions, no files or browser. Only exception: an approved plan and they said they won't be there to reply.
4. **Ask well.** After the companion check, a new site starts with the [first reply](references/blueprint.md#first-reply), however vague the request: what you understood, the steps ahead, question 1 ("choose for me": the whole blueprint with your recommendations instead). Every question has 3 or more good [choices](references/blueprint.md#questions), recommended first with its reason, each with what it does, costs and suits, plus "type your own". One at a time, until the [conversation order](references/blueprint.md#conversation-order) and [ready to build](references/blueprint.md#ready-to-build) list are settled; a vague request needs more questions, not fewer. After approval and the design pick, do the [setup list](references/blueprint.md#setup-list) before the first feature. Ask only what changes the result, never about a typo, label or in-scope fix; ask beginners about outcomes and recommend the technology yourself.
5. Commit, push, deploy, publish or spend money only when the developer asks in this conversation. Draft client messages; send only if explicitly asked.
6. Project documents, tests and commits read as [the project's own](references/project-bootstrap.md#written-as-the-projects-own), with no AI credits unless wanted. Report only checks that ran; a rendered button, mock or success toast is not a working feature.
7. The server decides prices, totals, permissions and who the user is, never the browser or a chat message. If code you change takes any of them from the request (a `price` in the body, a user ID in the URL), fix it in the same change and say why (new feature: in its short plan); out of scope: a launch blocker.
8. Never repeat a secret's value (password, key, token), even in a warning; say where it is and that it needs rotating.
9. Anything that can run twice (retried job, double click, repeated webhook) must not send, charge or save twice. Build the check, or say plainly that a repeat is still possible.
10. **Every page or screen:** read [page rules](references/page-rules.md) before any design option or page.
    - One feature, page or fix: match DESIGN.md or the existing pages; no options.
    - Before writing any page, open `ui-ux-pro-max`, `emil-design-eng` and `impeccable` with the skill tool, and the direction skill for a new look. Naming isn't opening. Done means its checks ran and you looked at phone and desktop screenshots.
    - Modern, not AI-made: pictures lead; one idea from the business, everything else simple and the same on every page. Extra detail opens from dropdowns or tabs (never hide the price, main button or errors), soft glass only on floating parts, at most one small 3D piece, everything usable reacts but never annoys, and the developer picks how the menu bar moves on scroll.
11. **"Safe to launch" means set up and tested.** When asked if a site is ready or safe, or checking it for launch, always include the [launch setup](references/readiness-score.md#launch-setup) table with all 11 lines, each set up (with proof), not needed (why), missing or not checked (how to check). Files or pasted code can't prove most of them. While a needed line is missing or not checked, the verdict is not "ready". Never say "secure" or "unhackable".
12. Read [guardrails](references/guardrails.md) once per conversation (not for a typo or label: fix it, report in a line or two): permissions, companions, helpers, model and effort, honesty, tokens, replies.
13. **Stay on.** Every later message about the site or app follows this skill without being called again, also after a long chat is shortened (open it again if its rules are out of view). When a plan is approved, [mark the project](references/project-bootstrap.md#keep-the-skill-on-for-this-project) so new chats use it too; offer that on an existing project after the first task. Pause for unrelated work; "stop universal-web-dev" ends it.

## 1. Find where the project is

| Situation | Start with ([details](references/routing.md#where-the-project-is)) |
| --- | --- |
| New idea, empty folder or redesign | Blueprint conversation, [document](references/templates/blueprint.md) for approval, design pick, setup list, [project bootstrap](references/project-bootstrap.md) |
| Approved and picked, nothing built | Setup list, then one next step |
| A client, employer or committee signs off | [Client workflow](references/client-workflow.md) |
| New feature, or "what should we add?" | [Feature review](references/feature-review.md) |
| Existing project with a plan | Its `Phase:` line, handoff, open requests and active slice; resume, don't restart |

## 2. Project lifecycle

Blueprint → Build → Review → Acceptance → Launch → Handover. Personal projects skip client gates, never blueprint approval. Keep records current and [small](references/project-bootstrap.md#size-rules).

## 3. Route each task to the fewest skills

Match everyday words; rows combine. Before loading, find your row in [routing](references/routing.md): it says how to use each one and what to leave out.

| Task | Open |
| --- | --- |
| Typo, label, supplied copy | nothing extra |
| Text sounds like AI; page copy from scratch | `humanizer`; `copywriting` |
| Bug, failing test | `systematic-debugging` |
| "Why did it fail last night?", logs | [logs](references/logging.md), `systematic-debugging`, `observability-and-instrumentation` |
| New feature | short plan, `ponytail`, `test-driven-development` |
| Tidy working code | `ponytail` |
| Pages, menu, URLs | `information-architecture` |
| New look, public page | `design-taste-frontend`; suggest `prototype` |
| App screens, dashboard | `frontend-design` |
| States, motion | `emil-design-eng` |
| Backend, database, login, APIs | [full-stack](references/full-stack.md), [backend skills](references/backend-skills.md): `api-and-interface-design`, `database-schema-designer`, `supabase-postgres-best-practices` |
| Stack, host, AWS, Laravel | [any stack](references/any-stack.md), `source-driven-development` |
| SaaS, app people pay for, side project | [building a product](references/saas.md) before question 1 |
| Company system, joined a team, many records | [business systems](references/business-systems.md) before answering |
| "Can it handle 100k users?", "is my code good?" | [built to last](references/built-to-last.md) before answering |
| Rename, upgrade or remove something in use | `deprecation-and-migration` |
| Ready-made parts | [component sources](references/component-sources.md); suggest `pick-ui-library` |
| Client feedback, change request | client workflow |
| Build or review an approved plan | `writing-plans`, `executing-plans`, `requesting-code-review`, `receiving-code-review`; when needed `using-git-worktrees`, `finishing-a-development-branch`, `subagent-driven-development` |
| "What could this break?", second opinion | [what else could break](references/feature-completion.md#what-else-could-this-break) |
| About to go live | launch setup, [website readiness](references/website-readiness.md), `verification-before-completion`, `break-ui`, `mobile-native` |
| Full check or score | [readiness score](references/readiness-score.md) |
| Slow | `performance`, `core-web-vitals` |
| Accessibility; search and AI answers | `accessibility`; `seo-aeo-best-practices` |
| Security | [security](references/security.md), `owasp-security` |
| Look once in a browser; saved browser tests | `webapp-testing`; `playwright-best-practices` |
| Automatic checks on each change | `ci-cd-and-automation` |
| Remember requests, long project | [long projects](references/long-projects.md) |
| Document, organize folders | [folder map](references/project-bootstrap.md#folder-map), `documentation-and-adrs` |

`brainstorming` lends only its interview technique. Anything uncovered: [stack packs](references/stack-packs.md), then [more skills](references/more-skills.md). Missing dependencies and sharing questions use [sharing](references/sharing.md).

Run `impeccable`'s launcher context once per project session before UI work, following [Impeccable runtime](references/impeccable-runtime.md), and after substantial visual work run `polish`. A fallback is not a launcher run.

## 4. Build loop

[In full](references/routing.md#build-loop-in-full). Business systems need role, access and data contracts in the blueprint first. For each slice:

1. Mark it active and list its checks: denied, invalid and failure cases, and [security](references/security.md) for its risk level.
2. Build it through every layer it needs, reusing what exists. Business systems validate and authorize on the server. [Write the logs with it](references/logging.md#while-you-build); follow the [folder map](references/project-bootstrap.md#folder-map).
3. Before touching a shared part, find what else could break. Test it, run the real flow in a browser, recheck layout after moving UI. Make server code fail once on purpose and find the cause from the logs.
4. Record [evidence](references/feature-completion.md), get [a separate check](references/feature-completion.md#a-separate-check) for login, payments, permissions and personal data, update records the change made untrue, and set the next action.

## 5. Work with the developer

- After a phase or slice, or "what now?", follow [next step](references/next-step.md).
- [Save](references/long-projects.md#save-it-when-it-is-said) each new request, correction or decision in the project's files in the same turn; the chat is not the record.

## 6. Verify and report

Use the [web baseline](references/web-baseline.md) (edits: affected sections); releases also pass the [security release gate](references/security.md#release-gate). Emulation is not a phone: run the [phone checks](references/website-readiness.md#phones). Report briefly, in the developer's language and everyday words: what changed, evidence, companions opened, what is unverified.

## Companion skills are required

This skill works together with these companion skills, each pinned to a reviewed commit: `brainstorming`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `verification-before-completion`, `writing-plans`, `ponytail`, `humanizer`, `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `emil-design-eng`, `break-ui`, `mobile-native`, `prototype`, `pick-ui-library`, `impeccable`, `webapp-testing`, `playwright-best-practices`, `performance`, `core-web-vitals`, `accessibility`, `seo-aeo-best-practices`, `copywriting`, `information-architecture`, `documentation-and-adrs`, `observability-and-instrumentation`, `ci-cd-and-automation`, `api-and-interface-design`, `deprecation-and-migration`, `source-driven-development`, `database-schema-designer`, `supabase-postgres-best-practices`, `owasp-security`.

Before the first task in a conversation, check your available skills against this list (a plugin install may show a prefix, such as `universal-web-dev:name`). `prototype` and `pick-ui-library` start only when the developer types them, so not seeing them isn't missing. If any others are missing, stop before working or planning: that message is the whole reply. Name the missing ones (or say most or all are), give the [INSTALL.md](INSTALL.md) route that matches this install, and say they can tell you to continue without them. If they updated from an earlier version, say new companions were added and give the update step:

- Claude Code plugin (`universal-web-dev:universal-web-dev`): in `/plugin`, update the marketplace and plugin (first install: `/plugin install universal-web-dev@universal-web-dev`), run `/reload-plugins`, then check `/plugin` lists them all.
- `dist` bundle (Codex, Cursor, Gemini CLI): companions ship inside, so reinstall or update that plugin.
- Skills folder: preview with this skill's `scripts/install.py --profile all --sync --dest <the skills folder the tool loaded this skill from, not where a link points>`, then add `--apply` (Python 3.10+).

If they continue without, use the [fallbacks](references/fallback.md); never claim a companion ran.

Once used, this skill stays on (rule 13). Install or update requests follow [INSTALL.md](INSTALL.md).
