---
title: "Internal knowledge assistant"
section: use-cases
order: 4
summary: "Staff spend hours each week hunting for policies, procedures, past proposals and answers that already exist somewhere in your documents, or interrupting the one person who knows."
updated: 2026-12-30
finder:
  area: finding-information
  good_fit: Teams of about 10 or more who spend time searching shared drives, policies, manuals or past work, or asking the same colleagues the same questions.
  not_a_fit: Very small teams where everyone already knows where everything is, or businesses with little written material to search; or when the need is to upload specific document sets and ask precise questions about them, which document upload and Q&A covers.
  signals:
  - finding information
  - policies
  - procedures
  - shared drive
  - manuals
  - training new staff
  - knowledge
  - asking colleagues
  roi:
    example_team_size: 25
    hours_saved_per_month: 54.17
    hourly_rate: 40
    running_cost_per_month: 576
    build_cost: 15000
    scales_with_team: true
---

## At a glance

| | |
|---|---|
| **What it does** | Lets staff ask questions in plain English and get answers from your own documents, with links to the source, and only from documents they're allowed to see |
| **Best for** | 20+ staff, lots of documents spread across SharePoint, Google Drive, wikis and shared folders |
| **Typical first version** | 4–8 weeks |
| **Worked example** | $15,000 to build, $1,591 net saving a month, pays back in 9.4 months |

## Signs you need it

- The same questions keep coming up in chat: "Where's the latest template?", "What's our policy on…?", "Have we done a project like this before?"
- New staff take months to find their way around.
- A few experienced people are constantly interrupted, and their knowledge would leave with them.

Surveys consistently find knowledge workers lose hours a week this way. A Cornell University and Qatalog study found employees spent about an hour a day looking for information, and an AMPLYFI survey put it at 7.7 hours a week. Estimates vary widely, so we use a much smaller figure below.

## How it works

1. Your documents are **synced** from where they already live: SharePoint, Google Drive, Confluence, Notion, shared folders.
2. Each document is **split into passages** and added to a search index, keeping a record of **who is allowed to see it**.
3. An employee asks a question in Teams, Slack or a web page. The assistant knows who they are.
4. It searches **only the passages that person is allowed to open**, using both keywords and meaning, so "holiday allowance" also finds "annual leave".
5. The AI writes an answer from those passages and **links to each source**, so the person can check it.
6. Thumbs up and down, and questions with no good answer, show where documents are missing or out of date.

This approach is called **retrieval-augmented generation (RAG)**: the AI looks things up in your material first, then answers from what it found. If instead your team needs to upload specific sets of documents, such as contracts or case files, and ask precise questions about them, see [Document upload and Q&A](/knowledge-base/ai-for-business/document-upload-and-qa/), which also explains each RAG step in more detail.

## Architecture

<figure>
<img src="/knowledge-base/ai-for-business/images/internal-knowledge-assistant.svg" alt="Diagram: company documents from SharePoint, Drive and wikis are synced and split, keeping each file's permissions, into a search index. An employee asks in Teams, Slack or the web; the assistant service signs them in and checks access; the AI model searches only what they may see and answers with links to the source documents. Feedback is collected.">
<figcaption>Answers come only from documents the person could already open, with links to check them.</figcaption>
</figure>

| Part | What it does | Typical options |
|---|---|---|
| **Connectors** | Copy documents and their permissions from where they live | Microsoft Graph for SharePoint and OneDrive, the Google Drive API, wiki APIs |
| **Splitting and indexing** | Breaks documents into passages and makes them searchable by meaning and keywords | An embedding model plus Postgres with vector search, or a hosted search service |
| **Permission filter** | Makes sure each search only covers what that user may see | Group and user permissions copied from the source system |
| **Assistant service** | Signs the user in, runs the search, calls the AI, records feedback | A small web service; sign-in through Microsoft 365 or Google |
| **AI model** | Writes the answer with citations | A mid-size model |
| **Where people ask** | Meets staff where they already work | A Teams or Slack app, or an intranet page |

**Build or buy?** Microsoft and Google both offer AI assistants that work across their own documents, and they're worth trying first if all your documents live there. A custom assistant earns its keep when knowledge is spread across several systems, when you need answers in a specific format (for example, drafting a proposal from past ones), or when you want control over cost and data.

## What it costs and what it saves

**Assumptions**

| | |
|---|---|
| Staff using it | 25 |
| Time saved per person per week | 1 hour |
| Fully loaded staff cost | $40 an hour |
| Share of saved time counted as value | 50% |
| Questions per month | 4,200 (8 per person per working day) |
| AI cost per question | $0.03 |
| Hosting and search per month | $150 |
| Upkeep per month | $300 |
| One-time build | $15,000 |

**Result**

| | |
|---|---|
| Hours saved per month | 25 × 1 h × 52 ÷ 12 = **108 hours** |
| Full value of that time | **$4,333** |
| Monthly benefit (counting 50%) | **$2,167** |
| Monthly running cost | 4,200 × $0.03 + $150 + $300 = **$576** |
| Net per month | **$1,591** |
| Payback | **9.4 months** |
| First-year ROI | **+27%** (two years: +155%) |

**Why so cautious?** Time saved searching is real, but it doesn't always become output. We count half. If your team is at capacity and the saved hours mean taking on more work without hiring, the full value applies and the payback halves. A question costs about 2 cents in AI usage at current prices; $0.03 allows for longer answers.

**What's not counted.** Faster onboarding, fewer interruptions for your experts, and knowledge that stays when people leave. For many businesses these matter more than the hours.

## How to start

1. **Pick one area with clear value**: HR and policies, sales proposals, or technical documentation.
2. **Clean it up first.** Archive duplicates and outdated versions, or the assistant will find them.
3. **Check permissions.** If a sensitive file is shared too widely today, the assistant will surface it. Fix the sharing settings before you connect it.
4. **Pilot with one team for a month.** Track questions asked, thumbs up and down, and the questions it couldn't answer.

## What to watch out for

- **Permissions are everything.** The assistant must never reveal a document a person couldn't open themselves. Test this deliberately, with users in different groups.
- **Old documents.** "The 2021 travel policy" will be found and quoted unless it's archived or marked as superseded.
- **Trust but verify.** Always show the sources, and encourage people to click through for anything important.
- **Sensitive data.** Exclude HR case files, salaries and legal matters unless you have a specific, controlled reason to include them.

## Sources

- Time spent looking for information: Cornell University and Qatalog study, reported by [Becker's Hospital Review](https://www.beckershospitalreview.com/digital-transformation/nearly-half-of-employees-say-too-much-digitalization-slashes-productivity.html); AMPLYFI survey, reported by [HRreview](https://hrreview.co.uk/?p=373765)
- AI model prices: [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing), December 2026
