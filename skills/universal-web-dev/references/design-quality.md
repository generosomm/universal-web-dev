# A distinctive, usable design

Use when establishing a visual direction, not for every existing-page edit. The selected direction skill supplies its technique; this file sets the outcome. Existing brand, accessibility needs and accepted design win over novelty. For a new look, read [modern, not AI-made](modern-ui.md) first: pictures lead, the interface stays quiet, and the finished look is measured against real sites.

1. Identify what is specific about the audience, content and product. Inspect a small relevant set of real category references when browsing is available. Record what to learn and what to avoid, with links; never claim research you could not do. User references can be enough. Avoid an open-ended inspiration search.
2. Choose a coherent direction: content hierarchy, typography, palette, layout rhythm, image/art treatment and purposeful interaction. Explain how these express this product. For a new direction, always show the developer [previews](#previews) to pick from, even when they delegate the look; your favourite goes first as the recommendation.
3. Implement one representative screen or section at phone and desktop widths before repeating its patterns. Reuse project tokens/components across pages. A reference guides principles, not copying another site's branding, protected assets or exact layout.
4. Review the rendered result: can a visitor identify the product, primary action and useful evidence quickly? Do imagery, copy and layout convey something specific? Is every element earning its space? Remove filler and decorative complexity that weakens the task.
5. Apply the chosen final polish pass after substantial visual work, then check contrast, keyboard/focus, reduced motion and responsive states. A source-code detector is a hint; screenshots and working interaction are necessary evidence. If no browser is available, label the visual result unverified.

Generic patterns are warning signs, not forbidden technologies. Gradients, cards, rounded corners and familiar navigation can be appropriate when justified by content and user needs. Swapping purple for green does not create art direction. Do not substitute elaborate motion, 3D or unusual fonts for usability. Do not fabricate customers, ratings, testimonials, metrics or awards. Use licensed assets, real supplied content or clearly marked draft placeholders; no unresolved placeholders in a claimed launch-ready critical path.

For a specific missing reference or token-tooling need, [more skills](more-skills.md#additional-on-demand-capabilities) includes Awesome DESIGN.md and Google's optional format/tooling. Read one relevant source; keep the project's existing design record.

Copied components must match the same tokens, accessibility and performance requirements. Consult [component sources](component-sources.md) only for an actual component need. One suitable specialist beats combining competing design engines.

## Unique, minimal, consistent

Every site gets its own idea, stays simple, and works the way people expect. The brand, the brief and the picked design come first when they ask for something else.

- **One idea for each site, taken from the business.** Write it in one sentence before drawing anything (for a ferry company: "the page is a tide table, and the next boat is the high-water line"). That is only an example of the form; find this business's own. Put another business's name on the page: if it still fits, the idea is too general. Don't reuse the layout, colours and type pairing of an earlier project, an example in this skill or the other two options.
- **Minimal around that idea.** One signature element carries it: a layout, a photo treatment, big type or one interaction. Everything else stays quiet: a neutral base with one accent, one or two typefaces, generous space, and nothing without a job. Minimal doesn't mean empty or another plain white page; the idea must be visible on the first screen.
- **Unusual in look, familiar in use.** Menus, links, buttons, forms and carts stay where people look for them and behave as expected. A creative part that hides the price, the menu or the main button is wrong. In every option the main button and the first prices or key facts are on the first phone screen, and lists stay in one straight, readable column.
- **The same on every page.** Same header, footer, buttons, fields, spacing, wording and states, from the [shared parts](#build-once-reuse-everywhere). A new page carries the idea without inventing a second one.
- **Everything still works.** Before restyling an existing site, list what works today (each menu, form, filter, login and link). Test the same list afterwards, on phone and desktop. A nicer page that lost a feature isn't finished.

## Compact, soft glass, a touch of 3D

The house finish for a new design. It is a finish, not the idea: the brand, brief and picked design win, and each site tints and shapes it to fit its own idea so two sites never look alike. It is on by default, because developers who use this skill asked for it:

- Every option (a label in a sketch, real in the full look) and the finished site has **soft glass on at least one floating part, visible on the first screen**, usually the sticky header; on a phone often the button bar too. This overrides Taste's "No glass" house rule, which is right about panels and cards; keep its other rules.
- At least one of the 3 options has a **small 3D piece**.
- Leave either out only when the developer, the brief or an accepted brand says so, and tell them in a line. "It doesn't suit the business" is a reason to shape it differently, not to drop it.

**Compact: show the next thing needed, not everything.**

- Each screen answers one question and has one main action. Show the short version first; put the rest one tap away in the part that fits: a dropdown or accordion (`<details>`) for extra detail and questions, tabs for views of the same thing, a "Show 6 more" button for long lists, a bottom sheet or side panel for filters, steps for a long form, "More options" for choices most people skip.
- The closed label says what is inside, and how much or what is set ("Delivery areas, 12", "More options, 2 set"), so nobody opens it to find out. One level deep; no dropdown inside a dropdown.
- **Never hide** the price or total, the main button, the phone number or address people came for, errors, required fields, stock, fees, or anything people must know before they pay or agree. In an app, never hide what staff read all day.
- Compact means less at once, not smaller or tighter: body text stays 16px or more, touch targets 44px, with room between groups.
- Hidden text stays in the page's HTML, opens with the keyboard, opens by itself when a link points into it, and keeps what was typed when it closes.

**Soft glass: only on what floats.** The header, menu, sheet, dropdown panel, dialog, a sticky action bar or a control over a photo: a see-through tint of the site's own background, at least 70% solid, `backdrop-filter: blur(20px) saturate(160%)`, a thin light edge on top, a slightly darker edge below and one soft shadow, so nothing behind it competes with its text. Put all of it on the header's `::before` layer (`position: absolute; inset: 0; z-index: -1`, with a `z-index` on the header), never on the header itself: a parent with `backdrop-filter` shrinks a `position: fixed` menu inside it to its own size. Taste's `lint.mjs` fails any edge and shadow, so put the comment `taste-skill-ignore` on those two lines of this one layer and nowhere else. Text and cards that don't float stay solid, and glass never sits on glass. Text on it passes contrast over the lightest and darkest thing that scrolls beneath. Start from a solid colour for browsers without blur, and go back to solid for `prefers-reduced-transparency` and `prefers-contrast: more`. A device with transparency effects turned off (Windows: Settings, Personalization, Colors) shows that solid version, and your test browser may copy that setting: emulate `no-preference` for one screenshot, and tell the developer in a line why their bar may look solid.

**A touch of 3D: one small piece a page at most.** It shows something real: the product turning, a layered card, a small scene from the site's idea. Try CSS `perspective` or a pre-rendered picture first; load a 3D library only when the visitor gains from turning the thing, after the page is usable, and pause it off screen. It never takes over scrolling, holds text people need, or blocks a tap, and it stands still for `prefers-reduced-motion` with a picture as its fallback. Most app screens need none.

## Interactive, never annoying

The small reactions that make a site feel alive are called microinteractions. The first kind belongs on every page, the second only where it helps:

**1. Everything usable reacts.** Each link, button, card, picture link, menu, dropdown and field has a hover, pressed and keyboard-focus look, from one shared set of styles, so the same kind of thing always reacts the same way. Hover is one step stronger in colour or a move of a few pixels, 100 to 200ms. Things that do nothing never get a hand cursor, lift or underline; a light row tint to help reading a table is the most they get.

**2. A few parts can be tried.** Go through each section and ask what a visitor would want to know, compare or test there. Add interaction where it answers that faster than text:

| The visitor wonders | Interaction that helps |
| --- | --- |
| "What does this mean?" | Pointing at, focusing or tapping an item explains it in simple words in one fixed place nearby; moving away brings the original text back |
| "Which one is better?" | A slider or switch between the two |
| "What would it cost me?" | A small calculator that uses the site's real prices |
| "How does it work?" | A short example they answer, with typed answers allowed |
| "Is there more?" | Arrows, tabs or filters that show what is left |

**Keep it only if it passes all of these.** Otherwise leave that part still, and say so:

- **Useful:** you can name the question it answers. "It looks cool" is not one. Usually one to three parts to try on a marketing page, more only when each answers a different question; app screens get only what speeds up the work.
- **Calm:** it starts because the visitor did something. No sound, custom cursor, chasing or shaking parts, popups on hover, autoplay, taken-over scrolling, or replaying each time they scroll past.
- **Steady:** nothing around it moves. Reserve the space for the longest text, and keep one answer showing while the pointer crosses the gaps between items.
- **Quick and forgiving:** it never delays a click or reading, can be interrupted, and undoes itself or has a clear way back.
- **For everyone:** the same information comes by tap and keyboard, nothing important shows only on hover, and movement stops for `prefers-reduced-motion`.
- **Fits the screen:** the controls and what they change are visible together, also in a 1366 × 650 window and on a phone.

Test it with a real pointer, the keyboard and a phone-size tap: start it, leave it, repeat it quickly, and check that the page did not jump.

## The frontend team

Open each one for its own job, so they add to one look instead of competing. When two disagree about looks, the picked design wins, then the [house finish](#compact-soft-glass-a-touch-of-3d), then the direction skill. Readability, keyboard use and accessibility win over any style.

| Job | Skill | When | Not for |
| --- | --- | --- | --- |
| The look: idea, layout, type, colour | `design-taste-frontend` (public pages) or `frontend-design` (app screens) | Before the 3 options | Pages after the pick, unless a new look is approved |
| Usability rules for what you are building: forms, menus, tables, touch, empty and error states | `ui-ux-pro-max`: one or two narrow searches, `python <its folder>/scripts/search.py "form error summary" --domain ux` | Before building each kind of screen | Picking a new palette, font or style |
| Hover, focus, pressed, loading and motion | `emil-design-eng` | While building controls and movement | A redesign, or motion for its own sake |
| Final polish | `impeccable`: `context`, the `polish` and `craft-floor` references, one `detect` | After the page works | Replacing the picked look |

A second page of the same site skips the options: read DESIGN.md, reuse the shared styles and components, use the usability, states and polish rows, then put its screenshot beside an existing page. Header, footer, buttons, forms, headings and spacing must match. A one-word or one-value fix needs none of this.

### Build once, reuse everywhere

- Before a new page, list the parts the site already has (header, footer, button, field with its error, card, price row, notice) and use them. Extend a part when it nearly fits; copy it never.
- With a framework, each part is one component file (React, Vue, Svelte, Astro, Blade or whatever the project uses), and pages only put parts together. The header and footer live in one layout.
- With plain HTML, CSS and JavaScript, use one stylesheet with one class for each part, and one shared script for what pages have in common, such as form checks, money and dates. Each page's own script holds only what is different. Header and footer markup has to be repeated there, so keep it identical, and suggest a framework or static site builder once the site passes about three pages.
- Make a part shared the second time it is needed, not before. A part used once stays in its page.
- List the shared parts and their states in DESIGN.md when the project has one, so the next page and the next developer find them.

### Frontend checklist

DESIGN.md starts with this table, one column for each page. In an existing project without DESIGN.md, put it in the report instead of adding a file nobody asked for. Write the result, not only a tick. "Not run" needs the error or refusal that stopped it.

```markdown
| Frontend check | Home | <next page> |
| --- | --- | --- |
| Look: direction skill opened, or DESIGN.md followed | | |
| Usability: ui-ux-pro-max opened, what was searched | | |
| States and motion: emil-design-eng opened, what changed | | |
| Design check scripts: FAIL count at the end | | |
| Polish: impeccable context, polish and detect, what was fixed | | |
| Phone and desktop screenshots looked at after the last change | | |
| [Look check](modern-ui.md#8-measure-it-before-you-show-it) numbers at 1280 and 390, and the app pattern used | | |
| No sideways scroll on any screen, from 360 to 1440 wide with 900, 1024 and 1100 included, as the person who sees the most | | |
| Shared parts reused, new ones added, nothing copied | | |
| The site's one idea, in a sentence, visible on the first screen | | |
| Compact: what is one tap away, and nothing important hidden | | |
| Interactive: every control reacts; which parts can be tried and the question each answers; tested by mouse, tap and keyboard | | |
| Menu bar when scrolling: the developer's [choice](menu-bar.md), tested | | |
| Soft glass on which floating part, solid fallback; 3D piece or "none", and why | | |
| Everything that worked before still works (existing site) | | |
| Matches the other pages: header, footer, buttons, forms, headings, spacing | n/a | |
```

## Previews

A new design direction is chosen from at least 3 options, during the [blueprint](blueprint.md) and before approval (after "choose for me": right after the plan is approved). It goes in two steps, so the developer can choose within minutes and nobody waits for finished pages that get thrown away:

1. **3 quick sketches** (low fidelity): layout, flow and idea. They pick one or mix parts.
2. **The full look of the pick only** (high fidelity): one real screen. They approve or change it, then the site is built.

If they ask to see finished designs right away, make the 3 as finished previews instead.

### Step 1: quick sketches

One plain page, `design-options/sketches.html` (another folder name if the project already has one), with the 3 sketches one after the other. Read [modern, not AI-made](modern-ui.md) now, because the colours, typeface and layout chosen here carry through to the finished site. Start from the [sketch kit](templates/sketches.html): copy its style block and fill in the 3 options. No direction skill, pictures, animation, installs or polish yet; write it in one go, look at it once at phone and desktop widths, fix only what can't be read or scrolls sideways, and send it.

- **Draw it, don't describe it.** Each sketch is a row of small screens joined by arrows: Home on a phone, Home on a desktop, then the main path to its last screen. On the page, each one gets its name and one sentence. The signature moment and what opens with a tap go in your reply.
- Each has its own layout, drawn from its idea and one [app pattern](modern-ui.md#4-start-from-a-pattern-people-know), named under its title. If two would look the same without their names, redraw one.
- Grey boxes and lines, with a crossed box for a photo or drawing. **Real words where they matter:** the headline, menu, main button, and the first prices or facts. Grey lines for the rest, and a "+" on what opens with a tap.
- One strip under each: its 4 colours (the page, the text, the accent and one more; the kit's greys are only placeholders), its name for the typeface shown in a similar one, its corners, and short labels for what a sketch can't show, such as soft glass or 3D. Only this strip has colour.
- Text is 16px or more, 14px or more inside the drawings, and contrast still counts.

Say in the reply that these are rough on purpose: they show layout and flow, and the full look comes next. In Claude Code only the developer can start `prototype` for a side-by-side picker: suggest it if they want to compare finished versions.

### Step 2: the full look of the pick

Open the direction skill, then make `design-options/picked.html`: the first screen and one section below it with real type, colours, [soft glass](#compact-soft-glass-a-touch-of-3d) and content, at phone and desktop widths. Check it as below, show it, and ask: approve, change something (say what), or try another sketch, plus type your own. For a public site with a floating menu bar, ask next how the bar should [move when people scroll](menu-bar.md): glide to the edges, stay still, or hide and return. Approval locks the tokens in DESIGN.md and the site is built from it. "Go ahead" is an approval; don't ask twice.

### Rules for both

- Make the options clearly different directions that all suit this site type and audience, not one style in three colours. Name each one's idea in a sentence. All three are [minimal, consistent and equally usable](#unique-minimal-consistent), with the [compact finish](#compact-soft-glass-a-touch-of-3d) shaped to each idea; what differs is the idea.
- **Be creative before you choose the 3.** List at least 6 ideas from this business: its objects, tools, places, habits, words, sounds and materials. Drop the first ones anyone would think of, and any that a competitor could use. Keep the 3 that are furthest apart: one calm, one bold, one the developer wouldn't have expected. Every one must still be easy to use.
- **Same finish, three characters.** The 3 differ in at least four of these: page layout, type, colour mood, treatment of photos or drawings, the way extra detail opens (drawer, card that turns, tabs, stepped rows, a tapped map or menu), where the glass sits and how it is tinted, and what the small 3D piece is, if any. If the names were swapped and nobody would notice, make them again. In your reply say, for each one: its idea, its signature moment, what stays in view, and what is one tap away.
- Every idea must be good enough to ship; a sketch is rough in finish, never in thinking. Before showing the full look, check it: measured text and control contrast, a working phone layout, real content or clearly labelled placeholders, keyboard focus, and none of the [defaults to refuse](modern-ui.md#7-defaults-to-refuse). Fix or replace a failing option; never show filler. If you would describe an option as generic or weak, improve it before showing it.
- With no browser available, write 3 options as tokens plus a short code sketch each, labelled "not yet viewed in a browser", and check what you can without one (contrast ratios from the token values). Render and check the picked one as soon as a browser is available.
- Ask the developer to pick one or mix parts, as a choice ([questions](blueprint.md#questions)).
- "The design is yours" tells you who leads the design, not to skip the options. Only when the developer says they won't be there to reply and the plan is approved, pick your recommended sketch yourself, say which and why, and build it.
- After building the pick, run the direction skill's own scripts when they can run here (for `design-taste-frontend`: `lint.mjs` and `inspect.mjs`), look at the screenshots at phone and desktop widths, fix what they show, and run them again. Look for empty holes in photo grids, a photo used twice, and sections with more space than content.
- When a checker dislikes something the developer picked (a colour, a typeface, the layout), keep the pick and mention the warning. Changing it is the developer's choice. Fix real faults, such as unreadable text, in the smallest way that keeps the picked look.
- Text over a photo: measure its contrast against the brightest part of the photo behind the letters, at phone and desktop widths (4.5:1, or 3:1 for large text). If it falls short, darken the photo evenly, move the text to a calm part, or put it beside the photo. Automated checkers usually skip text over images, so a clean report doesn't prove it is readable.
- Then polish with `impeccable`, inside the picked look. Its missing PRODUCT.md notice doesn't block a polish.
- In the report, name the design skills you opened and the checks you ran. If you opened none, the design step hasn't been done.

## Locked tokens and consistency

Record the picked direction in DESIGN.md before building, even for a one-page site: colours, type scale, spacing, radius, shadows, component styles and their states. These tokens are locked: every later page and component uses them, and after building a page, compare it with DESIGN.md (screenshot against the picked full look) before calling it done. A change to the locked tokens is a design decision that goes back to the developer as a choice. Once the pick is recorded, offer to delete the preview files you made, and only those; never remove a folder or file that was there before.
