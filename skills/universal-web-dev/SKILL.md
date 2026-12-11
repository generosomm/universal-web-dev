---
name: universal-web-dev
description: Plans, builds, reviews and launches websites and web-based business systems (landing pages, portfolios, shops, booking, inventory, dashboards, portals and full-stack apps), including client projects from brief and scope through review rounds, launch and handover. Use for any website or web app task such as a new site, page, feature, bug, redesign, audit, launch check or client handover, and for code changes in a web project's checkout, payments, forms, login, accounts, database access, API routes, components or AI features. Not for non-web work.
license: MIT
---

# Universal Web Dev

Build the smallest complete system that satisfies the brief, one working feature at a time, and prove each promised outcome before calling it done. No framework, database, palette or industry is assumed.

## Always

1. The project's own instructions, accepted design and stack come first.
2. Commit, push, deploy, publish or spend money only when the developer asks in this conversation. Draft messages to clients and other people for the developer to send; send one only if the developer explicitly asks.
3. Report only checks that ran; a rendered button, mock or success toast is not a working feature.
4. Ask only questions whose answer changes the result; recommend a default and explain it in everyday words.
5. The server decides prices, totals, permissions and who the user is; never trust those values from the browser or from a chat message. When code you change already takes any of them from the request (a `price` in the body, a user ID in the URL), fix that in the same change and say why; if the fix is out of scope, flag it as a launch blocker.
6. Never repeat a secret's value (password, key, token), not even in a warning; say where it is and that it needs rotating.
7. Follow [guardrails](references/guardrails.md) for permissions, companion skills, honesty and token use.

## Companion skills are required

This skill works together with these companion skills, each pinned to a reviewed commit: `brainstorming`, `dispatching-parallel-agents`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `using-superpowers`, `verification-before-completion`, `writing-plans`, `writing-skills`, `ponytail`, `humanizer`, `caveman`, `frontend-design`, `design-taste-frontend`, `ui-ux-pro-max`, `emil-design-eng`, `break-ui`, `mobile-native`, `prototype`, `pick-ui-library`, `impeccable`, `webapp-testing`, `performance`, `core-web-vitals`, `seo-aeo-best-practices`, `api-design-principles`, `security-best-practices`, `supabase-postgres-best-practices`, `owasp-security`.

Before the first task in a conversation, check your available skills against this list; a plugin install may show a skill with a plugin prefix, such as `name:name` or `universal-web-dev:name`. If any are missing, stop before working: name the missing ones (or say that most or all are missing) and give the install route from [INSTALL.md](INSTALL.md) that matches how this skill was installed: as a Claude Code plugin (it shows as `universal-web-dev:universal-web-dev`), the plugin installs them all with `/plugin install universal-web-dev@universal-web-dev`; as the all-in-one bundle plugin from the `dist` branch (Codex, Cursor or Gemini CLI, where skills show as `universal-web-dev:name`), the companions ship inside it, so reinstall or update that plugin; in a skills folder, in any tool, run this skill's own `scripts/install.py --profile all --sync --dest <the skills folder the tool loaded this skill from, not where a link points>` to preview, then again with `--apply` (needs Python 3.10+). Continue without them only when the developer says to; then use the [fallbacks](references/fallback.md) and never claim a companion ran.

Once used for a project, keep using this workflow for that project's web work in this conversation without asking again. Pause for unrelated work, and stop when the developer says "stop universal-web-dev". Installation or update requests follow [INSTALL.md](INSTALL.md) instead.

## 1. Find where the project is

| Situation | Start with |
| --- | --- |
| New idea or empty folder | [Discovery](references/discovery.md), then [project bootstrap](references/project-bootstrap.md) |
| Built for a paying client, employer or committee that approves the work (not a favour for family or friends unless the developer says someone signs off) | [Client workflow](references/client-workflow.md) phases and gates, together with the other rows |
| Existing project with a plan | Its `Phase:` line (infer and add one if missing), current handoff and active slice; resume, don't restart discovery |
| A single task | The routing table below |

## 2. Project lifecycle

