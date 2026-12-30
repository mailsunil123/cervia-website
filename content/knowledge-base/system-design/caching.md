---
title: "Caching"
section: data
order: 1
summary: "The same slow database queries or API calls run again and again, making pages slow and the database overloaded."
updated: 2026-12-28
---

## Signs you have it

- A handful of queries take most of the database time
- The same data is read far more often than it changes
- Pages slow down sharply at peak times

## The fix

First find out why it's slow: a missing index or an inefficient query is often the real fix. Then keep frequently read results in fast memory (such as Redis) for a set time, so most requests never reach the database.

## What to watch out for

- Users can see out-of-date data. Decide how stale is acceptable, and clear the cache whenever the data changes.
- When a popular cached item expires, thousands of requests can hit the database at once. Refresh popular items ahead of time.
- A cache can hide a problem that comes back the moment the cache is empty, for example after a restart.
