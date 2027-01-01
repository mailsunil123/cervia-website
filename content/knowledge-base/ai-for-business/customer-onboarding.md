---
title: "Customer onboarding"
section: use-cases
order: 6
summary: "New customers say yes, then wait weeks while you chase forms, documents and signatures by email. Some lose patience and leave before the work even starts."
updated: 2026-12-30
finder:
  area: forms-and-paperwork
  good_fit: Businesses that take on new clients, patients or customers regularly and spend hours collecting forms, documents and signatures from each one.
  not_a_fit: Businesses with few new customers a year, or where signing up is already a simple online checkout.
  signals:
  - onboarding
  - new clients
  - new patients
  - intake forms
  - paperwork
  - documents
  - signatures
  - chasing forms
  roi:
    example_team_size: 25
    hours_saved_per_month: 40
    hourly_rate: 40
    running_cost_per_month: 320
    build_cost: 12000
    scales_with_team: false
---

## At a glance

| | |
|---|---|
| **What it does** | Collects everything a new customer needs to provide, checks it as it arrives, chases what's missing, runs the required checks, and sets the customer up in your systems once a person approves |
| **Best for** | Businesses that onboard customers with paperwork: accountants and bookkeepers, financial and insurance advisers, agencies, B2B services, property managers |
| **Typical first version** | 3–6 weeks |
| **Worked example** | $12,000 to build; pays back in 9.4 months on time saved, or 4.3 months if it keeps one more customer every two months |

## Signs you need it

- Onboarding is a long email thread: "Could you also send…", "Just a reminder…", "That file didn't come through…".
- Weeks pass between a customer agreeing and the work actually starting, so billing starts late too.
- Staff copy the same details from forms and documents into three or four systems.
- Some customers stall halfway and never finish, and nobody notices until much later.

These problems are common. Karbon's research found that accounting firms took close to 60 days on average to onboard a new client, while the most efficient did it in under 30. In financial services, where identity checks add friction, Signicat's surveys of European consumers have repeatedly found that large shares of applicants give up during onboarding: 63% said they'd abandoned a financial application in the past year in its 2020 survey.

## How it works

1. When a customer accepts, they get a link to an **onboarding portal** with a checklist tailored to them: a form for their details, uploads for the documents you need, and an agreement to e-sign.
2. As each document arrives, the **AI checks it**. Is it the right document, readable, current and complete? Do the details match the form? It extracts the information you need, such as names, addresses, registration numbers, account details and dates.
3. If something is missing or wrong, a **follow-up assistant** sends a friendly, specific reminder ("The bank statement you uploaded covers March; we need April too"), and keeps following up on a schedule until it's done.
4. Once everything is in, **verification checks** run where your business needs them, using specialist providers for identity, sanctions and credit checks. The AI doesn't make these decisions; it gathers what they need.
5. A **staff member reviews a one-page summary** and approves the customer, or sends it back with a question.
6. On approval, the customer is **set up automatically** in your CRM, billing and project tools, and gets a welcome message with clear first steps and a booked kick-off call.

## Architecture

<figure>
<img src="/knowledge-base/ai-for-business/images/customer-onboarding.svg" alt="Diagram: a new customer uses an onboarding portal with a form, uploads and e-signature. An AI document check reads each document and finds gaps; a follow-up assistant chases anything missing. When everything is in, verification checks run, a staff member approves, and the customer is set up in the CRM, billing and project tools, and receives a welcome and kick-off.">
<figcaption>The AI collects, checks and chases; specialist services verify; a person approves every new customer.</figcaption>
</figure>

