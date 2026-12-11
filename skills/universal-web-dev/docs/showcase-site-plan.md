# Showcase website plan

Phase: 1 Brief (draft for the maintainer's review; nothing is built yet)
Risk: Static page, no forms (see [security](../references/security.md#risk-level))

## Goal

One website that explains Universal Web Dev more clearly than the README, gets a first-time Claude user from "what is a skill?" to a first working prompt, and proves the skill by being built with it.

## Who it's for

1. **First-time Claude users** who have never heard of skills. They need plain words, two install commands and one first prompt to copy.
2. **Freelancers and agencies** building sites for clients. They need the client workflow, the Launch Readiness Score and the handover.
3. **Experienced Claude Code users.** They want to know what's different, what it costs in tokens, how it stays safe, and the eval results.

## Pages and sections

One long page plus a docs-style "Start here" page. Sections in order:

| Section | What it shows | Interaction |
| --- | --- | --- |
| Hero | One sentence on what it does, the install command with a copy button, a 3D object of the kit: one core with 34 companion skills around it | Drag to rotate; hovering or tapping a node names the skill and its job |
| What's a skill? | Three steps in plain words: install once, describe your site, Claude picks the right expert | Short scroll-driven sequence |
| Your first site in five prompts | A real conversation from idea to launch, using the bakery example | Step through prompts and replies |
| The lifecycle | Brief → Scope → Content → Design → Build → Review → Acceptance → Launch → Handover, and where the client approves | Scroll timeline |
| The kit | All 34 companions grouped by job, each with its source, license and pinned commit, generated from `dependencies.lock.json` at build time so it never drifts | Filter by job |
| Safe by default | Pinned sources, no upstream hooks, OWASP-based security defaults, honest checks | Static |
| Launch Readiness Score | A sample report with evidence and "not run" items, including this site's own real score | Expand a category |
| Proof | The latest eval numbers as measured, including where the skill doesn't help yet | Static table |
| FAQ and install | Both install routes, troubleshooting, token cost | Tabs |

## Design direction

- Black and white only; contrast comes from scale, weight and space, not colour. A single grey for secondary text.
- One grotesk typeface for headings and body, one monospace for commands and skill names.
- 3D: one scene in the hero, rendered as fine white lines on black, lit by the cursor. Every other section is flat and fast.
- Motion explains something (the kit assembling, the lifecycle advancing); nothing loops for decoration.
- Run `design-taste-frontend` for the direction and `impeccable` polish and audit after the build, as the skill routes. No copying of any existing site's layout or assets.

## Technical approach

- **Astro**, a static site with one interactive island for the 3D hero, so pages ship as HTML and the 3D code loads only where it's used. **Three.js** for the scene.
- The 3D loads after the first paint. A still image stands in on slow devices, without WebGL, and with reduced motion turned on.
- Budget: LCP under 2.5 s and CLS under 0.1 on a throttled mid-range phone; 3D bundle under 200 KB compressed.
- Content (the skill list, install commands, eval numbers) is read from this repository at build time.
- Hosting: GitHub Pages or Cloudflare Pages free tier, in a **separate repository**, so plugin installs of the skill don't download the website.
- No analytics or cookies at launch; revisit only with a measurement goal and the consent rules in [website readiness](../references/website-readiness.md).
- Security headers and a strict Content Security Policy from the start; the release gate in [security](../references/security.md#release-gate) applies.

## Honesty rules for the content

No invented testimonials, user counts, star ratings or rankings. Eval numbers are copied from the release checklist with their date and model. "Free" means free to install; companions keep their own licenses, linked from the kit section.

## Build order

1. Content first: final copy for every section in a plain document, reviewed by the maintainer.
2. Design direction: two or three rendered options for the hero and one content section; the maintainer picks one.
3. Static page with all sections and real content, no 3D yet. Ship-quality on phones.
4. 3D hero with fallbacks, measured against the budget.
5. Launch Readiness Score on the site itself, fixes, then publish when the maintainer says so.

## Decisions

- Domain: the maintainer's own `generosomm.dev`, on a subdomain such as `uwd.generosomm.dev` so the main domain stays free for other work. `.dev` sites require HTTPS (the domain is HSTS-preloaded), which every planned host provides.
- Repository: `universal-web-dev-site`.
- Language: English only for now.
- Still open: whether to show the current eval numbers. Recommended: yes, with the cases where the skill doesn't help yet.
