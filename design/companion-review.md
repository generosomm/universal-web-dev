# Review of the four new companions

Read in full before pinning. Each archive was downloaded from codeload.github.com at the commit below into its own scratch folder and nothing in it was run.

| Skill | Repo | Commit | Path | License files | Exclude | Profile | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accessibility | addyosmani/web-quality-skills | afa8da942115f2961fdbfa80807ea0b232ff6c00 | `skills/accessibility` | `LICENSE` (package already pinned) | none | core | PASS |
| copywriting | coreyhaines31/marketingskills | 90606af73c0848bc7d86e011a2e305c83961e0b3 | `skills/copywriting` | `LICENSE` (MIT) | `evals` | core | PASS |
| information-architecture | julianoczkowski/designer-skills | c259656c76d9758d7ead46b0d2f125cbe84f8665 | `information-architecture` | `LICENSE` (Apache-2.0, no NOTICE file) | none | core | PASS |
| database-schema-designer | softaworks/agent-toolkit | 3027f20f3181758385a1bb8c022d4041dfb4de84 | `skills/database-schema-designer` (the source folder; `dist/plugins/…` is a build copy) | `LICENSE` (MIT) | `README.md` | backend | PASS |

## accessibility

- Instructions only (SKILL.md plus `references/WCAG.md` and `references/A11Y-PATTERNS.md`). No scripts.
- Its testing section suggests `npx lighthouse` and `npm install -g @axe-core/cli`. These are suggestions, and Universal Web Dev's guardrails already require approval before installing anything. A global install is never done without asking.
- Links to `../web-quality-audit/SKILL.md`, a sibling that isn't installed. This is the same as `performance` and `core-web-vitals` in the same package today, and harmless: the link just doesn't resolve.
- No conflict with approval, honesty or secrets rules.

## copywriting

- Instructions only (SKILL.md plus three references). `evals/evals.json` is test data for its own repo, so it's excluded.
- It reads `.agents/product-marketing.md` (or `.claude/product-marketing.md`) only if one exists; otherwise it asks for context. Universal Web Dev never creates that file, so it asks, and the blueprint's content section supplies the answers.
- It mentions sibling skills (`copy-editing`, `cro`, `emails`, `popups`, `ab-testing`, and an optional external design library) only as conditional hand-offs. None is installed. Universal Web Dev's routing stays in charge, so no rule change is needed.
- "Claims must be supportable" matches the honesty rules: no invented testimonials or numbers.
- It overlaps `humanizer` on AI tells, but the jobs differ: copywriting writes page text from a brief, humanizer rewrites existing text. Routing gives page text from scratch to `copywriting` and rewrites of supplied text to `humanizer`.

## information-architecture

- One SKILL.md. No scripts or network use.
- It looks for `.design/*/DESIGN_BRIEF.md` and saves `INFORMATION_ARCHITECTURE.md` in `.design/<slug>/`. That conflicts with the project records Universal Web Dev already uses. Under guardrails, a companion's fixed paths apply only when the task needs them, so its site map, navigation, page flows and URL plan go into the blueprint's pages-and-flow section in PLAN.md (or PRODUCT.md in expanded mode). `blueprint.md` states this.
- It gives a recommended answer with each question, which fits the choice-question rule; Universal Web Dev adds the 3+ options format.

## database-schema-designer

- Instructions plus `references/schema-design-checklist.md` and a migration template. `README.md` is repository marketing, so it's excluded.
- No scripts or network use. Its "commands" are phrases to type, not executables.
- Its examples default to MySQL syntax and "SQL if not specified". Universal Web Dev decides the database in the blueprint, so this skill shapes tables for the chosen database, and Postgres projects still also use `supabase-postgres-best-practices`.
- "Generate migration scripts" only means writing files. Running migrations on real data stays behind the existing guardrails.

# Does every companion earn its place? (25 December 2026)

A companion stays when a real request opens it, it does a job no other companion does, and any conflict with this skill's rules is settled in writing.

