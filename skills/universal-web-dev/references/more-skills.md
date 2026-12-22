# More skills

Read this only when a task needs something the routing table doesn't cover. Nothing here is installed by Universal Web Dev. Name an entry with its license, link and what it runs, then carry on without it. Adding one is the developer's own step: never add it or run a command for it. Review dates are in [review dates](https://github.com/generosomm/universal-web-dev/blob/main/docs/review-dates.md).

## Vetted, not installed

Former companions, no longer installed by Universal Web Dev and not pinned:

| Need | Skill | License | Name |
| --- | --- | --- | --- |
| Very short replies, when asked | [caveman](https://github.com/JuliusBrussee/caveman) | Apache-2.0, with retained MIT notices | `caveman` |
| A language-specific security review in Python, JavaScript, TypeScript or Go, when explicitly asked | [security-best-practices](https://github.com/openai/skills) | Apache-2.0 for its folder | `security-best-practices` |
| A project skill for one site, such as how a client updates the menu | [writing-skills](https://github.com/obra/superpowers) | MIT | `writing-skills` |

Other vetted skills:


| Need | Skill | License | Good to know |
| --- | --- | --- | --- |
| Diagrams for docs or case studies: architecture, flows, data models | [diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT | About 6 MB, with a long description every session loads. Its Python scripts run only when asked |
| A second copy pass, or a detect-only review | [no-ai-slop](https://github.com/petergyang/no-ai-slop) | MIT | Same job as the installed `humanizer`; keep one |
| A different website design direction | [Hallmark](https://github.com/Nutlope/hallmark) | MIT | Alternative to the existing director, never another simultaneous layer. Render checks need Node 18+, Chrome/Chromium and a resolvable local/global `puppeteer-core` (or its documented configured path). |
| A demo GIF of the site for a README | [demo-gif](https://github.com/conorbronsdon/demo-gif-skill) | MIT | In maintenance mode. Needs vhs, ffmpeg or Playwright; it commits the GIF and edits the README |
| A UI finish gate grounded in real product screens | [anti-ui-slop](https://github.com/uizze/uizze) | Apache-2.0, with MIT notices | Its playbooks are derived from the installed `impeccable`, and its description matches almost every UI task. Use it instead of Impeccable's final review, never both. Its hosted reference library is optional and partly paid |

## Additional on-demand capabilities

These extend capability without increasing the installed core catalog. Star counts and marketplace descriptions are not validation.

| Need | Source and license | Route and limits |
| --- | --- | --- |
| GSAP animation in a project using or explicitly choosing GSAP | [Official GSAP skills](https://github.com/greensock/gsap-skills), MIT skill instructions | Best new specialist: select `gsap-core` and only the relevant React, timeline, ScrollTrigger or plugin module. Do not load all eight. Check GSAP runtime terms separately; animation cleanup, reduced motion and performance still need testing |
| Design-reference research | [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md), MIT collection | Read one relevant analysis for layout/type principles, not the whole library. Adapt to this business; do not copy a brand's identity or assume all linked assets are licensed |
| Structured design tokens, lint/export | [Google DESIGN.md](https://github.com/google-labs-code/design.md), Apache-2.0 | Optional alpha format and Node tooling, not a universal skill pack. Preserve existing DESIGN.md; adopt only when useful. Token/contrast lint does not prove rendered accessibility |
| A separate design workspace | [OpenDesign](https://github.com/nexu-io/open-design), Apache-2.0 | Current source includes skills and headless use, beyond its desktop UI. It has its own separate setup |
| Measured component anatomy or redline sheet | [Dimensional Drawing](https://github.com/enesozturk/dimensional-drawing), MIT | Explicit documentation request only. Browser measurement required, unknown values stay unknown. Not an automatic build review |
| Reduce excessive animation | [Emil's skills](https://github.com/emilkowalski/skills), MIT | Offer its `remove-animations` specialist if existing motion guidance is insufficient; never keep duplicate versions of existing modules |
| Cinematic video-scrub landing page | [Scroll World](https://github.com/oso95/scroll-world), MIT instructions | Explicit opt-in only: large instruction file, external media-generation accounts/paid services and ffmpeg. Clarify budget, assets, phone fallback and setup first. Video scrubbing is not a true interactive 3D app |

UI/UX Pro Max, Taste, Impeccable and Emil's core skills are already covered; React Bits, Magic UI and Canvas UI are [component sources](component-sources.md). Use the matching upstream workflow only for an applicable task and report actual verification.

## Watch list

Promising, but very new. Review the source before use.

- [deadcode](https://github.com/seanpaulforonda/deadcode) (MIT): finds unused CSS, JavaScript and imports, and deletes only after approval.
- [fullstack-audit](https://github.com/Eurie92/fullstack-audit-skill) (Apache-2.0): maps routes, components and APIs; runs a separate package.
- [agent-qa](https://github.com/vostride/agent-qa) (Functional Source License 1.1, not open source): plain-language end-to-end tests for web apps. Needs Node 24 or later and a model provider key; link to it rather than redistributing it.
