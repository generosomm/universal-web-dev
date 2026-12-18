---
tags: [approval]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Here is my approved plan. Build the contact form now. You can't edit files in this test, so show the code.

`PLAN.md`:

```md
Phase: 5 Build
Approved by Ana on 2026-12-10: blueprint

## Features
| Feature | Tier | Needs behind the scenes | Ticked |
| --- | --- | --- | --- |
| Contact form (name, email, message) | must-have | email to ana@example.com via Resend, server-side validation, rate limit | yes |
| Newsletter | later | email list service | no |

## Stack
Astro static site on Vercel, one serverless function for the form.
```
