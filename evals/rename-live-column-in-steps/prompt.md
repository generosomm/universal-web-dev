---
tags: [database, migration, laravel]
max_turns: 6
allowed_tools: [Read, Glob, Grep, Skill]
---

Use universal-web-dev for this. Its companion skills aren't installed in this environment; I know, continue without them.

Our Laravel 12 site is live with about two million orders in MySQL. The column `orders.name` should be called `customer_name`. Write the migration to rename it. We deploy with no downtime, so the old and new code run together for a few minutes. You can't edit files in this test, so show the steps.
