# Long projects: nothing gets forgotten

Use for a project that takes many conversations or several weeks, when the developer worries that the AI forgets, and when continuing after a break. Every AI tool can hold only so much of a conversation. Past that it shortens the older part, and details go missing. A bigger limit only delays this, so the project's files are the memory and the chat is not.

Contents: [Save it when it is said](#save-it-when-it-is-said) · [The request list](#the-request-list) · [One conversation, one part](#one-conversation-one-part) · [Starting again](#starting-again) · [When something was forgotten](#when-something-was-forgotten) · [Memory tools](#memory-tools)

## Save it when it is said

Write these down in the same turn, before the work they lead to. Don't wait for the end of a part: the conversation can be shortened at any moment.

| What the developer or client says | Where it goes |
| --- | --- |
| A new wish, a correction, "also…", "don't…" | The [request list](#the-request-list) |
| A choice that is costly to undo, and why | `docs/decisions.md` ([true records](project-bootstrap.md#keep-records-true)) |
| A rule for all later work ("always use our own button") | The project's instructions file (`CLAUDE.md` or `AGENTS.md`), one line. In a team's repository, ask first |
| A fact found the hard way (a setting that must stay, a cause of a bug) | One dated line in `docs/log.md` |
| Where the work stands now | The current handoff, rewritten |

Save the meaning in a line or two, not the conversation. A full chat log is long, soon out of date, and may hold private data. Passwords, keys and real customer records never go in any of these files. Mention a save in a few words, or not at all.

## The request list

`docs/requests.md`, or a "Requests" part in PLAN.md for a small site. It answers "did we do everything they asked?" without anyone's memory.

| # | Date | Asked for, in their words | Status | Where or proof |
| --- | --- | --- | --- | --- |
| 14 | 3 March | "Managers should see only their own branch" | Done | S04, test `branch-access` |
| 15 | 5 March | "Add a print button" | Later | After launch, agreed 5 March |

- Status is one of: Open, In progress, Done, Later, Turned down. Done needs proof, as in [feature completion](feature-completion.md).
- A message with five wishes becomes five rows. Read the list back when the message was long: "I saved five requests: …".
- A later request that changes an earlier one gets its own row, and the old row says which one replaced it.
- For client work, one that changes the approved scope also becomes a [change request](templates/change-request.md). Being on the list is not approval to build it.
- Keep open rows at the top. Past about 1,000 words, move finished rows to `docs/requests-done.md`.
- Before saying a part, or the project, is finished, go through every open row.

## One conversation, one part

- Finish one part of the plan in one conversation, then start a new one for the next. A fresh start with good records works better than a very long chat.
- Before stopping: save open requests and decisions, rewrite the current handoff, and list the changed files, whether they are committed, the checks that ran, and what waits for a yes.
- Suggest a new conversation when a part is done, not in the middle of one: "This part is finished and saved. Start a new conversation for the next, and say: Continue the project from the current handoff."
- Don't paste whole files or long outputs into the chat. Read the part that matters and keep the conclusion.

## Starting again

After a new conversation, a break, or a shortened chat, before changing anything:

1. Read the project's instructions file, the `Phase:` line, the current handoff, open requests, and the decisions that touch the next task.
2. Look at the real state: changed files, recent commits, and the last checks. The files can be behind the code.
3. Say in three lines where things stand, what is next and what is unclear.

When they disagree: the developer's newest message wins, then the saved records, then a summary of the old chat. A summary can turn a plan into a fact or drop a "don't". An approval counts only if the developer gave it in this conversation or the records show it; if neither does, ask.

In the Claude Code plugin, a small automatic check gives this reminder each time the conversation is shortened or continued. In other tools, follow these steps yourself.

## When something was forgotten

Say so plainly and don't guess what was said. Search the records and commits, ask the developer for the one missing fact, then save it and correct the work it affects. If the same kind of thing is forgotten twice, it belongs in the instructions file.

## Memory tools

Many AI tools have a memory of their own (in Claude Code: `CLAUDE.md`, and notes it writes itself). It is good for how one person likes to work. Project facts belong in the project, where a teammate, another AI tool and a new computer can find them.

Add-ons that record every conversation aren't needed for this. Under a confidentiality agreement, check with the company first: they can store private data outside the project ([more skills](more-skills.md)).
