# Routing trial findings

What building this page taught about Universal Web Dev. Moved out of the [S01 record](sprints/S01.md) so the sprint record stays within its size limit.

Bugs found by the checks and fixed: an `export` in a classic script disabled every feature; a CSS rule stretched the main button over its folder; an off-screen card and a scaling photo caused horizontal scroll; tide windows across midnight read as the wrong day; one card failed contrast.

What the trial showed about Universal Web Dev:
1. Skill text read for this landing page: wrapper 5 KB, bootstrap 6 KB, readiness 6 KB, Taste 38 KB, Impeccable 12 KB (partly) + polish 7 KB + craft floor 6 KB: about 80 KB. `ponytail` and `verification-before-completion` (7 KB) are routed too but were not read in this trial. Taste is the bulk and was worth it for a new page.
2. Impeccable `critique` alone is 49 KB; `polish` (7 KB) is the right final pass unless a critique is requested.
3. `brainstorming` and `writing-plans` (20 KB together) added nothing to a fixed written brief and were not loaded.
4. Taste and Impeccable disagree on display size and entrance motion; Impeccable's own floor defers to the committed world, so the direction skill wins.
5. A skill's checking script can fail for environmental reasons; its documented fallback worked and the record says the check did not run.
