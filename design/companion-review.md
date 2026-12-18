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
