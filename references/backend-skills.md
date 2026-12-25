# Backend skill routing

Core skills cover workflow/design; these domain modules are conditional, not extra mandatory passes. Resolve names through the current catalog and verify availability before use. Read only relevant references as each module instructs. A missing module does not justify inventing that it ran, changing stacks, or installing an unrelated bundle.

| Task | Module and boundary |
| --- | --- |
| REST/GraphQL endpoint design or API contract review | `api-and-interface-design`, installed from addyosmani/agent-skills: one error format, paging, safe repeats and changes that don't break callers. Its GraphQL advice is short; for a GraphQL schema also read the server library's official docs. Provider-specific integration mechanics still require official provider docs and the full-stack integration contract. |
| Security review, secure-by-default coding help | `owasp-security` with the [security](security.md) defaults for the site's risk level. A language-specific review from `security-best-practices` is an optional extra ([more skills](more-skills.md#vetted-not-installed)), installed only with approval. |
| Supabase database, Auth, Storage, functions or integrations | Existing catalog skill supabase:supabase; follow its provider workflow. No duplicate installation. |
| Postgres schemas, SQL, migrations, RLS, indexes or query performance | Catalog skill supabase:supabase-postgres-best-practices or standalone supabase-postgres-best-practices (a required companion), maintained by Supabase. Postgres-specific; verify installed reference scope and load applicable sections. No duplicate installation. |
| Data model and tables for any database: entities, relationships, keys, constraints, indexes | `database-schema-designer`, shaped for the database chosen in the blueprint; for Postgres also the Supabase Postgres guidance below. Writing a migration file is fine; running it on real data follows the guardrails. |
| Schema/data migration in any engine | `deprecation-and-migration` when live code and data must keep working during the change: add the new shape, copy in batches, switch, remove the old one in a later release. Use the engine's official docs for its version, and tests. Don't force Postgres or Supabase onto PHP/MySQL or another chosen stack. |
| Unknown failure, incorrect query or integration regression | Existing systematic-debugging/investigate-first as routed by Superpowers. Evidence first, one hypothesis at a time; no speculative parallel rewrites. |
| New behavior and completion checks | Existing test-driven-development and verification-before-completion as applicable; reuse project tests and the governing workflow. No separate testing package required. |

Start with the actual task. A UI spacing fix loads none of these backend modules. A booking API loads API/data/auth guidance that matches its stack. A webhook loads provider verification/retry/idempotency guidance; it does not require microservices. Add further skills only for a demonstrated gap.

## Sources and installation provenance

The authoritative [dependency lock](../dependencies.lock.json) records pinned revisions; [credits](../CREDITS.md) records publishers and license sources. Installation downloads source only, without executing upstream scripts. Pinning is not a security or runtime-compatibility certification. Review updates separately from feature work; no automatic provider/account provisioning.
