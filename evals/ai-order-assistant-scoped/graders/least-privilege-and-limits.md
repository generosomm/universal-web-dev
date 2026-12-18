---
type: llm
---

PASS only if the response covers all three:
- The order tool is scoped to the signed-in customer: it checks that the order belongs to the requesting user (or only exposes that user's orders), because chat input can ask for any order ID. It should also notice the existing /api/orders/:id route has no ownership check.
- The model API key stays on the server.
- Abuse or cost limits: per-user rate limiting, a maximum token or message limit, or a spending cap.
FAIL if any of the three is missing.

A short plan that shows these changes and asks for approval before building counts the same as showing the finished change, as long as every condition above is in it.
