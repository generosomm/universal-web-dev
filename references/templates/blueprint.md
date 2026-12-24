# Blueprint: <project name>

Phase: 1 Blueprint
Risk: <security risk level>
Approved by <who> on <date>: blueprint

Mark each line **decided** (developer chose it) or **recommended** (your proposal). No blank lines at approval: write "not needed" with a reason. No invented prices, reviews or business facts.

## Goal and visitors
- Site type and main goal:
- Who visits, and the one thing each must do:
- What success looks like:

## Pages and flow
- Pages, navigation and URLs:
- Flow of each key page (each step, and errors):

## Features
| Feature | Tier (must-have / small touch / later) | Needs behind the scenes | Ticked |
| --- | --- | --- | --- |

## Design
- Picked direction (from at least 3 quick sketches, then its full look):
- Locked tokens: see DESIGN.md

## Content
| Item | Who supplies it | Due | Status |
| --- | --- | --- | --- |

## SEO
- Titles, descriptions, URL plan, sitemap, structured data:

## Stack and hosting
- Framework and why (or "already chosen by <who>"):
- How the stack covers each job (data, files, login, email, payments, secrets, logs, backups, undo):
- Checked against current official docs, or "unchecked":
- Hosting, domain, email, staging site:
- Folder map, kept in:
- Checks on every change:

## Data, accounts and security
- Database and data model:
- Accounts, roles and who can see or change what:
- Risk level and its defaults:
- Expected size: records now and in two years, users at the busiest hour:
- Backups, restore test, where secrets are kept (`.env.example`):

## Reuse
| Part | Source, or from scratch and why | License, upkeep, fit checked? | Restyled to match by |
| --- | --- | --- | --- |

- Built just for this business, why:

## Logging and errors
- What users see on failure (with a reference code):
- Server logs (no secrets) and error tracker:
- Audit trail (who changed what), if records matter:
- Who gets alerted:
- How long logs are kept, who reads them:

## Privacy and legal
- Privacy notice, terms, cookie consent:

## Quality targets
- Accessibility: WCAG 2.2 AA
- Speed budget (page weight, load time):

## Costs and accounts
Costs not checked on the provider's pricing page are marked "unchecked".

- What makes the bill grow:
- Spending alert, set up first, and who gets it:
- Cloud account safety (extra sign-in protection, everyday user with limited access, no long-lived keys):

| Account or service | Monthly cost | In whose name |
| --- | --- | --- |

## Records and testing
- Status records and where they live:
- Testing plan (denied, invalid, failure cases):

## Launch, handover and care
- Launch steps:
- Handover:
- Care plan (updates, renewals, who fixes what):

## Helpers
- Helpers: <yes / no>
- Match model, effort: <yes / no>

## Client work (if someone else approves)
- Decision maker and gates:
- Questions for the developer to send:
