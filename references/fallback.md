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
- Avoid the generic AI page: centred hero over a soft gradient, three icon cards, purple-blue gradients, glass cards (glass is for [floating parts](design-quality.md#compact-soft-glass-a-touch-of-3d)), emoji icons, stock "trusted by" logo rows, every section the same width and rhythm.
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

## Speed and search (`performance`, `core-web-vitals`, `seo-aeo-best-practices`)

Measure before changing: one throttled phone load of each main route, then fix the largest measured cost first (hero image, blocking scripts, fonts, layout shifts). For search, use the "Found and shared" items in [the readiness score](readiness-score.md#categories-and-items).

## Minimal code (`ponytail`)

Make the smallest change that fully solves the task, reuse what the project has, add no dependency or abstraction without a concrete need, and explain the change in a few lines.
