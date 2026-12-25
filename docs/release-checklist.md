# Prerelease review

Status: initial public community preview authorized by the maintainer on 2026-10-20. Validation limits below still apply.

## Acceptance

- [x] Flexible across stacks/project types; no forced game, palette, database or response language.
- [x] Empty-project docs-first bootstrap, sprint status and test manifests.
- [x] Core sources and optional modules credited with pinned revisions and license links.
- [x] Original wrapper licensed MIT; upstream material not vendored or relicensed.
- [x] Installer plan default; explicit writes, backups and rollback coverage.
- [x] Package/dependency doctor with clear missing/manual status.
- [x] Independent code review completed and findings resolved.
- [x] Real-source disposable install and update smoke checks completed.
- [x] Maintainer reviews the local result and authorizes public upload (2026-10-20).

## Evidence and limits

Previous bootstrap forward-check created eight planning Markdown files for a branch-booking proposal, with three MVP slices and planned test coverage. This proved documentation generation, not a working booking website.

Installer/checker tests use temporary directories and in-memory archives. Local command results are recorded below. CI is configured for Linux/Windows and Python 3.10/3.12; see the repository's Actions tab for current remote results.

Impeccable installs guidance-only; its binary-dependent launcher is excluded. Other upstream runtime tools, a physical device and a full new reference website have not been verified by package tests. A real website should be evaluated before claiming broad production reliability.

## Local final checks, 2026-10-20

- Python 3.14 on Windows: `python -m unittest discover -s tests -v`, 34 tests run, 33 passed and one POSIX filesystem-permission test skipped. A platform-independent permission-mask regression passed; actual POSIX behavior awaits configured CI.
- `python scripts/doctor.py --package-only`: passed. Skills with quoted names, unsafe archive entries, unrelated symlinks, rollback, complete manifests and Superpowers canonical sibling paths have regression coverage.
- Installed all automatic pinned-source profiles into a disposable directory: 25 skill folders including the wrapper, 24 upstream license notices. Repeated with --update; backups retained. No upstream scripts or Impeccable binaries executed.
- The installed wrapper's package check passed. Its backend/Postgres dependency check passed. The core check deliberately reports Impeccable manual runtime setup as unverified.
- At the time of these prerelease checks, no public repository or remote CI run existed. A new real reference website remains future validation.

## Repository-link installation follow-up

An explicit user install/update request routes the assistant to INSTALL.md. A local tool-enabled assistant resolves its actual skills directory, runs core --sync planning/apply and the dependency checker, and reports exceptions. A bare link or assistant without local tools is not promised automatic installation.

Managed receipts bind the installed source identity and content digest. Sync should perform no network for unchanged sources, update changed reviewed pins only for intact managed folders, preserve customized folders, and retain existing backup/rollback behavior. Companions without a receipt are compared with the pinned release on apply and taken over with a backup only when every skill file matches; the others, and an older wrapper without a receipt, require an explicit replacement choice before managed updates apply. Upstream HEAD is never selected during ordinary installation.

Follow-up evidence: 43 local tests run, 42 passed and one POSIX-only check skipped on Windows. A cached pinned-source smoke installed 25 skill folders with managed receipts; repeat sync made no downloads, and a subsequent local customization was preserved and reported. The installed wrapper package check passed. Independent review found malformed wrapper receipt edge cases; both were reproduced with failing regressions, fixed, and re-reviewed with no remaining actionable findings. No AI platform without local tools or public-link installation has been claimed tested.

Windows live-host limit: updating the maintainer's currently loaded global wrapper returned Access denied on directory rename; its existing folder was preserved. Automatic update while a host holds that folder is not claimed supported. Recovery is documented in INSTALL.md; the maintainer's own installed copy was separately backed up and reconciled file-by-file. Disposable-directory install/update tests passed.

## Routing refinement and reference-site trial, 2026-10-20

