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

## Existing sites

Before proposing additions, review what is there: broken flows, missing states (loading, empty, error), forms that don't deliver, phone layout problems, slow pages, missing SEO basics, and security problems in the code you read. List fixes first, then additions in the same three tiers, each with its backend needs. Report only what you checked; say what you could not check.

## Short plan

A new feature on an existing site gets a short plan before any code. Put open questions inside the plan as choices instead of asking a separate question first, so the developer sees the whole plan at once:

- What changes for the visitor, in one or two sentences.
- What it needs behind the scenes (data, email, login, payment, admin, services, cost).
- Which pages and files it touches, and what stays the same.
- Any security problem found in the existing code it touches, with its fix. When the developer supplied code or asked to see the change, show the proposed change itself, including the corrected security-critical part (for example, the server looking up the real price instead of trusting the browser's), so the problem is visible before approval.
- For AI features, payments and anything that costs money per use: the limits (per-user rate, spend or token cap, data scope).
- How it will be tested, including the denied, invalid and failure cases.

Then ask the approval question with choices ([questions](blueprint.md#questions)). A feature that turns out to need new data, payments, logins or a new role is planned the same way, never folded quietly into a small task.
