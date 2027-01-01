---
title: "How large language models work"
section: foundations
order: 1
summary: "AI tools look like magic until they confidently get something wrong. Knowing what a language model actually does explains both."
updated: 2027-01-01
---

## Signs you need this

- The AI gives a fluent, confident answer that turns out to be wrong.
- Results change when you ask the same question twice.
- It "forgets" the start of a long document or conversation.
- Nobody on the team can say why one prompt works and another doesn't.

## How it works

A large language model (LLM) is trained on a huge amount of text to do one thing: predict the next piece of text. Text is split into **tokens**, roughly three-quarters of a word each, and the model picks each next token based on everything before it.

- **The context window** is everything the model can see at once: your instructions, any documents you include and the conversation so far. Anything outside it doesn't exist for the model, and you pay for every token in it.
- **The model doesn't look things up.** Unless you give it documents or tools, it answers from patterns learned in training, which can be out of date or wrong. A fluent answer isn't a checked answer.
- **Temperature** controls how adventurous each choice is. Low settings give more consistent answers; higher ones more varied writing.
- **Instructions steer it.** A clear system prompt, examples of good answers and a fixed output format change results more than most people expect.

## What they're good and bad at

| Good at | Bad at, unless you add something |
|---|---|
| Reading, summarising and rewriting text | Facts it wasn't given: add your documents (see [RAG](/knowledge-base/ai-engineering/retrieval-augmented-generation/)) |
| Pulling fields out of messy documents | Exact arithmetic: do the numbers in code |
| Drafting emails, replies and reports | Taking actions: give it tools with checks (see [agents](/knowledge-base/ai-engineering/ai-agents-and-tools/)) |
| Classifying and routing requests | Knowing when it's wrong: measure it (see [evaluation](/knowledge-base/ai-engineering/evaluating-ai-quality-and-cost/)) |

## What to watch out for

- **Treat output as a draft** until you've measured how often it's right for your task.
- **Keep the numbers in code.** Let the model choose and explain; let your software calculate. Our [AI opportunity finder](/ai-opportunity-finder/) works this way.
- **Pick the smallest model that passes your tests.** Small models are faster and far cheaper; use a larger one only where it measurably helps.
