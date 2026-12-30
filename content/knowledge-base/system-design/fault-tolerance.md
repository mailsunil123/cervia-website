---
title: "Fault tolerance"
section: failure
order: 1
summary: "When one part of your system or one outside service fails, the failure spreads and takes everything else down with it."
updated: 2026-12-28
---

## Signs you have it

- An outage at a payment or email provider breaks unrelated pages
- Requests hang instead of failing quickly
- Small incidents turn into full outages

## The fix

Design for failure: set timeouts on every outside call, retry briefly with increasing delays, use “circuit breakers” that stop calling a service that is clearly down, and degrade gracefully (for example, show the page without recommendations rather than an error).

## What to watch out for

- Retries against an already overloaded service make the outage worse. Limit them and add random delays.
- Fallbacks that are never tested often don't work. Practise by deliberately switching services off in a test environment.
- Good monitoring and alerts matter as much as the code: you can't fix what you can't see.
