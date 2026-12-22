# Blueprint: <project name>

Phase: 1 Blueprint
Risk: <security risk level>
Approved by <who> on <date>: blueprint

Mark each line **decided** (the developer chose it) or **recommended** (your proposal, waiting for approval). Write "not needed" with a reason rather than deleting a section. No invented prices, reviews or business facts.

## Goal and visitors
- Site type and main goal:
- Who visits, and the one thing each must do:
- What success looks like:

## Pages and flow
- Pages, navigation and URLs:
- Flow of each key page (step by step, with what happens on errors):

## Features
| Feature | Tier (must-have / small touch / later) | Needs behind the scenes | Ticked |
| --- | --- | --- | --- |

## Design
- Picked direction (from at least 3 previews):
- Locked tokens: see DESIGN.md

## Content
| Item | Who supplies it | Due | Status |
| --- | --- | --- | --- |

## SEO
- Titles and descriptions, URL plan, sitemap, structured data:

## Stack and hosting
- Framework and why (or "already chosen by <who>"):
- How the stack covers each job (data, files, login, email, payments, secrets, logs, backups, undo):
- Checked against current official docs, or "unchecked":
- Hosting, domain, email, staging site:

## Data, accounts and security
- Database and data model:
- Accounts, roles and who can see or change what:
- Risk level and its defaults:
- Expected size: records now and in two years, users at the busiest hour:
- Backups and restore test; where secrets are kept (`.env.example`, no real values):

## Reuse
| Part | Source and license | Maintained? | Fits the stack? |
| --- | --- | --- | --- |

## Logging and errors
- What users see when something fails (with a reference code to search by):
- Server logs (no secrets) and error tracker:
- Audit trail (who changed what), if records matter:
- Who gets alerted:
- How long logs are kept, and who can read them:

## Privacy and legal
- Privacy notice, terms, cookie consent:

## Quality targets
- Accessibility: WCAG 2.2 AA
- Speed budget (page weight, load time):

## Costs and accounts
Costs not checked on the provider's pricing page are marked "unchecked".

- What makes the bill grow:
- Spending alert, set up before anything is created, and who gets it:
- Cloud account safety (extra sign-in protection, an everyday user with limited access, no long-lived keys in the project):

| Account or service | Monthly cost | In whose name |
| --- | --- | --- |

## Records and testing
- Status records and where they live:
- Testing plan (including denied, invalid and failure cases):

## Launch, handover and care
- Launch steps:
- Handover:
- Care plan (updates, renewals, who fixes what):

## Helpers
- Use helpers for big jobs: <yes / no>

## Client work (if someone else approves)
- Decision maker and gates:
- Questions for the developer to send:
