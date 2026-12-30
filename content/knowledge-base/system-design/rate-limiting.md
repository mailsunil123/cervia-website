---
title: "Rate limiting"
section: traffic
order: 3
summary: "One customer's script, a scraper or an attacker floods your service with requests, and everyone else's experience suffers."
updated: 2026-12-28
---

## Signs you have it

- Sudden traffic spikes from a few IPs or API keys
- Login pages hit by thousands of password attempts
- Costs jump with no matching rise in real customers

## The fix

Limit how many requests each user, API key or IP address can make in a given time, for example 100 per minute. Requests over the limit get a clear “too many requests” answer with a time to retry, instead of slowing the whole system down.

## What to watch out for

- Many people in one office can share an IP address. Limit by account or API key where you can.
- With several servers, the counters must be shared (for example in Redis), or each server enforces its own separate limit.
- Set limits from real usage data, so normal busy customers are never blocked.
