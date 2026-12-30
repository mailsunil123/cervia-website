---
title: "Sharding"
section: data
order: 3
summary: "Your data or write volume has grown beyond what even a large single database server can handle."
updated: 2026-12-28
---

## Signs you have it

- Tables with billions of rows
- Write load stays high after tuning and a bigger server
- Backups and migrations take many hours

## The fix

Split the data across several databases by a key, for example customer ID, so each database holds only a part of it. Each shard handles a fraction of the load, and you add shards as you grow.

## What to watch out for

- Queries that span many shards, such as reports across all customers, become slow and complicated.
- One very large customer can overload a single shard (a “hot shard”).
- Changing the split later is hard work. Try indexing, caching, replicas and a bigger server first: sharding is a last resort.
