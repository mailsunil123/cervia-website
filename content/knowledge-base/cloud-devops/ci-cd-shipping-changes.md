---
title: "CI/CD: shipping changes safely"
section: delivery
order: 1
summary: "Releases are slow, stressful and break things, so the team ships less often, and each release carries more risk."
updated: 2027-01-01
---

## Signs you need it

- Releasing takes a person, a checklist and a quiet afternoon.
- Bugs reach customers that a test would have caught.
- "It works on my machine" comes up often.
- Nobody is sure what's running in production.

## The fix

**Continuous integration (CI)** builds and tests every change automatically before it's merged. **Continuous delivery (CD)** deploys it the same way every time.

1. **Keep everything in version control**: code, configuration and infrastructure definitions.
2. **Run tests on every pull request**, and block merging when they fail: many fast unit tests, fewer API tests, and a small set of end-to-end tests for the journeys that matter most (sign-up, checkout, billing).
3. **Build once, deploy the same artifact** to test, staging and production.
4. **Deploy automatically to staging**, and to production with one click or automatically once checks pass.
5. **Make rollback easy**: keep the previous version ready, and use feature flags to switch new features off without a redeploy.

Common tools: GitHub Actions, GitLab CI or Azure DevOps for pipelines; Playwright or Cypress for browser tests; Terraform or similar for infrastructure.

## What to watch out for

- **Flaky tests** destroy trust in the pipeline. Track them and fix or remove them every week.
- **Database changes** need extra care: make them backwards compatible so old and new code can run side by side during a deploy.
- **Secrets** belong in the pipeline's secret store, never in the code.
- **Start small**: one pipeline that runs tests on every pull request already pays off. Add automated deploys next.
