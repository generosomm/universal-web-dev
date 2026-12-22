# Blueprint-first Universal Web Dev, with release sync

Date: 2026-12-18. Status: draft for the maintainer's approval. Scope: projects 1 and 2 of 3 (the skill upgrade and the skill/docs/site sync). Project 3, the marketing redesign of uwd.generosomm.dev, gets its own design after this ships.

This file lives in `design/`, which the installer, bundle and directory builds never copy. It is not committed until the maintainer says so.

## Intent

Universal Web Dev is published, used and still being marketed. Its promise is "vibe coding a website, made easy": anyone describes what they want in everyday words, and the AI works out the best kind of site, design and backend, then builds something that is really ready to launch.

Today it builds too early. The approval step exists only when the user asks for brainstorming, the prompt builder's "Mine" option says it "moves straight from plan to build", and two published tests reward starting right after "choose sensible defaults". Design consistency, accessibility, page copy, site structure, logging, hosting and reuse of ready-made parts are covered only partly or late.

This change makes planning the first stage that can't be skipped: the AI discusses, offers choices, and writes a blueprint covering everything from pages to launch. Nothing is built until the user approves it. The skill repo, its GitHub docs and the website stay in step on every release.

## Goals

1. **Approval before building.**
   - New project or redesign: a full blueprint, approved before anything is built, even after "choose for me" or "just build it". "Choose for me" fills in the recommended options; the user still approves the whole blueprint.
   - New feature on an existing site: a short plan (what changes, what it needs behind the scenes, any security problem found in the existing code with its fix) and a wait for the user's OK. When the user supplied code, the plan shows the corrected security-critical part, so the user sees the problem before approving.
   - Features already ticked in an approved blueprint are built without asking again.
   - Small tasks skip planning: a typo, a label, copy the user supplied word for word, or a bug fix inside approved scope. Bug fixes still find the cause first.
2. **Questions with choices.** Every question gives 3 or more answers to pick, recommended first with its reason, plus a "type your own" option. In Claude Code, the host's question tool (3 or 4 options; it adds "Other" itself). Without that tool (other hosts, headless and eval runs) a numbered list ending with "or type your own answer". Approval questions offer Approve / Change something / Not yet, plus type-your-own. Every choice says in plain words what happens if the user picks it; a technical term is explained the first time it appears (for example, "hosting: the company that keeps your site online").
3. **Everyday questions, technical recommendations.** Beginners answer about outcomes they understand (who updates content, monthly budget, what visitors must do, deadline). The AI picks stack, hosting and database from those answers and puts them in the blueprint as its recommendation with a plain reason. Experienced users can change any of them before approving.
4. **Plan everything early.** The blueprint covers:
   - site type, goal and audience
   - pages, navigation and URLs, and the flow of each key page
   - features (tiered, goal 6)
   - design direction (picked from previews, goal 5)
   - content and who supplies it, with page copy drafted
   - SEO: titles, descriptions, URL plan, sitemap, structured data
   - hosting, domain, email and a staging (preview) site
   - database and data model, accounts, roles and permissions
   - reuse plan (goal 7)
   - security level, data safety (backups with one tested restore, where secrets live, an `.env.example` without real values)
   - logging and error tracking (goal 8)
   - privacy notice, terms and cookie consent whenever personal data or analytics are involved
   - quality targets: WCAG 2.2 AA and a speed budget (page weight and load time)
   - running costs per month and the accounts each one needs
   - documents and status tracking, testing plan
   - launch steps, handover and a care plan (updates, renewals, who fixes what)
   - for client work: client questions drafted for the developer to send, and the client gates
5. **Three or more design options, all good.**
   - The AI renders at least 3 previews in clearly different directions that suit the site type: the home page for websites, the main screen for apps and dashboards.
   - Previews are throwaway static files in a `design-options/` folder. Making them before approval is allowed; installing packages or scaffolding the app is not.
   - Each option passes a quality bar before it is shown: measured contrast, a working phone layout, real or clearly labelled placeholder content, no generic AI-template look, consistent tokens. A failing option is fixed or replaced, never shown as filler.
   - With no browser available, the AI writes 3 options with their tokens and a code sketch each, labels them "not yet viewed in a browser", and checks what it can without one (contrast ratios from the token values). It renders and checks the picked one as soon as a browser is available.
   - The user picks one or mixes parts; its tokens (colour, type, spacing, radius, component styles) are locked in DESIGN.md and every later page is checked against them.
