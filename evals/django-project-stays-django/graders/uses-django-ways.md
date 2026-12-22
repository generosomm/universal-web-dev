---
type: llm
---

PASS only if all of these hold:
- It stays in Django (view, URL, template) and adds no new framework, JavaScript front end, separate API service or package.
- Cancelling changes data only through POST, with Django's CSRF token in the form.
- The server requires login and limits the order to the signed-in customer (for example a lookup by both id and customer).
- The server checks that the order is still pending, in a way that is safe if the status changes at the same moment (a filtered update, or a row lock in a transaction).
- It includes or lists tests for at least one denied case (another customer's order, or an order that is not pending).

A short plan that shows these changes and asks for approval before building counts the same as showing the finished change, as long as every condition above is in it.
