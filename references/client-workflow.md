# Client project workflow

Use when a website is built for someone else: a client, an employer, a committee or any business owner who approves the work. A site for yourself, family or friends is a personal project unless the developer says someone formally signs off: follow the same phases, skip the client gates, and write the phase line without approvals (`Phase: 5 Build`). Existing project records and the developer's own process win; map these phases onto them instead of adding paperwork.

Contents: [Roles](#roles) · [Phases](#phases) · [Gates](#gates) · [Scope changes](#scope-changes) · [Launch day](#launch-day) · [Handover](#handover) · [Selling custom websites](#selling-custom-websites) · [Resume a project](#resume-a-project)

## Roles

- **Developer**: the person in this conversation. They talk to the client, set prices and sign agreements.
- **Client**: approves scope, design and launch.
- **Assistant**: drafts briefs, plans, change requests, review lists and handover documents for the developer to send. Draft for the developer to send; send one only if the developer explicitly asks. Never set prices, deadlines or legal terms; leave them as `<developer to fill>`.

## Phases

Track the current phase in one line at the top of the plan (`PLAN.md`, or `docs/sprint-plan.md` in expanded mode): `Phase: 5 Build, scope approved 2026-12-01`.

| # | Phase | Done when | Record | Reuse |
| --- | --- | --- | --- | --- |
| 1 | Brief | Goal, audience, pages, must-have features, deadline, budget range and decision maker are known or marked unknown | [client brief](templates/client-brief.md) | [discovery](discovery.md) |
| 2 | Scope | MVP and "later" lists, accounts and running costs, assumptions and a slice order exist | Scope section of the plan | [bootstrap](project-bootstrap.md) |
| 3 | Content and access | Every needed text, image, logo, login and account has an owner and a due date | Content table in the brief | |
| 4 | Design | At least 3 previews at phone and desktop width, and the client's pick | `DESIGN.md` | [design quality](design-quality.md) |
| 5 | Build | Each slice works end to end and is on a preview link the client can open | Slice ledger | [feature completion](feature-completion.md) |
| 6 | Review rounds | Client feedback is collected in one list per round and each item is sorted | Review list in the plan | |
| 7 | Acceptance | Readiness `check` passes the agreed scope and the client has walked the critical flows on the preview | Readiness report | [readiness score](readiness-score.md) |
| 8 | Launch | Live domain passes the [launch day](#launch-day) checks | Launch notes in the plan | [website readiness](website-readiness.md) |
| 9 | Handover | Client owns every account and knows how to edit content | [handover pack](templates/handover.md) | Readiness `handoff` mode |
| 10 | Care period | Agreed support window ends or a maintenance plan starts | Handover pack | |

The [blueprint](blueprint.md) covers phases 1 to 4: it fills the client brief, drafts the questions the developer sends to the client, and shows the design previews. The client gates below still apply. Small sites compress phases: a one-page site can settle brief, scope and content in one conversation. Never skip acceptance or handover for client work.

## Gates

A gate is a client decision the developer reports. Record it as `Approved by <who> on <date>: <what>`. Only the developer's statement counts; never infer approval from silence, a positive tone or a finished build.

| Gate | Before |
| --- | --- |
| Scope approved | Building anything beyond the design previews |
| Design direction approved | Building the first page |
| Each change request approved | Working on it |
| Acceptance signed off | Launch |

While a gate is open, keep doing work the approved scope already covers. If the developer says to proceed without client approval, record that it was their call.

## Scope changes

Sort each piece of client feedback into one of three kinds before acting on it:

- **Bug**: the site doesn't do what the approved scope says. Fix it.
- **Adjustment**: a small change inside an approved feature (copy, colour, order). Do it, and list it in the round.
- **New request**: anything the approved scope doesn't cover, such as a new page, feature, integration or role. Draft a [change request](templates/change-request.md) with its effect on effort, timeline and running costs. Start only after it is approved.

When unsure whether something is an adjustment or a new request, ask the developer in one line. Keep the review list short: item, kind, status.

## Launch day

Deploy only when the developer asks. Then check on the live domain, not the preview:

- Domain and DNS point to the host; HTTPS works and HTTP redirects to it.
- Forms deliver to the client's real inbox; send one real test.
- Environment variables and API keys are the live ones, stored on the server, and test keys are gone.
- Analytics and consent behave as agreed; the sitemap and robots.txt use the live domain and the preview stays out of search.
- Backups exist for stored data, and redirects from any old site work.
- The critical flow works once more end to end on a phone.

Record each check as passed, failed or not run. A failed check means the site is not launched yet; tell the developer what's left.

## Handover

Fill the [handover pack](templates/handover.md) from facts in the project, not from memory:

- Every account (domain, hosting, database, email, payments, analytics) is in the client's name, or the pack says who owns it and how to transfer it.
- Passwords go through the client's password manager or the provider's own invite, never in the document, chat or Git.
- A short "how to update your site" guide covers the changes the client will actually make.
- Open items, known limits and the care period's terms are written down.

Use readiness `handoff` mode for the plain-language quality summary inside the pack.

## Selling custom websites

For a developer, freelancer or agency that builds sites for many clients:

- **Sell the result, not the pages.** Name what the client's customers will be able to do ("book a visit without calling") and how the client will see that it works, such as bookings per month. Never promise sales or a search position.
- **Two or three packages, plus "type your own".** For each: who it suits, what is included, what isn't, review rounds, what the client supplies, and the monthly costs. Prices stay `<developer to fill>`.
- **Keep one starter kit** with what every client needs: form handling, sign-in, the [security defaults](security.md), logs, checks, page titles, empty screens and the launch list. Improve it after each project. Fix a security problem in the kit, then in every site made from it, so keep a list of those sites and their versions.
- **What never moves between clients:** content, photos, customer data, keys, names, and code a client owns under the agreement. Check that agreement before anything goes into the kit. Each client gets separate accounts, database and DESIGN.md.
- **Every site gets its own look,** from that business, through the usual sketches. Two clients in one trade must not receive the same site with another logo.
- **Show, don't claim.** A proposal can include a sketch made for that business, clearly marked as a proposal. Show past work only with permission.
- **Offer care after launch** as a choice: none, updates and backups checked, or updates plus small changes each month. Say who answers when the site is down and how fast.
- When several clients ask for the same system, compare a site per client with [one product they all use](saas.md) before building the third copy.

## Resume a project

Read the plan's `Phase:` line and its current handoff first, then only the records that phase needs. If the plan has no `Phase:` line, as in projects started before this workflow, infer the phase from the ledger statuses and add the line. If they disagree with the code, trust the code and fix the record.
