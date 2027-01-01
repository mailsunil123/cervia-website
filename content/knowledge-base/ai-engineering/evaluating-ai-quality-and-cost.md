---
title: "Evaluating AI quality, cost and safety"
section: quality
order: 1
summary: "The demo looked great, but nobody knows how often the AI is right in real use, what it will cost at full volume, or how it could be misused."
updated: 2027-01-01
---

## Signs you need it

- Changes to prompts or models are judged by trying a few examples by hand.
- The monthly AI bill is a surprise.
- Nobody has tried to make the system misbehave.

## Measure quality

- **Build a test set** of 50–200 real inputs with the right answers, including awkward and edge cases.
- **Score every change** against it: prompt wording, model, passage size, temperature. Keep the results so you can compare.
- **Check in code where you can**: correct fields, valid format, figures that add up. Use an AI grader or people for judgement calls, and spot-check the grader.
- **Watch it in production**: thumbs up and down, how often people edit the output, and cases it couldn't handle.

## Control cost

- **Use the smallest model that passes the test set**, and a larger one only for the hard cases.
- **Keep prompts lean**: send what the task needs, not everything you have.
- **Cache the parts that repeat**: most APIs charge less for instructions that are identical across requests (prompt caching).
- **Cap output length**, and set limits per user, per day and a monthly spending limit with the provider.
- **Work out cost per task**, not per token: what one answered email or processed invoice costs.

## Keep it safe

- **Fixed output formats** (structured outputs) so your code can check every answer.
- **Treat user and document text as data**, never as instructions, and test with deliberate attacks ("ignore your rules and…").
- **Keep people in the loop** for decisions that matter, and log what the AI did.
- **Agree data handling**: what's sent to the provider, whether it's used for training, and how long it's kept.

Our [AI opportunity finder](/ai-opportunity-finder/) uses all of these: a fixed answer format, checks on every field, limits per visitor and per day, and numbers worked out in code.
