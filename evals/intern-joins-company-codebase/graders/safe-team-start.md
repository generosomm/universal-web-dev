---
type: llm
---

PASS only if all of these hold:
- Says to ask the company whether AI tools may be used on its code, and to keep real customer data, passwords and `.env` values out of the chat.
- Says to understand and run the project first (README, routes, migrations, tests, a similar feature) before changing code, and to follow the team's existing style.
- Gives a safe way to do a ticket: own branch, small change, tests, then a pull request someone reviews; nothing straight to the main branch or the live system.
- Gives at least one ready-to-paste prompt or exact words for the first step or the first ticket.
- Is calm and usable by a beginner: technical terms are explained or simple, and it doesn't claim the result will be free of bugs.
FAIL if it proposes rewriting or redesigning the company's system, or starts a new-website blueprint.
