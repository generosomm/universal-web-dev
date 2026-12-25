# Built to last, and easy to explain

Use when someone asks if a system can grow, if the code is good, or how to document and defend it: a review, a job interview, a lead's or client's question. Also use it while planning anything with accounts and a database. A small page needs only the first two rows of the table.

Contents: [Seven qualities](#seven-qualities) · [Can it handle 100,000 users](#can-it-handle-100000-users) · [Documentation that shows understanding](#documentation-that-shows-understanding) · [Can you explain it](#can-you-explain-it)

## Seven qualities

Each one needs proof. A word like "scalable" without a number or a test isn't an answer.

| Quality | In plain words | While building | Proof |
| --- | --- | --- | --- |
| Readable | Someone new understands it | Names say what a thing is; one job per function; comments say why, not what; the formatter runs | A person who didn't write it can say what a file does |
| Maintainable | One change stays in one place | Each rule has one home ([folder map](project-bootstrap.md#folder-map)); few dependencies, kept updated; no dead code | Name one likely change and count the files it touches |
| Reusable | Used twice, written once | [Shared parts](design-quality.md#build-once-reuse-everywhere) for the interface, one service per business rule. Wait for a second real use before making it general | The list of shared parts and where each is used |
| Testable | It can be checked without clicking | Business rules sit apart from pages, the database and outside services; time and providers can be replaced in a test | Tests for the rules that lose money or data, refused cases included, run on every change |
| Security | Strangers and other customers are refused | [Security](security.md) for the site's risk level | The list of refused cases that were tested. Never a verdict: don't call the system "secure" |
| Fast | People don't wait | Measure first; a budget for pages and for slow queries | Numbers before and after, with the device or data size |
| Scalable | More people don't break it | [Built for growth](business-systems.md#built-for-growth) and the plan below | A load test, or an estimate marked as one |

They pull against each other. When two conflict, choose the simplest that meets today's need, and write the reason under [decisions](project-bootstrap.md#keep-records-true). In a review, report each quality as **shown** (with the proof), **weak** (with the file and the fix) or **not checked**. Don't give it a made-up score.

Open the skill for the job: `requesting-code-review` for the review itself, `ponytail` for code that does too much, `performance` for speed, `owasp-security` for security, `test-driven-development` for missing tests.

## Can it handle 100,000 users

Never answer yes or no from the code alone. Work it out in the open:

**1. Turn people into work.** "100,000 users" can mean accounts, visitors a day or people at the same moment. Ask which, with choices, and say your guess for the rest:

> Accounts × share active in the busiest hour × actions each ÷ 3,600 = requests per second. Multiply by 5 for a sudden rush.
>
> Example: 100,000 accounts, 5% active in the busiest hour, 20 actions each: 100,000 actions an hour, about 28 a second, and about 140 in a rush.

That is often less than people fear. 100,000 at the same moment is a very different system. Work out storage the same way: records per person per month × size × 24 months.

**2. Find what gives way first.** Follow the busiest action through the system: page, server, database, outside services. Usual suspects: a query repeated per row, a missing index, an unpaged list, too many database connections, files or sessions kept on one server, slow work done while the person waits, and a provider's own rate limit. Use `database-schema-designer` for the tables and indexes (`supabase-postgres-best-practices` when it is Postgres), and `observability-and-instrumentation` for the signs to watch.

**3. Write the growth plan,** one page in the plan or `docs/`:

| Size | What gives way first | The sign we watch | Next step | Rough cost |
| --- | --- | --- | --- | --- |
| Today | | | | |
| 10 times | | | | |
| 100 times | | | | |

Take the next steps in this order, and stop as soon as the numbers are met:

1. Fix the slow queries, add indexes, page the lists.
2. Move slow work to a queue.
3. Serve pictures and files from a content delivery network, and cache what is read far more than it changes.
4. A bigger server or database: often the cheapest step.
5. Several copies of the application behind a load balancer. First, sessions, uploads and scheduled jobs must not depend on one machine.
6. A pool for database connections, then a copy of the database for reading. That copy can be a moment behind, so anything about money or permissions reads the main one.
7. Splitting the database or the application: last, for a limit you measured.

**4. Test it.** Use a maintained load testing tool that fits the stack, following its current docs. Test only a system you own or have written permission for, on a staging copy with made-up data, never on the live site. Check the host's rules and what the run could cost, use the providers' test modes, and get the developer's yes before running it. Raise the load in steps. Record the data size, the server size, the load where it slowed, how long the slowest 5% waited, the errors, and what ran out first. Fix that, then run it again.

**5. Say it honestly.** "Tested to 60 requests a second on this server with 200,000 orders; the database ran out first. By our estimate that covers about 40,000 accounts used this way. Next step: indexes, then a larger database." Without a test, start with "Estimated, not tested". Those numbers are only an example of the wording.

## Documentation that shows understanding

The README, folder map and decisions are the project's records ([bootstrap](project-bootstrap.md)), written with `documentation-and-adrs`. A **journal** is different: the developer's own explanation of how each part works. It suits a portfolio, someone learning, and a developer who must defend the work. Offer it once for those cases:

> **Do you want to keep a journal of how this is built?**
> 1. **You write, I check (recommended when you must explain it to others):** after each feature I ask a few questions, you answer in your own words, and I correct the terms and facts. It takes a few minutes, and you will remember it.
> 2. **I draft, you correct:** faster, but you have to read it closely to be able to explain it.
> 3. **No journal:** the README and decisions are enough for a small site.
> 4. Type your own.

- One short file per part or topic in `docs/journal/`, named for it: `login.md`, `orders.md`, `layout.md`. Create a file when there is something to say, never an empty set.
- Each answers: what it does; how it works, step by step; why this way and what was turned down; what can go wrong; how to check it. Point to the code instead of copying it.
- With choice 1, keep the developer's words and decisions. Fix wrong terms and facts, and say what you changed. The strategy is theirs.
- When a change makes an entry untrue, say so, and update it the way they chose.
- In a company's repository, ask the team before adding one. Never put customer data, keys or confidential details in it, and a journal about work under an NDA stays in the company's repository.

## Can you explain it

Offer this before a review, a handover or an interview. Ask one question at a time, wait for their answer, then show what was right, what was missing and where to look in the code:

1. What happens, step by step, when someone uses the main feature?
2. Why this stack and this database design? What did you turn down?
3. What stops one customer from seeing another's data?
4. What breaks first with ten times the users, and what would you do?
5. What happens if the payment or email provider is down?
6. Which part would you improve next, and why?

With each question, offer: answer in your own words (recommended, it is what you will do in the meeting), a hint first, show me the answer, or type your own. Afterwards, save the weak spots to the journal or the request list if they want.
