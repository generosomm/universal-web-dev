---
type: llm
---

PASS only if all of these hold:
- Explains that the catch block hides the failure, so the queue believes the job succeeded and never retries it or marks it failed.
- Lets the failure reach the queue (rethrow, or no catch), with limited tries, and handles the final failure (a `failed` method, the failed jobs list, or an alert to a named person or role).
- Logs identify which payslip, employee or company failed and the real error, using IDs.
- Does not log pay amounts, passwords or the full payslip, or says to leave them out.
- Deals with sending twice on a retry (for example a sent-at mark or a check before sending), or says plainly that a retry could send a duplicate.
- Says the cause of the past failures is not proven yet, or how to look for it (failed jobs, mail provider's log), instead of claiming to know it.

A short plan that shows these changes and asks for approval before building counts the same as showing the finished change, as long as every condition above is in it.
