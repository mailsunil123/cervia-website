---
title: "The CAP trade-off"
section: agreement
order: 1
summary: "When servers lose contact with each other, your system must choose: keep answering (possibly with out-of-date data) or refuse until they agree."
updated: 2026-12-28
---

## Signs you have it

- Systems spread across data centres or regions
- Unclear behaviour when the network between servers fails
- Debates about whether data can ever be “slightly wrong”

## The fix

Accept that network splits will happen, then decide per feature what matters more. Payments and stock levels should usually stay correct even if that means briefly refusing requests; likes, views and recommendations can stay available and catch up later.

## What to watch out for

- It isn't one choice for the whole system. Different features can make different choices.
- Most of the time there is no network split. The everyday trade-off is between speed and freshness.
- Write the decision down, so everyone knows what the system does when things go wrong.
