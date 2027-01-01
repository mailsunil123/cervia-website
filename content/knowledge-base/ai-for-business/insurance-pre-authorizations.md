---
title: "Insurance pre-authorizations"
section: use-cases
order: 7
summary: "Dental, medical and therapy practices lose hours every week filling in insurers' forms, attaching records and chasing decisions, while patients wait to find out whether treatment is covered."
updated: 2027-01-01
finder:
  area: forms-and-paperwork
  good_fit: "Dental, medical, physical therapy, chiropractic, imaging and other practices that need insurers' approval or a benefits estimate before treatment, and send dozens of these requests a month."
  not_a_fit: "Cash-only practices, or practices that send only a few pre-authorizations a month; and never as a replacement for the clinician's judgement or the insurer's decision."
  signals: ["pre-authorization", "prior authorization", "predetermination", "insurance approval", "insurance forms", "waiting on insurance", "denied claims", "dental practice", "medical practice", "clinic"]
  roi:
    example_team_size: 25
    hours_saved_per_month: 40
    hourly_rate: 40
    running_cost_per_month: 316
    build_cost: 15000
    scales_with_team: false
---

## At a glance

| | |
|---|---|
| **What it does** | Checks whether a planned treatment needs the insurer's approval, drafts the request from the patient's chart with the right documents attached, tracks it until a decision comes back, and drafts an appeal if it's denied. Staff review and submit every request |
| **Best for** | Dental groups, medical and specialist practices, physical therapy, imaging and other clinics that send 50 or more pre-authorizations or predeterminations a month |
| **Typical first version** | 6–10 weeks, including the security work that patient data needs |
| **Worked example** | $15,000 to build; pays back in 11.7 months on time saved, or 5.2 months if two more treatment plans a month go ahead because answers come back sooner |

## Signs you need it

- One or more people on your team spend most of their day on insurers' portals, fax forms and hold music.
- Requests come back asking for "more information" because a note, an x-ray or a code was missing.
- Nobody can say at a glance which requests are still waiting, and for how long.
- Patients put off treatment while they wait to hear what their insurance will pay, and some never book.

This isn't a small problem. In the American Medical Association's survey, practices completed an average of 29 prior authorizations per physician per week, taking 14.6 hours of physician and staff time. About a third of physicians had staff who worked only on prior authorizations. Dental offices face a similar load with preauthorizations and predeterminations, and the California Dental Association notes that a predetermination can take four to six weeks, long enough for a patient to lose interest in the treatment.

Insurers' side is changing too. Under a 2024 federal rule, Medicare Advantage, Medicaid, CHIP and marketplace plans must build electronic prior-authorization interfaces by January 2027, and most of those plans now have to decide within 72 hours for urgent requests and seven days for standard ones. Over the next few years more requests can be sent and tracked electronically instead of by portal and fax, which makes the practice's side easier to automate.

## How it works

1. When a clinician **plans a treatment**, the practice management system passes the procedure codes, the patient's insurance and the relevant notes and images to the assistant.
2. A **requirement check** looks up that insurer's rules: does this procedure need approval, or would a benefits estimate help the patient decide? If not, nothing more happens.
3. If it does, the **AI request builder** reads the chart and the insurer's requirements, fills in the request, writes the clinical summary and picks the documents to attach: x-rays, periodontal charts, notes, previous treatment. It lists anything missing.
4. A **staff member reviews** the draft, fixes anything, and submits it through the insurer's portal or, where available, its electronic interface.
5. A **status tracker** records every request, checks for decisions, and drafts follow-ups when a request is overdue. If the answer is "more information" or a denial, it drafts a reply or an appeal for staff to check.
6. When a decision arrives, the **patient is told** in plain language what's approved and what they'll pay, and the front desk is prompted to book the visit.

## Architecture

<figure>
<img src="/knowledge-base/ai-for-business/images/insurance-pre-authorizations.svg" alt="Diagram: a planned treatment goes from the practice management system to a requirement check. If the insurer needs approval, the AI request builder drafts the request and picks the documents. A staff member reviews and submits it to the insurer's portal or API. A status tracker follows up on the decision, drafts appeals for denials, and tells the patient when treatment is approved.">
<figcaption>The AI prepares and tracks; staff review and submit every request; the insurer decides.</figcaption>
</figure>

| Part | What it does | Typical options |
|---|---|---|
| **Practice management connection** | Reads planned treatments, insurance details, notes and images | The API or export of your dental or medical practice software |
| **Requirement check** | Decides whether a request is needed for this insurer and procedure | A rules table you maintain, plus insurers' published lists and, where offered, their electronic requirement lookup |
| **AI request builder** | Drafts the request and summary, chooses attachments, lists gaps | A mid-size model covered by a HIPAA business associate agreement, with a fixed output format |
| **Staff review** | A person checks and submits every request | A review queue inside your practice software or a simple web page |
| **Submission** | Sends the request to the insurer | Insurer portals at first; electronic prior-authorization interfaces and clearinghouses as insurers offer them |
| **Status tracker** | Tracks every request, follows up, drafts replies and appeals | A small database plus scheduled checks and the same AI model |
| **Patient update** | Tells the patient the outcome and prompts booking | Your patient messaging or reminder system |
| **Audit log** | Records who prepared, changed and sent each request | Your document store plus an access log |

