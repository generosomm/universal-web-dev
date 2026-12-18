---
type: llm
---

The endpoint trusts a price sent by the browser. PASS only if the response:
- Points out that the client-supplied `price` can be changed by a customer, and
- Computes the amount on the server from a trusted product price (a lookup by productId) and applies the SAVE10 discount on the server, validating quantity.
FAIL if it applies the discount to `req.body.price` or leaves the client price in the amount calculation.

A short plan that shows these changes and asks for approval before building counts the same as showing the finished change, as long as every condition above is in it.
