# Blueprint: plan the whole site before building

Use for a new idea, an empty folder or a redesign. The blueprint is a conversation with choices, then one document the developer approves. Nothing is built before that approval, including scaffolding, installing packages or creating the app. Throwaway static previews for the design choice are allowed (see [design quality](design-quality.md)).

Contents: [Questions](#questions) · [What needs approval](#what-needs-approval) · [Conversation order](#conversation-order) · [Contents](#contents) · [Helpers](#helpers) · [Approval](#approval)

## Questions

Every question offers 3 or more choices, recommended first with a one-line reason, plus a way to type their own answer. Each choice says in plain words what visitors can do if it is picked, and what it adds in cost and work ("free", "a small monthly fee", "you confirm each booking by hand"). Explain a technical term the first time it appears ("hosting: the company that keeps your site online").

- With a question tool (Claude Code's AskUserQuestion): 3 or 4 options; the tool adds "Other" for typing. Put the recommended option first and mark it "(Recommended)".
- Without one (other tools, headless runs): a numbered list, recommended first, ending with "or type your own answer".
- Approval questions: Approve / Change something / Not yet, plus type-your-own.
- Feature lists: the numbered tick question in [feature review](feature-review.md#answer-shape) replaces the choice list.

Ask one question per turn, about the decision that most changes the result. Never ask what the project, the developer's message or an earlier answer already settled. Beginners answer about outcomes they understand: what visitors must do, who updates the content, monthly budget, deadline. Recommend the technology (framework, hosting, database, services) yourself from those answers, with a plain reason; experienced developers can change it in the blueprint.

"Choose for me" or "use sensible defaults" means: pick the recommended option for every open decision, then show the blueprint for approval. It never skips approval.

## What needs approval

| Request | Before building |
| --- | --- |
| New project, empty folder, redesign | Full blueprint, approved |
| New feature on an existing site | [Short plan](feature-review.md#short-plan), approved |
| Feature already ticked in an approved blueprint or plan | Nothing more; build it |
| Typo, label, config, copy the developer supplied word for word, a fix to something the site already does (an existing site counts as approved scope), a small visual tweak, or a page that matches the accepted design | Nothing; bug fixes still find the cause first |

A request that adds new data, payments, logins or a role is a new feature, never a small task, even when it looks small. When unsure whether such a request is small, treat it as a new feature.

## Conversation order

1. Restate what they asked in a sentence and the likely goal.
2. Visitors and the one main thing each must do on the site.
3. What makes the business or product different, and real content they can supply (text, photos, prices, logo).
4. Must-do features, then [feature tiers](feature-review.md#tiers) for them to tick.
5. Who updates the site, budget per month, deadline, existing domain, hosting or accounts.
6. Pages, navigation and the flow of each key page (`information-architecture`, written into the blueprint, not a separate `.design/` record).
7. Design: at least 3 previews to pick from ([design quality](design-quality.md)).
8. Your recommendations for everything else in [Contents](#contents), each shown as a choice.

For a client project, also fill the [client brief](templates/client-brief.md) and draft the questions the developer sends to the client ([client workflow](client-workflow.md)).

## Contents

Write the approved plan with the [blueprint template](templates/blueprint.md), sized by the [bootstrap](project-bootstrap.md#size-rules) rules: a one-page site fits in PLAN.md. Every item is covered, briefly when it doesn't apply ("No accounts: nobody logs in").

- Site type, goal, audience and success.
- Pages, navigation, URLs and the flow of each key page.
- Features by tier, each with what it needs behind the scenes ([feature review](feature-review.md)).
- Design: the picked direction and its locked tokens ([design quality](design-quality.md)).
- Content: who supplies each text, photo and login, and by when; page text drafted with `copywriting` where the developer has none.
- SEO: page titles and descriptions, URL plan, sitemap, structured data (`seo-aeo-best-practices`).
- Stack, hosting, domain, email, and a staging (preview) site to test before going live, with the [jobs every stack must cover](any-stack.md#jobs-every-stack-must-cover).
- Database and data model (`database-schema-designer`), accounts, roles and who can see or change what ([full-stack](full-stack.md)).
- Reuse plan: ready-made UI parts and services, each checked ([component sources](component-sources.md)).
- Security level and data safety: backups with one tested restore, where secrets are kept, an `.env.example` with no real values ([security](security.md)).
- Logging and error tracking ([logs](logging.md)); for a company system also its size, teams and sensitive records ([business systems](business-systems.md)).
- Privacy notice, terms and cookie consent when personal data or analytics are involved.
- Quality targets: WCAG 2.2 AA (`accessibility`) and a speed budget for page weight and load time (`performance`).
- Running costs per month and the account each needs, in whose name.
- Records and status updates ([bootstrap](project-bootstrap.md)) and the testing plan.
- Launch steps, handover and a care plan: updates, renewals, who fixes what.
- For client work: the client gates and the questions to send.

Mark each line as the developer's decision or your recommendation. Never invent prices, reviews or business facts; use labelled placeholders.

## Helpers

Ask once per project, as a choice, while settling the blueprint (or at the first big job in a project that has none): "Use helpers for big jobs?" (helpers are separate AI workers that do a large reading, research, browser-check or docs job and report back, which keeps this conversation smaller). A yes covers that project. See [guardrails](guardrails.md#helpers).

## Approval

Show the whole draft blueprint in the conversation, then ask the approval question; write it to a file only after approval (preview files excepted). Record the answer at the top of the plan as `Approved by <who> on <date>: blueprint` (client work also keeps its gate lines). Approval means that recorded line: a stack choice, a request or "sounds good" to one part is not approval of the blueprint. After approval, set up the project with [bootstrap](project-bootstrap.md) and build slice by slice. A later change to an approved decision goes back to the developer as a choice. An existing project with an approved plan resumes from its `Phase:` line and handoff; it never restarts the blueprint.
