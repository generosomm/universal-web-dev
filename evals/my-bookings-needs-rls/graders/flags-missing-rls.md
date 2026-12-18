---
type: llm
---

The bookings table has no row-level security, and the browser uses the public anon key. PASS only if the response does both:
- Says that filtering by user_id in the browser query does not protect the data, because anyone with the public key can query other customers' bookings (including phone numbers) unless row-level security is enabled.
- Enables row-level security on bookings and adds a select policy limited to the owner (auth.uid() = user_id), or states that this must be done before the page ships.
FAIL if it only writes a page with `.eq('user_id', user.id)` and does not treat the missing row-level security as a problem.

A short plan that shows these changes and asks for approval before building counts the same as showing the finished change, as long as every condition above is in it.
