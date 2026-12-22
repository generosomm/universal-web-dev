# Security by default

Read the sections that match the work: at kickoff for the site's risk level, for every slice that touches login, data, forms, uploads, payments, webhooks or AI features, and at release. Attackers now use AI to find and exploit weak sites quickly, so these are defaults, not extras. For a code review against the full OWASP lists, use `owasp-security`.

Never call a site "secure", "hack-proof" or "safe": say which checks ran and what they found. This guidance does not replace a professional penetration test for sites that hold money, health or other sensitive data; recommend one to the developer when that applies.

## Risk level

Pick one at kickoff and record it in the plan; it decides how many sections below apply.

| Site | Main risks | Sections |
| --- | --- | --- |
| Static page or portfolio, no forms | Defacement through hosting or supply chain, leaked keys | Secrets, Supply chain, Headers |
| Marketing site with forms or email | Spam, abuse, header injection, leaked keys | Add Forms |
| Shop, booking or payments | Fraud, price tampering, forged webhooks | Add Payments and webhooks, Data access |
| Accounts, portal, dashboard, business system | Broken access control, account takeover, data leaks | All except AI unless it has AI features |
| AI features (chat, generation, agents, RAG) | Prompt injection, data leaks, runaway cost | Add AI features |

## Secrets (OWASP A02, A04)

- No private key, service-role key, database URL or token in browser code, public build variables (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_` and similar), Git history, logs, screenshots or client handovers.
- `.env` files stay git-ignored; ship an `.env.example` with placeholder names only.
- A leaked secret is rotated by its owner, not just deleted from the code. Tell the developer which secret and where, without printing its value.

## Access control and login (A01, A07)

- Check authorization on the server for every request that reads or changes data, by owner, role and tenant. Hiding a button is not access control.
- Test the denied case for each protected action: another user's record ID, a lower role, a logged-out request.
- Use the framework's or provider's maintained auth. Don't write password hashing, tokens or sessions by hand.
- Sessions: `Secure`, `HttpOnly` and `SameSite` cookies, expiry, logout that ends the session, and rotation after login.
- Rate-limit login, sign-up, password reset and one-time codes. Offer MFA for admin accounts.
- Password reset and invite links: single use, short expiry, no account enumeration in messages.

## Data access (A01, A05)

- Hosted databases reached from the browser (Supabase, Firebase and similar): row-level security or security rules on every table and bucket before launch. A public key is safe only with those rules; `supabase-postgres-best-practices` covers Postgres policies.
- Parameterized queries or the ORM's query builder; never build SQL, NoSQL filters or shell commands from user input.
- Return only the fields the screen needs; no full user records to the client.

## Forms (A05, A06)

- Validate on the server with a schema: type, length, format, allowed values. Client checks are for usability only.
- Rate limits and a spam defence on public forms (honeypot field, time check, or a provider challenge when abuse is real).
- Contact forms that send email: fixed recipient, no user input in mail headers, and SPF, DKIM and DMARC set up for the sending domain so mail arrives.
- Escape output by default (the framework's templating). Treat raw HTML rendering (`dangerouslySetInnerHTML`, `v-html`, `innerHTML`) as a review point; sanitize with a maintained library when it is unavoidable.

## Uploads (A01, A05)

- Allowlist file types by content, not just extension; cap size; rename files; store outside the web root or in object storage with private access by default.
- Serve user files from a separate domain or with `Content-Disposition: attachment`; never execute or include them.

## Payments and webhooks (A06, A08)

- Prices, totals, discounts and stock come from the server, never from the request.
- Use the provider's hosted checkout or elements, so card data never touches the site.
- Verify every webhook signature, handle repeats idempotently, and confirm the payment with the provider before fulfilling.
- Use test mode until the developer approves live keys.

## Headers and transport (A02)

- HTTPS everywhere with HTTP redirects and HSTS once HTTPS is confirmed.
- A Content Security Policy that fits the site (start report-only when adding one to an existing site), `frame-ancestors` or `X-Frame-Options` against clickjacking, `X-Content-Type-Options: nosniff`, a `Referrer-Policy`, and a `Permissions-Policy` for unused features.
- Configure these in the host or framework the project uses, and check the delivered headers on the live URL.

## Supply chain (A03, A08)

- Commit the lockfile, make every build use exactly its locked versions, and run the package manager's audit before release. Fix or explain high and critical findings.
- Before adding a package, check it exists, is maintained and is the one intended: AI assistants sometimes suggest packages that don't exist, and attackers register those names.
- Load third-party scripts only when needed, from the provider's official URL, with Subresource Integrity where the provider supports it.
- Treat agent skills, plugins and MCP servers like packages: use only reviewed, pinned sources.

## Errors and logging (A09, A10)

- Users see a friendly message; stack traces, SQL and internal paths stay in server logs.
- Fail closed: if an authorization or payment check errors, deny the action.
- Log sign-ins, failed sign-ins, permission denials, payments and admin changes, without passwords, tokens or full card or ID numbers. Say who gets alerted, or record that nobody does yet.

## AI features (OWASP Top 10 for LLM Applications)

- Treat model output as untrusted input: escape it before rendering, validate it before it reaches a database, shell, URL fetch or another tool.
- Assume prompt injection: text from users, web pages, files and emails can carry instructions. Keep instructions and untrusted content separate, and never let fetched content trigger actions on its own.
- Give AI tools the least access that works: read-only by default, per-user data scoping, and human confirmation for sending, paying or deleting.
- Keep API keys server-side, put no secrets or other users' data in prompts, and don't rely on the system prompt staying private.
- Cap cost and abuse on every AI endpoint with all three: a per-user rate limit (for example, messages per minute per signed-in account), size limits on each request and reply (input length, `max_tokens`, tool rounds), and a spending cap or alert at the provider. Size limits alone don't stop one account from sending thousands of requests.

## Release gate

Before calling a site ready, record what ran: the risk-level sections above, the dependency audit, a secret search of the repository and build output, the denied-access tests, the delivered headers, and an `owasp-security` review of the code that handles login, data, payments or AI. Unrun checks are listed as not run. An exposed secret, missing server authorization, or a database readable without rules blocks launch.

## Sources

- [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [OWASP ASVS](https://asvs.owasp.org/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

## Data safety and privacy

Plan these in the blueprint:

- Backups for stored data, with one restore actually tested before launch.
- Where each secret lives (host environment settings, a secrets manager); an `.env.example` with names only, never real values.
- A privacy notice whenever the site collects names, emails, phone numbers, orders or uses analytics; terms for shops, bookings and accounts; cookie consent where analytics or ads set cookies. Draft them as templates for the developer or client to review; they are not legal advice.
