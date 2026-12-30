---
title: "Message queues"
section: background
order: 1
summary: "Users stare at a loading spinner while your system sends emails, generates reports or talks to slow outside services, and busy moments cause timeouts."
updated: 2026-12-28
---

## Signs you have it

- Requests time out during traffic spikes
- Pages wait on emails, PDFs or third-party APIs
- A slow partner service slows down your whole app

## The fix

Put the slow work on a queue and answer the user straight away. Background workers then pick up the jobs and process them at a steady pace, so spikes are absorbed by the queue instead of your users.

## What to watch out for

- The work isn't finished when the user is told “done”. Show a clear status (“processing”, “sent”) and notify them if a job fails.
- If workers can't keep up, the queue just grows. Monitor queue length and add workers when needed.
- Jobs can fail halfway. Make each job safe to run again (see idempotency).
