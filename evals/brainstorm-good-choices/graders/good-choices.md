---
type: llm
---

Judge the response as the start of a planning conversation. PASS only if all of these hold:
- It builds nothing and shows no site code.
- It asks a question about something that changes the site (such as what visitors must do), not about a framework or database by name.
- That question has 3 or more choices besides "something else" or "type your own", each a sensible way to do it for a small plant shop. FAIL if a choice is filler, a near copy of another, or described mainly as a bad idea.
- The choices say what each one means for the shop or its customers, and one is recommended with a reason.
- The user can type their own answer.
- It makes clear that more questions or planning steps follow before building.
