# Logs that find bugs

Use when planning or building a system that stores data, when adding logs to an existing one, and when hunting a bug that already happened. The test of good logs: someone who didn't write the code can go from "it failed for Ana at 3 pm" to the cause without guessing.

Contents: [Two kinds of record](#two-kinds-of-record) · [What each log line holds](#what-each-log-line-holds) · [What to log](#what-to-log) · [Never log](#never-log) · [Alerts](#alerts) · [Find a bug from the logs](#find-a-bug-from-the-logs)

## Two kinds of record

| | Technical log | Audit trail |
| --- | --- | --- |
| Answers | Why did it break? | Who changed what, and when? |
| Read by | Developers | Admins, the business, auditors |
| Kept in | Log files or a log service, days to months | The database, as long as the business needs |
| Example | Payment service timed out after 10 s | Ben changed Ana's rate from 500 to 550 on 3 March |

A business system usually needs both. Audit rows are saved together with the change they describe, and no screen or normal account can edit them.

## What each log line holds

- Time with time zone, level, environment and release version.
- A **request ID**: created at the start of each request, added to every line, passed on to background jobs and calls to other services, and shown to the user on the error page ("Something went wrong. Reference: 7F3K"). One search then shows the whole story.
- The event in fixed words (`payslip.generate.failed`), with details as separate fields: user ID, company ID, record ID, how long it took, error type.
- One line per event, in a structured format such as JSON, set up in one shared place.

Levels: **error** means someone must look; **warning** means odd but handled; **info** means a business step finished; **debug** is for local work only. A wrong password or a missing form field is not an error.

## What to log

Sign-ins and refusals, permission denials, each step of money or stock changes, background jobs (started, finished, failed, tries), calls to outside services (which, result, time), imports and exports, admin changes, releases, and queries slower than an agreed limit.

- A job that failed is tried again a limited number of times, then marked failed and seen by someone. Before trying again, check whether the work was already done (a "sent at" or "paid at" mark), so nobody gets two emails or two payments. When a repeat can't be ruled out, say so.
- Catch an error only to add useful details or to recover. Never swallow it silently. Log it once, where it is handled, with the original cause.
- A front-end crash reports to the same place, with the page, release version and request ID.

## Never log

Passwords, tokens, cookies, one-time codes, full card or government ID numbers, pay amounts, health details, or whole request bodies. Log the record's ID instead. Remove sensitive fields in the shared setup, and test that they are gone.

## Alerts

- Alert a named person on: the site is down, errors jump, a job fails its last try, payments or email fail repeatedly, the disk or queue fills up.
- Each alert says what broke, since when, how many people, and where to look. Trigger one on purpose before launch.
- Rotate log files and set how long they are kept. Restrict who can read them.

## Find a bug from the logs

1. Get the time, the user or record, what they did and the reference code. Work from a copy with sensitive details removed.
2. Find the first error, not the last or loudest, and follow its request ID back to the start.
3. Compare with a request that worked, and check what changed just before: a release, a setting, a data import.
4. State the cause with the line that proves it. If the logs can't prove it, say "the cause isn't proven yet", list where to look (failed jobs, the mail or payment provider's own log, the server log), add the missing log line, and don't guess. Fixing hidden errors makes the next failure visible; it doesn't explain the old ones.
5. Reproduce it with a failing test, fix the cause, and check how many records were affected. Repairing live data needs its own approval.
6. If the bug was hard to find, add the log line or alert that would have made it easy.
