# Prove the promised outcome

Use for new features and completion/release checks. Extend the existing acceptance record instead of creating a second tracker. A tiny fix needs only its focused evidence.

For each promised user-visible feature record: **outcome | implementation mode | acceptance/check | evidence/environment | status | remaining dependency**. Modes are real implementation, sandbox, or demo/mock. Statuses are planned, implemented but unverified, verified in the named environment, blocked, or intentionally deferred. "Verified locally" does not mean "verified in production". Keep data/provider boundaries visible.

## Minimum evidence by feature

| Feature | Evidence that matters |
| --- | --- |
| Navigation, CTA, downloads | Actual destination/action, deep-link/reload behavior, correct file and mobile/keyboard access |
| Contact/newsletter/email | Server/provider acceptance, invalid input, failure feedback and duplicate-submit handling; recipient delivery separately checked. An API 200 or toast is not inbox delivery |
| CRUD, settings, cart | Relevant create/read/update/delete flow; persisted values survive reload/new session as required. Browser storage is not a shared database |
| Search, filters, pagination | Known matching/no-match inputs, reset/navigation and representative data; search scope matches the promise |
| Login and roles | Valid/invalid/expired session, logout, recovery if promised; denied direct request and another user's/tenant's object ID. Hiding a button proves nothing |
| Bookings, stock, orders | Server validation and durable persistence; concurrent and duplicate requests preserve the recorded invariant |
| Payments/webhooks | Provider sandbox result and server-verified event, signature/idempotency checks and failure/cancel recovery. A browser success redirect is insufficient |
| Uploads/user content | Allowed type/size/content rules, permissions, unsafe input handling, failed upload and access to the stored result |
| CMS/admin | Owner can perform the promised update and published/user-visible data actually changes |
| Errors and logs, for anything with server code | One failure caused on purpose: the visitor sees a clear message, and its reference finds the cause in the logs ([how](logging.md#while-you-build)). No unexpected console errors and no temporary debug lines left |

Select relevant cases rather than running every row. Reuse tests/fixtures and available browser tools. Run required build/lint/tests and the critical user journey. Inspect console and failed network requests where browser access exists. Test relevant loading/empty/error/success/disabled states and retry without duplicate side effects. Use [full-stack contracts](full-stack.md) for backend details.

## What else could this break

Use before changing something other parts depend on: shared code, prices, permissions, a table, an API answer, a job that runs by itself, or a small change nobody trusts. A label or a style on one page doesn't need it.

1. **Say what really changes,** including what the request didn't mention.
2. **Look past the search results.** Besides the code that calls it, check what a search misses: saved data in the old shape, emails and exports, scheduled jobs, caches, other apps or companies using the API, and the installed version of a library.
3. **Name the one fact that makes it safe,** such as "only unpaid orders reach this line". If there are several, the change may be too big: split it.
4. **Prove that fact by running the real code:** a small test or script that fails when the fact is wrong. Use made-up data, never the live system. Reading the code is weaker proof; saying so is none. When it can't be run, write "unproven" and what would prove it.
5. **Report** the fact and its proof, what could still break and how likely, what was checked and is fine, and how to undo it. Keep the test when it guards something that matters.

## A separate check

Whoever built something tends to see what they meant, not what is there. For login, permissions, payments, personal data, a change to live data and the last review before launch, the conversation that built it doesn't give the final pass. Pick the strongest that is available:

1. **Automatic checks on a clean copy,** run by the code host on every change (`ci-cd-and-automation`). Always worth having, but they only catch what the tests cover.
2. **A person who didn't build it,** such as a teammate or the lead.
3. **A fresh reviewer:** a [helper](guardrails.md#helpers) if the developer said yes to helpers, or a new conversation. Give it the approved plan, the acceptance list and the change, not the builder's opinion of it. Ask it to find what fails and to run the checks itself.

Record who or what checked, what ran and the result. Never change a test or a pass rule just to make it pass; a rule that is really wrong is changed openly, with the reason. If no separate check happened, say "checked only by the conversation that built it" and offer the exact words for a new one: "Review this change against PLAN.md. Run the checks yourself and list what fails. Don't fix anything yet."

## Missing tools or provider access

Build and test independent local behavior. Mark mocks explicitly, keep privileged configuration server-side, provide an accurate environment example and concise setup instructions. Never silently substitute a demo for a promised integration. State the specific missing account/tool/credential or owner action and how to finish verification. Do not ask users to paste secrets into chat or commit them.

A feature blocked on email credentials stays blocked for live delivery even if local tests pass. If browser access is unavailable, run available non-browser checks and provide a short manual flow, but leave browser/visual acceptance unverified. Do not silently drop features to get a passing result.

## Handoff

Report what works and where it was verified, required setup and costs, and unresolved features with the smallest next action. For a new site include the actual local run/preview command and how the owner changes content. Distinguish built, verified, deployed and launch-ready. The whole site is not fully working while a promised critical outcome is demo-only, blocked or unverified. A scoped prototype can still be complete as a prototype.