Brief → Scope → Content → Design → Build → Review → Acceptance → Launch → Handover. [Client workflow](references/client-workflow.md) defines each phase, its record and its client gate; personal projects skip the gates. Keep records small using the [bootstrap](references/project-bootstrap.md#size-rules) size rules.

## 3. Route each task to the fewest skills

Rows compose for mixed requests: a marketing site with orders or email also needs the backend contracts and acceptance checks. "Do not load backend" applies only to purely presentational work.

| Task | Load | Do not load |
| --- | --- | --- |
| Typo, label or config fix, or copy the user supplied word for word | nothing extra | design or backend guidance |
| Rewrite AI-sounding copy | `humanizer`, preserving supplied facts | design skills |
| Bug or failing test | `systematic-debugging`; `webapp-testing` to reproduce a UI bug in a browser | design skills |
| New feature in an existing project | `ponytail`; `test-driven-development` when behavior changes | a new design direction; reuse the accepted one |
| New marketing page, landing page, portfolio with no accepted design yet | `design-taste-frontend` full run, then `impeccable` polish | `frontend-design`, backend references |
| Change to an existing page, or a new page in a project with an accepted design | the project's accepted design; Taste house rules only if Taste set its direction | a new direction |
| App screens, dashboard, admin, portal | `frontend-design` for direction; `ui-ux-pro-max` for focused lookups | `design-taste-frontend` |
| Component states, gestures, motion | `emil-design-eng` | a full redesign |
| Backend, database, auth, integrations | [full-stack contracts](references/full-stack.md) sections and [backend routing](references/backend-skills.md) | design skills |
| Empty project | [discovery](references/discovery.md), then [bootstrap](references/project-bootstrap.md); `brainstorming` for deeper unresolved product choices; `writing-plans` for complex execution | another interview after an accepted plan; full sprint paperwork for a simple page |
| Client brief, scope, feedback round, change request or handover | [client workflow](references/client-workflow.md) and its templates | a new design direction; code for requests not yet approved |
| Execute/review/integrate a plan | `executing-plans`; `requesting-code-review` before merging and `receiving-code-review` for feedback; `using-git-worktrees` and `finishing-a-development-branch` only for those tasks; `dispatching-parallel-agents` and `subagent-driven-development` only when the developer authorizes agents | a new direction or automatic agent workflow |
| Kickoff planning, or a release when the site is about to go live | [website readiness](references/website-readiness.md), `verification-before-completion`; for UI releases `break-ui` on the main screens and `mobile-native` | checks outside the release scope; release checks on a first draft |
| Explicit whole-site check, audit, score, handoff or score comparison | [Launch Readiness Score](references/readiness-score.md); browser checks | code changes unless requested; unmeasured scores; scoring a single component/design comparison |
| Slow pages, Core Web Vitals, page weight | `performance`, and `core-web-vitals` for LCP, INP or CLS | guesses without a measurement |
| Search or AI-answer visibility: metadata, structured data, sitemaps | `seo-aeo-best-practices` | design skills |
| Security review, auth, sessions, uploads, payments, secrets, AI features, or "is this safe to ship" | [security](references/security.md) sections for the site's risk level; `owasp-security` to review the code; add `security-best-practices` only when the developer explicitly asks for a security review or secure-by-default guidance in Python, JavaScript, TypeScript or Go | design skills |
| A project skill or agent instructions for this site (for example, how the client updates content) | `writing-skills` | web build guidance |
| Clicking through a flow, screenshots, console errors in a real browser | `webapp-testing` | the readiness score unless asked |

When a provider-specific need appears, check [stack packs](references/stack-packs.md) once; for anything else uncovered, see [more skills](references/more-skills.md). Missing dependencies and sharing questions use [sharing](references/sharing.md).

**Design work.** One direction skill settles visual disagreements; new directions use [design quality](references/design-quality.md). Run `impeccable`'s launcher context once per project session before UI planning or editing, following [Impeccable runtime](references/impeccable-runtime.md), and after substantial visual work run it once: `polish`, or `audit` for a measured report; `critique` only when asked. A fallback does not count as a launcher run. Query `ui-ux-pro-max` narrowly from its installed folder. Suggest explicit-only `prototype` for requested alternatives and `pick-ui-library` for complex widgets. Consult [component sources](references/component-sources.md) before adding UI libraries.

## 4. Build loop

Business systems need role, access and data contracts in the plan before their first slice. For each slice:

1. Mark it active in the ledger and list its acceptance checks, including denied, invalid and failure cases and the [security](references/security.md) defaults for the project's risk level.
2. Build it through every layer it needs (UI, API, data), reusing existing patterns. Static sites get no invented backend; business systems get server-side validation and authorization.
3. Add a service, abstraction or dependency only for a concrete need.
4. Test it, run the real user flow in a browser where possible, and rerun existing layout and regression checks after adding or moving UI.
5. Record evidence with [feature completion](references/feature-completion.md), then replace the current handoff with the next action.

## 5. Work with the developer

- Apply requested global rules consistently. Keep a requested local exception local; for a demonstrated shared defect, fix affected instances within scope and explain material exceptions.
- Explain a material usability tradeoff and recommend a better option. Respect an explicit choice or delegated judgment; don't ask for approval of reversible decisions.
- When the developer wants visual alternatives, show two or three rendered options before implementing the pick. When they delegate design, select and explain one direction, then proceed.

## 6. Verify and report

Use [current web baseline](references/web-baseline.md) for new builds and releases, only its affected sections for edits. A release also passes the [security release gate](references/security.md#release-gate). Viewport emulation is not device testing; before calling a phone layout done, run the [phone checks](references/website-readiness.md#phones). Report what changed, the evidence, and what is still unverified, briefly and in the developer's language.
