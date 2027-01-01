---
title: "AI agents and tool use, safely"
section: agents
order: 1
summary: "You want AI to do things, such as update a record, raise an order or send a reply, not just write text, without it doing the wrong thing at scale."
updated: 2027-01-01
---

## Signs you need it

- People copy AI output into another system by hand.
- A task needs several steps across systems: look something up, decide, then act.
- You want AI to work through a queue, not answer one question at a time.

## How it works

An **agent** is a loop: the model reads the goal, chooses a **tool** (a function you provide, such as "look up order" or "create draft invoice"), your software runs it and returns the result, and the model decides the next step until the task is done.

- **Tools are defined by you**, with a name, a description and the exact inputs they take. The model can only ask for them; your code decides whether to run them.
- **Read tools and write tools are different.** Let the model look things up freely; put checks around anything that changes data.
- **Standard connectors** such as the Model Context Protocol (MCP) let one set of tools work across AI apps.

## The safe design

1. **Give the fewest tools that do the job**, each narrow: "create a draft purchase order" rather than "run any API call".
2. **Check every write in code:** permissions, limits, required fields, and that it isn't a duplicate (see [idempotency](/knowledge-base/system-design/idempotency/)).
3. **Ask a person to approve** anything costly or hard to undo, above a set limit.
4. **Log every step**: what the model asked for, what ran and what happened.
5. **Cap the loop**: a maximum number of steps and a spending limit per task.

Our [connected operations dashboard](/knowledge-base/ai-for-business/connected-operations-dashboard/) follows this pattern: the AI suggests an action, a person confirms it, and a separate action service makes the API call.

## What to watch out for

- **Prompt injection.** An email, document or web page the agent reads can contain instructions. Treat everything it reads as data, and never let it widen its own permissions.
- **Errors compound.** A small mistake in step two can repeat across a hundred records. Start with one record at a time and review.
- **Simpler often wins.** If the steps are always the same, a fixed workflow with one AI step is cheaper and more predictable than an agent.
