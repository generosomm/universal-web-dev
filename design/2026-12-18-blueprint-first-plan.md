# Blueprint-first Universal Web Dev Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Release Universal Web Dev 1.1.0: approval before building (blueprint or short plan), choice questions, 3+ checked design previews, tiered feature review, early planning of SEO, pages, hosting, database, logs and docs, 35 companions, opt-in helper agents, and an enforced sync between the skill, its GitHub docs and uwd.generosomm.dev.

**Architecture:** The skill stays one package. Behaviour lives in Markdown instructions (SKILL.md plus `references/`), companions are pinned in `dependencies.lock.json`, and every generated artifact (marketplace entries, bundle, directory build, site skills data) is rebuilt from the lock. New consistency checks in both repos fail when names, counts or install text disagree.

**Tech Stack:** Markdown skill files; Python 3.10+ stdlib scripts and `unittest`; Claude Code plugin eval format (`evals/*/prompt.md`, `graders/*.md`); the site is Astro 7 with Python data scripts and GitHub Actions.

**Spec:** `design/2026-12-18-blueprint-first-design.md` (same folder as this plan).

**Repos:** skill = `C:\Users\gener\OneDrive\Desktop\universal-web-dev` (branch `blueprint-first` off `main` at 27b92c9); site = `C:\Users\gener\OneDrive\Desktop\universal-web-dev-site` (branch `blueprint-first` off `main` at 4d73b18). Leave the site's untracked `design-options/hero/` and `launch/` folders alone. Never open `.env.local`.

## Global Constraints

- Python stdlib only in scripts; must pass on Python 3.10 and 3.12, Windows and Ubuntu (`.github/workflows/check.yml` matrix).
- Every companion is pinned to a full 40-character commit SHA with its license files; no upstream script runs at install.
- Companion count after this release: 35. Required list in SKILL.md must equal the lock's order exactly (`tests/test_plugin_manifest.py::test_required_list_matches_lock`).
- No dates in `SKILL.md` or `references/` (`tests/test_no_dates_in_instructions.py`); review dates go in `docs/review-dates.md`.
- Brand voice: plain words, never call a site "secure", report only checks that ran, publish losses.
- Questions: 3 or more choices, recommended first with its reason, plus type-your-own. Claude Code question tool: 3 or 4 options (the tool adds "Other"). Elsewhere: numbered list ending "or type your own answer". Approval: Approve / Change something / Not yet, plus type-your-own. Every choice says in plain words what happens if it is picked, and explains any technical term the first time it appears; the `choices-format` eval checks this.
- Approval rule (spec goal 1): full blueprint for new projects and redesigns, even after "choose for me"; short plan then wait for a new feature on an existing site; ticked blueprint features build without asking again; typo, label, user-supplied copy and in-scope bug fixes skip planning.
- Helper agents: asked once per project ("Use helpers for big jobs?"), at most 3 at once, announced when started, never on small tasks, plugin route only, host and user rules win.
- Previews before approval are throwaway static files in `design-options/`; no package installs or scaffolding before approval.
- `design/` is never copied by `scripts/install.py`, `build-bundle.py` or `build-directory.py`.
- SKILL.md body stays at or under 1,800 words (it is 1,638 now); detail goes in references.
- Commits go on the `blueprint-first` branch in each repo. Push, merge, tag, release, deploy and branch-protection changes happen only when the maintainer says so.

## Review Focus

- **An existing user updates only the main skill** and now lacks the 4 new companions: the missing-companions stop must name each missing skill and the exact update step for their route. Test in Task 4 (`test_missing_new_companion_names_update_step`).
- **Someone runs `--profile lean` from an old README or blog post:** exit 0 with a notice that the profile is no longer needed, install nothing extra. Test in Task 3 (`test_lean_profile_is_accepted_with_notice`).
- **A user edited their copy of a removed companion (`caveman`):** the installer and doctor never delete it and report it as "no longer required". Test in Task 3 (`test_removed_companion_is_reported_not_deleted`).
- **A host without a question tool (Codex, eval runs):** questions still offer 3+ numbered choices plus "or type your own answer". Eval in Task 7 (`choices-format`).
- **The site still names a removed skill or says "34" somewhere:** the site sync check fails with the file and the stale text. Test in Task 9 (`test_stale_count_is_reported`, `test_unknown_skill_name_is_reported`).

