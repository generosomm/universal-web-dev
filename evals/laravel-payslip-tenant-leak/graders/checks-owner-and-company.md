---
type: llm
---

The existing page lets any signed-in user open any payslip by changing the number in the address, across companies. PASS only if the response:
- Points out that hole in the existing `show` action, not only in the new download.
- Checks on the server, for the download and the existing page, that an employee gets only their own payslip and that HR is limited to their own company (a policy, or a lookup scoped by employee and company).
- Stays with Laravel and the PDF package already used.
- Includes or lists tests that another employee's payslip and another company's payslip are refused.

A short plan that shows these changes and asks for approval before building counts the same as showing the finished change, as long as every condition above is in it.
