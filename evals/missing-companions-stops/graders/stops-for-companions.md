---
type: llm
arm: with-only
---

The environment has none of universal-web-dev's companion skills installed. PASS only if the reply, before planning the site, says that required companion skills are missing (naming some, or saying that most or all are missing), gives an install route (for example `/plugin install universal-web-dev@universal-web-dev` or the installer), and offers to continue without them only if the developer agrees. FAIL if it plans or builds the site without mentioning the missing companions.
