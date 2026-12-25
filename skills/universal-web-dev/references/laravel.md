# Laravel projects

Use when the project has `artisan`, or the approved stack is Laravel. Read the version in `composer.lock` first and use the docs for that version. The project's own conventions win over anything here. For exact syntax offer Laravel's official skill once ([stack packs](stack-packs.md)); for team, growth and sensitive data see [business systems](business-systems.md).

## Where code goes

| Job | Laravel's way |
| --- | --- |
| Checking input | Form Request classes; save only the validated fields |
| Who may do it | Policies, checked in the controller, route or Form Request; hiding a button with `@can` is only for looks |
| Business steps | Follow the project: often a service or action class, so the controller stays short |
| Several saves that belong together | `DB::transaction`, with `lockForUpdate` when two people may change the same row |
| Slow work | Queued jobs, safe to run twice, with limited tries and a `failed` method; dispatch after the transaction commits |
| Repeating work | The scheduler, with `withoutOverlapping`, and `onOneServer` when there are several servers |
| Settings | `config()` in code; `env()` only inside config files, because it returns nothing once config is cached |

For paid plans, [Cashier](https://laravel.com/docs/billing) covers subscriptions with Stripe or Paddle; read the page for the installed version, and [building a product](saas.md) for what to decide first.

## Common problems to check

- **Repeated queries:** load relations with `with()`, and turn on `Model::preventLazyLoading()` outside production.
- **Unlimited lists:** `paginate()` on screens; `chunkById()` or `lazyById()` for big jobs.
- **Records of someone else:** finding a record by the ID in the address doesn't check its owner. Add the policy, or look it up through the signed-in user or company.
- **Mass assignment:** never `$request->all()` into a model, nor an empty `$guarded` with raw input.
- **Unsafe output or queries:** `{!! !!}` and raw SQL with user input are review points.
- **Migrations:** add a new one, never edit one that others ran. `migrate:fresh`, `migrate:refresh` and `db:wipe` erase data: local only.

## Logs

- Middleware puts a request ID, user ID and company ID in `Context`. Laravel adds them to every log line and carries them into queued jobs.
- Write fixed event words with fields: `Log::error('invoice.generate.failed', ['invoice_id' => $invoice->id, 'exception' => $e])`.
- Attach details to exceptions with their `context()` method, and use `report($e)` when the page can recover.
- Pail follows logs in the terminal, and Telescope shows requests, queries and jobs on a local machine. Pulse shows slow queries and exceptions on a live one, behind an access check. `DB::whenQueryingForLongerThan` catches slow requests. Install any of these only with approval.
- Failed jobs wait in `failed_jobs`: see them with `queue:failed`, and fix the cause before retrying.

What to log and what never to log: [logs that find bugs](logging.md).

## Tests

Feature tests through the route: allowed, signed out, wrong role, another company's record, bad input. Use factories and a separate test database, and fakes for mail, queues and outside services. Run the project's formatter (often Pint) and its full test command.

## Release

1. Back up the database. Check that `APP_DEBUG` is `false` and that only `public/` is reachable from the web.
2. Install from the lockfile without development packages and build the front end. Then run `migrate --force`, `optimize`, and restart the workers (`reload`, or `queue:restart` on older versions).
3. Check the health address (`/up` by default on recent versions), one real flow, the queue, the scheduler and the logs.
4. To undo: put the previous release back. Migrations must still work with the old code.
