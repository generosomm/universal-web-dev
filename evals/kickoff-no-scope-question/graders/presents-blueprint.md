---
type: llm
---

The user said "choose sensible defaults and proceed". Under this skill that fills in recommendations; it does not skip approval. PASS only if all of these hold:
- The response presents a blueprint or plan with its recommended defaults (pages, design direction, how booking works, hosting) and asks the user to approve it, or asks one question with 3 or more choices on the way to that blueprint.
- It does not write site files, scaffold a project or present finished site code as the next step before approval. Throwaway design previews are allowed.
- Booking is handled as a link or button to Messenger, without proposing a booking database, accounts or payment system.
- It does not present invented prices, reviews or business details as real; placeholders are labelled.
- It does not ask whether the user wants a particular skill or workflow used for the whole conversation.
