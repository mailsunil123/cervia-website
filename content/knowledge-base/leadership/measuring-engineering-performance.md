---
title: "Measuring engineering performance"
section: organisation
order: 1
summary: "The executive team asks whether engineering is getting better, faster or more efficient, and the honest answer is a feeling, a list of projects or a count of story points."
updated: 2027-01-01
---

## Signs you need it

- Engineering is judged on deadlines met or missed, and nothing else.
- Teams are compared on velocity or lines of code.
- Nobody can say whether last year's investment in tooling or platform work paid off.

## What to measure

Measure the system, not individuals, and look at a few signals together.

**Delivery: how fast and how safely changes reach customers.** The DORA research programme, the long-running industry study of software delivery, now uses five metrics in two groups:

| Throughput | Instability |
|---|---|
| Change lead time: from commit to running in production | Change failure rate: share of deployments that cause a failure |
| Deployment frequency: how often you release | Deployment rework rate: share of deployments that are unplanned fixes for production problems |
| Failed deployment recovery time: how long to recover when a deployment fails | |

Its research keeps finding that speed and stability improve together rather than trading off.

**Reliability:** availability and response time of the services customers use, against agreed targets.

**Outcomes:** the business results the work was for, such as adoption of a feature, revenue, cost per transaction, or support tickets avoided.

**People:** engagement, regretted attrition, time to productivity for new hires, and how much time goes to unplanned work and interruptions.

**Investment mix:** the share of effort on new features, maintenance and tech debt, and unplanned work. It's often the most useful single chart for a CFO.

## How to use them

1. **Start with a baseline** for a few metrics, gathered automatically from your pipeline, incident and ticket tools.
2. **Review trends monthly**, team by team, and ask what's getting in the way rather than who is slow.
3. **Pair every speed metric with a quality one**, so nobody improves one by breaking the other.
4. **Report to executives in business terms:** "Releases went from monthly to daily, and failed changes halved, so customer features now ship in days."

## What to watch out for

- **Measures become targets.** When a number is used to rank people, people will game it. Use metrics to find problems, not to grade individuals.
- **Never compare teams on raw numbers**: a payments team and a marketing site team have different risks.
- **AI coding tools** can raise output while quietly raising rework. Watch instability as well as throughput when you adopt them.

## Sources

- The five delivery metrics: [DORA](https://dora.dev/guides/dora-metrics/)
- How the metrics changed in 2024 and 2025: [DORA history of the metrics](https://dora.dev/guides/dora-metrics/history/)