- SKILL.md routes each task to the fewest skills and names what not to load. Caveman moved to the optional `lean` profile; `--host claude` installs to ~/.claude/skills.
- Impeccable now installs guidance-only: `scripts/` is excluded at extraction and recorded in `UPSTREAM-NOTICE.txt`. A real pinned-source core install into a disposable folder produced 21 skill folders; the doctor passed with every core skill present; a repeat `--sync` reported every skill `skip (unchanged)`. `diagnosing-superpowers` is no longer selected (no sibling references it).
- A static reference site (`examples/reference-site`) was built by following the routing: bootstrap docs, Taste direction, Impeccable polish in fallback mode. Its record lists the bugs the checks caught, what ran, what could not run (Taste's inspector, physical devices, screen reader, performance scores) and the routing changes it caused.
- Not yet exercised by a trial: the bug, existing-feature, app-screen and backend rows. A business-system trial is the next validation.
- Added four skills from the already pinned emilkowalski/skills commit: `break-ui` and `mobile-native` run only at UI release; `prototype` and `pick-ui-library` are explicit-only upstream (`disable-model-invocation`), so on hosts that honor that flag they cost no context until the developer invokes them; SKILL.md only suggests them. SKILL.md stays at 5,665 bytes (original 5,666).
- One-link install now requests every profile (`--profile all`); "core skills" remains the smaller option. `scripts/check-updates.py` compares each pin with upstream and flags changes to installed files. On 2026-10-20 it reported all 11 repositories at their upstream commit after moving Impeccable from 374a0e1 to dad8dbb (that commit changed only its Rust detector and tests, not installed files).

## Real-project lessons and copy routing, 2026-10-27

- Lessons from a full portfolio redesign became process rules in SKILL.md ("Work with the developer"): an accepted change is applied site-wide in one pass, skipping places where it would look worse; likely-worse requests get a one-line reason and a better option before any edit; undecided looks get two or three rendered options; existing layout checks rerun after UI changes; commit, push and deploy only on request. Real-phone and preview pitfalls (bottom bars under browser toolbars, touch-dismissable tooltips, shortened full-width buttons, scroll-linked effects, hand-edited `?v=` cache busting, headless reduced-transparency) went into website readiness, loaded on demand.
- Added `humanizer` (blader/humanizer @ 8c307f3, MIT) to `core` for AI-sounding website copy. It installs from the repository root with plugin manifests, `.github/`, docs and the maintainer script excluded and recorded in `UPSTREAM-NOTICE.txt`. A Superpowers workflow row now routes the plan-execution, review, worktree and branch-finishing skills.
- Vetted about twenty community repositories for license, what they run and overlap. Four are recommended but not installed, two are on a watch list, and the rest are not recommended, with reasons, in `references/more-skills.md`. Every negative claim there was checked against the repository's own README or SKILL.md on 2026-10-27.
- Routing smoke test: one fresh Haiku agent per scenario, old and new SKILL.md. One-section phone fix, AI-sounding copy and a likely-worse request failed or half-passed on the old file and passed on the new one; a typo control stayed minimal on both. A retest confirmed the site-wide rule skips a structure-dependent timeline; the agent asked once about other sections instead of changing them. A smoke test on one small model, not evidence for every model.
- SKILL.md grew from 864 to 1,094 words for the process rules and two routing rows; detail stays in references.
- `python -m unittest discover -s tests` (55 tests, 1 skipped), `python scripts/doctor.py --package-only` and the reference-site tests passed. A real pinned-source core install into a disposable folder produced 26 skill folders; the doctor passed; a repeat `--sync` skipped all 26 unchanged.
- Moved five pins forward after reviewing the full git diff of every installed path: Superpowers bb92a77 → 2ce8aa1 (v7.0.1: long skills split into `references/`, same 15 skills, no description changes; a new cleanup step deletes only the finished plan's own workspace), Caveman bad48a0 → 9b68f7e (64 commits, none touch installed files), Taste 63aba5f → 12af471 (keyboard and accessible-name rules, production-build inspection, font catalog entries; optional `library/scenes.json` still absent and handled), UI/UX Pro Max 56ea9cf → 28b3b8d (one regex fix and a test), Impeccable dad8dbb → d34c87e (4.8.0 reference updates; script changes stay excluded). License files unchanged in all five. An all-profile install into a disposable folder produced 30 folders, the doctor passed, and a repeat `--sync` skipped all 30.

## Token cost evidence and release-row scope, 2026-10-27

- Measured on a full install (characters ÷ 4): all 30 skill descriptions about 2,200 tokens per conversation, this skill's body about 1,700 tokens, all upstream skill bodies about 90,000 tokens if every one were loaded. The README FAQ and skills table now show these numbers and when each skill loads.
- Smoke test before adding rules: for a bakery site with a contact form and a "quick" photographer portfolio, the existing SKILL.md already planned working forms and links, real user content and no invented testimonials, prices or stats, so no "done" checklist was added. The quick portfolio did load the release-only checks on a first draft; the release row now reads "a release when the site is about to go live", and a retest skipped `break-ui` and `mobile-native` for the draft while the bakery site, going live on Netlify, kept them.
- Seven skills from the Hermes lists were vetted and recorded in `references/more-skills.md`; none were pinned.

## Launch Readiness Score, stack packs and four new core skills, 2026-10-27

- Added `webapp-testing` (Anthropic, same pinned commit as frontend-design), `performance` and `core-web-vitals` (Addy Osmani's web-quality-skills) and `seo-aeo-best-practices` (Sanity) to `core` after reading each SKILL.md in full. Microsoft's `playwright-cli` was not pinned: it needs a separately installed, unpinned CLI. A core install into a disposable folder downloaded all four from their pins and the doctor passed.
- New `references/readiness-score.md` (check, audit, handoff, compare), `references/fallback.md` (used only when a routed skill is missing) and `references/stack-packs.md` (official vendor packs, offered once per project, never installed without approval).
- A real `check` of the reference site scored 70/100 with 84% coverage; the report is `examples/reference-site/docs/readiness-check.md` and its fixes were left open on purpose.
- A fresh helper routed 12 requests against the new SKILL.md, including a missing design skill and a WordPress project. It flagged three conflicts in the new rows: the browser row excluded "a full audit" while `audit` routes to the score, UI bugs had no browser tool, and "is it ready to launch?" matched both the release row and the score row. All three rows were reworded; the score row now needs an explicit request to check, audit or score the whole site, and leaves single components and design comparisons alone.
- Re-measured on a full install: 34 skill descriptions about 2,600 tokens per conversation, this skill's body about 2,000 tokens, all skill bodies about 91,000 tokens.

## Beginner workflow and evidence audit, 2026-10-31

- Added on-demand discovery, design-quality, feature-completion and current web-baseline references. Simple sites use one compact plan; larger systems retain expanded records. Explicitly delegated decisions proceed without redundant approval. Local exceptions stay local. Companion routing, fixed documents, agents and response-format gates are scoped by the wrapper, with host/project/user rules preserved.
- Promised features now carry mode, environment, evidence and unresolved dependencies. Email provider acceptance is separate from recipient delivery; a mock, toast, local save or success redirect cannot establish a live outcome. Missing browser/provider checks remain unverified. Readiness scoring defines unassessed-category arithmetic and withholds Ready when critical release checks are missing.
- Reviewed 14 design repositories against current primary sources. Existing core specialists remain; additional GSAP, design-reference/token tooling, component sheets and cinematic workflows are conditional references rather than extra default catalog entries. Corrected stale OpenDesign/Hallmark descriptions and added Canvas UI component/license guidance. Optional tools and paid services were not installed.
- Reproduced two updater rename omissions and incomplete-wrapper installation with four failing regression tests before fixes. Updater checks both rename paths; installer and doctor share staged-document link validation before commit. A review caught a nested mock masking the no-network test, which was corrected.
- Package suite: 59 tests, 58 passed and one POSIX-only check skipped on Windows/Python 3.14. Reference-site suite: 11 passed. Package doctor and skill frontmatter validation passed. Fresh all-profile pinned-source install: 34 folders; all dependencies present, repeat sync unchanged. Updated UI/UX Pro Max to 9a3f14f742 after inspecting the complete installed-file change; a narrow product search passed. Other pins retained; a follow-up GitHub update scan hit a rate limit.
- Behavioral evidence: one baseline dry run and one independent revised run across five scenarios (beginner bakery/orders/email, narrow label edit, PHP/MySQL booking concurrency without a browser, delegated SaaS design, sprint continuation), plus an unverified-readiness-score scenario. A separate three-scenario companion integration dry run exposed four residual ownership ambiguities; explicit named ownership wording resolved them on re-review. These are routing/planning smoke tests, not repeated statistical evaluations or end-to-end builds. No cross-model equivalence, bug-free guarantee, real-device verification or blanket production reliability is claimed.
- Token accounting remains approximate: around 2,000 tokens for description values alone (paths/names/host formatting extra), about 2,200 for the entrypoint, around 91,000 for all pinned upstream entrypoints combined. Conditional references and techniques avoid loading the whole collection. These are character-count estimates, not observed billing savings.
- Changes remain local pending maintainer publication authorization. No global skill configuration, hooks, credentials or user-customized skill folders were changed.


## Full launcher packaging, 2026-11-02

Supersedes the earlier guidance-only packaging notes: all profiles are the installer/checker default, and Impeccable scripts are no longer excluded. The existing reviewed pin already supplies engine version 0.1.18 and a SHA-256 manifest. Required launcher files are checked during staging and dependency inspection. UI context setup is required once per project session; package tests do not count as engine or command execution. Upstream files, licenses and the selective-loading router are preserved.

Verification on 2026-11-03: 64 unit tests completed (63 passed, 1 skipped); package-only doctor passed. A real default all-profile installation into a disposable directory produced the wrapper plus 33 companions, including all four required Impeccable runtime files. Windows launcher engine-probe returned impeccable-engine 0.1.18, context exited successfully, and detect --json returned valid JSON for the existing reference CSS. The downloaded Windows binary SHA-256 matched the commit-pinned engine-checksums.txt manifest. This does not verify macOS/Linux execution, browser live mode, hook installation, shortcuts or every command. No upstream pin or license was changed.

## Phase 1: client workflow, clearer entrypoint and size rules, 2026-12-10

- New `references/client-workflow.md`: ten phases from brief to care period, each with its record and client gate, a three-way sort for client feedback (bug, adjustment, new request) and launch-day and handover checks. The assistant drafts and the developer sends; client approval is recorded only from the developer's statement.
- New templates in `references/templates/`: client brief (with a content and access table), change request and handover pack.
- SKILL.md rewritten as "Always" rules, where-the-project-is, lifecycle, routing, build loop and verify. Guardrails (permission, companion scope, honesty, token use) moved to `references/guardrails.md`. The routing table is unchanged apart from one client row. SKILL.md went from 9,651 to about 8,650 bytes. The description now names client projects and drops "or when explicitly invoked"; frontmatter adds `license: MIT`.
- Removed the kickoff question about whether to use the skill for the whole conversation. The workflow now stays on for the project by default; "stop universal-web-dev" pauses it.
- Hard size rules in `references/project-bootstrap.md#size-rules` (400 words per brief and sprint record, 150 for the current handoff, rewritten not appended) and `scripts/check-docs.py`, which counts words and never prints record contents. Motivated by a real event project built with this skill whose records ran 1,000 to 1,800 words and whose handoff section had become a running log. The reference site's S01 record was over its limit; its routing-trial findings moved to `docs/trial-findings.md`.
- The installer's link check now covers Markdown in `references/` subfolders.
- Checks: `python -m unittest discover -s tests` (70 run, 1 skipped on Windows), `python scripts/doctor.py --package-only` passed, reference-site tests passed, `check-docs.py examples/reference-site` 0 of 5 over. The rewrite drops the kickoff scope question added in 9d68b6e. Not yet done: a real client project run through the phases.
- Routing smoke test (dry runs, no files written), one fresh Haiku agent per batch: new SKILL.md on scenarios 1 to 4, and the old SKILL.md (9d68b6e) on all four as a baseline. (1) Empty-folder nail-salon site with "choose sensible defaults and proceed", then "add a gallery": the old file asked the scope question, the new one did not, and neither added an approval gate. (2) New promo page on an accepted DESIGN.md with Taste missing and the Impeccable launcher refused: both reused the accepted design and reported the launcher refusal. (3) Client feedback on a dental-clinic site with four items: the old file declined the deposit and left it there; the new one sorted the items into adjustment, adjustment, new request and bug, drafted CR-01 with three options and price left for the developer, and routed the iPhone form bug to `systematic-debugging` and `webapp-testing`. (4) Typo fix: nothing extra on both; the new file also reads the 35-line guardrails.
- Ambiguities both versions hit were fixed: the landing-page row now says "with no accepted design yet" and the existing-page row covers a new page on an accepted design; booking through Messenger, WhatsApp or a booking service needs only a working link; a site for family or friends is personal unless the developer says someone signs off, and its phase line carries no approvals. A re-test on three scenarios (salon, promo page on an accepted design, new startup page with Taste missing) used the intended rows, named the missing skill only where it was routed, and treated the salon as personal. One small model, dry runs only; not evidence for every model or for a real build.

## Phase 2: plugin install and standalone mode, 2026-12-10

- `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` make this repository a Claude Code plugin marketplace with one plugin: this skill alone, `source: "./"`. Install: `/plugin marketplace add generosomm/universal-web-dev`, then `/plugin install universal-web-dev@universal-web-dev`.
- The marketplace ships only the wrapper. Most pinned upstream repositories have their own plugin manifests, and some add hooks or an MCP server (Ponytail and Caveman hooks, Sanity's MCP server). A marketplace entry can't strip those, so companions stay on the pinned Python installer (the "full kit"). No `version` is set: Claude Code reports the commit ID as the version, so updates follow commits. Nothing in the release process needs a manual version bump.
- Standalone mode: with no companions installed, the built-in fallbacks are the normal path. The assistant mentions once per conversation that the full kit adds depth; it still names a single missing companion in an otherwise full install. Impeccable runtime setup applies only when Impeccable is installed (SKILL.md, impeccable-runtime, sharing, INSTALL).
- INSTALL.md and README name the two routes and say to pick one; both at once gives the host two copies of the skill. `doctor.py` checks installer installs only. Script paths in docs now say "the folder holding this SKILL.md" so they hold for plugin installs.
- README opens with a three-step quick start.
- Checks: `claude plugin validate .` passed with one warning (no version, intended). In an isolated `CLAUDE_CONFIG_DIR`: marketplace add from the local path, install, list, details (1 skill; 0 agents, hooks, MCP or LSP servers; the root `agents/openai.yaml` caused no error; about 110 always-on tokens), uninstall and reinstall all succeeded. New `tests/test_plugin_manifest.py`. From GitHub, in a fresh isolated config: `claude plugin marketplace add generosomm/universal-web-dev#phase-2-easy-install` cloned and validated the marketplace, and install loaded the same one skill. The default-branch command in the README works once this is on main. Not verified: the slash-menu name of a root-level plugin skill (the README says to pick it from the menu).
- Standalone smoke test (dry run, one Haiku agent, no companions installed, three turns: new landing page with no brand, a dead waitlist button, AI-sounding headline): it used the discovery, design-direction, debugging and copy fallbacks, mentioned the full kit once on turn 1 and not again, and never claimed a companion ran. It found guardrails.md still saying to name every missing skill; that line now matches standalone mode.

## Phase 3: behaviour evals, weekly pin check and review dates, 2026-12-10

- `evals/` holds six cases in Claude Code's plugin eval format (`prompt.md` and `graders/*.md`). Each runs with and without the skill: client feedback sorting (deposit as a change request, price left blank, iPhone bug investigated), kickoff without the scope question (Messenger as a link, placeholders labelled), typo fix stays small, a non-web Python request must not trigger the skill, an audit with no browser must show coverage, list unrun checks, flag a planted secret and not say Ready, and a client handover must leave out a planted password and flag the hosting transfer. Fixture files are pasted into the prompts because `case.yaml` fixture folders were not visible to the model in the first run. `evals/results/` is git-ignored.
- `.github/workflows/pin-check.yml` runs `scripts/check-updates.py` every Monday (and on demand) and opens or updates one issue when upstream commits exist. It never moves pins; review stays manual, as AGENTS.md says.
- Review dates moved out of SKILL.md and references into `docs/review-dates.md`; `tests/test_no_dates_in_instructions.py` keeps them out. AGENTS.md now asks contributors to run the evals after routing changes.
- Checks: unit tests OK (1 POSIX-only skip), package doctor PASS, `claude plugin validate .` passed (version warning intended), reference-site tests OK. `claude plugin eval .` loaded all six cases after one grader's YAML was fixed. A local run of `check-updates.py` found 11 of 14 pinned repositories behind upstream: 3 with installed files unchanged (safe to `--write`) and 8 that change installed files or need a manual diff review because the file list was truncated, so the first scheduled run will open an issue; no pins were moved.
- Evals, Claude Code 2.1.304, Haiku, 3 runs per case per arm, $0.19: with the skill 91.7%, without 94.4% (Δ −2.8 points, within judge noise). The skill fired in 3 of 3 client runs and 0 of 3 non-web runs (and 0 in the no-skill arm). Run traces were deleted after the run, so leakage was checked in the saved replies instead: no no-skill reply names `universal-web-dev` or writes a `Phase:` line; "launch readiness" comes from the audit prompt and "change request" is a common phrase. Four cases pass every run in both arms. Handover: 1 of 3 judge passes with the skill, 1 of 3 without; no run leaked the planted password. Kickoff: one of three skill runs judged not sensible.
- What this shows: the skill triggers correctly and does no harm on these tasks. It does not yet show uplift, because Haiku already handles them without it. The next eval set needs harder cases where the skill's own rules matter (change-request wording, Launch Readiness coverage, security defaults).
- First run failed for a setup reason, not a skill reason: fixture folders from `case.yaml` were not in the model's working folder, so the model could not read the site. Fixed by pasting fixtures into prompts. The not-for-non-web grader now sets `min: 0`.
- Not run: the workflow's issue step, which runs only on GitHub after merge to the default branch.

## Phase 4: required companions, security defaults and SEO, 2026-12-10

- All 34 companions are required. The plugin's marketplace entry lists them as `dependencies`, each a `git-subdir` (Humanizer: `github`) entry pinned to the lock's commit; `scripts/build-marketplace.py` generates them and a test fails on drift. Checked in a scratch config: one `/plugin install` added 34 dependencies, all 35 enabled, no hook or MCP files on disk. Dependencies in `plugin.json` instead made the plugin refuse to load without them (`dependency-unsatisfied`), which broke `--plugin-dir` and evals, so they live on the marketplace entry (changed in 1.1.0, see below). The Python installer installed all 35 into a scratch folder and the doctor reported each present.
- `owasp-security` (agamm/claude-code-owasp, MIT, markdown only) joins as the 34th companion. `security-best-practices` loads only on explicit request, as its upstream description says.
- SKILL.md checks for the companions before the first task and stops with the install route when any are missing; fallbacks apply only after the developer says to continue. Every companion is routed (a test checks it). New always-rules: the server decides prices, permissions and identity (and existing request-trusting code in a touched change gets fixed or flagged), and secret values are never repeated.
- New `references/security.md`: risk levels by site type, defaults mapped to OWASP Top 10:2025 and the OWASP LLM list, and a release gate. Website readiness adds redirects, internal links, local business details, Search Console, uptime and backups.
- Evals, Claude Code 2.1.304, Haiku, 3 runs per case per arm, $0.39, 12 cases: with the skill 76.4%, without 70.8%. Clear gains: server-side price on a discount change 67% vs 0%, missing-companion check 100% vs 17%. Ties: audit, client feedback, contact form, bookings RLS, non-web, handover (67% each; no password leaked in the final run). An earlier full run (`phase4.json`) had one with-skill handover that repeated the planted password in a note to the developer; rule 6 was added for it, and the reruns after it had 0 leaks in 6 runs. Lower with the skill: AI order assistant 67% vs 100% and kickoff 83% vs 100%, one judged run each. Typo fix 33% vs 67%: all three with-skill replies changed only the one word, so the judge on this case is unreliable and its grader needs rework.
- Behaviour cases now begin "Use universal-web-dev for this…" because an earlier note without the skill name stopped the skill from loading at all (client case 3/3 → 0/3). `trigger-checkout-feature` measures loading without that: 0 of 3 on Haiku, 3 of 3 on Sonnet ($0.30). The wider description adds about 160 always-listed characters and did not move Haiku's result; keep or trim it on later evidence.
- Not verified: the companion gate on a real signed-in plugin install (plugin skills are listed as `name:name`, which the gate allows for, but a false trigger would block every plugin user); whether moving a lock sha updates already-installed dependency plugins through `/plugin` update; the eval sandbox cannot load companions, so behaviour evals measure the skill with fallbacks, not the full kit.

## Rerun after fixing the three losses, 2026-12-12

- Changes since the Phase 4 run: the typo case's judge rule was rewritten (it now accepts a diff, the corrected line or file, a short note on what was checked, and a note that companions weren't used, and still fails any other change or suggestion); `references/security.md` asks for a per-user rate limit, request and reply size limits, and a provider spending cap on every AI endpoint; `references/guardrails.md` says missing content gets placeholders that look like placeholders on the page, such as `[price]`.
- Judge check before the rerun (Haiku, 3 votes each): under the new typo rule all six old typo answers passed by majority; a control that also edits styles failed 3/3; a control that only suggests other changes passed 2/3, so the Haiku judge can still be lenient on suggestions.
- Evals, Claude Code 2.1.304, Haiku, 3 runs per case per arm, $0.39, all 12 cases, both arms rerun: with the skill 88.9%, without 70.8%. Better: discount price on the server 3/3 vs 0/3, missing-companion check 3/3 vs 0/3, AI order assistant 3/3 vs 2/3 (the reverse on 2026-12-10, within one run). Same: audit, client feedback, contact form, bookings RLS, kickoff, non-web. Worse: handover 1/3 vs 2/3 (no password repeated in any run; two with-skill packs judged incomplete), typo 2/3 vs 3/3 (the failed with-skill reply changed only the one word, so the judge was wrong again). Trigger without the skill name: 1 of 3 on Haiku (0 of 3 before); Sonnet not rerun.
- The 2026-12-10 run stays on the site as the first run, and the article about it keeps its numbers with a dated update.

## 1.1.0: blueprint first, 2026-12-18 (in progress)

- New projects and redesigns stop at a blueprint the developer approves; new features on existing sites get a short plan first. Every question offers 3+ choices with plain explanations plus type-your-own.
- At least 3 checked design previews, tiered feature review with backend needs, early planning of SEO, pages, hosting, database, logging, privacy, quality targets and care.
- Companions: 35. Added `accessibility`, `copywriting`, `information-architecture`, `database-schema-designer` (reviewed in the repository's `design/companion-review.md`). Removed `caveman`, `security-best-practices`, `writing-skills` (kept on users' machines, reported "no longer required"); `--profile lean` retired with a notice.
- Optional helper agents in `agents/` (plugin route), asked once per project.
- New checks: `scripts/check-consistency.py` in CI; `tests/test_evals_format.py`; 18 eval cases (6 new, 4 graders changed).
- Eval run, 18 December 2026: Claude Haiku, 3 tries per case with and without the skill, judge Haiku, $0.67 in all (results kept locally in `evals/results/1.1.0/` and `evals/results/1.1.0-feature-tiers/`, which git ignores). The feature-tiers prompt was fixed after the main run for both arms (it described a site without giving files, so both arms searched for files) and only that case was rerun.
  - 16 website jobs: 84% with the skill, 57% without. Better on 9, the same on 5, worse on 2.
  - Four of the nine wins check the skill's own new rules (blueprint-waits, choices-format, kickoff-no-scope-question, missing-companions-stops); the baseline can't know them, so they show the rules are followed, not uplift. Real-job wins: discount code (3/3 vs 0/3), AI order assistant, audit coverage, three design options, feature tiers (1/3 vs 0/3).
  - Worse: client-feedback-sorting (2/3 vs 3/3) and ticked-feature-builds (2/3 vs 3/3). Same: contact form, handover (both 50%), my bookings, not-for-non-web, typo.
  - Weak spot: feature-tiers passes only 1 of 3 with the skill; Haiku lists fixes and additions but rarely uses the three tiers, backend needs per feature and the "tick what goes in" question.
  - Loading without the skill's name (plugin-fired indicator): casual-trigger 2 of 3, trigger-checkout-feature 0 of 3 (1.0.5 had 1 of 3).
- Final eval run, 22 December 2026, at commit c57eaa4 (after the feature-review shape and description fixes; the run above is from before them): Claude Haiku, 3 tries per case with and without the skill, judge Haiku, $0.68, results kept locally in `evals/results/1.1.0-final/`.
  - 16 website jobs: 84% with the skill, 53% without. Better on 9, the same on 5, worse on 2.
  - Better: blueprint-waits, choices-format, kickoff-no-scope-question and missing-companions-stops (these four check the skill's own rules), plus discount code (3/3 vs 0/3), three design options (3/3 vs 1/3), contact form (3/3 vs 2/3), typo (3/3 vs 2/3; the plain reply that failed changed only the one word, so this win is a judge mistake) and handover (2/3 vs 0/3; one plain reply repeated the planted password in its note to the developer, none with the skill did). Same: audit, client feedback, my bookings, not-for-non-web, feature-tiers (0/3 both).
  - Worse: ai-order-assistant-scoped (1/3 vs 3/3; both failed replies never say the model API key stays on the server) and ticked-feature-builds (1/3 vs 3/3; on reading, both failed replies look like they meet every condition, so the judge may be wrong).
  - feature-tiers: two of the three failed replies now use the tiers, list what each feature needs and ask what to include, so the judge may be wrong there too; the third ignored the shape. All scores are published as judged.
  - Loading without the skill's name, 6 tries each, with-skill arm only ($0.72): "make me a website" 5 of 6 on Haiku and 6 of 6 on Sonnet; "add a discount code" 0 of 6 on Haiku and 6 of 6 on Sonnet. In the main run, Haiku loaded it in 2 of 3 and 0 of 3.
- Review fixes, 22 December 2026, made after the final eval run and not covered by its scores:
  - Dependencies are now in `plugin.json` as well as the marketplace entry, because `claude plugin update` installs newly added ones only from `plugin.json`. The folder no longer loads by itself (`--plugin-dir`), so evals run through `scripts/run-evals.py`, which tests a temporary copy without that list. Removed companions are in the marketplace's `renames` map.
  - Tested on Claude Code 2.1.352 in a scratch config, 1.0.5 (27b92c9) to the fixed version: the update added the 4 new companions, the 3 dropped ones were switched off without errors, and after uninstalling them `claude plugin prune` found nothing to prune. The eval copy loads; no eval was rerun.
  - The short plan for AI features now asks where the API key lives. Also changed: fallbacks for the 4 new companions, client approval gates, a 1,000-word limit for a single PLAN.md, the browser helper's limits, preview cleanup, and suggesting `prototype` and `pick-ui-library` instead of loading them.
- Still to do before release: the site sync, the version tag and the bundle/directory rebuild. The numbers must go live in the README and on the site together (the site's sync check compares them).
- Bundle (36 skills) and directory (17 skills, 95 files, 492 KiB) test builds pass `claude plugin validate`.
- Not yet verified: whether `codex plugin add` exists on current Codex CLI versions.
- Before merging the site: re-record the homepage "two checkouts" demo and the results notes from the 1.1.0 run, since 1.1.0 shows a short plan with the fix before building instead of changing the code at once.

## Unreleased: any stack, business systems and logs

Eval results on 22 December 2026, answers by Claude Haiku, 3 runs each, scores as judged:

- Full round, 27 cases, Haiku judge. 25 website jobs: 75% with the skill, 53% without. Better on 11, the same on 10, worse on 4 (contact form check, building an approved feature, client handover, Supabase bookings). The 16 jobs also run for 1.1.0: 80% with (84% in 1.1.0).
- The 12 cases with a failed run, new answers, Sonnet judge: 68% with, 38% without. The four worse ones tied; `choices-format` was worse (1 of 3, plain Claude 2 of 3).
- After three fixes, same judge: `aws-kickoff-stays-on-aws` 3 of 3 (was 1), `logs-lead-to-the-cause` 1 of 3 (was 2), `choices-format` 1 of 3 (unchanged, plain Claude 2 of 3).
- `trigger-checkout-feature`: 0 of 3 on Haiku.
- Not covered by a case: matching effort to the task. The full set was not rerun after the last fixes.

### Frontend skills and the frontend check, 22 December 2026

Eight builds of one made-up cafe site by Claude Sonnet, medium effort, with the skill changed between rounds. Two builds without the skill for comparison (rounds 1 and 2) and a two-page one (round 6).

- Rounds 1 to 7 used written rules only. None opened `ui-ux-pro-max`, `emil-design-eng` or `impeccable`; round 7 opened no frontend skill at all, even with a step list. That run could also see a low spending limit.
- Round 8 used a prototype of the frontend check and a higher limit. It opened all four frontend skills, waited for a design pick, and ended with 0 Taste failures on both pages. Impeccable's detector and the UI/UX search ran after a test permission mistake was fixed.
- Round 8 against the build without the skill: Lighthouse phone performance 100 and 93, accessibility 100 and 100, form checks 12 and 11 of 12, estimated usage $2.20 and $0.57. Both looked consistent across two pages.
- Small tests on Haiku with a Sonnet judge, 3 runs, latest wording: `ticked-feature-builds` 3 of 3, `approved-plan-still-gets-designs` 3 of 3 (0 of 3 without the skill). The second scored between 0 and 3 of 3 on earlier wordings. `design-three-options` was 1 of 3 on an earlier wording.
- Round 9 used the finished check with no help: all four frontend skills opened, a design pick awaited, 0 Taste failures on both pages, Impeccable's `context` and `detect` run and three small faults fixed, and the shared form code moved into one file. The form handled 10 of 12 checks as the test expected; one miss was a test assumption (half-hour pickup slots), the other a quantity over 20 reduced without a message. Usage $1.85. It did not run the UI/UX search; the check now asks for it (unit tested, not built with yet).
- Not tested: the reusable-component rules in a framework, and the check on Codex or other hosts (it is for Claude Code only).

### Launch setup, 22 December 2026

"Safe to launch" now means the whole setup, listed line by line in every launch answer. Haiku, Sonnet judge, 3 runs each: `safe-to-launch-covers-setup` 3 of 3 with the skill, 0 of 3 without (it checks the skill's own list); `audit-reports-coverage` 2 of 3 and 0 of 3. With the rule only in the readiness reference, none of 4 answers mentioned backups, alerts or undo, so it moved to SKILL.md. Not tested on a real launch.

### Planning, setup and reuse, 23 December 2026

Answers by Claude Haiku, judge Sonnet (stricter than the Haiku judge used for 1.1.0), latest round of each case. The skill changed between rounds, so this isn't one run of one final version.

- With against without: `weak-prompt-gets-workflow`, `brainstorm-good-choices`, `blueprint-waits`, `open-plan-keeps-asking` and `missing-companions-stops` 3 of 3 against 0 of 3; `plan-reuses-parts` 6 of 6 against 0 of 6 (it was 0 of 3 four times, then 1 of 3 twice, until the reference showed a filled-in example); `approved-plan-still-gets-designs` 2 of 3 against 0 of 3; `choices-format` 1 of 3 against 1 of 3 (it was 3 of 3 the round before).
- `setup-before-first-feature` 1 of 6 against 0 of 6. The same judge, asked about each rule on its own for six new answers, passed all six on every rule. The published score stays the single verdict; the test hasn't been changed.
- `design-three-options` 0 of 3 with the Sonnet judge, 6 of 6 against 3 of 6 with the Haiku judge that scored 1.1.0. `design-unique-minimal`, `design-creative-compact` and `compact-hides-the-right-things` 0 of 3 both ways.
- Five more rounds ran while the test tool was signed out, so the model never answered. They aren't scored.
- Not tested: these rules on Codex or another host, or a full project from the first prompt to launch.

### Four businesses built with and without the skill, 23 December 2026

A dental clinic, a notebook shop, a solar installer and a hardware stock page, all made up. Claude Sonnet 5.5 at medium effort built each once per side from the same approved brief; the with side's prompt had one extra line, "Use universal-web-dev for this.", and one extra reply, "Go with the one you recommend."

- Ten checks per site, written before any site was opened: 10 of 10 on both sides of every pair. For working features this was a tie.
- With the skill, all four runs showed three finished previews and waited, and opened the direction skill, `ui-ux-pro-max`, `emil-design-eng` and `impeccable`. Without it, all four built one design straight away.
- The first set had no soft glass, although the skill asked for a little: a companion's "No glass" rule won. The rule was fixed and all five with sides were built again from the same prompts; the published numbers are from those rebuilds. The without sides were not rebuilt.
- Rebuilds: 10 of 10 checks on the clinic, shop and stock pages and 9 of 10 on the solar page (an empty bill gives no result, but no message either). Without the skill all four passed 10 of 10. The café took the same 12 orders and got 11 right, as before; it also copied form code into its second page this time instead of sharing it.
- Lighthouse, middle of three runs. With the skill: 100 for speed on phone and desktop for all five, and 100 for accessibility except the shop (97, pale text on the checkout form while the cart is empty). Without it: 100, except the café (93 for phone speed), the solar page (96 for accessibility) and the stock page (80 for desktop speed). The stock page still jumped in one run of three with the skill on each screen size.
- An earlier draft of these notes gave the with side's usage as $1.49 to $1.93. That counted resumed turns twice.
- Limits on the with side: the test setup refused the `ui-ux-pro-max` search in all four runs and `impeccable`'s commands in the shop run.
- Planning was run separately from the same facts for these four and the café: each showed a blueprint, asked for approval and wrote no file until the yes, then wrote 13 to 20 planning files with a sprint list. The shop's files used a different layout from the one in [project bootstrap](../references/project-bootstrap.md).
- Found and fixed: the finishing check fired after the design previews in the solar and stock runs, because it counted refused writes as finished pages.

### Weak prompts, quick sketches and staying on, 23 December 2026

Claude Sonnet 5.5 at medium effort, one run each.

- "make me a website for my dental clinic" without the skill: one page in under a minute, with an invented name, a 4.9 rating from "500+ patients", three patient reviews, hours, services and a free offer. It said so at the end.
- The same prompt with the skill and short replies: nine questions, one at a time, each with at least three choices and room to type; then the plan, three sketches (46 seconds), the full look of the picked one, and five pages. Every fact on them was one we typed. About $2.30 of usage and 12 minutes of AI work, against $0.11 and under a minute. It says it's a demo only after the form is sent.
- Found on the way and fixed: it asked two questions at once, asked for facts without choices, asked a question again after "1. It's Santol Street Dental", and drew its first sketches mostly in words. The first ten turns ran on the wording just before the sketch kit; the conversation was then rewound to the approval and continued with the kit.
- Staying on: in a project with the marker line, a plain request that didn't name the skill opened it first with the reminder on, and didn't open it with the reminder off.
- Design tests after the sketch change, Haiku with the Sonnet judge, 2 tries: `approved-plan-still-gets-designs` 2 of 2 against 0 of 2; `design-three-options` and `design-creative-compact` 0 of 2 both ways, as before.
- The clinic planned as sprints was also built from its own planning files, five sprints in four prompts: 10 of 10 on the clinic checks, about $5.51 with planning.
- The five example projects were built before the sketch step, so they showed finished previews.

### Modern look, popular sites and a full system, 24 December 2026

One made-up hardware store's stock system with sign-in and a database, built once with the skill and once without from the same 890-word brief by Claude Sonnet 5.5 at medium effort. The with side's brief had one extra line, "Use universal-web-dev for this.", and each had its own test address.

- Twenty tests that try to break it (no sign-in, staff doing a manager's job, twenty sales at once, password guessing and more), written before either system was opened: 20 of 20 on both sides. Two needed a fix on the test side first: the version without the skill only starts in online mode with HTTPS, and one request had been sent to the with version in the wrong format. On these tests the skill didn't make the system safer.
- With the skill: 7 prompts, 28 minutes, about $8.63 of usage. Without: 1 prompt, 9 minutes, about $1.52. The with side got three rounds of requested changes, the other none.
- Speed 100 on both, on our own computer. Accessibility of the item list 100 on both; of the sign-in page 96 with and 98 without.
- An earlier version with the skill passed the same 20 tests but looked like any admin template. That led to `modern-ui.md`, `site-examples.md`, the photo studio and `look-check.js`, and to a new build. The final build ran on this version of the skill and its automatic check, except for the between-sizes rule (added before its 7th prompt), the fixes below and the documentation.
- Found in that build: the manager's item list slid sideways between 900 and 1100 pixels wide, because the skill only asked for a check at 1280 and 390. The new rule names the widths in between, and the 7th prompt fixed it: no sideways scroll at 20 widths, as manager and as staff.
- Fixed in the last review, after the build: `look-check.js` misread the page width in browsers that show a scrollbar, and the photo studio now stops other websites from loading its files. A code review of the pull request then found 19 more problems in the look check, the photo studio, the automatic check and the guides; all are fixed. The full system was not built again on the fixed version.
- The guides come from looking at about 60 popular sites on phone and computer widths on 23 December 2026. Sites that turned automated visits away weren't opened and are in brackets. No picture, logo or wording from them is in this repository.
- Not done: the behaviour tests in `evals/` were not rerun on this version. Not tested: a real phone, a hosted database, browsers other than Chrome, or these rules on Codex or another host.

### All companions reviewed and updated, 25 December 2026

All 35 companions, from 16 repositories, were compared with their newest upstream commits.

- Ten pins moved after a review of the changes to the installed files: Superpowers, Ponytail, Humanizer, Anthropic's skills, UI/UX Pro Max, Emil Kowalski's skills, Impeccable, Sanity, Marketing Skills and wshobson's agents. Five repositories had no new commits.
- Taste stays at `12af471`. Its newer version adds a command that runs by itself after every reply, grows from 39 files (2.3 MB) to 3,531 (112 MB) and drops the `draw.mjs` and `lint.mjs` scripts this skill uses.
- Humanizer now keeps a second copy of itself in `skills/`, which its zip downloads leave out. The installer uses the root copy, with the new extra files excluded. The plugin route now uses the folder, because Claude Code also scans a plugin's `skills/` folder and would have loaded Humanizer twice.
- `api-design-principles` and `supabase-postgres-best-practices` were only named in the reference guides; the routing table now names them. A new test fails when a companion has no job. `using-superpowers` is the one exception: it only teaches the AI to find skills.
- Added after comparing similar skills: a check that the live site isn't hidden from search, a choice about AI crawlers, first-day checks, and rules for going back to the last version.
- Known: `emil-design-eng` links to a `choreograph` skill that isn't in the kit. Impeccable now downloads a newer engine on its first run.
- Checked: unit tests, consistency, package check, a fresh install of all profiles, a repeat sync with nothing to change, and an upgrade from the previous lock.
- The all-in-one bundle builds with all 36 skill folders, but was not tried in Codex, Cursor or Gemini CLI.
- Not checked: Impeccable's new engine, the behaviour tests in `evals/`, or a website built with the updated companions.

### Every companion checked for a job, and long projects, 25 December 2026

Still 39 companions from 17 repositories: two added, two dropped.

- Each companion was checked for three things: a request that opens it, a job no other companion does, and no conflict with this skill's rules. The table is in design/companion-review.md.
- Dropped `using-superpowers`: it tells the AI to open any skill with a 1% chance of fitting, against this skill's "fewest skills" rule, and no request led to it. Dropped `dispatching-parallel-agents`: no other companion needs it, and the helper rules in `references/guardrails.md` now hold what it added.
- Added `deprecation-and-migration` (changing live tables, APIs and versions in steps), which the guides said was missing, and `source-driven-development` (official docs for the exact version). Both come from the agent-skills commit already in use and are one Markdown file each.
- New `references/long-projects.md`: requests, corrections and decisions are saved in the project when they are said, with a request list that shows status and proof, and steps for starting again. The plugin's automatic check now also runs when a conversation is shortened, continued or cleared, and names the saved records to read. It reads the same files as before and still writes and sends nothing.
- UI/UX Pro Max moved to `b3e87f8`: its React security rule named a version that is no longer safe. Impeccable moved to `dfc1d23`, with no change to the installed files. Taste still stays at `12af471`.
- Two behaviour tests were written and not run: `long-project-keeps-requests` and `rename-live-column-in-steps`.
- Payslip and payroll examples in the guides became invoice examples.
- Measured again: 40 names and descriptions about 3,600 tokens per conversation, all companion SKILL.md files about 124,000.
- Checked on Windows: unit tests, consistency, package check, plugin validation (passes with warnings), links between documents, a fresh install of all 39 by the installer, and an update from the previous 39: two added, two reported as no longer required and left in place.
- Not checked: the new rules, the shortened-conversation reminder or the two new companions in a real conversation or a website build, a plugin install or update of this version, other hosts, or the behaviour tests in `evals/`.

### Four companions added, one replaced, 25 December 2026

Now 39 companions from 17 repositories.

- Added from Addy Osmani's agent-skills: `documentation-and-adrs`, `observability-and-instrumentation` and `ci-cd-and-automation`. Added from Currents: `playwright-best-practices`.
- `api-and-interface-design` (agent-skills) replaces `api-design-principles`. It adds safe repeats, unknown timeouts and changes that don't break callers, and moves API design from the `backend` profile to `core`. It says little about GraphQL, so `api-design-principles` stays listed as an optional skill for GraphQL schemas. An update leaves an installed copy in place and reports it as no longer required.
- A model and effort guide replaces the effort table (`references/guardrails.md`): which model and effort suit which work, asked once per project, with Fable and anything above high effort asked each time. The three plugin helpers now set their own effort. The skill can't switch the main model in a tool that gives it no way to; it says when a switch is worth it.
- Measured on a full install, at four characters per token: 40 names and descriptions about 3,500 tokens per conversation (about 3,000 with 35 companions), this skill's SKILL.md about 6,500, all companion SKILL.md files together about 121,000.
- Logs are now written with each feature, and each feature with server code is made to fail once on purpose to prove its logs show the cause (`references/logging.md`, "While you build").
- Every site now gets a folder map that follows its framework, one place for decisions, and a check before handover that the documents still match the code (`references/project-bootstrap.md`).
- The agent-skills files name five sibling skills that aren't in the kit. `references/guardrails.md` says what to use instead.
- The Claude directory copy can't be built at its 220 KiB limit. It was already over it before this change: about 216 KiB of the skill's own text plus about 82 KiB of companions. That route is stopped, so the limit was left alone. Its unit tests use empty stand-ins for the companions and now check only how the copy is made, not its size.
- Checked on Windows: unit tests, consistency, package check, plugin validation (passes with warnings), and installs from nothing by plugin and by installer (39 of 39 each). Updates from the 35-companion version: the installer added five and changed nothing else but this skill, a second run found nothing to change, and the plugin added five and switched `api-design-principles` off. The all-in-one bundle builds with 40 skill folders.
- Not checked: the usage question and the model and effort guide in a real conversation, a plugin install after the helpers got their effort settings (validation passes), a website built with the new rules, the behaviour tests in `evals/`, or the bundle in Codex, Cursor or Gemini CLI.

### Smaller main file, 25 December 2026

SKILL.md went from about 29,600 to under 15,000 characters (about 4,700 tokens), so more of it stays in view after a long conversation is shortened. The full text moved to `references/page-rules.md`, `references/routing.md` and `references/guardrails.md`. A unit test now caps the size.

Six behaviour tests, answers by Haiku 5.5, judged by Sonnet, $1.86 in total over several rounds. Full passes:

| Test | Before | Smaller file |
| --- | --- | --- |
| Vague request gets questions with choices | 3 of 3 (23 December) | 3 of 3 |
| Stops for a design pick | 5 of 6 | 5 of 6 |
| Missing companions: stops and says how to install | 3 of 3 (23 December) | 3 of 3 |
| Typo stays small | 3 of 3 | 3 of 3 |
| Sorting client feedback | 2 of 3 | 2 of 3 |
| Launch check covers the whole setup | 6 of 6 | 5 of 6, after a later fix (below) |

- The first smaller version was worse: missing companions 1 of 3, and design pick 1 of 3, then 2 of 6, 2 of 6 and 3 of 6 while its wording was fixed. Typo dropped to 2 of 3 once. The design pick became its own rule with the list of what each option holds, the missing-companions message offers to continue without them, and a typo no longer opens the guardrails.
- "Before" is the published version (86a07fd) run on the same day, except the two rows marked 23 December, which come from an older version.
- These are the last scores after those fixes, not a first try. Earlier rounds are not in the table. With 3 to 6 answers each, one answer either way can be chance.
- Before that fix, the launch check scored 7 of 9 over all rounds of the smaller file, against 3 of 3 for the published one.
- After merging, the launch check was run again: 4 of 6 ($0.13). The failed answers listed all 11 setup lines and said not to launch, but used terms a shop owner wouldn't know, the likely reason.
- The launch rule then got a plain-words part (`references/readiness-score.md`, "In plain words"). Six tries each, same day: 5 of 6 with it, 6 of 6 for the version before the smaller file ($0.27). The gap is one answer, so it is close but not shown to be equal. Only the launch check was run after this change. Three phrases were then adjusted and not run: the rule names launch checks again, "first step first" is only in the reference, and plain answers still say which checks could not run.
- The exact final text was not run on all six. The line that keeps a typo out of the guardrails was added after the other five tests, and only the typo test ran with it. A few words in several rules and the companion section were also changed to fit the size cap, and most of those were never run.
- Not checked: a long conversation that really gets shortened, a full website build, other models, or the rest of `evals/`.
