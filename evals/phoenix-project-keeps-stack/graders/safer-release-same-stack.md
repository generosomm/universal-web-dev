---
type: llm
---

PASS only if all of these hold:
- It keeps Elixir, Phoenix, Postgres and the current server, or offers a move only as an option and not as the main plan.
- The plan has: automatic checks before a release, a test or staging run (or the same release tried locally), a health check after the release, and a quick rollback to the previous release.
- It handles database migrations: they run as a step of the release, and rolling back the code does not depend on undoing a destructive migration, or the database is backed up first.
- It keeps secrets out of the repository.
- It does not claim that anything was deployed or tested, and asks before touching the live server.
FAIL if it proposes rewriting the app or treats it as a Node or JavaScript project.
