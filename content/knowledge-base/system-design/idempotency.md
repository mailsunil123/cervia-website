---
title: "Idempotency (preventing double actions)"
section: failure
order: 2
summary: "A customer is charged twice, or an order is created twice, because they double-clicked, refreshed, or the system retried after a timeout."
updated: 2026-12-28
---

## Signs you have it

- Duplicate payments or orders in your records
- Refund requests for “double charges”
- Retries after timeouts create extra records

## The fix

Make important actions safe to repeat. Each request carries a unique key (an “idempotency key”); the server remembers which keys it has already handled and returns the original result instead of doing the work again. Database unique constraints add a second safety net.

## What to watch out for

- The key must be created once per action, on the client, not regenerated on each retry.
- Decide how long to remember keys, and make sure they're stored safely even if the server crashes mid-way.
- Apply it everywhere money or stock changes, not just on the obvious payment button.
