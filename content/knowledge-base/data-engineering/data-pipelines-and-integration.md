---
title: "Data pipelines and integration"
section: pipelines
order: 1
summary: "The data you need is spread across Shopify, QuickBooks, a CRM and spreadsheets, so every report starts with exports, copy and paste, and arguments about whose numbers are right."
updated: 2027-01-01
---

## Signs you need it

- Reports are built by hand from exports every week or month.
- The same figure differs between systems.
- A report breaks whenever someone renames a column.

## The fix

A **data pipeline** moves data from where it's created to where it's used, the same way every time.

- **Extract** from each source through its API, a database connection or scheduled files.
- **Load** into one database or warehouse, keeping the raw copy.
- **Transform** it there into clean, joined tables for reporting. Loading first and transforming in the warehouse (ELT) makes it easy to fix a mistake and re-run.

**How fresh does it need to be?**

| Approach | Freshness | Good for |
|---|---|---|
| Nightly or hourly batch | Hours | Most reporting and finance |
| Incremental sync (only what changed) | Minutes | Dashboards, stock levels |
| Webhooks or change data capture | Seconds | Alerts, order status |

Start with the slowest option that meets the need: it's the cheapest and simplest to run.

## What to watch out for

- **Only fetch what changed**, using "updated since" filters or change feeds. It's faster and stays within API limits and fees.
- **Make every step safe to re-run**, so a retry doesn't create duplicates (see [idempotency](/knowledge-base/system-design/idempotency/)).
- **Match records across systems**: product codes, customer names and IDs rarely line up. Keep a mapping table.
- **Alert on failures and on stale data**, not just crashes. A pipeline that silently stops is worse than one that fails loudly.
- **Buy or build**: managed connectors cover common sources such as Shopify and QuickBooks; custom code is needed for in-house or self-hosted systems.

See it applied: [Connected operations dashboard](/knowledge-base/ai-for-business/connected-operations-dashboard/).