| Part | What it does | Typical options |
|---|---|---|
| **Onboarding portal** | One place for forms, uploads and signatures, with a checklist per customer type | A client portal in your practice or CRM software, a form tool, or a simple custom page |
| **AI document check** | Recognises document types, reads them, compares them with the form, extracts details | A mid-size model that reads PDFs and images, with a fixed output format |
| **Follow-up assistant** | Writes specific reminders and sends them on a schedule | The same model plus your email or SMS service |
| **Verification checks** | Identity, sanctions, credit or licence checks where required | Specialist identity and compliance providers; never the AI on its own |
| **Staff approval** | A person reviews and approves each new customer | A review page or a task in your existing tools |
| **Account setup** | Creates the customer in every system you use | APIs for your CRM, accounting or billing, and project tools |
| **Record of what happened** | Keeps documents, checks and approvals together | Your document store plus an audit log |

## What it costs and what it saves

**Assumptions**

| | |
|---|---|
| New customers per month | 20 |
| Staff time per customer today (chasing, checking, data entry, setup) | 4 hours |
| Time saved with the system | 50% (2 hours per customer) |
| Fully loaded staff cost | $40 an hour |
| AI usage per customer | About $1 |
| Portal and e-signature tools per month | $100 |
| Hosting and upkeep per month | $200 |
| One-time build | $12,000 |
| *Retention scenario:* customers kept who would have dropped out | 1 every two months |
| *Retention scenario:* first-year gross profit per customer | $3,000 |

**Why these numbers.** A small CPA firm reported that setting up each new bookkeeping client used to take two to four hours, and about an hour after it changed its process. Chasing documents adds more on top, so 4 hours in total and a 50% saving is a reasonable middle case. AI usage works out to around 30 cents per customer at current prices for reading about 25 documents and writing a few reminders; $1 leaves plenty of margin.

**Result**

| | Time saved only | With the retention scenario |
|---|---|---|
| Monthly benefit | 20 × 2 h × $40 = **$1,600** | $1,600 + $3,000 ÷ 2 = **$3,100** |
| Monthly running cost | 20 × $1 + $100 + $200 = **$320** | **$320** |
| Net per month | **$1,280** | **$2,780** |
| Payback | **9.4 months** | **4.3 months** |
| First-year ROI | **+28%** | **+178%** |

**What's not counted.** Starting work, and billing, days or weeks sooner; fewer data-entry mistakes; a better first impression; and a complete, consistent record for compliance and audits.

## How to start

1. **Map your current onboarding**: every form, document, check, system and hand-off, and how long each takes. Most businesses find steps nobody owns.
2. **Write one checklist per customer type**, for example individual, sole trader, company. That's what the portal and the AI check against.
3. **Start with collection and chasing**: the portal, the document check and reminders. Keep account setup manual until the data coming in is reliably complete.
4. **Measure** days from "yes" to "ready to start", staff hours per customer, and how many customers stall.

## What to watch out for

- **Sensitive documents.** IDs, bank statements and tax records need secure storage, limited access, encryption, and deletion when you no longer need them. Check your AI provider's data terms: no training on your data, and a data location that suits your regulations.
- **Compliance decisions stay with people and specialists.** AI can gather and pre-check documents, but identity, anti-money-laundering and credit decisions should rely on approved verification services and a human sign-off.
- **Forged or altered documents.** AI reading a document doesn't prove it's genuine. Use verification providers for anything that matters.
- **Reminder fatigue.** Friendly and specific works; daily nagging doesn't. Cap the number of reminders, then hand over to a person.
- **One size doesn't fit all.** Make it easy for a customer to reach a person if their situation doesn't fit the checklist.

## Sources

- Onboarding time per bookkeeping client: [CPA Practice Advisor](https://www.cpapracticeadvisor.com/2026/06/11/how-a-small-cpa-firm-cut-client-onboarding-time-in-half-and-built-a-more-scalable-advisory-practice/185010/), June 2026
- Average onboarding time for accounting firms (Karbon research): [Firm of the Future](https://www.firmofthefuture.com/running-a-business/how-to-consistently-complete-client-onboarding-in-less-than-30-days/)
- Onboarding abandonment in financial services: Signicat, *The Battle to Onboard 2020*, reported by [Finextra](https://finextra.com/pressarticle/84775/european-financial-institutions-lose-almost-two-thirds-of-applicants-during-onboarding)
- AI model prices: [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing), December 2026
