# Any tech stack

Use when a blueprint picks a stack or host, when the project already has one (AWS, Azure, Google Cloud, a PHP host, a VPS, anything), and before setting up or changing where a site runs. The workflow never changes with the stack: blueprint, approval, one working slice at a time, proof. Only the tools do.

Contents: [Keep or choose](#keep-or-choose) · [Look it up first](#look-it-up-first) · [Jobs every stack must cover](#jobs-every-stack-must-cover) · [Before touching a cloud account](#before-touching-a-cloud-account) · [Release loop](#release-loop) · [Platform notes](#platform-notes)

## Keep or choose

1. **Existing project:** read its manifest, lockfile, config and deploy files first. Keep its language, framework, host and conventions. Suggest a change only for a concrete problem, as a choice, with what moving would cost.
2. **The developer named a stack or host:** that is decided. Plan within it; don't steer them to one you know better. If part of it can't do a required job, say which part and offer 3 ways to solve it inside or beside that stack.
3. **Nothing chosen:** recommend the simplest that does the job, from who updates the site, monthly budget, what must be stored, and what the developer already knows:
   - pages only: static files on a managed host;
   - content someone edits: a CMS or site builder with a managed host;
   - logins, orders, bookings: a full-stack framework on a managed host with a managed database;
   - long-running jobs, special software or company rules: containers or a cloud provider.

A cloud provider such as AWS is a good choice when the developer, employer or client already uses it, or needs its services. For a small site with no such reason, say plainly that a managed host (a service that runs the server for you) is less work and let them decide. Explain why the bigger setup isn't needed without comparing jargon to jargon.

## Look it up first

Cloud services, free tiers, prices and supported versions change, and memory is often out of date (AWS App Runner, once a common recommendation, is closed to new customers). Before recommending or setting up a service, check the provider's current official documentation (`source-driven-development` has the method: exact version, official page, source named) for: open to new customers, supported framework version, region, limits, price. If you can't check, name the service, mark it "unchecked" in the blueprint and give the official page to confirm. Never invent a service, command, flag or price.

When the stack has an official skill, offer it once from [stack packs](stack-packs.md).

## Jobs every stack must cover

Fill this in for the project's stack, in the blueprint. Leave out a job the site doesn't need, with the reason.

| Job | Decide | Proof before launch |
| --- | --- | --- |
| Pages and server code | Where each runs, and the runtime version | The production build runs, not only the dev server |
| Data | Engine, who can reach it, migrations | A saved record survives a redeploy; another user can't read it |
| Files and images | Storage, private or public, upload limits | A private file's direct link is refused |
| Login | The stack's maintained auth, never home-made | A logged-out or lower-role request is denied by the server |
| Email | Sending service and sender domain | A real message arrives at an outside address |
| Payments | The provider's hosted checkout | A test payment and a repeated webhook give one order |
| Background jobs | Queue or schedule, only if needed | A failed job retries once and is visible |
| Secrets | The host's secret store, per environment | None in the repository, browser files or logs |
| Domain and HTTPS | DNS owner, certificate, renewal | The live address works; plain HTTP redirects |
| Logs and alerts | Where errors go, who is told | A forced error shows up there |
| Backups and undo | What is copied, how to roll back | One restore and one rollback were tried |
| Cost | Monthly estimate and what makes it grow | A spending alert reaches a real person |

## Before touching a cloud account

- The developer creates the account, signs in and enters payment details; never ask for keys, passwords or codes in chat. Use their already signed-in tool or a short-lived login, not long-lived keys.
- First, once: extra sign-in protection on the main account, a separate everyday user with only the access needed, and a spending alert. Alerts warn; they don't stop charges.
- Before creating anything, list each resource, its region, what it costs while idle, and how to delete it. Create it only after a yes.
- Never open storage, a database or an admin port to everyone to make an error go away. Find the missing permission.
- Keep the setup in files in the repository (the platform's config or an infrastructure tool), so it can be repeated and reviewed. One tool per project.
- Separate test and live data. Changing or deleting live resources is always its own question.

## Release loop

1. Run the checks and the production build locally.
2. Deploy to a preview or staging address and walk the main flow there.
3. Show the developer the address and what was checked. Go live only when they ask.
4. On the live address, repeat the main flow, then check the logs.
5. If something breaks, roll back first, then find the cause.

A provider saying "deployed" is not proof that the site works.

## Platform notes

Starting points to check against current docs, not a shopping list. Pick one row's simplest option that does the job.

| Platform | Usual shape | Watch for |
| --- | --- | --- |
| AWS | Pages or a full-stack framework: Amplify. Static files with more control: a private S3 bucket behind CloudFront. Server code: Lambda, or containers on ECS. Data: RDS or Aurora for related records such as orders; DynamoDB when the lookups are known and simple. Login: Cognito or the framework's own. Email: SES | CloudFront certificates must be in us-east-1. New SES accounts can only email verified addresses until AWS approves production access, so ask early. Databases, load balancers and network gateways can cost money with no visitors. Give code a role, not access keys |
| Azure | Static Web Apps, App Service or Container Apps; Azure SQL or PostgreSQL; Entra External ID; Key Vault | Which plan sleeps or bills when idle; use managed identities, not stored passwords |
| Google Cloud, Firebase | Firebase Hosting or App Hosting, Cloud Run; Firestore or Cloud SQL; Firebase Auth | Security rules on every collection and bucket before launch; test the denied case |
| Vercel, Netlify, Cloudflare | Connect the repository, get a preview per change, add a managed database | Function time and size limits; business use on free plans (Vercel's Hobby plan is for non-commercial use only); which Node features the runtime supports |
| Supabase and similar | Database, login and files in one service, with any front end | Row-level security on every table; free projects may pause |
| Containers or a VPS | One image or one server, a reverse proxy with HTTPS, a managed database when possible | The developer now owns updates, firewall, backups and restarts; say so before they pick it |
| WordPress with a page builder (Elementor and similar) | Pages live in the database, not in the code; custom code goes in a child theme or a small plugin | Work on a staging copy with a backup first, never edit the parent theme or a plugin's files, keep add-ons few and updated, and check the page on a phone and logged out after clearing the cache |
| Shared hosting (cPanel) | WordPress, Laravel or plain PHP, with the host's MySQL | Only the public folder may be web-visible, never `.env`; often no background workers, so use the host's scheduler; keep a copy to roll back to |

Laravel has [its own page](laravel.md). Languages differ less than they seem. For any framework (Django, Rails, Laravel, Spring, ASP.NET, Express, Go, others), find its own way to do these and use it: migrations, form and input validation, access checks, sessions, CSRF protection, tests, config per environment, a production server. Don't port habits or libraries from another ecosystem.
