# A distinctive, usable design

Use when establishing a visual direction, not for every existing-page edit. The selected direction skill supplies its technique; this file sets the outcome. Existing brand, accessibility needs and accepted design win over novelty.

1. Identify what is specific about the audience, content and product. Inspect a small relevant set of real category references when browsing is available. Record what to learn and what to avoid, with links; never claim research you could not do. User references can be enough. Avoid an open-ended inspiration search.
2. Choose a coherent direction: content hierarchy, typography, palette, layout rhythm, image/art treatment and purposeful interaction. Explain how these express this product. For a new direction, always show the developer [previews](#previews) to pick from, even when they delegate the look; your favourite goes first as the recommendation.
3. Implement one representative screen or section at phone and desktop widths before repeating its patterns. Reuse project tokens/components across pages. A reference guides principles, not copying another site's branding, protected assets or exact layout.
4. Review the rendered result: can a visitor identify the product, primary action and useful evidence quickly? Do imagery, copy and layout convey something specific? Is every element earning its space? Remove filler and decorative complexity that weakens the task.
5. Apply the chosen final polish pass after substantial visual work, then check contrast, keyboard/focus, reduced motion and responsive states. A source-code detector is a hint; screenshots and working interaction are necessary evidence. If no browser is available, label the visual result unverified.

Generic patterns are warning signs, not forbidden technologies. Gradients, cards, rounded corners and familiar navigation can be appropriate when justified by content and user needs. Swapping purple for green does not create art direction. Do not substitute elaborate motion, 3D or unusual fonts for usability. Do not fabricate customers, ratings, testimonials, metrics or awards. Use licensed assets, real supplied content or clearly marked draft placeholders; no unresolved placeholders in a claimed launch-ready critical path.

For a specific missing reference or token-tooling need, [more skills](more-skills.md#additional-on-demand-capabilities) includes Awesome DESIGN.md and Google's optional format/tooling. Read one relevant source; keep the project's existing design record.

Copied components must match the same tokens, accessibility and performance requirements. Consult [component sources](component-sources.md) only for an actual component need. One suitable specialist beats combining competing design engines.

## Previews

A new design direction is chosen from at least 3 rendered previews, during the [blueprint](blueprint.md) and before approval.

- Make each preview a throwaway static page in a new `design-options/` folder (pick another name if the project already has one): the home page for a website, the main screen for an app or dashboard, at phone and desktop widths. No package installs, scaffolding or app code before approval. In Claude Code only the developer can start `prototype` for a side-by-side picker: suggest it, and make plain pages yourself otherwise.
- Make the options clearly different directions that all suit this site type and audience, not one style in three colours.
- Every option must be good enough to ship. Before showing it, check it: measured text and control contrast, a working phone layout, real content or clearly labelled placeholders, keyboard focus, and no generic AI-template look (centred hero over a gradient, three identical icon cards). Fix or replace a failing option; never show filler.
- With no browser available, write 3 options as tokens plus a short code sketch each, labelled "not yet viewed in a browser", and check what you can without one (contrast ratios from the token values). Render and check the picked one as soon as a browser is available.
- Ask the developer to pick one or mix parts, as a choice ([questions](blueprint.md#questions)).

## Locked tokens and consistency

Record the picked direction in DESIGN.md: colours, type scale, spacing, radius, shadows, component styles and their states. These tokens are locked: every later page and component uses them, and after building a page, compare it with DESIGN.md (screenshot against the picked preview) before calling it done. A change to the locked tokens is a design decision that goes back to the developer as a choice. Once the pick is recorded, offer to delete the preview files you made, and only those; never remove a folder or file that was there before.
