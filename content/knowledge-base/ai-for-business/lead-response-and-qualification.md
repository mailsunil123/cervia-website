---
title: "Lead response and qualification"
section: use-cases
order: 3
summary: "New enquiries sit for hours before anyone replies, good leads go cold, and your salespeople waste time on spam and poor fits."
updated: 2026-12-30
finder:
  area: leads-and-sales
  good_fit: Businesses that get a steady flow of enquiries from their website, email or ads and lose some because nobody replies quickly enough.
  not_a_fit: Businesses that win nearly all work through a few long-standing relationships, or get only a few enquiries a month.
  signals:
  - new leads
  - enquiries
  - quotes
  - slow to reply
  - sales
  - web form
  - follow up
  - booking requests
  roi:
    example_team_size: 25
    hours_saved_per_month: 30
    hourly_rate: 40
    running_cost_per_month: 160
    build_cost: 10000
    scales_with_team: false
---

## At a glance

| | |
|---|---|
| **What it does** | Replies to every new enquiry within a minute, works out what the person needs and how good a fit they are, records it in your CRM, and alerts sales to the hot ones |
| **Best for** | Any business that wins work through website forms, email or chat enquiries |
| **Typical first version** | 2–5 weeks |
| **Worked example** | $10,000 to build; pays back in 9.6 months on time saved alone, or 1.8 months if it wins one extra deal in every 100 enquiries |

## Signs you need it

- Enquiries are answered "when someone gets to them", often the next day.
- Salespeople copy details from emails into the CRM by hand, or not at all.
- Real leads are mixed in with spam, job applications and support questions.

**Speed matters a lot.** The well-known Lead Response Management study found that contacting a web lead within 5 minutes, rather than 30, made qualifying that lead about 21 times more likely. Note that it measured reaching and qualifying leads, not closed sales. Separate research reported in Harvard Business Review found that firms contacting leads within an hour were nearly seven times as likely to qualify them as those that waited longer, and that the average B2B response time was 42 hours.

## How it works

1. An enquiry arrives from your website form, an email address or chat.
2. The AI **sorts** it: new business, existing customer, support request, job application, supplier pitch or spam.
3. For new business, it **pulls out the details** (name, company, what they need, timeline, budget if mentioned) and scores how well they fit your ideal customer.
4. It creates or updates the **CRM record** with those details and a short summary.
5. It **drafts a reply** tailored to what they asked, with a link to book a call. At first a person approves each reply; once the drafts are consistently good, routine replies can go out automatically.
6. **Hot leads trigger an alert** to the right salesperson with the summary, so their first call is informed.

## Architecture

<figure>
<img src="/knowledge-base/ai-for-business/images/lead-response.svg" alt="Diagram: a new enquiry arrives through a webhook, the AI triages it, filters spam and support requests, and writes a CRM record with a score. A drafted reply is approved by a person, then sent with a booking link, and sales are alerted to hot leads. Once trusted, replies can be sent automatically.">
<figcaption>Every enquiry gets a fast, relevant reply, and sales only spend time on real opportunities.</figcaption>
</figure>

| Part | What it does | Typical options |
|---|---|---|
| **Intake** | Receives each enquiry the moment it's submitted | Your website form's webhook, a monitored inbox, chat |
| **AI triage** | Sorts, extracts details, scores fit | A small or mid-size model with a fixed output format |
| **CRM** | Stores the contact, details, score and conversation | HubSpot, Salesforce, Pipedrive, Zoho |
| **Reply drafting** | Writes a personal first response | The same model, using your services and tone of voice |
| **Approval step** | Lets a person check replies before they go out | A button in Slack, Teams or the CRM |
| **Alerts** | Tells sales about hot leads | Slack, Teams, SMS or email |
| **Booking link** | Lets the lead pick a time straight away | Calendly, HubSpot Meetings, Microsoft Bookings |

## What it costs and what it saves

**Assumptions**

| | |
|---|---|
| New enquiries per month | 150 |
| Staff time saved per enquiry (sorting, CRM entry, first reply) | 12 minutes |
| Fully loaded staff cost | $40 an hour |
| AI usage per month | About $10 |
| Tools and hosting per month | $150 |
| One-time build | $10,000 |
| *Revenue scenario:* extra deals won | 1 more in every 100 enquiries |
| *Revenue scenario:* gross profit per deal | $3,000 |

**Result**

| | Time saved only | With the revenue scenario |
|---|---|---|
| Monthly benefit | 150 × 12 min × $40/h = **$1,200** | $1,200 + 1.5 deals × $3,000 = **$5,700** |
| Monthly running cost | **$160** | **$160** |
| Net per month | **$1,040** | **$5,540** |
| Payback | **9.6 months** | **1.8 months** |
| First-year ROI | **+25%** | **+565%** |

**How to read this.** The time saving alone pays for the system within a year. The real prize is revenue, but that depends on your sales process, so treat it as a scenario to test, not a promise. A useful way to think about it: if your average deal is worth $3,000 in gross profit, each extra win adds nearly three months of the system's net time savings.

## How to start

1. **Measure your current response time** for the last 50 enquiries, and how many became customers.
2. **Write down what a good lead looks like**: industry, size, need, budget. This becomes the scoring guide.
3. **Start with drafts and alerts only**: AI drafts the reply and CRM notes, a person sends. Compare response times and conversion after a month.
4. **Automate routine replies** once the drafts need few edits, and keep approval for large or unusual opportunities.

## What to watch out for

- **Sounding robotic.** A fast reply that's obviously generic does more harm than good. Make it specific to what they asked, and sign it from a real person who follows up.
- **Wrong sorting.** Check the "spam" and "support" piles regularly in the first weeks so good leads aren't lost.
- **Promises it can't keep.** The reply shouldn't quote prices, timelines or guarantees unless you've approved that wording.
- **Privacy.** Enquiries contain personal data. Only collect what you need, and make sure your AI provider doesn't use it for training.

## Sources

- Lead Response Management study (Oldroyd and InsideSales.com): summarised by [Customer Think](https://customerthink.com/?p=91555) and [Vendasta](https://vendasta.com/blog/lead-response-time), which notes it did not measure close rates
- Harvard Business Review lead response research and 42-hour average: summarised by [Rework](https://resources.rework.com/libraries/lead-management/lead-response-time) and [Qualified](https://www.qualified.com/blog/the-5-minute-rule-for-lead-response-time)
- AI model prices: [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing), December 2026
