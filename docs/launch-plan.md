# Launch and growth plan

Goal: make Universal Web Dev the free web-development skill people recommend first. Nobody controls rankings; installs, stars and word of mouth follow from three things this plan works on: it measurably helps, it's easy to start, and people hear about it from someone they trust.

Every post, listing and submission below is sent by the maintainer. The assistant drafts; the maintainer reviews and publishes.

## 1. Be worth recommending (ongoing)

- **Prove uplift.** Keep adding eval cases where plain Claude gets it wrong and the skill gets it right (the discount-price case is the first; the AI order-assistant case does not show uplift yet). Publish the numbers, including the cases where it doesn't help.
- **Weekly upkeep.** Review the pin-check issue each Monday, move safe pins, regenerate the plugin dependencies (`python scripts/build-marketplace.py`), and note changes in a short changelog.
- **Answer issues within a few days.** Early users judge a project by its issue tracker.
- **Release notes.** Tag each release in git (for example `v2.0.0`) and write three plain-language lines on what changed. Plugin installs follow the latest commit, since `plugin.json` has no version.

## 2. Easy to find (week 1)

| Where | How | Cost |
| --- | --- | --- |
| GitHub | Topics (`claude-code`, `claude-skills`, `agent-skills`, `web-development`, `website-builder`), a social preview image, a pinned "Start here" issue | Free |
| Claude plugin directory | Submit the plugin bundle at claude.ai/directory/manage (needs a paid Claude plan; validate in the form first) | Free with a paid plan |
| skills.sh | Check `npx skills add generosomm/universal-web-dev --list` finds it; if it isn't listed after installs, open an issue on vercel-labs/skills with the repo URL and install command | Free |
| Agensi | List it as a free skill in the Frontend & Web Apps category | Free |
| Awesome lists | One pull request each to travisvn/awesome-claude-skills and other active lists; follow each list's contributing rules | Free |
| Showcase website | Links to all of the above; see [showcase site plan](showcase-site-plan.md) | Domain optional |

## 3. Tell people (weeks 2–6)

One honest launch post per channel, each adapted to the channel's rules on self-promotion, with a demo.

- **Demo video (60–90 s):** idea → plan → built page → Launch Readiness Score, recorded from a real session. Reused everywhere.
- **Reddit:** r/ClaudeAI and r/ClaudeCode (show the workflow and the eval results); r/webdev and r/freelance only where their rules allow tools, framed around the client workflow.
- **Hacker News:** a "Show HN" with the showcase site, the evals and what doesn't work yet.
- **Dev.to or Hashnode article:** "What I learned building a skill that coordinates 34 other skills": pinning, plugin dependencies, evals that showed no uplift and how that changed the skill.
- **X, Threads, LinkedIn, Facebook developer groups (including Philippine groups):** short clips of the demo; one post per feature (client workflow, security defaults, honest score).
- **Product Hunt:** once the showcase site is live.
- **Community Discords:** share in showcase channels only, once.

## 4. Help first-time users succeed (ongoing)

- A "Start here" page on the site: what a skill is, two install commands, the first prompt to try.
- Three starter prompts in the README: a personal site, a client site, an audit.
- A short troubleshooting section (already in the README FAQ).

## Measures, checked monthly

GitHub stars and forks, plugin and skills.sh installs where shown, issues opened and closed, eval uplift, and site visits only if the site later adds privacy-friendly analytics.

## Honesty rules

No bought stars, fake reviews, invented user counts or "#1" claims. Credit every companion's author. Don't post the same message to many places at once.
