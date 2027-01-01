---
title: "Document upload and Q&A (RAG)"
section: use-cases
order: 9
summary: "Your team keeps opening the same contracts, leases, policies and case files to find one clause or date, and answering a question across fifty documents takes a day of reading."
updated: 2027-01-01
finder:
  area: finding-information
  good_fit: "Document-heavy businesses such as property managers, law firms, insurance brokers, engineering and construction firms, and consultancies that upload sets of contracts, leases, policies, reports or case files and need to ask questions about them, including across many documents at once."
  not_a_fit: "Businesses with few documents; or where the goal is staff answers across documents already in SharePoint, Google Drive or a wiki, which the internal knowledge assistant covers; or anything that needs a lawyer's or other professional's judgement rather than finding what a document says."
  signals: ["upload documents", "contracts", "leases", "ask questions about documents", "search PDFs", "case files", "policies", "clauses", "document review", "RAG", "chat with documents", "tender documents"]
  roi:
    example_team_size: 25
    hours_saved_per_month: 42
    hourly_rate: 40
    running_cost_per_month: 492
    build_cost: 18000
    scales_with_team: true
---

## At a glance

| | |
|---|---|
| **What it does** | Lets your team upload documents into collections, such as a client, a property, a project or a tender, and later ask questions in plain English. Every answer cites the document and page it came from, and questions across many documents come back as a table you can check and export |
| **Best for** | Property managers, law firms, insurance brokers, engineering and construction firms, and consultancies working with large sets of contracts, leases, policies, reports or case files |
| **Typical first version** | 5–8 weeks |
| **Worked example** | $18,000 to build; pays back in 15.2 months on time saved, or 8.2 months if it catches one costly clause a quarter that would otherwise be missed |

**How this differs from the [internal knowledge assistant](/knowledge-base/ai-for-business/internal-knowledge-assistant/).** Both use the same technique, retrieval-augmented generation (RAG). The knowledge assistant syncs everything your staff already keep in SharePoint, Google Drive or a wiki, and answers general questions. This one starts with documents that people upload into a specific collection, and answers precise questions about exactly those documents, down to the page.

## Signs you need it

- People open the same long PDFs again and again to find one clause, date or figure.
- A question across a whole set ("Which of these 40 leases renew automatically?") takes a day of reading.
- Important terms get missed: an auto-renewal, a notice period, a price increase, an exclusion.
- New team members can't answer client questions without the person who read the file.

## How it works

RAG has two halves: preparing the documents once when they're uploaded, and answering each question.

**When a document is uploaded**

1. A user **uploads** files into a collection: PDFs, Word and Excel files, or scans and photos. Each file is checked for viruses and the original is stored encrypted.
2. The text is **extracted with its page numbers**, keeping headings and tables. Scanned pages go through **OCR** (optical character recognition) first; without it there's no text to search or cite.
3. The text is **split into passages** of a few hundred words each, following the document's headings where it can, with a small overlap so a sentence isn't cut in half. Each passage keeps its document, page and heading.
4. Each passage is turned into an **embedding**: a list of numbers that captures its meaning, so "notice to vacate" and "termination notice" end up close together.
5. Passages, embeddings and keywords go into a **search index**, tagged with the collection and who may see it. The document shows as "ready" when this is done, usually within a minute.

**When someone asks a question**

6. The question is searched in two ways at once, **by meaning and by exact words**, only inside the collections that person may open. Exact-word search matters for names, clause numbers and figures that meaning search can miss. The two result lists are merged.
7. A **reranker** reads the top 30 or so passages against the question and keeps the best handful.
8. The AI **answers only from those passages, with citations** to the document and page. If the passages don't contain the answer, it says so rather than guessing.
9. The user clicks a citation to open the original document at that page and check it.

**Questions across many documents** work differently: the system asks the same question of each document in turn (for example, renewal date, notice period and rent review for each lease) and builds a table, with every cell linked to its page. It can be exported to a spreadsheet.

## Architecture

<figure>
<img src="/knowledge-base/ai-for-business/images/document-upload-and-qa.svg" alt="Diagram: a user uploads documents; they are parsed and OCRed with page numbers, split into passages and embedded, and stored in a search index per collection. When a user asks a question within a collection, hybrid search and a reranker find the best passages, and the AI answers citing the document and page; the user can open the cited page.">
<figcaption>Prepared once on upload; every answer comes only from the collection's own passages, with page citations to check.</figcaption>
</figure>