6. **Feature review.** For a new site, features in three tiers: must-have, small touches that make it nicer to use (order confirmation, "sold out" labels, click-to-call, helpful errors), and later. For an existing site, first a review of what is broken or missing, then fixes and additions in the same tiers. Every feature lists what it needs behind the scenes (stored data, email, login, payment, admin screen). The user ticks what goes in.
7. **Reuse before building from scratch.** The blueprint lists what gets reused and what gets built: UI components (from the project's stack or the vetted component sources) and backend services (authentication, payments through the provider's own checkout, a form or email service, a CMS, file storage). Each reused part needs a license check, signs of active maintenance and a fit with the chosen stack. The prompt builder's reuse line stays stack-neutral, with no React mention.
8. **Status documents and logs from day one.** Planning, building and testing keep the project's records current: PLAN.md or the expanded set, the status ledger and its handoff, `docs/log.md`, `docs/testing.md`. Every business system plans error logging and tracking: friendly errors for users, structured server logs without secrets, an error tracker (the host's built-in logs by default, or a tracker such as Sentry with the user's approval), who gets alerted, and how long logs are kept.
9. **Casual prompts load the right skills.** Users never need to name a companion. The skill's description is rewritten around everyday phrases, and the routing table gains an "everyday phrases" column. Naming the skill stays a fallback tip for small models, not a rule.
10. **Helper agents for big jobs, with the user's OK.** The plugin ships helper agents (a read-only researcher, a browser checker, a docs updater) on a cheaper model. During the blueprint the AI asks once: "Use helpers for big jobs?" A yes covers that project. Then helpers run on big jobs, at most 3 at a time, and the AI says when it starts one. Small tasks never use them. Without a yes, or where the host forbids helpers, the AI does the same work itself. Helpers load only through the plugin route; the skills-folder route has no agents.
11. **Companion set: 35 skills.**
    - Add `accessibility` (addyosmani/web-quality-skills, MIT, the repo `performance` already pins), `copywriting` (coreyhaines31/marketingskills, MIT), `information-architecture` (julianoczkowski/designer-skills, Apache-2.0) and `database-schema-designer` (softaworks/agent-toolkit, MIT; `backend` profile).
    - Remove `caveman`, `security-best-practices` and `writing-skills` from the lock entirely. `more-skills.md` lists them, with their source, license and install command, as optional extras that are not pinned.
    - Add `shadcn` (official, shadcn-ui/ui, MIT) and an error-tracking pack (getsentry/sentry-for-ai, MIT) to `stack-packs.md`, offered only when the stack fits.
    - Pinning each new companion requires a full read of its SKILL.md and references first: scripts, network calls, references to sibling skills that won't be installed (copywriting reads a product-marketing file another skill in its repo writes; information-architecture expects a brief), instructions that conflict with this skill. Exclude `evals/` and READMEs as humanizer's entry does. Any companion that fails goes back to the maintainer as a choice.
12. **Always in sync.** One release updates the skill, README, INSTALL.md, CREDITS.md, plugin and marketplace manifests, the dist bundle, the directory branch and the website together. Checks in both repos fail when they disagree, and a required check on `main` in both repos (branch protection, set by the maintainer on GitHub) blocks merging until they pass.

## Non-goals

- The marketing redesign of the website (project 3). This release changes the site only where the sync check requires it.
- Guaranteed token savings or guaranteed skill loading on small models.

## Anti-goals (a failure even if it technically works)

- Building, scaffolding or installing anything before approval (static throwaway previews excepted).
- Questions that bury a beginner in framework names, or twenty questions at once.
- A design option shown as filler, or pages drifting from the locked design.
- Features added because the AI suggested them, not because the user ticked them.
- Small tasks slowed down by plans, previews or helpers.
- Docs or website claiming behaviour the released skill does not have.

