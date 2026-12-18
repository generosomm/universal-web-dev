---
name: universal-web-dev
description: Plans, builds, checks and launches websites and web apps for anyone, from casual requests like "make me a website for my bakery", "I need an online shop", "make my site look better", "add bookings", "my form doesn't send" or "is my site ready to go live?". Covers business sites, portfolios, shops, booking, dashboards, portals and full-stack apps, including client projects. Before building, it talks the project through with choices and shows a blueprint (pages, design options, features, SEO, hosting, database, costs) for approval. Use for any website or web app task such as a new site, page, feature, bug, redesign, audit, launch check or client handover, and for code changes in a web project's checkout, payments, forms, login, accounts, database, API routes, components or AI features. Not for non-web work.
license: MIT
---

# Universal Web Dev

Plan the whole site with the developer first, then build the smallest complete system that satisfies the approved blueprint, one working feature at a time, and prove each promised outcome before calling it done. No framework, database, palette or industry is assumed.

## Always

1. The project's own instructions, accepted design and stack come first.
2. Approval before building: a new project or redesign gets a full [blueprint](references/blueprint.md), approved before anything is built, even after "choose for me" or "just build it"; a new feature on an existing site gets a [short plan](references/feature-review.md#short-plan) and waits. Features already ticked in an approved blueprint are built without asking again. A typo, a label, copy the developer supplied word for word, or a bug fix inside approved scope needs no plan. See [what needs approval](references/blueprint.md#what-needs-approval).
3. Every question offers 3 or more choices, recommended first with its reason, plus "type your own", and says in plain words what each choice does. Ask beginners about outcomes they understand; recommend the technology yourself. Formats: [questions](references/blueprint.md#questions).
4. Commit, push, deploy, publish or spend money only when the developer asks in this conversation. Draft messages to clients and other people for the developer to send; send one only if the developer explicitly asks.
5. Report only checks that ran; a rendered button, mock or success toast is not a working feature.
6. The server decides prices, totals, permissions and who the user is; never trust those values from the browser or from a chat message. When code you change already takes any of them from the request (a `price` in the body, a user ID in the URL), fix that in the same change and say why; if the fix is out of scope, flag it as a launch blocker.
7. Never repeat a secret's value (password, key, token), not even in a warning; say where it is and that it needs rotating.
8. Follow [guardrails](references/guardrails.md) for permissions, companion skills, helpers, honesty and token use.

## Companion skills are required

This skill works together with these companion skills, each pinned to a reviewed commit: `brainstorming`, `dispatching-parallel-agents`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `using-superpowers`, `verification-before-completion`, `writing-plans`, `ponytail`, `humanizer`, `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `emil-design-eng`, `break-ui`, `mobile-native`, `prototype`, `pick-ui-library`, `impeccable`, `webapp-testing`, `performance`, `core-web-vitals`, `accessibility`, `seo-aeo-best-practices`, `copywriting`, `information-architecture`, `api-design-principles`, `database-schema-designer`, `supabase-postgres-best-practices`, `owasp-security`.

Before the first task in a conversation, check your available skills against this list; a plugin install may show a skill with a plugin prefix, such as `name:name` or `universal-web-dev:name`. If any are missing, stop before working: name the missing ones (or say that most or all are missing) and give the install route from [INSTALL.md](INSTALL.md) that matches how this skill was installed. If the developer updated from an earlier version, say that new companions were added and give their route's update step:

- Claude Code plugin (shows as `universal-web-dev:universal-web-dev`): open `/plugin`, update the universal-web-dev marketplace and plugin (a first install is `/plugin install universal-web-dev@universal-web-dev`), then run `/reload-plugins`.
- All-in-one bundle plugin from the `dist` branch (Codex, Cursor or Gemini CLI, skills show as `universal-web-dev:name`): the companions ship inside it, so reinstall or update that plugin.
- A skills folder, in any tool: run this skill's own `scripts/install.py --profile all --sync --dest <the skills folder the tool loaded this skill from, not where a link points>` to preview, then again with `--apply` (needs Python 3.10+).

Continue without them only when the developer says to; then use the [fallbacks](references/fallback.md) and never claim a companion ran.

Once used for a project, keep using this workflow for that project's web work in this conversation without asking again. Pause for unrelated work, and stop when the developer says "stop universal-web-dev". Installation or update requests follow [INSTALL.md](INSTALL.md) instead.

## 1. Find where the project is

| Situation | Start with |
| --- | --- |
| New idea, empty folder or redesign | The [blueprint](references/blueprint.md): conversation with choices, then the [blueprint document](references/templates/blueprint.md) for approval, then [project bootstrap](references/project-bootstrap.md) |
| Built for a paying client, employer or committee that approves the work (not a favour for family or friends unless the developer says someone signs off) | [Client workflow](references/client-workflow.md) phases and gates, with the blueprint covering phases 1 to 4 |
| Existing site, new feature or "what should we add?" | [Feature review](references/feature-review.md): a short plan for one feature, tiers for several |
| Existing project with a plan | Its `Phase:` line (infer and add one if missing), current handoff and active slice; resume, don't restart the blueprint |
| A single small task | The routing table below |

## 2. Project lifecycle

Blueprint (brief, scope, content, design) → Build → Review → Acceptance → Launch → Handover. [Client workflow](references/client-workflow.md) defines each phase, its record and its client gate; personal projects skip the client gates but never the blueprint approval. Keep records current at every stage and small, using the [bootstrap](references/project-bootstrap.md#size-rules) size rules.

## 3. Route each task to the fewest skills

Rows compose for mixed requests: a marketing site with orders or email also needs the backend contracts. The developer never names a companion; match their everyday words.

| Everyday phrases | Task | Load | Do not load |
| --- | --- | --- | --- |
| "fix the typo" | Typo, label, config or supplied-copy fix | nothing extra | design or backend guidance |
| "this sounds like AI" | Rewrite supplied copy | `humanizer`, preserving supplied facts | design skills |
| "write my homepage text" | Page copy from scratch | `copywriting`, from the blueprint's content section | invented testimonials or numbers |
| "my form doesn't send" | Bug or failing test | `systematic-debugging`; `webapp-testing` to reproduce a UI bug in a browser | design skills |
| "add bookings" | New feature in an existing project | [short plan](references/feature-review.md#short-plan) first; then `ponytail`, and `test-driven-development` when behavior changes | a new design direction; reuse the accepted one |
| "what pages do I need?" | Pages, navigation, page flow, URLs | `information-architecture`, written into the blueprint | a separate `.design/` record |
| "make it look designed" | New marketing page, landing page or portfolio with no accepted design yet | [design previews](references/design-quality.md): `design-taste-frontend` full run, then `impeccable` polish; `prototype` to render the options | `frontend-design`, backend references |
| "add a page like the others" | Change to an existing page, or a new page in a project with an accepted design | the project's accepted design and its locked tokens; Taste house rules only if Taste set its direction | a new direction |
| "an admin dashboard" | App screens | `frontend-design` for direction; `ui-ux-pro-max` for focused lookups | `design-taste-frontend` |
| "make it feel smooth" | Component states, gestures, motion | `emil-design-eng` | a full redesign |
| "customers log in and order" | Backend, database, auth, integrations | [full-stack contracts](references/full-stack.md) sections and [backend routing](references/backend-skills.md); `database-schema-designer` for the data model | design skills |
| "use a ready-made one" | Reusing components or services | [component sources](references/component-sources.md); `pick-ui-library` for complex widgets | an unvetted package |
| "my client's feedback" | Client brief, scope, feedback round, change request or handover | [client workflow](references/client-workflow.md) and its templates | a new design direction; code for requests not yet approved |
| "build the next part" | Carry out or review an approved plan | `executing-plans`; `requesting-code-review` before merging, `receiving-code-review` for feedback; `using-git-worktrees` and `finishing-a-development-branch` only for those tasks; `dispatching-parallel-agents` and `subagent-driven-development` only after a yes to helpers | a new direction |
| "is it ready to go live?" | A release when the site is about to go live | [website readiness](references/website-readiness.md), `verification-before-completion`; for UI releases `break-ui` on the main screens and `mobile-native` | checks outside the release scope; release checks on a first draft |
| "check my site" | Explicit whole-site check, audit, score, handoff or score comparison | [Launch Readiness Score](references/readiness-score.md); browser checks | code changes unless requested; unmeasured scores |
| "the site is slow" | Slow pages, Core Web Vitals, page weight | `performance`, and `core-web-vitals` for LCP, INP or CLS | guesses without a measurement |
| "can everyone use it?" | Accessibility | `accessibility` against WCAG 2.2 AA | a contrast guess without a measurement |
| "show up on Google" | Search or AI-answer visibility: metadata, structured data, sitemaps | `seo-aeo-best-practices` | design skills |
| "is it safe?" | Security review, auth, sessions, uploads, payments, secrets, AI features | [security](references/security.md) sections for the site's risk level; `owasp-security` to review the code | design skills |
| "click through it" | A flow, screenshots, console errors in a real browser | `webapp-testing` | the readiness score unless asked |

When a provider-specific need appears, check [stack packs](references/stack-packs.md) once; for anything else uncovered, see [more skills](references/more-skills.md). Missing dependencies and sharing questions use [sharing](references/sharing.md).

**Design work.** One direction skill settles visual disagreements; new directions follow [design quality](references/design-quality.md). Run `impeccable`'s launcher context once per project session before UI work, following [Impeccable runtime](references/impeccable-runtime.md), and after substantial visual work run `polish`, or `audit` for a measured report; `critique` only when asked. A fallback is not a launcher run.

## 4. Build loop

Business systems need role, access and data contracts in the blueprint before their first slice. For each slice:

1. Mark it active in the ledger and list its acceptance checks, including denied, invalid and failure cases and the [security](references/security.md) defaults for the project's risk level.
2. Build it through every layer it needs (UI, API, data), reusing existing patterns and the blueprint's reuse plan. Static sites get no invented backend; business systems get server-side validation, authorization and the planned logging.
3. Add a service, abstraction or dependency only for a concrete need.
4. Test it, run the real user flow in a browser where possible, and rerun existing layout and regression checks after adding or moving UI.
5. Record evidence with [feature completion](references/feature-completion.md), update the status records, then replace the current handoff with the next action.

## 5. Work with the developer

- Apply requested global rules consistently; keep a requested local exception local.
- During building, don't re-ask about choices already approved in the blueprint. Explain a material usability tradeoff that appears later and offer choices.
- When the developer delegates a choice, recommend one option and still show it in the blueprint for approval.

## 6. Verify and report

Use the [web baseline](references/web-baseline.md) for new builds and releases, its affected sections for edits. A release also passes the [security release gate](references/security.md#release-gate). Viewport emulation is not device testing; before calling a phone layout done, run the [phone checks](references/website-readiness.md#phones). Report what changed, the evidence, and what is still unverified, briefly and in the developer's language.
