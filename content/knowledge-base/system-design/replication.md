---
title: "Database replication"
section: data
order: 2
summary: "Your database is a single point of failure: if it goes down, the business stops. Heavy reporting queries also slow down everyday use."
updated: 2026-12-28
---

## Signs you have it

- No live copy of the database exists
- Reports and dashboards slow the main app
- Recovering from a failure would mean restoring a backup

## The fix

Keep one or more live copies (replicas) of the database that stay in sync with the main one. Send reports and read-heavy pages to the replicas, and fail over to a replica automatically if the main database fails.

## What to watch out for

- Replicas run slightly behind. A user who saves something and immediately reloads may not see their change unless that read goes to the main database.
- Replicas help with reads, not writes. If writes are the bottleneck, look at queries, indexes or sharding instead.
- Test failover regularly. One that has never been tried usually fails when you need it.
