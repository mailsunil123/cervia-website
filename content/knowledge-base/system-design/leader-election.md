---
title: "Leader election"
section: agreement
order: 3
summary: "Two servers both believe they're in charge (“split brain”), so scheduled jobs run twice, or both accept conflicting changes."
updated: 2026-12-28
---

## Signs you have it

- Scheduled jobs occasionally run twice
- Conflicting writes after a network glitch
- Failover that leaves two “primary” servers

## The fix

Use a proven coordination service (such as etcd, ZooKeeper or Consul, or a managed database lock) to choose exactly one leader. A leader only stays in charge while a majority of nodes agree, and every action carries a “term” number so commands from an old leader are rejected.

## What to watch out for

- Don't build your own election logic. It's one of the hardest problems in computing; use battle-tested tools.
- Test with a network split, not just by stopping a server: a cut-off old leader that keeps running is the dangerous case.
- Keep the leader's job small, so a change of leader is quick and harmless.
