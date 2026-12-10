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

Managed receipts bind the installed source identity and content digest. Sync should perform no network for unchanged sources, update changed reviewed pins only for intact managed folders, preserve unmanaged/modified folders, and retain existing backup/rollback behavior. Older installs without receipts require an explicit replacement choice before managed updates apply. Upstream HEAD is never selected during ordinary installation.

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
- Checks: `claude plugin validate .` passed with one warning (no version, intended). In an isolated `CLAUDE_CONFIG_DIR`: marketplace add from the local path, install, list, details (1 skill; 0 agents, hooks, MCP or LSP servers; the root `agents/openai.yaml` caused no error; about 110 always-on tokens), uninstall and reinstall all succeeded. New `tests/test_plugin_manifest.py`. Not verified: adding the marketplace from GitHub before this branch is merged, and the slash-menu name of a root-level plugin skill (the README says to pick it from the menu).
- Standalone smoke test (dry run, one Haiku agent, no companions installed, three turns: new landing page with no brand, a dead waitlist button, AI-sounding headline): it used the discovery, design-direction, debugging and copy fallbacks, mentioned the full kit once on turn 1 and not again, and never claimed a companion ran. It found guardrails.md still saying to name every missing skill; that line now matches standalone mode.