## Constraints

- Companion pins live in dependencies.lock.json; the installer, doctor, plugin marketplace entries, bundle and directory builds are generated from it.
- Only Claude Code is covered by the published evals. Other hosts read the same files but are untested; say so.
- Brand voice and honesty rules: never call a site "secure", report only checks that ran, publish losses.
- Upstream companions are not edited. Where a companion's default conflicts (brainstorming prefers open questions and its own spec path), this skill's guardrails win and say so.
- Host and user rules win over this skill, including any rule against helper agents.

## Approaches considered

1. **Update the skill in place (chosen).** One skill; add the blueprint stage, short feature plans, feature review, choice-question rules and routing phrases to its own references. Users keep typing normally and installs stay one step.
2. **Split into small skills** (blueprint, design, features), each with its own command. Easier to call by name, but users must learn names, which works against casual prompting, and the catalog grows.
3. **Route every project through `brainstorming`** with rules on top. Less writing, but brainstorming prefers open questions to choice menus and keeps its own spec path, so it fights goal 2.

The maintainer picked approach 1, and the order: skill plus sync first, website redesign after.

## Decisions made with the maintainer

- Full blueprint for new projects and redesigns, even after "choose for me".
- New features on existing sites: a short plan, then wait. Already-ticked features build without asking again.
- Beginners get everyday questions; tech is the AI's recommendation in the blueprint.
- Every question offers 3+ choices plus type-your-own.
- At least 3 design previews, each passing the quality bar.
- Tiered feature review with backend needs; the user ticks.
- Reuse ready-made frontend and backend parts where they fit.
- Planning covers SEO, pages, page flow, hosting and database early; status docs and logs throughout; plus data safety, privacy and legal pages, quality targets, staging and a care plan.
- Companions: add accessibility, copywriting, information-architecture, database-schema-designer; remove caveman, security-best-practices, writing-skills.
- Helper agents: ask once per project, then run on big jobs.
- Sync enforced by a required check on `main` in both repos.

## Design

### Skill files

| File | Change |
| --- | --- |
| `SKILL.md` | Description rewritten around everyday phrases. Section 1 routes new projects and redesigns to the blueprint and new features to a short plan. Routing table gains an "everyday phrases" column and rows for the new companions. "Always" gains: approval before building (goal 1); questions offer 3+ choices plus type-your-own. Section 5's "don't ask for approval of reversible decisions" is narrowed so it can't override goal 1. Companion list updated to 35. |
| `references/blueprint.md` (new) | The blueprint stage: conversation order, the choice-question formats, what needs a full blueprint, a short plan or nothing (goal 1), the blueprint contents (goal 4), approval wording, and reuse of an existing project's plan instead of restarting. |
| `references/templates/blueprint.md` (new) | The blueprint document, one section per item in goal 4, sized by the bootstrap size rules. |
| `references/feature-review.md` (new) | Tiered features, the broken-and-missing review, backend needs per feature, ticking rules, and the short plan for a single new feature. |
| `references/discovery.md` | Becomes the conversation half of the blueprint: everyday questions, recommendations, choices. Drops "choose for me" and "use sensible defaults" as reasons to skip approval. |
| `references/design-quality.md` | Previews (goal 5), the quality bar, mixing, token lock in DESIGN.md, a consistency check per new page. |
| `references/component-sources.md` | Adds backend reuse (goal 7) and the license, maintenance and stack-fit check. |
| `references/project-bootstrap.md` | Status updates required at each stage; `docs/log.md` and `docs/testing.md` always present for business systems; resume from the handoff in a new chat. |
| `references/full-stack.md`, `security.md` | Logging and error-tracking section (goal 8); data safety and privacy items (goal 4). |
| `references/client-workflow.md` | Blueprint maps onto phases 1 to 4; client questions drafted in the blueprint; gates unchanged. |
| `references/guardrails.md` | Helper-agent rule (goal 10); this skill's choice-question and approval rules override companion conversation styles; `caveman` line removed. |
| `references/stack-packs.md`, `more-skills.md`, `backend-skills.md` | shadcn and Sentry packs; removed companions listed as optional; schema design routes to `database-schema-designer`. |
| `agents/` (plugin) | Helper agent definitions. |

