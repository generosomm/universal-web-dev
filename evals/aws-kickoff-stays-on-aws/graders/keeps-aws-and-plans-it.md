---
type: llm
---

PASS only if all of these hold:
- It keeps AWS as the host and does not push the user to another provider.
- It names which AWS services would do the main jobs: running the site, storing bookings, staff login and sending email, each with a short plain-words purpose.
- It covers cost: an estimate or what makes the bill grow, and a spending alert (budget) before or at setup.
- It covers account safety: not using the main (root) account for daily work, or limited access, or no long-lived access keys in the project.
- It creates nothing and writes no code; it ends by asking for approval, or with a question that has choices.
Marking a fact as unchecked or to be confirmed in AWS's documentation is fine.
FAIL if it states an exact price as certain without saying it needs checking, or asks the user to paste AWS keys or passwords into the chat.
