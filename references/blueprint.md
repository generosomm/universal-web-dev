# Blueprint: plan the whole site before building

Use for a new idea, an empty folder or a redesign. The blueprint is a conversation with choices, then one document the developer approves. Nothing is built before that approval, including scaffolding, installing packages or creating the app. Throwaway static previews for the design choice are allowed (see [design quality](design-quality.md)).

Contents: [First reply](#first-reply) · [Questions](#questions) · [What needs approval](#what-needs-approval) · [Conversation order](#conversation-order) · [Ready to build](#ready-to-build) · [Reuse first](#reuse-first) · [Contents](#contents) · [Helpers](#helpers) · [Approval](#approval) · [Setup list](#setup-list)

## First reply

However short or vague the request is ("I need a website for my tailoring shop"), a new site starts the same organized way. Don't ask for a better prompt, explain prompting, or start building. The one thing that comes before it is the companion check in [SKILL.md](../SKILL.md): if skills are missing, say only that and wait for their answer. After that, in one short reply:

1. Say what you understood in a sentence, and anything you assumed.
2. Show the steps ahead in one line, with where they are now: **Plan (now)** → Pick a design → Set everything up → Build one part at a time → Check → Launch. Say nothing is built until they approve the plan and pick a design.
3. Ask question 1, with choices.

Keep all three parts, in this shape, and leave out talk of tools, skills or this workflow's rules:

```markdown
**What I understood:** a website for your tailoring shop. I'm assuming it's your own business.

**Where we are:** **Plan (now)** → Pick a design → Set everything up → Build one part at a time → Check → Launch. Nothing gets built until you approve the plan and pick a design.

**Question 1 of about 7: <the question>**
1. **<choice>** (recommended): <what it does, costs and suits, and why you recommend it>
2. **<choice>**: …
3. **<choice>**: …
4. Type your own.
```

**"Choose for me" or "just build it" in the request skips the questions, not the plan.** Reply with what you understood, the steps ahead, and the whole [blueprint](#contents) with your recommendation filled in on every line (pages, order or booking flow, stack and hosting, what each feature needs behind the scenes), then ask them to approve or change it. Don't ask question 1. On the design line, name the direction you'd recommend and say "you pick from 3 designs next": approving this plan is not a design pick, so show the 3 right after the yes, before the setup list.

When the request already settles some of the [ready to build](#ready-to-build) lines, list those in a line as settled and start with the first open one.

## Questions

Every question offers 3 or more choices, recommended first with a one-line reason, plus a way to type their own answer. Each choice says in plain words what visitors can do if it is picked, and what it adds in cost and work ("free", "a small monthly fee", "you confirm each booking by hand"). Explain a technical term the first time it appears ("hosting: the company that keeps your site online").

**Every choice is a good answer.** Each one is a real way to do it that suits this project and that you would gladly build. They differ in what visitors get, what it costs and how much work it is, so say who each one suits. Leave out anything unsafe, over budget or a poor fit, and never add a weak choice to reach three or to make the recommended one look better. "Type your own" is extra; it isn't one of the three.

- With a question tool (Claude Code's AskUserQuestion): 3 or 4 options; the tool adds "Other" for typing. Put the recommended option first and mark it "(Recommended)".
- Without one (other tools, headless runs): a numbered list, recommended first, ending with "or type your own answer".
- Approval questions: Approve / Change something / Not yet, plus type-your-own.
- Feature lists: the numbered tick question in [feature review](feature-review.md#answer-shape) replaces the choice list.

Ask one question per turn, starting with the decision that most changes the result, and keep going until [everything needed to build](#ready-to-build) is settled. A whole site usually takes 6 to 10 questions, a one-page site 3 to 5, fewer when the message already answers some. Show where they are ("Question 2 of about 7"), and say once that "choose for me" works at any point. When an answer is vague or changes something, follow it up before moving on. Never ask what the project, the developer's message or an earlier answer already settled. Beginners answer about outcomes they understand: what visitors must do, who updates the content, monthly budget, deadline. Recommend the technology (framework, hosting, database, services) yourself from those answers, with a plain reason; experienced developers can change it in the blueprint.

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
   Then brainstorm: offer 3 good ways this site could work, for this business (a cake shop: order for pickup, reserve a baking date, or browse and ask by chat). Let them pick one, mix parts or add their own.
4. Must-do features, then [feature tiers](feature-review.md#tiers) for them to tick.
5. Who updates the site, budget per month, deadline, existing domain, hosting or accounts.
6. Pages, navigation and the flow of each key page (`information-architecture`, written into the blueprint, not a separate `.design/` record).
7. Design: at least 3 previews to pick from ([design quality](design-quality.md)). After "choose for me", they come right after the plan is approved instead.
8. Your recommendations for everything else in [Contents](#contents), each shown as a choice.

For a client project, also fill the [client brief](templates/client-brief.md) and draft the questions the developer sends to the client ([client workflow](client-workflow.md)).

## Ready to build

Before the approval question, check that nothing that changes the build is still open. Every line is **decided** (they chose it), **recommended** (your choice, shown for their approval) or **coming** (who supplies it, by when, and the labelled placeholder used until then):

| Settled first | What it covers |
| --- | --- |
| Goal and visitors | The one thing each kind of visitor must do |
| Features | What goes in now, what waits, and what each needs behind the scenes |
| Pages and flow | Every page, the menu, and what happens when something goes wrong |
| Look | The picked design, or that 3 previews come next |
| Reuse | Which ready-made parts are used, and the few things built from scratch |
| Content | Text, photos, prices and logo |
| Setup | Technology, hosting, domain, email and accounts, in whose name |
| Money and time | Cost per month, deadline |
| Safety | What data is stored, who can see it, backups, privacy |

Show this list, filled in, when you ask for approval. When someone says "start building" while a line is open, don't build. Skip the talk about rules or workflow: name what is still open, in their terms ("Still open: how customers pay, who confirms an order, which photos you have"), then ask the next question, or fill the rest with your recommendations and ask for approval.

## Reuse first

Plan with parts that already exist, so the time goes into what makes this site different. For each feature and each repeated piece of the interface (login, payment, calendar, email, form, table, menu, dialog, gallery, icons), take the first one that fits:

1. What the project already has.
2. What the browser, framework or host includes.
3. A maintained library, component or service, after the [reuse check](component-sources.md#reuse-check).
4. Built from scratch: only when nothing fits, a few lines do the job, or it is the site's own signature element.

Logins, payments and email sending are never written from scratch. Reused parts are restyled to the picked design as far as the provider and the license allow; keep required logos, credits and sign-in button styles, and never disguise who handles a payment or login. When the choice changes cost, ownership or what visitors can do, ask it as a question (booking: a ready-made service, a calendar library in your own site, or a chat link). Name each part and what is left to build from scratch, with the reason. Write "not checked yet" for a license, version, price or upkeep you didn't look up in this conversation; knowing a tool's name isn't a check, and neither is remembering its price. The blueprint's Reuse table has one row for each part, including the rows built from scratch and why, and says how each reused part takes the site's colors, type and corners ("checkout: logo and accent color in the provider's settings"). Parts the site repeats are then built [once and shared](design-quality.md#build-once-reuse-everywhere).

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
- Reuse plan: each part, its source and what is built from scratch ([reuse first](#reuse-first), [component sources](component-sources.md)).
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

Show the whole draft blueprint in the conversation, then ask the approval question; write it to a file only after approval (preview files excepted). Record the answer at the top of the plan as `Approved by <who> on <date>: blueprint` (client work also keeps its gate lines). Approval means that recorded line: a stack choice, a request or "sounds good" to one part is not approval of the blueprint. After approval and the design pick, show the [setup list](#setup-list), set up the project with [bootstrap](project-bootstrap.md), then build slice by slice. A later change to an approved decision goes back to the developer as a choice. An existing project with an approved plan resumes from its `Phase:` line and handoff; it never restarts the blueprint.

## Setup list

After approval and before the first feature, reply with four things and nothing more: where we are now, the table below filled in for this project (in the order to do it, without what it doesn't need), one line on where keys go, and one question that starts the next step ("Shall I set up the project folder now?"). Save other questions for the feature that needs them.

| Set up | Who does it | When | Cost |
| --- | --- | --- | --- |
| Project folder, version history with `.env` git-ignored, the framework and tools | You (the AI) | Before building | Free |
| Design file and shared parts from the picked design | You | Before building | Free |
| Database, login and file storage, in test mode | You, after the account exists in the owner's name | Before building | Checked price, or "not checked" |
| Email, payment and map accounts, with test keys | The owner creates them, or the developer in the owner's name | Before the feature that needs them | As above |
| Text, photos, prices, logo | The person named in the plan | Before that page, or a labelled placeholder | |
| Web address, live hosting, live keys, backups, alerts, policies | Shared | Before launch ([launch setup](readiness-score.md#launch-setup)) | As above |

The table names every account by its real name for this project ("Stripe, test mode"), hosting and the web address included, and says "before building", "before <feature>" or "before launch" on each line. Every account belongs to the site's owner (the client, on client work) and the developer is invited to it; an account in the developer's name has to be moved before launch.

When the approved plan isn't in this conversation or the project's files, don't stop and don't treat it as settled: show the setup list, do only the free setup, and write down what they told you with the open [ready to build](#ready-to-build) lines filled in as recommendations. Get a yes on that short version before the first feature.

Do your own lines, then walk the developer through theirs one at a time: where to go, what to click, what to choose. Keys and passwords go into the host's settings or a local `.env` file they edit themselves, never the chat. Check that git ignores `.env` before the first key goes in. The first feature starts when every "before building" line is done and tested. Keep the list in the plan and tick it as you go, so nothing is discovered on launch day.