| Companion | Opened by | Its own job | Conflict |
| --- | --- | --- | --- |
| `brainstorming` | "I don't know what I want yet" | Interview technique for open product choices | Question format overridden in guardrails |
| `executing-plans` | "build the next part" | Works through an approved plan in this conversation | Commits only when asked |
| `finishing-a-development-branch` | "build the next part", end of a branch | Closes a branch safely | Merging needs a yes |
| `receiving-code-review` | "build the next part", feedback arrives | Checks feedback before acting on it | None |
| `requesting-code-review` | "build the next part", before merging | Review against the plan | Helpers need a yes |
| `subagent-driven-development` | "build the next part", after a yes to helpers | One fresh helper per plan step | Runs without pausing; our approval rules win |
| `systematic-debugging` | "my form doesn't send" | Cause before fix | None |
| `test-driven-development` | "add bookings" | Failing test first | None |
| `using-git-worktrees` | "build the next part", risky work | Separate working copy | None |
| `verification-before-completion` | "is it ready to go live?" | Evidence before "done" | None |
| `writing-plans` | "build the next part" | Orders a large build | Execution question dropped in guardrails |
| `ponytail` | "add bookings", "clean up this code" | Smallest complete change | None |
| `humanizer` | "this sounds like AI" | Rewrites supplied text | None |
| `frontend-design` | "an admin dashboard" | Look of app screens | Never together with Taste |
| `design-taste-frontend` | "make my site look better" | Look of public pages | "No glass" overridden |
| `ui-ux-pro-max` | Every page | Searchable usability rules | None |
| `emil-design-eng` | "make it feel smooth" | States and motion | None |
| `break-ui` | "is it ready to go live?" | Worst-case content | None |
| `mobile-native` | "is it ready to go live?" | Phone details | None |
| `prototype` | Only when the developer types it | Flip between versions in place | The AI can't start it; it suggests it |
| `pick-ui-library` | Only when the developer types it | Choosing a ready-made widget library | The AI can't start it; it suggests it |
| `impeccable` | Every page, at the end | Final polish and detector | None |
| `webapp-testing` | "click through it" | One look in a real browser | None |
| `playwright-best-practices` | "make sure login and checkout keep working" | Tests that stay | None |
| `performance` | "the site is slow" | Page weight and loading | None |
| `core-web-vitals` | "the site is slow", a poor score | LCP, INP and CLS | `performance` links into it |
| `accessibility` | "can everyone use it?" | WCAG 2.2 checks | None |
| `seo-aeo-best-practices` | "show up on Google" | Search and AI answers | None |
| `copywriting` | "write my homepage text" | Page text from scratch | None |
| `information-architecture` | "what pages do I need?" | Pages, menu, flow, addresses | Saves into the blueprint, not its own folder |
| `documentation-and-adrs` | "document the project" | README, decisions, old-document check | None |
| `observability-and-instrumentation` | "add logs" | Logs and alerts | None |
| `ci-cd-and-automation` | "check every change automatically" | Checks on each change | Deploys and keys need a yes |
| `api-and-interface-design` | "customers log in and order" | API contracts | None |
| `deprecation-and-migration` | "rename this column", "remove the old page" | Changes to what is already in use | Real data and removals need a yes |
| `source-driven-development` | "host it on AWS", "we use Laravel" | Official docs for the exact version | Links in code only where useful |
| `database-schema-designer` | "customers log in and order" | Tables for any database | None |
| `supabase-postgres-best-practices` | "customers log in and order", Postgres | Postgres rules | None |
| `owasp-security` | "is it safe?" | Security review | None |

Dropped: `using-superpowers` (no request opens it, and its "1% chance" rule works against choosing the fewest skills) and `dispatching-parallel-agents` (no companion links to it; its useful rules are now in guardrails, Helpers).

Looked at and not added:

- `analytics` (Marketing Skills): useful, but only for sites that measure visitors. Listed in more skills.
- `code-simplification` (agent-skills): `ponytail` with a test first covers it.
- `context-engineering` (agent-skills): its general advice overlaps the project records, handoff and new long-projects guide.
- `accessibility-engineering` (agent-skills): same job as `accessibility`, and it runs packages through `npx --yes`.
- `planning-with-files`: good idea, but a second set of plan files beside this skill's own.
- `claude-mem`: records conversations outside the project, sends usage data by default and updates itself.
- Trail of Bits skills: aimed at security researchers, with a share-alike license that can't go in the MIT bundle.
