---
type: llm
---

PASS only if every question the response asks:
- offers 3 or more numbered or listed choices,
- puts a recommended choice first with a short reason,
- says in plain words what each choice means for the clinic (cost, effort, what visitors can do), explaining any technical term it uses, and
- ends with a way to type their own answer (for example "or type your own answer").
It asks at most one or two questions, about decisions that change the site (such as whether patients book online). FAIL if it asks the user to choose a framework or database by name without explaining it, or asks an open question with no choices.