| Part | What it does | Typical options |
|---|---|---|
| **Upload app** | Collections, uploads, status, permissions, the question box and answers | A web app with sign-in; or a client portal if clients upload too |
| **File storage** | Keeps the original files, encrypted | Cloud object storage such as Amazon S3 or Azure Blob Storage |
| **Parsing and OCR** | Extracts text, headings, tables and page numbers | A PDF and Office text extractor, plus an OCR service for scans |
| **Splitting and embeddings** | Passages of a few hundred words with their metadata, turned into vectors | An embedding model such as Voyage's, at a few cents per million words |
| **Search index** | Meaning search plus exact-word search, filtered by collection and user | PostgreSQL with pgvector and full-text search, or a hosted search service |
| **Reranker** | Picks the most relevant passages from the search results | A reranking model |
| **AI model** | Writes the answer with citations, or extracts fields document by document | A mid-size model; Claude's citations feature points to page numbers in PDFs |
| **Evaluation set** | 50 or so real questions with known answers, re-run after every change | A simple test script and a results sheet |

**Build or buy?** General tools that let you chat with a few PDFs are fine for one-off reading. A custom system earns its keep when you need collections with permissions, hundreds or thousands of documents, page-level citations you can rely on, tables across whole document sets, and control over where the data is stored.

## What it costs and what it saves

**Assumptions**

| | |
|---|---|
| Business | About 25 people, around 5,000 documents, for example a property manager's leases and service contracts |
| Lookups today | 300 a month, 10 minutes each to find and read the right place |
| Lookups with cited answers | 3 minutes each, including checking the cited page |
| Cross-document reviews (for example, renewal dates across a portfolio) | 10 hours a month, 70% saved |
| Fully loaded staff cost | $40 an hour |
| Embedding all 5,000 documents once | About $1.50 |
| AI usage per month (about 400 questions at roughly 3 cents) | About $12 |
| Parsing and OCR per month | $30 |
| Hosting, database and file storage per month | $150 |
| Upkeep per month | $300 |
| One-time build | $18,000 |
| *Clause scenario:* a costly clause caught each quarter that would otherwise be missed (an auto-renewal, a rent increase, a penalty) | $3,000 each |

**Why these numbers.** Finding a specific clause in a long contract and checking it typically takes several minutes even when you know which file to open; cited answers cut that to reading one highlighted page. The AI itself is cheap: embedding text costs a few cents per million tokens, and each answer uses a few cents of AI. Most of the cost is building reliable parsing, search, permissions and the review screens.

**Result**

| | Time saved only | With the clause scenario |
|---|---|---|
| Monthly benefit | (35 h + 7 h) × $40 = **$1,680** | $1,680 + $3,000 ÷ 3 = **$2,680** |
| Monthly running cost | $12 + $30 + $150 + $300 = **$492** | **$492** |
| Net per month | **$1,188** | **$2,188** |
| Payback | **15.2 months** | **8.2 months** |
| First-year ROI | **−21%** | **+46%** |

On time alone this pays back slowly; the stronger case is usually risk. Missing one auto-renewal, notice deadline or exclusion can cost more than the system. If your documents are few, or people rarely need to search across them, a good folder structure and a general AI tool may be enough.

**What's not counted.** Faster answers to clients; new staff becoming useful sooner; consistent answers across the team; and a record of which document and page every answer came from.

## How to start

1. **Pick one collection type**, such as leases, client contracts or tender packs, and collect 50 real questions people ask about them, with the right answers. This becomes your test set.
2. **Check your documents**: how many are scans, how many have tables, and which formats you use. Parsing quality decides answer quality.
3. **Build the upload-and-ask flow** for that collection type, and measure it against the test set: does search find the right passage, and is the answer right?
4. **Add the cross-document table** for the three or four fields people check most often.
5. **Measure** minutes per lookup, how often people accept an answer after checking its citation, and clauses or dates caught.

## What to watch out for

- **Answers must be checkable.** Show the citation with every answer and make it one click to the page. Treat the system as a fast way to find what a document says, not as legal, financial or professional advice.
- **Scans and tables.** If OCR misreads a scan or a table is flattened into a jumble, search can't find it and the AI can't cite it. Test your worst documents first.
- **Permissions and clients.** Keep collections separate, check access on every search, and never let one client's documents appear in another's answers. Encrypt files, use an AI provider that doesn't train on your data, and log who asked what.
- **"Not found" is a good answer.** Set the AI to say when the documents don't contain the answer, rather than filling the gap from general knowledge.
- **Versions and deletion.** When a document is replaced or deleted, remove its passages from the index too, or old terms will keep turning up.
- **Changing the recipe.** Passage size, the embedding model, the number of passages and the reranker all affect quality. Change one at a time and re-run the test set.

## Sources

- Claude citations, page numbers for PDFs and limits: [Claude API documentation](https://platform.claude.com/docs/en/build-with-claude/citations)
- Embedding and reranking prices: [Voyage AI pricing](https://docs.voyageai.com/docs/pricing)
- Hybrid search (meaning plus exact words) and reranking: [Canonical](https://ubuntu.com/blog/hybrid-search-and-reranking-a-deeper-look-at-rag)
- AI model prices: [Claude API models and pricing](https://platform.claude.com/docs/en/about-claude/models/overview), January 2027
