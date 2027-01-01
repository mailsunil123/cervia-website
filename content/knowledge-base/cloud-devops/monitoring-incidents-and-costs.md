---
title: "Monitoring, incidents and cloud costs"
section: operations
order: 1
summary: "Customers notice problems before you do, nobody knows who should respond, and the cloud bill keeps growing for reasons no one can explain."
updated: 2027-01-01
---

## Signs you need it

- You hear about outages from customers.
- Alerts fire so often that people ignore them.
- Fixing an incident starts with "who knows how this works?"
- The cloud bill rises faster than your usage.

## Monitoring

- **Logs, metrics and traces**: logs say what happened, metrics show trends (requests, errors, response time), traces follow one request across services.
- **Measure what users feel**: error rate and response time on key pages and APIs, plus a simple outside check that the site is up.
- **Set targets (SLOs)**, such as "99.9% of checkout requests succeed", and alert when you're at risk of missing them, not on every spike.
- **Every alert needs an owner and an action.** If nobody would do anything, it isn't an alert.

## Incidents

1. **Know who's on call**, and how they're reached.
2. **Fix first, investigate second**: roll back, switch off the feature, or scale up.
3. **Keep a short written runbook** for the common problems.
4. **Write a blameless review** afterwards: what happened, why, and the one or two changes that prevent it.

## Cloud costs

- **Tag everything** by product and environment, so the bill can be read.
- **Switch off what isn't used**: test environments at night, old snapshots, forgotten servers.
- **Right-size**: most servers and databases are bigger than they need to be.
- **Commit for steady workloads** with reserved or savings plans, and set budget alerts.
- **Watch the hidden costs**: data transfer, logs kept forever and per-request AI or API charges.

## What to watch out for

- **Too many tools**: one place for logs, metrics and alerts beats five.
- **Logs can hold personal data**: mask it and set retention periods.
