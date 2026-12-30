---
title: "Consistency models"
section: agreement
order: 2
summary: "Users see old data, or different users see different data, which leads to confusion, support tickets and lost trust."
updated: 2026-12-28
---

## Signs you have it

- “I saved it but it's not there” support tickets
- Two screens show different numbers for the same thing
- Data that “fixes itself” after a few seconds

## The fix

Choose the right level of consistency for each feature. Strong consistency means everyone always sees the latest data (slower, but essential for balances). “Read your own writes” means each user always sees their own changes. Eventual consistency means everyone catches up within moments (fast, fine for feeds and counters).

## What to watch out for

- Stronger consistency costs speed and availability. Use it where it truly matters.
- Most “my change disappeared” bugs are fixed by reading a user's own data from the main database right after they change it.
- Caches and replicas each add their own delay. Count them all when deciding what users will see.
