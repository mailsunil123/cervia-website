---
title: "Retrieval-augmented generation (RAG)"
section: rag
order: 1
summary: "You want AI to answer from your own documents and data, not from whatever it learned in training, and to show where each answer came from."
updated: 2027-01-01
---

## Signs you need it

- Answers must come from your policies, contracts, manuals or records.
- The material is too large to paste into every request.
- People need to check the source of every answer.

## How it works

RAG has two halves.

**Prepare once, when documents arrive:**

1. **Extract** the text, keeping page numbers and headings; run OCR on scans.
2. **Split** it into passages of a few hundred words, with a little overlap.
3. **Embed** each passage: turn it into a list of numbers that captures its meaning.
4. **Index** the passages with their embeddings, keywords and who may see them.

**For each question:**

5. **Search** by meaning and by exact words together (hybrid search), only in what the user may see.
6. **Rerank** the top results and keep the best handful.
7. **Answer** only from those passages, with citations, and say "not found" when they don't contain the answer.

## When you don't need RAG

If your material is small, put all of it in the prompt every time. Our [AI opportunity finder](/ai-opportunity-finder/) sends all its use cases on every request: no search step, nothing to keep in sync, and nothing the search could miss. RAG earns its complexity once the material is too big or too varied for that, usually hundreds of pages or more.

## What to watch out for

- **Parsing decides quality.** Badly extracted tables and scans are the most common cause of wrong answers. Test your worst documents first.
- **Exact words matter.** Meaning search alone misses names, codes and clause numbers; combine it with keyword search.
- **Permissions on every search**, not just at sign-in.
- **Build a test set** of real questions with known answers, and re-run it whenever you change passage size, models or prompts.
- **Keep the index in step** with your documents: remove passages when a file is replaced or deleted.

See it applied: [Document upload and Q&A](/knowledge-base/ai-for-business/document-upload-and-qa/) and the [internal knowledge assistant](/knowledge-base/ai-for-business/internal-knowledge-assistant/).
