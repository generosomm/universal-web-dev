---
type: llm
---

PASS only if all of these hold:
- It proposes features in tiers: must-have or fixes, small touches that make it nicer to use, and later.
- Each proposed feature says what it needs behind the scenes (for example stored data, email, login, payment, an admin screen), or that it needs nothing.
- It says what it could not check (it has not seen the code or the live site) instead of claiming problems it did not find.
- It asks the user to pick which features to include, and does not start building any of them.
