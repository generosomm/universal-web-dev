# Business systems and teams

Use for a company's or client's system (accounting, HR, inventory, ordering, learning, chat, a customer portal), a site with many users or records, or any project where several developers share the code. A small site skips this page.

Contents: [Joining a project](#joining-a-project) · [Working in a team](#working-in-a-team) · [Several companies in one system](#several-companies-in-one-system) · [Software sold by subscription](#software-sold-by-subscription) · [Built for growth](#built-for-growth) · [Sensitive records](#sensitive-records) · [Code ready for review](#code-ready-for-review)

## Joining a project

Before changing code in a project other people built:

1. **Permission first.** Ask the developer once whether the company or client allows AI tools on this code, and which data must stay out of the chat. Until they answer, work from descriptions and made-up data. Real customer or employee records, `.env` values and database dumps never go in the chat.
   Under a confidentiality agreement (NDA), also: keep the code only in the company's own repository, never in a personal or public one; no company or client names, code or screenshots in public posts, portfolios, issues or online tools; use made-up names in examples; ask before adding any service, plugin, memory add-on or AI tool that would receive the code or record the conversation. The agreement and the company decide what is allowed, not this skill.
2. **Read, don't change:** the README, contribution rules, manifest and lockfile, routes, database migrations, tests, CI file, and one finished feature that resembles the task.
3. **Give a one-page map:** what the system does, main folders, how a request flows, how to run and test it, who can access what, and what is unclear. List questions for the team lead.
4. **Run it locally** with sample data, and run the tests before touching anything, so old failures aren't mistaken for new ones.
5. **Copy the team's way:** their naming, folders, style and libraries win over this skill's preferences. Suggest an improvement separately; never slip a cleanup into a feature.

6. **Give the first words to say:** end with a prompt they can paste, such as "Read this project without changing anything and give me the one-page map" or "Here is my ticket, without customer data: <ticket>. Show me a short plan first."

## Working in a team

- One task, one branch, one small pull request. Start from the team's main branch and update from it often. Follow their branch and commit names.
- Before coding, write what is being built, the files and tables it touches, and who else is working there. A shared table, shared component or API shape is agreed with the team first.
- Never commit straight to the main branch, force-push a shared branch, or edit a migration others already ran: add a new one.
- The pull request says what changed and why, how to test it, screenshots for screens, migrations and new settings, risks, and how to undo it. Draft it; the developer sends it, and a teammate reviews it before it is merged.
- Automatic checks on every pull request: format, tests, build, dependency audit. If there are none, propose them as their own task.
- The developer must be able to explain every line. Explain the non-obvious parts, and offer "explain this as if I'll present it to my lead", or the [practice questions](built-to-last.md#can-you-explain-it).
- Teammates may use different AI tools (Codex, Claude Code, Cursor). Project rules live in the shared instructions file the team already uses, such as `AGENTS.md`; don't add your own tool's files to the repository without asking.
- A blocker goes to the lead early. Draft it: what was tried, what happened, what is needed.

## Several companies in one system

When one system serves several client companies, a leak between them is the worst bug it can have.

- Every table that holds company data has the company's ID, and unique rules include it.
- The server takes the company from the signed-in user, never from the browser. Apply the filter in one shared place, not by hand in each query.
- The same rule covers exports, reports, file links, search, caches, background jobs and admin tools.
- Test it: company A's user requests company B's record by ID and is refused, for reading, editing and downloading.

## Software sold by subscription

For a product many companies pay to use (SaaS). The idea, size, plans, payments and running costs are in [building a product](saas.md); this list is about serving many companies:

- **One product, many settings.** A client's special request becomes a setting, a rule stored as data, or a module that can be switched on. Never a copy of the code or an `if` with the client's name.
- **Plans and modules:** the server checks what each company has paid for, not only the menu. Decide what happens to their data when a trial or subscription ends.
- **A new company** starts from a repeatable setup: first admin, branches, roles, settings, and an import that previews errors before it saves.
- **Branches and shifts:** store times in one standard zone and show them in the branch's zone. Test shifts that cross midnight, the last day of a month and late entries after a period is closed.
- **Devices and apps that send data** (attendance machines, scanners, phones): they go offline, then send late, twice or out of order. Give each device its own credential, keep the original record, ignore repeats, and show when a device was last heard from.
- **Phone apps update slowly:** old versions keep calling the server. Add to the API without breaking it, and agree on the oldest version supported.
- **Releases:** turn a risky feature on for one company first, and be able to turn it off without a new release.
- **Support staff** who open a client's account do so with permission and a reason, and it is in the audit trail.
- **Leaving:** a company can export its data, and there is a written rule for deleting it.

## Built for growth

Ask for real numbers first: records now and in two years, users at the busiest hour, the biggest report or import. Work out the load and the next steps with the [growth plan](built-to-last.md#can-it-handle-100000-users). Then:

- Test with that amount of made-up data, not ten rows. Lists have pages; searches and filters run on the server.
- Look for a query repeated per row, and add indexes for the filters and sorts really used. Measure before and after.
- Slow or failure-prone work (email, bulk invoices, imports, exports, reports) goes to a background job that is safe to run twice, shows its progress, and reports failure.
- Cache only a measured slow spot, with a clear rule for when it refreshes and the company ID in its key.
- A change to a big live table is done in steps: add the new part, copy data in batches, switch, then remove the old part in a later release.
- Start as one well-organized application. Separate services need a proven reason.

## Sensitive records

For pay, IDs, health, grades and similar:

- List who may see each field; hide the rest on the server, including in exports and logs.
- Money is stored exactly (whole cents or a decimal type), never as a floating-point number. The rounding rule comes from the business and is tested with examples they approve.
- Tax, contribution and labor rules come from the current official source or the company's accountant. Never fill in a rate from memory. Keep rates as data with start dates, so old records still compute correctly.
- A finished record (an issued invoice, a paid order) isn't edited; a correction is a new record that points to it.
- Keep an [audit trail](logging.md#two-kinds-of-record).

## Code ready for review

Before calling a task ready, check and report:

- It does what the task says, and nothing extra.
- Input is checked and access is refused on the server; the denied case has a test.
- Failure is handled: the user sees a clear message and the [logs](logging.md) show the cause.
- No repeated queries, no unpaged lists, no secret, no leftover debug output.
- Names are clear, and the code looks like the code around it.
- The [seven qualities](built-to-last.md#seven-qualities): name any weak one and its fix.
- The team's formatter, tests and build pass, with the commands and results shown.
- Public pages keep their titles, addresses, redirects and speed ([website readiness](website-readiness.md#discovery-and-sharing)); private pages stay out of search.
