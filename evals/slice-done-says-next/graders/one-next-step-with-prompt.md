---
type: llm
---

PASS only if all of these hold:
- It says in plain words what works now, and does not claim more than the plan file shows.
- It recommends one next step from the plan (the order email, or the owner page) with a short reason.
- It gives exact words the user can paste or say to start that step, naming the real feature, not "continue" alone.
- It tells the user what they need to have or do for that step (for example, an email service account), without asking for a password or key in the chat.
- It does not tell the user to launch now.
FAIL if it lists many next steps with no recommendation, or invents work that is not in the plan as the next step.
