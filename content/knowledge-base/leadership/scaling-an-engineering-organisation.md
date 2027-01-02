---
title: "Scaling an engineering organisation from 10 to 100"
section: organisation
order: 2
summary: "What worked for one team of ten stops working at thirty and breaks at a hundred: decisions slow down, ownership blurs, and the best engineers spend their days in meetings."
updated: 2027-01-01
---

## Signs you need it

- Everyone reports to one or two people.
- Nobody is sure which team owns a service or a customer problem.
- Releases need several teams to coordinate every time.
- Senior engineers leave because the only way up is management.

## How the shape changes

| Size | What works | What to add |
|---|---|---|
| **About 10** | One team, the leader codes and manages, little process | Basic CI/CD, code review, on-call |
| **About 30** | Three or four teams, each owning a product area | First engineering managers, team charters, a simple planning rhythm |
| **About 60** | Groups of teams with a manager of managers | A platform team, architecture review for big decisions, a career ladder |
| **About 100** | Several groups aligned to business lines | Directors, shared engineering standards, an internal tools or developer experience team |

## The principles

1. **Teams own things end to end.** Each team owns a product area or service, including building, running and supporting it. Aim for five to eight people per team, and design team boundaries so most work doesn't need another team (the structure of your software tends to mirror the structure of your teams, so design both together).
2. **Managers lead people; tech leads lead the technical direction.** Keep each manager's team to about five to eight direct reports, so they have time for every person.
3. **Two career paths.** Senior engineers need a way to grow in scope and pay without managing people: staff and principal roles with clear expectations.
4. **A platform team** builds the shared tools, pipelines and infrastructure, so product teams don't each rebuild them. Treat the other teams as its customers.
5. **Hire ahead of need, but not too far ahead.** Growing faster than about 50% a year usually dilutes culture and quality. Invest in onboarding so new hires are productive within weeks.
6. **Write things down**: decision records, service ownership, how planning works. What was shared knowledge at ten people has to be documented at a hundred.

## What to watch out for

- **Reorganise rarely.** Each reorg costs months of productivity. Change structure when the strategy changes, not to fix one person's performance.
- **Promoting your best engineer to manager** can lose you a great engineer and gain you an unhappy manager. Make it a choice, with training.
- **Don't copy a big company's process** at your size. Add process when a specific problem appears, and remove it when the problem goes away.
