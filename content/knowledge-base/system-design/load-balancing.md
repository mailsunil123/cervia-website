---
title: "Load balancing"
section: traffic
order: 1
summary: "Your site slows to a crawl at busy times, and if the one server running it goes down, everything goes down with it."
updated: 2026-12-28
---

## Signs you have it

- Response times climb as traffic grows
- CPU on a single server sits near 100%
- Any restart or deploy means downtime

## The fix

Run several identical copies of your application and put a load balancer in front of them. It spreads incoming requests across the copies and uses health checks to stop sending traffic to any copy that fails, so you can also add capacity by simply adding servers.

## What to watch out for

- If login sessions or uploads are stored on one server, users get logged out when they land on another. Keep servers stateless and store sessions in a shared store.
- The load balancer itself must not become the new single point of failure. Use a managed, redundant one.
- More servers won't help if the real bottleneck is the database behind them.
