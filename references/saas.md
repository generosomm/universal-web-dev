# Building a product people sign up for

Use for a SaaS, an online tool, a side project or a fun app that strangers will use, free or paid. When many companies share it, also read [business systems](business-systems.md#software-sold-by-subscription). For a website sold to one client, use the [client workflow](client-workflow.md#selling-custom-websites) instead.

Contents: [What the blueprint adds](#what-the-blueprint-adds) · [Is it worth building](#is-it-worth-building) · [Pick the size](#pick-the-size) · [First use](#first-use) · [Public pages](#public-pages) · [Free and paid](#free-and-paid) · [Taking payments](#taking-payments) · [When a subscription changes](#when-a-subscription-changes) · [Costs and abuse](#costs-and-abuse) · [Running it](#running-it) · [Starting from a template](#starting-from-a-template)

These questions join the [conversation order](blueprint.md#conversation-order), one at a time, with choices. Skip what doesn't apply: a free tool needs no billing questions.

## What the blueprint adds

Fill these lines under Costs and accounts, or write "not needed":

- Size of the first version, and the time set for it
- The first result a new person reaches, and in how many steps
- Plans, prices (set by the developer) and limits, checked on the server
- Payment provider, and the seller's country checked on its own page
- Failed payment, cancel, refund, account deletion
- Highest cost per user, and the limit for the whole product

## Is it worth building

Settle these before features. They matter for a fun project too, because people come back to a small tool that solves a real annoyance. Each question comes with three or more answers drawn from their idea, plus "type your own".

- **Who has this problem, and how do they solve it today?** Offer: a spreadsheet or notes, a group chat, a bigger product that does too much, or nothing yet. That is the real competitor. Say what gets easier.
- **What will one person have finished after their first visit?** Suggest three results as one sentence each, such as "a split bill they can send to friends". Everything that doesn't lead there can wait.
- **Who are the first five people who will try it?** Offer: friends or coworkers, a group or community they belong to, current customers. If nobody comes to mind, suggest showing the sketches to a few people before building.

Give your honest view when a well-known free tool already does it, with a narrower idea they could serve better. The developer decides. Never promise users, income or ranking.

## Pick the size

Ask this early. It decides the cost, the time and most of the setup.

> **How big should the first version be?**
> 1. **A tool that just opens (recommended for a first or fun project):** no login. Work stays in the visitor's browser. Cheapest to run and little private data to protect, but nothing follows them to another device.
> 2. **A small product with accounts:** people sign in and their work is saved; it can have one paid plan. Needs a database, emails and backups.
> 3. **A product for teams:** members, roles, invitations, and a bill per team. More to test, because each team's data must stay apart.
> 4. **A product many companies run on:** settings per company, imports, support access, an audit trail. Plan it as a [business system](business-systems.md).
> 5. Type your own.

Recommend the smallest one that delivers the first result. Name what would make them move up, such as "people ask to open it on their phone too".

**Set the time first, then cut the features to fit.** Ask how long they want to spend: a weekend, two weeks or six weeks. What doesn't fit goes to the "later" list; the time doesn't grow. Safety, backups and a way to undo are never what gets cut.

**One application, one database** at every size to start. Well-known large products grew for years this way. Splitting services or databases answers a limit that was measured, not one that is imagined ([growth plan](built-to-last.md#can-it-handle-100000-users)).

## First use

- **Let people try before they sign up** when the work can stay on their device or in a short-lived draft. Ask for an account at the moment it helps them: to save, share or open it elsewhere. Then keep what they already made.
- When data is private from the start, or each try costs money, show a live demo with made-up data instead.
- **Never open on an empty screen.** Offer one ready example, one template, or one clear first action.
- Ask only for what the first result needs. Job title and team size can wait or be left out.
- Say where the work is kept. "Saved only in this browser" also needs a way to export it.
- Test it with a new account each time: count the steps to the first result, and remove one.

## Public pages

| Page | What it answers |
| --- | --- |
| Home | What it is in one line, the real product large on the first screen, one main button ("Create a form", not "Get started" when a clearer verb exists), and a way to try or see a demo |
| Pricing | What is free, what is paid, for whom each plan is, what happens at the limit, how to cancel |
| One page per use or comparison | Only when there is something true and useful to say. A comparison is fair, dated and checked |
| Help | The five questions new people ask, with pictures |
| What's new | Dated changes, so people see it is looked after |
| Privacy and terms | What is stored, where, who else receives it, how to delete it |

A small tool can be its own home page: the tool on top, a short explanation below it. A free related tool can bring visitors, but only build one after the main product works. Show real numbers and quotes with permission, or none; never "trusted by" with made-up names.

## Free and paid

> **How should people pay?**
> 1. **Free with one clear limit, then one paid plan (recommended for a small product):** easy to understand; free users cost you something.
> 2. **Free trial, then paid:** fits work tools whose value shows within days; decide whether a card is needed to start, and say so on the button.
> 3. **Pay once:** simple for a tool people use now and then; no steady income for running costs.
> 4. **Free for everyone:** fits a fun project; set a cost limit so a busy day can't hurt.
> 5. Type your own (per person, per use, by quote).

- Charge for what grows with the value people get: people, projects, storage, sends. The free limit should let someone finish real work, not stop them halfway.
- Two or three plans. Each says who it is for in a few words. A longer comparison goes below, one tap away.
- Show the full price, the currency, tax, and whether it is per month or billed for the year. No hidden renewal and no preselected extra.
- The developer sets the prices. Give the cost per user so they can decide.
- Write the plans once, as data: name, limits, features. **The server checks the plan and the limit on every action**; hiding a button is only for looks. Two requests at the same moment must not pass the limit together.
- At the limit, say what was reached and what to do. Never lock people out of what they already made.

## Taking payments

**First ask where the business is registered and where its bank account is:** the country they seem to be in, another country, not registered yet, or type your own. Payment providers don't accept sellers from every country, so check the provider's own current country page before choosing, and never answer from memory. Then offer three routes:

1. **A payment provider's hosted checkout and billing page:** the usual choice when the country is supported. The owner handles sales tax.
2. **A merchant of record:** a company that sells on the owner's behalf and handles sales tax and payment disputes, for a higher fee. Useful when selling to many countries. Check the seller's country, and that this kind of product is allowed.
3. **A local provider, or an invoice and bank transfer:** fits customers in one country who pay with local methods. Check whether it can charge again by itself each month; if not, plan reminders and how access is renewed.

Use the provider's hosted pages. Card numbers never touch the site. Build and test everything with test payments first; live keys come at launch. What tax applies is a question for the owner's accountant.

## When a subscription changes

Access follows what the server learned from the provider, never the "thank you" page. Follow [payments and webhooks](security.md#payments-and-webhooks-a06-a08) and [the webhook contract](full-stack.md): check the signature, ignore repeats, expect events late or out of order, and ask the provider for the current state when unsure. Decide every row in the blueprint and test it before launch:

| What happens | Decide |
| --- | --- |
| Trial is about to end | When they are told, what it will cost, what happens without a card |
| Payment succeeds | Access starts; a receipt is sent |
| The bank asks for confirmation | Access waits, and they are shown how to finish |
| A payment fails | Tell them, try again, a few days of grace, then limited access. Never delete their work at this step |
| They move up or down a plan | When it starts, what is charged, and what happens to work above the lower limit |
| They cancel | They can do it themselves; access lasts until the paid time ends; coming back is easy |
| A yearly plan renews | A reminder some days before |
| Refund, dispute or fraud warning | Who is alerted, who decides, whether access stops |
| They delete the account | Export first, billing stops too, and when data is really gone |

Also run a daily check that compares paid customers with who has access, and tells a person about any difference: messages do get lost.

## Costs and abuse

- List what costs money each time someone uses it: AI calls, emails, messages, storage, video, maps. Estimate a normal user and the worst user on each plan.
- Every such action has a limit per person and one for the whole product, checked on the server **before** the money is spent. Reaching the total turns that feature off with a clear message and alerts a person.
- Set the provider's own spending alert or cap too. An alert doesn't stop spending; say which one it is.
- Free sign-ups attract spam. Confirm the email before anything that costs money or sends a message, and limit attempts by account and address. Add a human check only where abuse shows up.
- Anything people can publish or send through it (pages, forms, links, emails) will be used for scams one day. Have a report link, a way to switch off an account, and rules in the terms.

## Running it

- **Count five things,** no personal details needed: visited, signed up, reached the first result, paid, cancelled. The biggest drop is what to improve next. Follow the privacy choice in the blueprint.
- Ask people who cancel one optional question. Don't make them explain in order to leave.
- One support address that someone reads, with a promise they can keep.
- Emails that must arrive (sign in, receipt, failed payment) are tested in a real inbox, and are separate from news people can turn off.
- An alert when sign-up, payment or the main action fails, sent to a named person ([logs](logging.md)).
- **Stopping one day:** people are told ahead of time, billing ends, and they can download their work. Write this down for a fun project too.

## Starting from a template

A starter can save days on login, billing and team screens. Offer it as one choice beside "add the parts we need to a clean project", after the [reuse check](component-sources.md#reuse-check): license, last update, open security problems, and whether they need most of it. Examples to check: [Open SaaS](https://github.com/wasp-lang/open-saas) (React and Node with the Wasp framework) and the [Next.js SaaS Starter](https://github.com/nextjs/saas-starter) (Next.js and Postgres, meant for learning). On Laravel, [Cashier](https://laravel.com/docs/billing) handles subscriptions inside the project they have.

After choosing one: remove what isn't needed, replace its sample login and keys before anything goes online, test its login, billing and team separation like your own code, and give it the picked design so it doesn't look like the template.