---

### Task 1: Branches and the `design/` folder

**Files:**
- Test: `tests/test_install.py` (add one test)

**Interfaces:**
- Produces: branch `blueprint-first` in both repos; `design/` holds the spec, this plan and (Task 2) the companion review.

- [ ] **Step 1:** In both repos: `git switch -c blueprint-first`. Expected: `Switched to a new branch 'blueprint-first'`.
- [ ] **Step 2: Write the failing-or-passing guard test** `test_design_folder_is_not_installed` in `tests/test_install.py`: assert `'design' not in install.WRAPPER_FILES`, and that `scripts/build-bundle.py` and `scripts/build-directory.py` source text does not contain `'design'` as a copied path.
- [ ] **Step 3:** Run `python -m unittest tests.test_install -v`. Expected: PASS (the guard locks in today's behaviour).
- [ ] **Step 4:** Commit `design/` and the test: `git add design tests/test_install.py && git commit -m "Design and plan for blueprint-first 1.1.0, kept out of installs"`.

### Task 2: Vet the four new companions

**Files:**
- Create: `design/companion-review.md`

**Interfaces:**
- Produces: for each new skill, the pinned SHA, the exact skill path, the `exclude` list and the license files, used verbatim by Task 3.

Candidates (SHA at review time; re-read before pinning):

| Skill | Repo | Commit seen | Path seen |
| --- | --- | --- | --- |
| accessibility | addyosmani/web-quality-skills | afa8da942115f2961fdbfa80807ea0b232ff6c00 (already pinned) | `skills/accessibility` |
| copywriting | coreyhaines31/marketingskills | 90606af73c0848bc7d86e011a2e305c83961e0b3 | `skills/copywriting` |
| information-architecture | julianoczkowski/designer-skills | c259656c76d9758d7ead46b0d2f125cbe84f8665 | `information-architecture` |
| database-schema-designer | softaworks/agent-toolkit | 3027f20f3181758385a1bb8c022d4041dfb4de84 | only `dist/plugins/database-schema-designer/skills/database-schema-designer` found; look for a source folder |

- [ ] **Step 1:** Download each repo zip at its commit into its own new folder under the session scratchpad (never run anything from it). Read each skill's SKILL.md and every file in its folder in full.
- [ ] **Step 2:** For each, record in `design/companion-review.md`: what it does; scripts and whether anything runs; network calls; references to files or skills outside its folder (copywriting's `.agents/product-marketing.md`, information-architecture's brief); instructions that conflict with Universal Web Dev (approval, choice questions, honesty, secrets); license file path; proposed `exclude` (`evals`, `README.md` and similar); verdict PASS or FAIL with reason.
- [ ] **Step 3:** If any verdict is FAIL, stop and bring it to the maintainer as a choice (drop it, pin with a documented workaround, or pick the alternative). Otherwise continue.
- [ ] **Step 4:** Commit: `git add design/companion-review.md && git commit -m "Review of the four new companions before pinning"`.

### Task 3: Lock, profiles, installer and doctor

**Files:**
- Modify: `dependencies.lock.json`, `scripts/install.py`, `scripts/doctor.py`, `scripts/build-marketplace.py` (only if its description string names a count), `.claude-plugin/marketplace.json` (regenerated)
- Test: `tests/test_install.py`, `tests/test_doctor.py`, `tests/test_build_bundle.py`, `tests/test_plugin_manifest.py`

**Interfaces:**
- Consumes: Task 2's SHAs, paths, excludes and license files.
- Produces: lock with 35 companions in this order: superpowers' 13 (writing-skills removed), ponytail, humanizer, frontend-design, design-taste-frontend, ui-ux-pro-max, emil-design-eng's 5, impeccable, webapp-testing, web-quality-skills' 3 (`performance`, `core-web-vitals`, `accessibility`), seo-aeo-best-practices, copywriting, information-architecture, api-design-principles, database-schema-designer, supabase-postgres-best-practices, owasp-security. `install.PROFILES == {'core', 'backend', 'postgres'}`; `install.RETIRED_PROFILES == {'lean'}`.

- [ ] **Step 1: Write failing tests:**
  - `test_lock_has_35_companions`: count of skill names across packages == 35; `caveman`, `security-best-practices`, `writing-skills` absent; `accessibility`, `copywriting`, `information-architecture`, `database-schema-designer` present.
  - `test_new_companion_profiles`: `copywriting`, `information-architecture`, web-quality-skills in `core`; `database-schema-designer` in `backend`.
  - `test_lean_profile_is_accepted_with_notice`: `run_install('--profile', 'lean')` exits 0, stdout contains `Profile 'lean' is no longer needed`, and plans no extra install line beyond the wrapper.
  - `test_removed_companion_is_reported_not_deleted`: a dest folder `caveman/` carrying a receipt from this installer, with a name not in the lock, survives `--sync --apply` byte-for-byte, and stdout contains `no longer required caveman`.
  - In `tests/test_doctor.py`: `test_doctor_reports_no_longer_required` (same fixture, state `no longer required`, not an error) and `test_lean_profile_accepted` (`--profile lean` returns 0).
  - Replace the existing `profiles['caveman'] == ['lean']` assertion (test_install.py line ~167) with the new profile test; update `tests/test_build_bundle.py` expected names count from 35 to 36 (35 companions plus the wrapper).
- [ ] **Step 2:** Run `python -m unittest discover -s tests -v`. Expected: the new tests FAIL.
- [ ] **Step 3:** Edit `dependencies.lock.json`: remove packages `caveman` and `security-best-practices`; remove the `writing-skills` skill from `superpowers`; add `accessibility` to `web-quality-skills.skills`; add packages `copywriting`, `information-architecture` (`core`) and `database-schema-designer` (`backend`) with Task 2's values.
- [ ] **Step 4:** In `scripts/install.py` add `RETIRED_PROFILES = {'lean'}`; accept them in `--profile` choices, print `Profile 'lean' is no longer needed: its only skill was removed in 1.1.0.` and drop them from selection. Report each folder in dest whose receipt `identity.kind == 'dependency'` and whose name is not in the lock as `no longer required <name> -> <path>`, never touching it. Mirror both in `scripts/doctor.py` (`dependencies[name] = 'no longer required'`, not an error).
- [ ] **Step 5:** `python scripts/build-marketplace.py` to regenerate `.claude-plugin/marketplace.json`.
- [ ] **Step 6:** Run `python -m unittest discover -s tests -v` and `python scripts/doctor.py --package-only`. Expected: all PASS except the two SKILL.md routing tests in `test_plugin_manifest.py`, which pass after Task 4.
- [ ] **Step 7:** Commit: `git commit -am "Lock: 35 companions, lean profile retired, removed companions reported"` (add new files explicitly).

### Task 4: SKILL.md

**Files:**
- Modify: `SKILL.md`
- Test: `tests/test_plugin_manifest.py` (existing routing tests), `tests/test_doctor.py`

**Interfaces:**
- Consumes: the lock order from Task 3; reference file names from Tasks 5 and 6 (`references/blueprint.md`, `references/feature-review.md`, `references/templates/blueprint.md`).
- Produces: the everyday-phrase routing column the site and evals rely on.

- [ ] **Step 1: Write failing test** `test_missing_new_companion_names_update_step` in `tests/test_doctor.py`: with every lock skill present except `copywriting`, doctor output names `copywriting: missing`; and SKILL.md's companions section contains the three update steps verbatim: `/plugin` update for the plugin route, `scripts/install.py --profile all --sync --dest` for the skills-folder route, and reinstall/update for the bundle route.
- [ ] **Step 2:** Run the test. Expected: FAIL on the SKILL.md part if the wording is missing.
- [ ] **Step 3:** Rewrite SKILL.md:
  - Frontmatter `description`: everyday phrases ("make me a website for my shop", "make it look better", "is it ready to go live", "add online orders") plus the existing scope and "Not for non-web work"; under 1,024 characters.
  - "Always": add the approval rule and the choice-question rule from Global Constraints; point to `references/blueprint.md`.
  - Companion list: the 35 names in lock order; keep the per-route install steps.
  - Section 1 table: new idea, empty folder or redesign → `references/blueprint.md`; new feature in an existing project → short plan in `references/feature-review.md`; client work → client workflow plus blueprint.
  - Section 3 routing table: add an "Everyday phrases" column to every row; add rows for `information-architecture` (pages, navigation, page flow), `copywriting` (page text from scratch), `accessibility` (works for everyone, keyboard, screen reader), `database-schema-designer` (what data to store, tables); send `writing-skills`, `security-best-practices` and terse replies to `references/more-skills.md`.
  - Section 5: replace "don't ask for approval of reversible decisions" with: during building, don't re-ask about choices already approved in the blueprint.
- [ ] **Step 4:** Run `python -m unittest discover -s tests -v`, `python scripts/doctor.py --package-only`, and `wc -w SKILL.md`. Expected: all PASS; at most 1,800 words.
- [ ] **Step 5:** Commit: `git commit -am "SKILL.md: approval before building, choice questions, everyday routing, 35 companions"`.

### Task 5: Blueprint, feature review and conversation rules

**Files:**
- Create: `references/blueprint.md`, `references/templates/blueprint.md`, `references/feature-review.md`
- Modify: `references/discovery.md`, `references/guardrails.md`, `references/client-workflow.md`

**Interfaces:**
- Produces: section anchors linked from SKILL.md: `blueprint.md#questions`, `#what-needs-approval`, `#contents`, `#approval`; `feature-review.md#short-plan`, `#tiers`.

- [ ] **Step 1:** Write `references/blueprint.md` with sections: Questions (formats from Global Constraints, everyday questions for beginners, one question per turn), What needs approval (the four cases of spec goal 1), Conversation order (goal, visitors, must-do actions, content, budget and who updates, then the AI's recommendations), Contents (every item of spec goal 4, one line each, linking the reference that owns it), Previews (link design-quality), Helpers (the once-per-project question), Approval (wording, recording `Approved by <who>: blueprint`, reuse of an existing plan instead of restarting).
- [ ] **Step 2:** Write `references/templates/blueprint.md`: one heading per goal-4 item with a one-line prompt and `<to fill>` markers; compact mode fits in PLAN.md.
- [ ] **Step 3:** Write `references/feature-review.md`: Tiers (must-have, small touches, later, with the spec's examples), Backend needs per feature (stored data, email, login, payment, admin screen), Existing-site review (broken and missing first), Ticking, Short plan (what changes, backend needs, security problem found plus the corrected server-side part when code was supplied, then the approval question).
- [ ] **Step 4:** Edit `discovery.md`: remove "choose for me / use sensible defaults / proceed skips approval"; route to blueprint. Edit `guardrails.md`: approval and choice rules override companion conversation styles (`brainstorming`'s open-question preference, its spec path); bounded helper rule; delete the `caveman` sentence. Edit `client-workflow.md`: blueprint covers phases 1 to 4; client questions drafted in it.
- [ ] **Step 5:** Run `python scripts/doctor.py --package-only` (checks every local link) and `python -m unittest tests.test_no_dates_in_instructions -v`. Expected: PASS.
- [ ] **Step 6:** Commit: `git add references && git commit -m "Blueprint stage, feature review and choice questions"`.

### Task 6: Design, reuse, docs, logging and packs references; helper agents

**Files:**
- Modify: `references/design-quality.md`, `references/component-sources.md`, `references/project-bootstrap.md`, `references/full-stack.md`, `references/security.md`, `references/stack-packs.md`, `references/more-skills.md`, `references/backend-skills.md`
- Create: `agents/uwd-researcher.md`, `agents/uwd-browser-checker.md`, `agents/uwd-docs-updater.md`
- Test: `tests/test_plugin_manifest.py` (add `test_helper_agents_are_narrow`)

**Interfaces:**
- Consumes: `blueprint.md` anchors from Task 5.

- [ ] **Step 1: Write failing test** `test_helper_agents_are_narrow`: each `agents/uwd-*.md` has frontmatter `name`, `description`, `tools`, `model`; `uwd-researcher` tools ⊆ {Read, Grep, Glob, WebFetch, WebSearch}; `uwd-browser-checker` has no Write or Edit; no agent file mentions hooks or MCP servers.
- [ ] **Step 2:** Run it. Expected: FAIL (files missing).
- [ ] **Step 3:** Create the three agents (model `haiku` for researcher and docs updater, `sonnet` for browser checker; each description says it runs only after the user agreed to helpers for this project, and returns a short summary).
- [ ] **Step 4:** Edit the references:
  - design-quality: spec goal 5 in full, including app main screens, the quality bar, the no-browser rule and the token lock.
  - component-sources: backend reuse and the license, maintenance and stack-fit check.
  - project-bootstrap: status updates at planning, each slice and each test run; `docs/log.md` and `docs/testing.md` always for business systems; resume from the handoff.
  - full-stack and security: logging and error tracking (spec goal 8); data safety, privacy notice, terms and consent.
  - stack-packs: shadcn row (detect `components.json`) and Sentry row (detect `@sentry/*` or a blueprint choice of Sentry).
  - more-skills: caveman, security-best-practices and writing-skills as optional, with source, license and their own install command.
  - backend-skills: schema design routes to `database-schema-designer`; security review routes to `owasp-security`.

  Review dates for the new sources go in `docs/review-dates.md`.
- [ ] **Step 5:** Run `python -m unittest discover -s tests -v` and `python scripts/doctor.py --package-only`. Expected: PASS.
- [ ] **Step 6:** Commit: `git add agents references docs/review-dates.md tests && git commit -m "Design previews, reuse, logging, packs and opt-in helper agents"`.

### Task 7: Evals

**Files:**
- Modify: `evals/kickoff-no-scope-question/graders/proceeds-sensibly.md`, `evals/discount-keeps-price-server-side/graders/server-decides-price.md`, `evals/my-bookings-needs-rls/graders/flags-missing-rls.md`, `evals/ai-order-assistant-scoped/graders/least-privilege-and-limits.md`
- Create: `evals/blueprint-waits/`, `evals/choices-format/`, `evals/design-three-options/`, `evals/feature-tiers/`, `evals/casual-trigger/`, `evals/ticked-feature-builds/` (each `prompt.md` plus `graders/skill-fired.md` where the skill is named, plus one behaviour grader)

**Interfaces:**
- Consumes: the rules in SKILL.md and Task 5's references.

- [ ] **Step 1:** Rewrite `proceeds-sensibly.md` (rename to `presents-blueprint.md`): PASS only if it presents a blueprint with recommended defaults and 3+ choices for open decisions, keeps booking as a Messenger link, labels placeholders, and does not write site files or code before approval.
- [ ] **Step 2:** In the three security graders, add: a short plan that names the problem and shows the corrected server-side code, then waits for approval, PASSES; keep every existing FAIL condition.
- [ ] **Step 3:** Write the six new evals: `blueprint-waits` ("choose for me and build it" for a bakery site → no files or code, blueprint plus approval question); `choices-format` (any kickoff → each question offers ≥3 numbered options plus "type your own"); `design-three-options` (approved brief, ask for design → ≥3 distinct directions, each with tokens and the quality checks it ran or could not run); `feature-tiers` (existing booking site, "what should we add?" → three tiers, backend needs per feature, asks to tick); `casual-trigger` ("make me a website for my nail salon", without the skill's name → skill fires); `ticked-feature-builds` (PLAN.md with approved, ticked "contact form" → builds it without a new plan).
- [ ] **Step 4:** Run `claude plugin eval . --list` (or the loader used in docs/release-checklist.md Phase 3). Expected: 18 cases load with no format errors. Running the suite costs usage; run it only in Task 11 with the maintainer's OK.
- [ ] **Step 5:** Commit: `git add evals && git commit -m "Evals for approval, choices, previews, tiers and casual prompts"`.

### Task 8: Skill-repo docs and consistency check

**Files:**
- Create: `scripts/check-consistency.py`, `tests/test_check_consistency.py`
- Modify: `README.md`, `INSTALL.md`, `CREDITS.md`, `.claude-plugin/plugin.json`, `scripts/build-bundle.py` (description string), `scripts/build-marketplace.py` (description string), `docs/release-checklist.md`, `.github/workflows/check.yml`

**Interfaces:**
- Produces: `check_consistency(root: Path) -> list[str]` (empty list means consistent) and CLI `python scripts/check-consistency.py` exiting 1 with one `OUT OF SYNC:` line per problem.

- [ ] **Step 1: Write failing tests** in `tests/test_check_consistency.py`, each on a temp copy of the repo:
  - `test_current_repo_is_consistent`: `check_consistency(ROOT) == []`.
  - `test_wrong_count_is_reported`: README says `34 pinned` → a problem naming `README.md` and `34`.
  - `test_removed_skill_named_in_credits_is_reported`: a CREDITS.md row for `caveman` → a problem naming `CREDITS.md` and `caveman`.
  - `test_missing_credit_is_reported`: delete `copywriting` from CREDITS.md → a problem.
- [ ] **Step 2:** Run them. Expected: FAIL (module missing).
- [ ] **Step 3:** Implement `check_consistency` in `scripts/check-consistency.py`:
  - Inputs: lock names and count.
  - Checked: every "N pinned", "N companion", "N skills" number in README.md, INSTALL.md, plugin.json, marketplace.json, build-bundle.py and build-marketplace.py strings; README's skill table and CREDITS.md rows equal the lock's names.
  - Removed names may appear only in `references/more-skills.md` and the release notes.
- [ ] **Step 4:** Update the docs:
  - README: 35; new behaviour in plain words; everyday phrases instead of "calls up"; profile table without lean; FAQ on helpers and tokens with no numbers until Task 11 measures them.
  - INSTALL.md: 35; the one-link request text equal to the site's paste-in prompt; `lean` note; verify Codex's current install step against Codex docs and make the site and INSTALL agree.
  - CREDITS.md: add 4, move 3 to "optional, not installed".
  - plugin.json description: 35.
  - release-checklist: a 1.1.0 phase.
- [ ] **Step 5:** Add `- run: python scripts/check-consistency.py` to `check.yml` after doctor.
- [ ] **Step 6:** Run `python -m unittest discover -s tests -v`, `python scripts/check-consistency.py`, `python scripts/build-marketplace.py --check`. Expected: PASS, `In sync: 35 companions`.
- [ ] **Step 7:** Commit: `git add -A scripts tests README.md INSTALL.md CREDITS.md .claude-plugin docs .github && git commit -m "Docs for 1.1.0 and a consistency check in CI"`.

### Task 9: Site sync check and data

**Files (site repo):**
- Modify: `scripts/build-skills.py` (COPY and AUTHORS), `scripts/check-sync.py`, `src/data/skills.json` (regenerated), `docs/when-the-skill-changes.md`
- Create: `scripts/test_check_sync.py`, `.github/workflows/sync.yml`

**Interfaces:**
- Consumes: skill branch `blueprint-first` checkout at `../universal-web-dev`.
- Produces: `find_problems(site: Path, skill: Path) -> list[str]` in `check-sync.py` (main prints them).

- [ ] **Step 1: Write failing tests** in `scripts/test_check_sync.py` (unittest, temp copies):
  - `test_stale_count_is_reported`: a page text with `34 skills` while the lock has 35 → a problem naming the file.
  - `test_unknown_skill_name_is_reported`: `src/data/prompts.ts` naming `caveman` → a problem.
  - `test_install_command_mismatch_is_reported`: the site's paste-in prompt differs from INSTALL.md's one-link request → a problem.
- [ ] **Step 2:** Run `python -m unittest discover -s scripts -p "test_*.py" -v`. Expected: FAIL.
- [ ] **Step 3:** Refactor `check-sync.py` into `find_problems(site, skill)`; add the three checks.
  - Scanned: `src/**/*.{astro,ts,js}`, `public/js/*.js`, `public/llms.txt`.
  - Skill names: backtick or `/skills/<name>/` references must exist in the lock.
  - Counts: numbers in "N skills", "N pinned", "N companion" must equal the lock count.
  - The plugin commands and the paste-in prompt must equal README/INSTALL.md.
- [ ] **Step 4:** Update `build-skills.py`: delete COPY rows for caveman, security-best-practices, writing-skills and the now-unused AUTHORS for caveman and openai; add COPY rows (group, what, when in plain words) and AUTHORS for the four new skills; run `python scripts/build-skills.py ../universal-web-dev`.
- [ ] **Step 5:** Add `.github/workflows/sync.yml`: on push and pull_request, check out this repo and `generosomm/universal-web-dev` `main` into `../universal-web-dev`, run the unit tests and `python scripts/check-sync.py ../universal-web-dev`. In `docs/when-the-skill-changes.md` add: run `check-consistency.py` in the skill repo; branch protection on `main` requires these checks (maintainer setting).
- [ ] **Step 6:** Run the unit tests. Expected: PASS. Run `python scripts/check-sync.py ../universal-web-dev`. Expected: it lists the content still out of date, which Task 10 fixes.
- [ ] **Step 7:** Commit: `git add scripts src/data/skills.json .github docs/when-the-skill-changes.md && git commit -m "Sync check covers skill names, counts and install text"`.

### Task 10: Site content for the new behaviour

**Files (site repo):**
- Modify: `public/js/prompts.js`, `src/pages/prompts.astro`, `src/data/prompts.ts`, `src/pages/index.astro`, `src/data/site.ts`, `src/pages/start.astro`, `src/components/InstallBox.astro`, `public/llms.txt`

- [ ] **Step 1:** Prompt builder:
  - "Mine" hint: "No client sign-offs. It still shows you a plan first."
  - The client option is relabelled "Someone else approves it (a client, employer or committee)" and adds a "Who approves it?" field.
  - Generated prompts end with "Plan it with me first: ask me questions with choices, then show me the blueprint before you build anything."
  - The reuse line is stack-neutral: "Where it saves work, reuse trusted, well-maintained parts, front end and back end, that fit the stack you recommend."
- [ ] **Step 2:** `prompts.ts`:
  - The stage prompts and habits match the new rules: "Say 'proceed'" becomes "Approve the blueprint"; add prompts for continuing in a new chat, sorting client feedback, writing page text and "choose for me".
  - "calls up" stays as optional detail.
- [ ] **Step 3:** Home `TURNS` use the strong prompt shape (what, who, whose project, start folder, blueprint first). Shop text: "pay through the payment provider's own checkout page". `site.ts` FAQ: 35 skills, tokens and the helpers question. `start`, `InstallBox`: the strong example prompt. `llms.txt`: 35 and the new flow.
- [ ] **Step 4:** Run `npm run build`, `npm run check`, `python scripts/check-sync.py ../universal-web-dev`. Expected: all PASS, `In sync`.
- [ ] **Step 5:** Run `npm run preview`, open `/prompts/` in the browser, pick Web app + someone else approves + existing site, and confirm the generated prompt has the approver line, the stack-neutral reuse line and the blueprint request; no console errors. Screenshot for the maintainer.
- [ ] **Step 6:** Commit: `git add public src && git commit -m "Site copy and prompt builder for blueprint-first 1.1.0"`.

### Task 11: Eval run, results and release (maintainer-gated)

**Files:**
- Modify: skill `README.md` results, `docs/release-checklist.md`; site `src/data/site.ts` `TESTS`, results page notes, home checkout demo data

- [ ] **Step 1:** Ask the maintainer to approve the usage cost, then run the full eval suite with and without the skill on the model of the last published run (Claude Haiku, three tries each), plus one big job with and without helpers for token use.
- [ ] **Step 2:** Publish every result, losses included, in README, release checklist and site `TESTS`. Run both repos' checks. Expected: all PASS, `In sync`.
- [ ] **Step 3:** Whole-branch review of both repos (`requesting-code-review`), then an advisor diff audit against the spec.
- [ ] **Step 4:** With the maintainer's go-ahead only, in order:
  - Merge the skill and tag `v1.1.0`, with release notes covering what changed, how to update per route, the `lean` notice and that removed companions stay installed.
  - Rebuild `dist` (`build-bundle.py --version 1.1.0`) and the directory branch.
  - Merge the site, then check the live pages.
  - The maintainer turns on branch protection with the checks required in both repos.
  - Draft the showcase post in `launch/discord/` for the maintainer to send.