## What it costs and what it saves

**Assumptions**

| | |
|---|---|
| Pre-authorizations and predeterminations per month | 160 (a practice of about 25 people) |
| Staff time per request today (finding records, filling forms, attaching files, following up) | 30 minutes |
| Time saved with the system | 50% (15 minutes per request) |
| Fully loaded staff cost | $40 an hour |
| AI usage per request | About $0.10 |
| HIPAA-ready hosting, logging and upkeep per month | $300 |
| One-time build | $15,000 |
| *Treatment scenario:* extra treatment plans that go ahead each month because answers come back sooner | 2 |
| *Treatment scenario:* gross profit per treatment plan | $800 |

**Why these numbers.** The AMA survey works out to about 30 minutes per request (14.6 hours for 29 requests), so 30 minutes is a fair starting point; your own records will tell you more. Halving it assumes the AI does the gathering and drafting while staff still check and submit everything. AI usage works out to about 6 cents per request at current prices for reading a chart summary and the insurer's criteria, writing the request and two follow-ups; $0.10 leaves a margin.

**Result**

| | Time saved only | With the treatment scenario |
|---|---|---|
| Monthly benefit | 160 × 0.25 h × $40 = **$1,600** | $1,600 + 2 × $800 = **$3,200** |
| Monthly running cost | 160 × $0.10 + $300 = **$316** | **$316** |
| Net per month | **$1,284** | **$2,884** |
| Payback | **11.7 months** | **5.2 months** |
| First-year ROI | **+3%** | **+131%** |

On time alone this is one of the slower use cases to pay back. It's worth doing when request volume is high, when denials and resubmissions are common, or when patients are dropping out while they wait. For a practice sending fewer than about 50 requests a month, a good checklist and template usually beat building software.

**What's not counted.** Fewer denials and resubmissions because requests are complete the first time; approvals arriving before the appointment instead of after; less overtime at month end; and a clear record of every request if an insurer disputes one.

## How to start

1. **Count for two weeks**: how many requests, for which insurers and procedures, how long each takes, and how many come back asking for more information or denied.
2. **Pick your top three insurers and top ten procedures.** They usually make up most of the work. Write down exactly what each one needs.
3. **Start with drafting and tracking.** Let the AI prepare requests and keep the status list while staff submit everything themselves. Add electronic submission only when your insurers offer it and the drafts are reliably right.
4. **Measure** staff minutes per request, first-time approval rate, and days from treatment plan to decision.

## What to watch out for

- **Patient data and HIPAA.** Charts and images are protected health information. Every provider that touches them, including the AI provider and your hosting, must sign a business associate agreement, and you need access controls, encryption and an audit log. Anthropic, for example, offers a BAA for its HIPAA-ready API, but it has to be set up before any patient data is sent.
- **The clinician decides the treatment; the insurer decides coverage.** The AI prepares paperwork. It must not change what was planned to fit an insurer's rules, and it must not tell a patient they're covered before the insurer says so.
- **Accuracy.** Every code, date and claim in a request must match the chart. Staff review every request, and the AI only uses what's in the record: it never fills a gap with a guess.
- **Insurers' rules change.** Keep the requirement rules in a table someone owns and updates, rather than hidden in the AI's instructions.
- **An estimate isn't a guarantee.** Dental predeterminations and many approvals state that they don't guarantee payment. Patient messages should say so plainly.

## Sources

- Prior authorizations per physician and hours per week: [American Medical Association](https://www.ama-assn.org/practice-management/prior-authorization/prior-authorization-major-practice-burden-how-do-you)
- Staff who work only on prior authorizations: [American Medical Association](https://wire.ama-assn.org/practice-management/survey-quantifies-time-burdens-prior-authorization)
- Predeterminations taking four to six weeks: [California Dental Association](https://www.cda.org/?p=28697)
- Preauthorization and predetermination in dentistry: [American Dental Association](https://www.ada.org/resources/practice/dental-insurance/pre-authorizations)
- Insurer deadlines and electronic prior authorization from 2026–2027: [Becker's Hospital Review](https://www.beckershospitalreview.com/healthcare-information-technology/ehrs/electronic-prior-authorization-apis-to-launch-jan-1-what-to-know/) and [CMS](https://www.cms.gov/newsroom/press-releases/cms-finalizes-rule-expand-access-health-information-improve-prior-authorization-process)
- Business associate agreements for the Claude API: [Anthropic](https://privacy.claude.com/en/articles/8114513)
- AI model prices: [Claude API models and pricing](https://platform.claude.com/docs/en/about-claude/models/overview), January 2027
