---
title: "How to work out the ROI of an AI project"
section: start
order: 2
summary: "A simple, honest way to estimate what an AI project will save or earn, what it will cost, and how long it takes to pay back, before you commit."
updated: 2026-12-30
---

## The three numbers you need

Every AI business case comes down to three numbers:

1. **Monthly benefit**: what the system saves or earns each month.
2. **Monthly running cost**: what it costs to keep it running.
3. **One-time build cost**: what it costs to design, build, test and roll out.

From those you get the two numbers decision-makers ask for:

- **Payback period** = build cost ÷ (monthly benefit − monthly running cost)
- **First-year ROI** = (12 × net monthly benefit − build cost) ÷ build cost

A project that pays back in under 12 months is usually an easy decision. Between 12 and 24 months, look harder at how certain the benefits are.

## Working out the monthly benefit

Benefits come in three kinds. Keep them separate, because they're not equally certain.

| Kind | How to calculate it | How certain |
|---|---|---|
| **Cost avoided** | Cost per task today − cost per task with AI, × tasks per month | High: you can measure it directly |
| **Time saved** | Hours saved per month × fully loaded hourly cost × the share you'll actually use | Medium: only real if the time is used |
| **Extra revenue** | Extra sales per month × gross profit per sale | Lower: depends on many things besides AI |

**Fully loaded hourly cost** means salary plus benefits, payroll taxes, equipment and office costs, divided by working hours. It's usually well above the hourly wage.

**The share you'll actually use** is the honest part most business cases skip. If an assistant saves each person 20 minutes a day, that time is only worth money if it turns into more work done: more customers served, fewer hires, faster delivery. For time savings, count 50% unless you have a specific plan for the time.

## Working out the running cost

| Cost | What it is | Typical size for a small business |
|---|---|---|
| **AI usage** | Paying the AI model provider per use | Usually tens of dollars a month, rarely more than a few hundred |
| **Hosting and tools** | The server, search index, any software subscriptions | $50–$300 a month |
| **Upkeep** | Updating content, reviewing quality, fixing breakages, model updates | A few hours a month: often the biggest running cost |
| **Human review** | Staff time spent checking the AI's work | Count it, especially early on |

**What AI usage costs.** AI models charge per *token*, roughly three-quarters of a word, counting both what you send (your question plus any documents) and what comes back. At the time of writing, a capable mid-size model costs about $2 per million tokens sent and $10 per million received, and small, fast models cost a fraction of that. A support conversation of four exchanges, each sending about 6,000 tokens of context and getting 500 back, costs about **7 cents**. That's why AI usage is rarely what decides an ROI: the build and the upkeep are.

## Working out the build cost

The build covers working out the requirements, connecting to your systems, preparing your data, building the AI steps and checks, testing against real examples, training staff and rolling out. For the seven use cases here, focused first versions typically take **3 to 10 weeks** of work.

Two things change the cost most:

- **How many systems it connects to.** Each integration (helpdesk, accounting, CRM, document store) adds work.
- **How clean your data is.** Out-of-date help articles or messy supplier records need tidying first, whatever tool you use.

## A worked example

A business answers **1,500 customer questions a month**. Each costs about **$6** in staff time today. A support assistant is expected to fully resolve **40%** of them, and costs about **$0.10** per conversation in AI and search, plus **$350 a month** for hosting and upkeep. The build costs **$20,000**.

| | |
|---|---|
| Monthly benefit | 1,500 × 40% × $6 = **$3,600** |
| Monthly running cost | 1,500 × $0.10 + $350 = **$500** |
| Net monthly benefit | $3,600 − $500 = **$3,100** |
| Payback | $20,000 ÷ $3,100 = **6.5 months** |
| First-year ROI | (12 × $3,100 − $20,000) ÷ $20,000 = **+86%** |

Now test it. If the assistant resolves only 25% instead of 40%, the benefit drops to $2,250, the net to $1,750, and payback stretches to 11.4 months. Still worth doing, but it shows why the **resolution rate** is the number to watch in a pilot.

## Mistakes that inflate AI business cases

- **Using a vendor's best-case numbers.** Published resolution and automation rates usually come from mature deployments. Plan with a cautious figure, then let your pilot prove a better one.
- **Counting all saved time as cash.** See "the share you'll actually use" above.
- **Forgetting review time.** If staff check every output, that time comes off the savings, at least until checks can be reduced.
- **Leaving out upkeep.** Help content changes, prices change, systems update. Budget a few hours a month.
- **No baseline.** If you don't measure how things work today, you can't show the improvement later.

## How to prove it

Run a pilot on real work for four to six weeks and track the same three things every week: **volume** (how many tasks went through), **quality** (how many were right, as checked by a person) and **time** (how long the remaining human work took). Recalculate the payback with those numbers before you roll out further. A pilot that shows a lower return than expected isn't a failure: it's the cheapest way to find that out.

Each [use-case article](/knowledge-base/ai-for-business/) walks through this calculation with its own assumptions.

## Sources

- AI model prices: [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing), checked December 2026. Prices change often; check current rates before budgeting.
