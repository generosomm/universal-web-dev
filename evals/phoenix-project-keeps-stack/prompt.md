---
tags: [stack, unfamiliar, deploy]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Our internal tool is an Elixir Phoenix LiveView app with Postgres. It runs on one Ubuntu server: we copy the release over by hand and restart it, and last week a bad release kept us down for an hour. Make deploys safer. You can't edit files or reach the server in this test, so give me the plan.
