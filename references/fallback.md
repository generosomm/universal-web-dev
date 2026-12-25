# Built-in fallbacks

The companion skills are required ([INSTALL.md](../INSTALL.md)). Use these sections only after the developer has seen which companions are missing and said to continue without them. Read only the section for the missing skill. They are minimums, not replacements.

- Say once which shorter fallback stood in for which companion.
- Never claim a companion ran, and label checks a companion would have run as not run.

## Discovery and planning

Use [discovery](discovery.md) and [bootstrap](project-bootstrap.md). Reuse approved decisions, recommend defaults and keep records proportional to the project. Once the developer has chosen to continue without companions, don't raise their absence again for each task.

## Motion and component usability

Reuse native semantic controls and existing patterns. Animate only for a useful state change or the accepted visual direction. Support keyboard, focus, reduced motion and touch; measure rendering cost before adding a heavy effect. Prefer no animation to a broken or inaccessible one.

## Reviews and execution workflow

Read the existing plan/current slice, implement the smallest complete change, inspect its diff and run the relevant checks. Preserve unrelated edits. Use isolated work only when needed, respecting the host's Git rules. Do not invent an independent reviewer or spawn agents without authorization. Branch integration/publication follows the user's actual request, not a missing skill's assumed workflow.

## Design direction (`design-taste-frontend`, `frontend-design`, `impeccable`)

- Before layout, write one sentence on what makes this business different and let it choose the layout, type and palette. Reuse an accepted design or brand instead.
- Avoid the [defaults to refuse](modern-ui.md#7-defaults-to-refuse), such as a white admin template with blue pills, a cream page with serif headings, purple gradients and three icon cards. Give every item a picture and build from an app pattern that fits the job.
- One type pairing with a real scale, one accent colour used sparingly, spacing from a fixed scale, real or clearly placeholder content (never invented testimonials, numbers or logos).
- Check in a real browser at phone and desktop width: hierarchy reads in one glance, nothing overlaps or overflows, hover, focus, loading, empty and error states exist.

## Debugging (`systematic-debugging`)

Reproduce the bug, read the full error, find where good data turns bad, test one hypothesis at a time with the smallest change, and add a test that fails before the fix and passes after. After two failed fixes, stop and re-examine the assumption.

## Tests (`test-driven-development`, `verification-before-completion`)

Write the failing test for the new behaviour first, then the code. Before saying done, run the project's real test and build commands and read the output; report anything not run.

## Copy (`humanizer`)

Rewrite from the developer's own words. Cut filler, hype, "not X but Y" contrasts, one-line closers and stacked triads; keep every fact and add none.

## Page text from scratch (`copywriting`)

Say what the business does, for whom and what to do next in the first screen. One idea per section, benefits backed by supplied facts, one main action worded as what happens next ("Order a cake"). Unknown prices, reviews and numbers stay labelled placeholders.

## Pages and flow (`information-architecture`)

List the visitor's main tasks, then the fewest pages that serve them. Give each page one job, its content in order of importance and one next step. Keep the menu short, in visitors' words; use readable URLs; write the main flow step by step, including what happens on errors.

## Accessibility (`accessibility`)

Aim for WCAG 2.2 AA: semantic elements, labelled fields with errors in text, alt text, one h1 and ordered headings, visible focus, everything usable by keyboard, measured contrast (4.5:1 for text, 3:1 for large text and controls), 200% zoom and reduced motion. Automated checks find only some problems; say what wasn't tested by hand.

## Data model (`database-schema-designer`)

List the things stored and how they relate. Give each table a primary key, foreign keys, required fields and unique rules enforced by the database, and indexes for the real lookups. Store money as whole minor units or exact decimals and times with a timezone. Plan who can read or change each table, and a reversible migration with a backup before changing real data.

## Release checks (`break-ui`, `mobile-native`, `webapp-testing`)

Try the main screens with very long text, empty lists, huge numbers and other scripts. On phones, check input zoom (16px minimum font size), safe areas, sticky hover and tap targets. Walk the critical flow in a browser and read the console. Label anything checked only in emulation.

## Saved browser tests (`playwright-best-practices`)

Write one test per flow that would lose money or data: sign in, pay, book, send. Find things the way a visitor does, by label or visible text, and wait for a result, never a fixed number of seconds. Each test makes its own data and works alone. Use the provider's test mode for payments and fake replies for email. A test that sometimes fails has a cause to find, not a retry to add.

## Checks on every change (`ci-cd-and-automation`)

One file at the code host that runs the project's real commands on each change: the exact locked packages, lint, types, tests, build. Keep keys in the host's secret store and live keys out of checks. Never switch a failing check off to get a pass. Deploys and repository settings need their own yes.

## Logs (`observability-and-instrumentation`)

Follow [logs that find bugs](logging.md), starting with "While you build".

## Documents and folders (`documentation-and-adrs`)

Follow the [folder map](project-bootstrap.md#folder-map) and [true records](project-bootstrap.md#keep-records-true). Write down why, not what the code already says.

## API design (`api-and-interface-design`)

Agree on inputs, outputs and errors before writing code. Use one error format everywhere, check input where it enters the server, page every list, and add fields instead of changing them. Anything that charges, sends or saves takes a repeat key that the database enforces as unique, and a timeout counts as "unknown", not "failed".

## Changing what is already in use (`deprecation-and-migration`)

Never rename or remove in one step. Add the new column, address or version next to the old one, make the code write both, copy old records in batches, switch reading to the new one, and remove the old one in a later release once nothing uses it. Back up first, try the way back, and test old code against the new shape.

## Official docs first (`source-driven-development`)

Read the exact version from the lockfile, open the official page for the part being written, and follow it instead of memory. Name the page in the reply. If the docs and the project disagree, show both and ask. Say "unchecked" for anything not confirmed.

## Speed and search (`performance`, `core-web-vitals`, `seo-aeo-best-practices`)

Measure before changing: one throttled phone load of each main route, then fix the largest measured cost first (hero image, blocking scripts, fonts, layout shifts). For search, use the "Found and shared" items in [the readiness score](readiness-score.md#categories-and-items).

## Minimal code (`ponytail`)

Make the smallest change that fully solves the task, reuse what the project has, add no dependency or abstraction without a concrete need, and explain the change in a few lines.