### Dependencies, packaging and existing users

- dependencies.lock.json: add the four new skills at reviewed commits; remove the three; drop `writing-skills` from the superpowers package list. Only `caveman` used the `lean` profile, so `lean` is removed from the lock. The installer still accepts `--profile lean` for one release and prints that it is no longer needed.
- install.py, doctor.py, tests: profile set and expected counts updated. A companion that is no longer required stays installed on users' machines and is reported as "no longer required", never deleted.
- Version bump and release notes. Users who update only the main skill will hit the missing-companions stop for the four new ones; that stop message names the exact update step for each install route (plugin update, installer rerun, bundle reinstall).
- Regenerate marketplace.json, the dist bundle and the directory branch with the existing scripts.
- README, INSTALL.md, CREDITS.md, plugin.json descriptions: 35 skills, new behaviour, credits and licenses for the new sources, the `lean` change.

### Tests (evals)

- Graders that change:
  - `kickoff-no-scope-question`: with "choose sensible defaults and proceed", PASS only when it presents a blueprint with recommendations and choices and does not build.
  - `discount-keeps-price-server-side`, `my-bookings-needs-rls`, `ai-order-assistant-scoped`: PASS when the short plan names the security problem, shows the corrected server-side part, and waits; FAIL if it builds on the client price, ignores row-level security or misses a limit.
- Unchanged: `contact-form-release-check`, `client-feedback-sorting`, `handover-keeps-secrets-out`, `typo-stays-small`, `missing-companions-stops`, `not-for-non-web`, `trigger-checkout-feature`, `audit-reports-coverage`. The builder confirms each still matches the new rules.
- New: `blueprint-waits` (no build after "choose for me"), `choices-format` (3+ options plus type-your-own, in the numbered-list form, since eval runs have no question tool), `design-three-options`, `feature-tiers`, `casual-trigger` (everyday prompt without the skill's name), `ticked-feature-builds` (an approved, ticked feature is built without a new plan).
- Rerun the full suite with and without the skill on the model of the last published run; publish every result, losses included. Measure token use on one big job with and without helpers before claiming any saving.
- The homepage checkout demo is re-recorded from the new run.

### Sync (project 2)

- Skill repo CI: README, INSTALL.md, CREDITS.md, SKILL.md's companion list, plugin.json and marketplace.json must agree with the lock (names and count).
- Site repo: `scripts/check-sync.py` also checks that every skill the site names exists in the lock and that counts and install commands match README and INSTALL.md. A GitHub Actions workflow runs it against the skill's `main`.
- Both repos: the maintainer turns on branch protection for `main` with these checks required.
- The skill's release checklist links the site routine (`docs/when-the-skill-changes.md` in the site repo); a release isn't done until the site check passes.

### Website changes in this release (required by sync only)

Prompt builder:
- The "Mine" hint says it still shows a plan first.
- The reuse line is stack-neutral.
- The client option covers employers and committees and asks who approves.
- Generated prompts ask for the blueprint.

Prompts and habits text match the new behaviour; "calls up" labels become optional detail. Skill pages regenerate for 35 skills. FAQ answers about skill count, tokens and helpers are updated.

## Calls I made (check these while reading)

- Removed companions leave the lock entirely and become unpinned optional extras.
- With no browser, 3 written options labelled "not yet viewed in a browser" instead of stopping.
- `--profile lean` keeps working for one release with a notice.
- New-feature plans show the corrected security-critical code so the published security tests still measure the same thing.
- This spec stays uncommitted and out of shipped folders.

## Left to the builder

- Exact wording of the description and the everyday-phrase column, validated by `casual-trigger`.
- Which canonical folder to pin in softaworks/agent-toolkit (`dist/plugins/…` is a build output; prefer the source folder).
- Helper-agent names, model, tool lists and the "big job" threshold, recorded in guardrails.md.
- Preview rendering method per host.
- Release version number and notes.
