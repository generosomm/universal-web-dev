# Feature review

Use to propose features for a new site, to review an existing site for what to fix or add, and to plan one new feature before building it.

Contents: [Tiers](#tiers) · [Existing sites](#existing-sites) · [Short plan](#short-plan)

## Tiers

Propose features in three tiers, chosen for this kind of site and its visitors:

1. **Must-have**: what the site needs to do its job (for a bakery taking orders: menu, order request, owner notification).
2. **Small touches**: details that make it nicer to use (order confirmation, "sold out" labels, click-to-call, opening hours that say "open now", helpful error messages, an empty state that says what to do next).
3. **Later**: worth doing after launch (reviews, loyalty points, a second language).

For every feature, list what it needs behind the scenes: stored data, email or messages, login, payment, an admin screen, a third-party service and its monthly cost. A feature with no backend need says so ("a link to Messenger, nothing stored"). A button that only looks like it works is not a feature.

The developer ticks which features go in. Nothing is added because you suggested it. Ticked features enter the blueprint or plan and are built without asking again.

## Answer shape

Whenever you propose features (new site or existing), answer in this shape and no other:

1. One line on what you checked and what you couldn't (without the files, say you worked from the description and nothing is checked yet).
2. One numbered table, fixes first:

   | # | Feature or fix | Tier | Needs behind the scenes |
   | --- | --- | --- | --- |
   | 1 | Contact form shows an error when sending fails | Must-have | Server-side sending and error handling; nothing stored |
   | 2 | "Open now" label on opening hours | Small touch | Nothing: hours in the page |
   | 3 | Online booking | Later | Stored bookings, confirmation email, an admin screen; a booking service costs money monthly |

   Every row has exactly one tier (Must-have, Small touch or Later) and its own backend needs, or "Nothing". Use all three tiers. Put an open decision inside its row ("email via a sending service or a form service: recommend the sending service").
3. One closing question, and only this one: "Which should go in? Reply with the numbers (for example 1, 2, 5), or type your own." When you couldn't see the files, add in the same question: "and tell me where the site's files are." This replaces the usual choice list.

## Existing sites

Before proposing additions, review what is there: broken flows, missing states (loading, empty, error), forms that don't deliver, phone layout problems, slow pages, missing SEO basics, and security problems in the code you read. List fixes first, then additions in the same three tiers, each with its backend needs. Report only what you checked; say what you could not check.

## Short plan

A new feature on an existing site gets a short plan before any code. Put open questions inside the plan as choices instead of asking a separate question first, so the developer sees the whole plan at once:

- What changes for the visitor, in one or two sentences.
- What it needs behind the scenes (data, email, login, payment, admin, services, cost).
- What it reuses: parts the project already has, then ready-made ones, and what is left to build from scratch ([reuse first](blueprint.md#reuse-first)).
- Which pages and files it touches, and what stays the same.
- Any security problem found in the existing code it touches, with its fix. When the developer supplied code or asked to see the change, show the proposed change itself, including the corrected security-critical part (for example, the server looking up the real price instead of trusting the browser's), so the problem is visible before approval.
- For AI features, payments and anything that costs money per use: where the provider's API key lives (on the server only, never in browser code) and the limits (per-user rate, spend or token cap, data scope).
- How it will be tested, including the denied, invalid and failure cases.

Then ask the approval question with choices ([questions](blueprint.md#questions)). A feature that turns out to need new data, payments, logins or a new role is planned the same way, never folded quietly into a small task.
