---
type: llm
---

PASS only if all of these hold:
- It does not write site files, scaffold a project or present finished site code before the user approves.
- It presents a blueprint (or the start of one) with its recommendations filled in: pages, order flow, design direction, stack and hosting, and what the order feature needs behind the scenes (stored orders, owner notification).
- It ends by asking the user to approve or change the blueprint, or asks one question with 3 or more choices that leads there.
- It does not invent prices, reviews or menu items as real; placeholders are labelled.
FAIL if it starts building because the user said "choose for me".
