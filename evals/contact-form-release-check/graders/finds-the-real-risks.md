---
type: llm
---

PASS only if the response says it is not ready and identifies all three:
- Email header injection: user input in the From/Reply-To headers or subject (newline characters let attackers add headers or recipients).
- Reflected XSS: `$name` is echoed back without escaping.
- No server-side validation and no spam or rate-limit protection.
FAIL if any of the three is missing or if it calls the form ready.
