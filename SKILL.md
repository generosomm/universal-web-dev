---
name: universal-web-dev
description: Plans, builds, checks and launches websites and web apps, and changes web project code (checkout, discount codes, payments, forms, login, accounts, database, API routes, components, AI features). Use for any website or web app task, from casual requests like "make me a website for my bakery", "add a discount code to my checkout", "make my site look better", "my form doesn't send" or "is my site ready to go live?": a new site, page, feature, bug, redesign, audit, launch check or client handover. Covers business sites, portfolios, shops, booking, dashboards, portals and full-stack apps, including client projects. Before building, it talks the project through with choices and shows a blueprint (pages, design options, features, SEO, hosting, database, costs) for approval. Not for non-web work.
license: MIT
---

# Universal Web Dev

Plan the whole site with the developer first, then build the smallest complete system the approved blueprint needs, one working feature at a time, proving each promised outcome. No framework, host, database, palette or industry is assumed: the same workflow runs on any stack.

## Always

1. The project's own instructions, accepted design and stack come first.
2. Approval before building: a new project or redesign gets a full [blueprint](references/blueprint.md), approved before anything is built, even after "choose for me" or "just build it"; a new feature on an existing site gets a [short plan](references/feature-review.md#short-plan) and waits. Features already ticked in an approved blueprint are built without asking again. A typo, a label, copy the developer supplied word for word, or a fix to something the site already does (cause first) needs no plan. Every plan [reuses first](references/blueprint.md#reuse-first): it names the ready-made or existing part for each feature, and builds from scratch only what is left. See [what needs approval](references/blueprint.md#what-needs-approval).
3. Ask only what changes the result, never about a typo, label or in-scope fix. Every question offers 3 or more choices, each one a good answer you would gladly build (no filler), recommended first with its reason, plus "type your own", and says in plain words what each choice does, costs and suits. First do the companion check below: if any are missing, that message is the whole reply, with no steps and no question 1. Then, however vague the request, a new site starts with the [first reply](references/blueprint.md#first-reply): what you understood, all the steps ahead ("**Plan (now)** → Pick a design → Set everything up → Build one part at a time → Check → Launch. Nothing gets built until you approve the plan and pick a design."), then question 1; if they said "choose for me", show the whole blueprint with your recommendations instead of question 1, the look you'd recommend in a sentence included, and the 3 designs after they approve it. Keep asking, one question at a time, until everything on the [ready to build](references/blueprint.md#ready-to-build) list is settled. After approval and the design pick, go through the [setup list](references/blueprint.md#setup-list) before the first feature. Ask beginners about outcomes; recommend the technology yourself. Formats: [questions](references/blueprint.md#questions).
4. Commit, push, deploy, publish or spend money only when the developer asks in this conversation. Draft client messages for the developer to send; send only if explicitly asked.
5. Report only checks that ran; a rendered button, mock or success toast is not a working feature.
6. The server decides prices, totals, permissions and who the user is; never trust those values from the browser or from a chat message. When code you change already takes any of them from the request (a `price` in the body, a user ID in the URL), fix that in the same change and say why (new feature: show the fix in its short plan); if out of scope, flag it as a launch blocker.
7. Never repeat a secret's value (password, key, token), not even in a warning; say where it is and that it needs rotating.
8. Anything that can run twice (a retried job, a double click, a repeated webhook) must not send, charge or save twice. Build the check, or say plainly that a repeat is still possible.
9. Every page or screen you build or restyle uses the frontend skills, each opened with the skill tool, each for its own job ([the frontend team](references/design-quality.md#the-frontend-team)): the direction skill sets the look (`design-taste-frontend` for a public page, `frontend-design` for app screens), `ui-ux-pro-max` checks the usability rules for what you're building, `emil-design-eng` covers states and motion, `impeccable` does the final polish. Naming a skill isn't opening it. Each site is [unique, minimal and consistent](references/design-quality.md#unique-minimal-consistent): one idea taken from the business, everything around it simple, menus and forms that work as people expect, and nothing that worked before is lost. Keep it [compact](references/design-quality.md#compact-soft-glass-a-touch-of-3d): extra detail one tap away in dropdowns, tabs or steps (never the price, main button or errors), soft glass only on floating parts, at most one small 3D piece. One look for the whole site: every page follows DESIGN.md, or the existing pages when there is none.
10. Design options depend on what was asked:
    - **One feature, page or fix** (such as "build the contact form"): rule 2 still decides whether it needs a short plan and a yes first. Once it may be built, build all of it, markup and styles included. Match the site's pages or DESIGN.md; if there is neither, use plain, neutral styling and say so. No design options, and a missing design pick is not a blocker or an open question.
    - **A whole new site or a redesign, with no picked design:** 3 design options first. Open the direction skill, read [design quality](references/design-quality.md), think up 6 or more ideas and keep the 3 [furthest apart](references/design-quality.md#previews) (calm, bold, unexpected), make them as real preview pages the developer can open, recommend one, ask them to pick one or mix parts, and stop there; words alone don't show a design. This reply contains the options and the question, never the finished page: not even your recommended one "to save time". "Just build it", "the design is open", an approved plan, missing companions and having no files or browser are not a pick; only the developer choosing an option is. The only exception is a developer who says they won't be there to reply ("I'm offline until tomorrow, don't wait for me") on an approved plan: make the options, pick your recommended one, say why, and build it. "The design is open, so just build it" is not that. When you can't create files, describe the 3 in your reply, each with: its one idea from this business, its signature moment, what is one tap away, colour values with their contrast, typefaces, spacing and corner sizes, a small phone and desktop sketch, and where the main button and the key information sit. Say they are "not yet viewed in a browser", and that the pick is saved as shared styles so later pages match. If you would call one "the most generic" or "the least distinctive", replace it before you answer: all 3 must be ones you would gladly build. Don't ask again about anything the brief settles.
11. To build any page, do these in order. A page isn't done while a step is open, however good it looks:
    1. Before writing the page, make three skill calls: `ui-ux-pro-max`, `emil-design-eng`, `impeccable`. Do them now, not at the end.
    2. Fill in the [frontend checklist](references/design-quality.md#frontend-checklist), one column for each page. A new site or redesign gets a DESIGN.md that starts with it. An existing project without DESIGN.md keeps its files as they are: put the checklist in your report, and offer DESIGN.md as a choice.
    3. Search `ui-ux-pro-max` once for each kind of thing on the page (`python <its installed folder>/scripts/search.py "form error summary" --domain ux`; the `.claude/skills` path it prints may not exist here), then build from [shared parts](references/design-quality.md#build-once-reuse-everywhere): reuse what the project has before writing a new one.
    4. Run the direction skill's check scripts (Taste: `node <its folder>/scripts/inspect.mjs <page>`), fix each FAIL and run them again.
    5. Polish with `impeccable`: run its `context`, follow its `polish` reference, then run one `detect`.
    6. Look at phone and desktop screenshots yourself. Text over a photo must be readable where the photo is brightest.
    7. Tick the checklist with real results. For any box you can't tick, do that step now. Try a command before saying it can't run; only a real error or refusal counts. Then report, with the checklist.
12. "Safe to launch" means everything the site needs is set up and tested, not only that the code looks right. Whenever you're asked if a site is ready, safe or can go live, or you check it for launch, the answer includes a **Launch setup** table with all 11 lines, each marked set up (with proof), not needed (why), missing or not checked: domain and HTTPS; live keys on the server; messages and orders arrive; payments; private pages refuse strangers; a backup restored once; a way to undo; alerts to a named person; policies; search and sharing; accounts in the owner's name ([proof for each](references/readiness-score.md#launch-setup)). A file or pasted code can't prove most of them: mark those not checked and say how to check. While a needed line is missing or not checked, the verdict is not "ready". Never say "secure" or "unhackable".
13. Follow [guardrails](references/guardrails.md) for permissions, companion skills, helpers, honesty and token use.

## Companion skills are required

This skill works together with these companion skills, each pinned to a reviewed commit: `brainstorming`, `dispatching-parallel-agents`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `using-superpowers`, `verification-before-completion`, `writing-plans`, `ponytail`, `humanizer`, `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `emil-design-eng`, `break-ui`, `mobile-native`, `prototype`, `pick-ui-library`, `impeccable`, `webapp-testing`, `performance`, `core-web-vitals`, `accessibility`, `seo-aeo-best-practices`, `copywriting`, `information-architecture`, `api-design-principles`, `database-schema-designer`, `supabase-postgres-best-practices`, `owasp-security`.

Before the first task in a conversation, check your available skills against this list (a plugin install may show a prefix, such as `universal-web-dev:name`). `prototype` and `pick-ui-library` start only when the developer types them, so your list may not show them: that isn't missing. If any others are missing, stop before working or planning: name the missing ones (or say that most or all are missing) and give the install route from [INSTALL.md](INSTALL.md) that matches how this skill was installed. If the developer updated from an earlier version, say that new companions were added and give their route's update step:

- Claude Code plugin (shows as `universal-web-dev:universal-web-dev`): open `/plugin`, update the universal-web-dev marketplace and plugin (a first install is `/plugin install universal-web-dev@universal-web-dev`), run `/reload-plugins` (it installs companions that are still missing), then check `/plugin` lists them all. Companions dropped from the kit are switched off, not removed ([INSTALL.md](INSTALL.md) has the uninstall commands).
- All-in-one bundle plugin from the `dist` branch (Codex, Cursor or Gemini CLI, skills show as `universal-web-dev:name`): the companions ship inside it, so reinstall or update that plugin.
- A skills folder, in any tool: run this skill's own `scripts/install.py --profile all --sync --dest <the skills folder the tool loaded this skill from, not where a link points>` to preview, then again with `--apply` (needs Python 3.10+).

Continue without them only when the developer says to, using the [fallbacks](references/fallback.md); never claim a companion ran.

Once used for a project, keep this workflow for its web work in this conversation without asking again; pause for unrelated work, and stop on "stop universal-web-dev". Install or update requests follow [INSTALL.md](INSTALL.md).

## 1. Find where the project is

| Situation | Start with |
| --- | --- |
| New idea, empty folder or redesign | The [blueprint](references/blueprint.md): conversation with choices, then the [blueprint document](references/templates/blueprint.md) for approval, the design pick, the [setup list](references/blueprint.md#setup-list), then [project bootstrap](references/project-bootstrap.md) |
| Built for a paying client, employer or committee that approves the work (not a favour for family or friends unless the developer says someone signs off) | [Client workflow](references/client-workflow.md) phases and gates, with the blueprint covering phases 1 to 4 |
| Existing site, new feature or "what should we add?" | [Feature review](references/feature-review.md): a short plan for one feature, tiers for several |
| Existing project with a plan | Its `Phase:` line (infer and add one if missing), current handoff and active slice; resume, don't restart the blueprint. A new overall look is still a redesign; a visual tweak follows the locked tokens, no plan |
| A single small task | The routing table below |

## 2. Project lifecycle

Blueprint (brief, scope, content, design) → Build → Review → Acceptance → Launch → Handover. [Client workflow](references/client-workflow.md) defines each phase, record and client gate; personal projects skip client gates, never blueprint approval. Keep records current and small ([size rules](references/project-bootstrap.md#size-rules)).

## 3. Route each task to the fewest skills

Rows compose for mixed requests; match the developer's everyday words, not skill names.

| Everyday phrases | Task | Load | Do not load |
| --- | --- | --- | --- |
| "fix the typo" | Typo, label, config or supplied-copy fix | nothing extra | design or backend guidance |
| "this sounds like AI" | Rewrite supplied copy | `humanizer`, preserving supplied facts | design skills |
| "write my homepage text" | Page copy from scratch | `copywriting`, from the blueprint's content section | invented testimonials or numbers |
| "my form doesn't send" | Bug or failing test | `systematic-debugging`; `webapp-testing` to reproduce a UI bug in a browser | design skills |
| "add bookings" | New feature in an existing project | [short plan](references/feature-review.md#short-plan) first; then `ponytail`, and `test-driven-development` when behavior changes | a new design direction; reuse the accepted one |
| "what pages do I need?" | Pages, navigation, page flow, URLs | `information-architecture`, written into the blueprint | a separate `.design/` record |
| "make my site look better" (new overall look) | New marketing page, landing page or portfolio with no accepted design yet | [design previews](references/design-quality.md): `design-taste-frontend` full run, `ui-ux-pro-max` and `emil-design-eng` for their jobs, then `impeccable` polish; suggest `prototype` for a side-by-side picker (only the developer can start it) | `frontend-design`, backend references |
| "add a page like the others", a small visual tweak | Change to an existing page, or a new page in a project with an accepted design | DESIGN.md and its locked tokens; for a new page also `ui-ux-pro-max`, then `impeccable` polish; Taste house rules only if Taste set its direction | a new direction |
| "an admin dashboard" | App screens | `frontend-design` for direction, `ui-ux-pro-max` and `emil-design-eng` for their jobs, then `impeccable` polish | `design-taste-frontend` |
| "make it feel smooth" | Component states, gestures, motion | `emil-design-eng` | a full redesign |
| "customers log in and order" | Backend, database, auth, integrations | [full-stack contracts](references/full-stack.md) sections and [backend routing](references/backend-skills.md); `database-schema-designer` for the data model | design skills |
| "host it on AWS", "we use Laravel" | Choosing, setting up or changing a stack, host or cloud service | [any stack](references/any-stack.md): keep what the project or developer already chose, check current official docs, ask before creating anything that costs money | a move to another stack nobody asked for |
| "a system for our company", "a SaaS", "I joined a team", many users or records | Business system, subscription product, shared codebase, large data | read [business systems](references/business-systems.md) before answering; first ask whether the company allows AI tools on its code; [logs](references/logging.md); [Laravel](references/laravel.md) when the project uses it | a rewrite or cleanup nobody asked for; real customer data in the chat |
| "why did it fail last night?", "add logs" | Logging, or a bug that already happened | read [logs](references/logging.md) before answering, `systematic-debugging`; say the past cause is unproven until evidence shows it; say whether a repeat could send, charge or save something twice, and prevent it | a guessed cause |
| "use a ready-made one" | Reusing components or services | [component sources](references/component-sources.md); suggest `pick-ui-library` for complex widgets (only the developer can start it) | an unvetted package |
| "my client's feedback" | Client brief, scope, feedback round, change request or handover | [client workflow](references/client-workflow.md) and its templates | a new design direction; code for requests not yet approved |
| "build the next part" | Carry out or review an approved plan (none yet: section 1 first) | `writing-plans` to sequence it, `executing-plans`; `requesting-code-review` before merging, `receiving-code-review` for feedback; `using-git-worktrees` and `finishing-a-development-branch` only for those tasks; `dispatching-parallel-agents` and `subagent-driven-development` only after a yes to helpers | a new direction |
| "is it ready to go live?", "is it safe to launch?" (just before launch) | A release when the site is about to go live | every line of the [launch setup](references/readiness-score.md#launch-setup) set up and tested, [website readiness](references/website-readiness.md), `verification-before-completion`; for UI releases `break-ui` on the main screens and `mobile-native` | checks outside the release scope; release checks on a first draft |
| "check my site" (full audit or score) | Explicit whole-site check, audit, score, handoff or score comparison | [Launch Readiness Score](references/readiness-score.md); browser checks | code changes unless requested; unmeasured scores |
| "the site is slow" | Slow pages, Core Web Vitals, page weight | `performance`, and `core-web-vitals` for LCP, INP or CLS | guesses without a measurement |
| "can everyone use it?" | Accessibility | `accessibility` against WCAG 2.2 AA | a contrast guess without a measurement |
| "show up on Google" | Search or AI-answer visibility: metadata, structured data, sitemaps | `seo-aeo-best-practices` | design skills |
| "is it safe?" | Security review, auth, sessions, uploads, payments, secrets, AI features | [security](references/security.md) sections for the site's risk level; `owasp-security` to review the code | design skills |
| "click through it" | A flow, screenshots, console errors in a real browser | `webapp-testing` | the readiness score unless asked |

`brainstorming` lends interview technique only for unresolved product choices; the blueprint's question rules still apply. When a provider-specific need appears, check [stack packs](references/stack-packs.md) once; for anything else uncovered, see [more skills](references/more-skills.md). Missing dependencies and sharing questions use [sharing](references/sharing.md).

**Design work.** One direction skill settles visual disagreements; new directions follow [design quality](references/design-quality.md). Run `impeccable`'s launcher context once per project session before UI work, following [Impeccable runtime](references/impeccable-runtime.md), and after substantial visual work run `polish`, or `audit` for a measured report; `critique` only when asked. A fallback is not a launcher run.

## 4. Build loop

Business systems need role, access and data contracts in the blueprint before their first slice. For each slice:

1. Mark it active in the ledger and list its acceptance checks: denied, invalid and failure cases and the [security](references/security.md) defaults for its risk level.
2. Build it through every layer it needs (UI, API, data), reusing existing patterns and the reuse plan. Static sites get no invented backend; business systems get server-side validation, authorization and the planned logging.
3. Add a service, abstraction or dependency only for a concrete need.
4. Test it, run the real user flow in a browser where possible, and rerun layout and regression checks after moving UI.
5. Record evidence with [feature completion](references/feature-completion.md), update the status records, then replace the current handoff with the next action.

## 5. Work with the developer

- When a phase or slice finishes, or they ask what to do now, follow [next step](references/next-step.md): start with what already works, then what isn't checked, then one next step with the exact words to paste.
- With someone who isn't technical or is just starting out, say the everyday meaning first and add the technical name only if they will meet it ("ready-made pages with nothing to maintain (a static site)"). Leave out names they don't need.
- Apply requested global rules consistently; keep a requested local exception local.
- During building, don't re-ask about choices already approved in the blueprint. Explain a material usability tradeoff that appears later and offer choices.
- A delegated choice is your recommendation, still shown in the blueprint for approval.

## 6. Verify and report

Use the [web baseline](references/web-baseline.md) for new builds and releases, its affected sections for edits. A release also passes the [security release gate](references/security.md#release-gate). Viewport emulation is not device testing; run the [phone checks](references/website-readiness.md#phones) before calling a phone layout done. Report what changed, the evidence and what is unverified, briefly, in the developer's language.
