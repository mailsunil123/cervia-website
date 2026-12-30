---
title: "Delivery guarantees"
section: background
order: 2
summary: "Messages between parts of your system occasionally go missing, or get processed twice, causing lost orders or duplicate emails."
updated: 2026-12-28
---

## Signs you have it

- Rare missing orders or notifications
- Customers receive the same email twice
- Numbers in two systems never quite match

## The fix

Understand the guarantee your queue gives. “At most once” can lose messages; “at least once” never loses them but may deliver some twice. The reliable approach is at-least-once delivery combined with handlers that safely ignore duplicates, plus a “dead letter” queue for messages that keep failing.

## What to watch out for

- “Exactly once” delivery is mostly a marketing promise. In practice it means at-least-once plus duplicate handling.
- Only acknowledge a message after the work is really done, or a crash will lose it.
- Review the dead-letter queue regularly. It's where real problems quietly pile up.
