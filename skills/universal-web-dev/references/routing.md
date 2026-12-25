# Which skills for which task

The full version of the routing table in SKILL.md: what each task loads, how, and what to leave out. Find your row by its phrase (search this file) before you load anything; reading the whole table is rarely needed. For where to start, see [where the project is](#where-the-project-is). Rows compose for mixed requests; match the developer's everyday words, not skill names.

## Tasks

| Everyday phrases | Task | Load | Do not load |
| --- | --- | --- | --- |
| "fix the typo" | Typo, label, config or supplied-copy fix | nothing extra | design or backend guidance |
| "this sounds like AI" | Rewrite supplied copy | `humanizer`, preserving supplied facts | design skills |
| "write my homepage text" | Page copy from scratch | `copywriting`, from the blueprint's content section | invented testimonials or numbers |
| "my form doesn't send" | Bug or failing test | `systematic-debugging`; `webapp-testing` to reproduce a UI bug in a browser | design skills |
| "add bookings" | New feature in an existing project | [short plan](feature-review.md#short-plan) first; then `ponytail`, and `test-driven-development` when behavior changes | a new design direction; reuse the accepted one |
| "what pages do I need?" | Pages, navigation, page flow, URLs | `information-architecture`, written into the blueprint | a separate `.design/` record |
| "make my site look better" (new overall look) | New marketing page, landing page or portfolio with no accepted design yet | [design previews](design-quality.md): `design-taste-frontend` full run, `ui-ux-pro-max` and `emil-design-eng` for their jobs, then `impeccable` polish; suggest `prototype` for a side-by-side picker (only the developer can start it) | `frontend-design`, backend references |
| "add a page like the others", a small visual tweak | Change to an existing page, or a new page in a project with an accepted design | DESIGN.md and its locked tokens; for a new page also `ui-ux-pro-max`, then `impeccable` polish; Taste house rules only if Taste set its direction | a new direction |
| "an admin dashboard" | App screens | `frontend-design` for direction, `ui-ux-pro-max` and `emil-design-eng` for their jobs, then `impeccable` polish | `design-taste-frontend` |
| "make it feel smooth" | Component states, gestures, motion | `emil-design-eng` | a full redesign |
| "customers log in and order" | Backend, database, auth, integrations | [full-stack contracts](full-stack.md) sections and [backend routing](backend-skills.md); `api-and-interface-design` for API endpoints, `database-schema-designer` for the data model, `supabase-postgres-best-practices` when the database is Postgres | design skills |
| "host it on AWS", "we use Laravel" | Choosing, setting up or changing a stack, host or cloud service | [any stack](any-stack.md): keep what the project or developer already chose, `source-driven-development` to check the official docs for its exact version, ask before creating anything that costs money | a move to another stack nobody asked for |
| "a SaaS", "an app people pay for", "a side project", "a fun tool people can use" | Product strangers sign up for, free or paid | read [building a product](saas.md) before the first question; for an employer or client, first ask whether AI tools are allowed on its code; [business systems](business-systems.md) too when many companies share it | teams, billing or services the first version doesn't need; promises of users or income |
| "a system for our company", "I joined a team", many users or records | Business system, shared codebase, large data | read [business systems](business-systems.md) before answering; first ask whether the company allows AI tools on its code; [logs](logging.md); [Laravel](laravel.md) when the project uses it | a rewrite or cleanup nobody asked for; real customer data in the chat |
| "can it handle 100k users?", "is my code good?", "help me explain this to my lead" | Growth, code quality, or understanding your own project | read [built to last](built-to-last.md) before answering: numbers and proof, never a plain yes; `requesting-code-review` for code quality, `performance` to measure, `database-schema-designer` and `observability-and-instrumentation` for the growth plan | a rewrite; new services nobody measured a need for; a load test without a yes |
| "rename this column", "move to the new version", "remove the old page" | Changing or removing something people already use: live tables, an API, a framework version, old code | `deprecation-and-migration`: add the new, move over, remove the old later, each step able to go back; `source-driven-development` for the official upgrade guide; running it on real data needs its own yes | a rename or removal in one step |
| "clean up this code" | Tidying code that works | `ponytail`; first a test that holds today's behaviour, then one small change at a time, apart from any feature | new features; files nobody asked about |
| "why did it fail last night?", "add logs" | Logging, or a bug that already happened | read [logs](logging.md) before answering, `systematic-debugging` for the bug, `observability-and-instrumentation` to add logs; say the past cause is unproven until evidence shows it; say whether a repeat could send, charge or save something twice, and prevent it | a guessed cause |
| "use a ready-made one" | Reusing components or services | [component sources](component-sources.md); suggest `pick-ui-library` for complex widgets (only the developer can start it) | an unvetted package |
| "my client's feedback" | Client brief, scope, feedback round, change request or handover | [client workflow](client-workflow.md) and its templates | a new design direction; code for requests not yet approved |
| "build the next part" | Carry out or review an approved plan (none yet: plan first) | `writing-plans` to sequence it, `executing-plans`; `requesting-code-review` before merging, `receiving-code-review` for feedback; `using-git-worktrees` and `finishing-a-development-branch` only for those tasks; `subagent-driven-development` only after a yes to [helpers](guardrails.md#helpers) | a new direction |
| "what could this break?", "did it really pass?" | Risk of a change, or a second opinion on finished work | [what else could break](feature-completion.md#what-else-could-this-break) and [a separate check](feature-completion.md#a-separate-check); `requesting-code-review` | fixes before the findings are shown |
| "is it ready to go live?", "is it safe to launch?" (just before launch) | A release when the site is about to go live | every line of the [launch setup](readiness-score.md#launch-setup) set up and tested, [website readiness](website-readiness.md), `verification-before-completion`; for UI releases `break-ui` on the main screens and `mobile-native` | checks outside the release scope; release checks on a first draft |
| "check my site" (full audit or score) | Explicit whole-site check, audit, score, handoff or score comparison | [Launch Readiness Score](readiness-score.md); browser checks | code changes unless requested; unmeasured scores |
| "the site is slow" | Slow pages, Core Web Vitals, page weight | `performance`, and `core-web-vitals` for LCP, INP or CLS | guesses without a measurement |
| "can everyone use it?" | Accessibility | `accessibility` against WCAG 2.2 AA | a contrast guess without a measurement |
| "show up on Google" | Search or AI-answer visibility: metadata, structured data, sitemaps | `seo-aeo-best-practices` | design skills |
| "is it safe?" | Security review, auth, sessions, uploads, payments, secrets, AI features | [security](security.md) sections for the site's risk level; `owasp-security` to review the code | design skills |
| "click through it" | One look at a flow, screenshots, console errors in a real browser | `webapp-testing` | the readiness score unless asked |
| "make sure login and checkout keep working" | Browser tests saved in the project that run again after every change | `playwright-best-practices`, with the test tool the project already has | a saved test for every page; start with the flows that lose money or data |
| "check every change automatically" | Checks that run by themselves on each change, and release steps | `ci-cd-and-automation`, within its [limits](guardrails.md#companion-skills): deploys, keys and repository settings each need a yes | a new host or paid service |
| "don't forget this", "you forgot what I said", a project of many weeks | Keeping requests and decisions across conversations | [long projects](long-projects.md): save it when it is said, the request list, how to start again | a log of the whole chat; an add-on that records conversations |
| "document the project", "organize the folders" | README, folder map, decisions, records that no longer match the code | [folder map](project-bootstrap.md#folder-map) and [true records](project-bootstrap.md#keep-records-true), `documentation-and-adrs`; a [journal](built-to-last.md#documentation-that-shows-understanding) when they must explain the work | a second set of documents; moving files nobody asked to move |

One direction skill settles visual disagreements. After substantial visual work run `impeccable`'s `polish`, or `audit` for a measured report; `critique` only when asked.

## Where the project is

| Situation | Start with |
| --- | --- |
| New idea, empty folder or redesign | The [blueprint](blueprint.md): conversation with choices, then the [blueprint document](templates/blueprint.md) for approval, the design pick, the [setup list](blueprint.md#setup-list), then [project bootstrap](project-bootstrap.md) |
| Blueprint approved and design picked, nothing built yet ("what happens now?") | Read the [setup list](blueprint.md#setup-list) and reply in its shape: what to set up before building, before each feature and before launch, who does each, test payments first, no keys in the chat, then one next step. No questions about features yet |
| Built for a paying client, employer or committee that approves the work (not a favour for family or friends unless the developer says someone signs off) | [Client workflow](client-workflow.md) phases and gates, with the blueprint covering phases 1 to 4 |
| Existing site, new feature or "what should we add?" | [Feature review](feature-review.md): a short plan for one feature, tiers for several |
| Existing project with a plan | Its `Phase:` line (infer and add one if missing), current handoff, open requests and active slice ([starting again](long-projects.md#starting-again)); resume, don't restart the blueprint. A new overall look is still a redesign; a visual tweak follows the locked tokens, no plan |
| A single small task | The task table above |

## Build loop in full

Blueprint (brief, scope, content, design) → Build → Review → Acceptance → Launch → Handover. [Client workflow](client-workflow.md) defines each phase, record and client gate; personal projects skip client gates, never blueprint approval. Keep records current and small ([size rules](project-bootstrap.md#size-rules)).

Business systems need role, access and data contracts in the blueprint before their first slice. For each slice:

1. Mark it active in the ledger and list its acceptance checks: denied, invalid and failure cases and the [security](security.md) defaults for its risk level.
2. Build it through every layer it needs (UI, API, data), reusing existing patterns and the reuse plan. Static sites get no invented backend; business systems get server-side validation and authorization. [Write the logs with the feature](logging.md#while-you-build), and put files where the [folder map](project-bootstrap.md#folder-map) says.
3. Add a service, abstraction or dependency only for a concrete need.
4. Before touching something other parts depend on, find [what else could break](feature-completion.md#what-else-could-this-break). Test it, run the real user flow in a browser where possible, and rerun layout and regression checks after moving UI. When it has server code, make it fail once on purpose and find the cause from the logs.
5. Record evidence with [feature completion](feature-completion.md), get [a separate check](feature-completion.md#a-separate-check) for login, payments, permissions and personal data, update the status records and any README, folder map or decision the change made untrue, then replace the current handoff with the next action.

Before you report: Use the [web baseline](web-baseline.md) for new builds and releases, its affected sections for edits. A release also passes the [security release gate](security.md#release-gate). Viewport emulation is not device testing; run the [phone checks](website-readiness.md#phones) before calling a phone layout done. Report what changed, the evidence, which companion skills you opened and what is unverified, briefly, in the developer's language.
