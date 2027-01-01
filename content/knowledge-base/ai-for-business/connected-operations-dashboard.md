---
title: "Connected operations dashboard"
section: use-cases
order: 8
summary: "Your sales are in Shopify, your stock in Fishbowl and your money in QuickBooks, so every answer means exporting spreadsheets, and every action means logging into another system."
updated: 2027-01-01
finder:
  area: reports-and-spreadsheets
  good_fit: "Product, e-commerce, wholesale and distribution businesses that run on several systems such as Shopify, Fishbowl, QuickBooks, a CRM or a warehouse tool, and spend hours each week combining exports into reports or switching between systems to act."
  not_a_fit: "Businesses that run almost everything in one system that already has good reports, or whose systems have no API or export to connect to."
  signals: ["dashboard", "reports", "spreadsheets", "exports", "Shopify", "Fishbowl", "QuickBooks", "inventory", "stock levels", "multiple systems", "KPIs", "reorder"]
  roi:
    example_team_size: 25
    hours_saved_per_month: 45
    hourly_rate: 40
    running_cost_per_month: 480
    build_cost: 20000
    scales_with_team: true
---

## At a glance

| | |
|---|---|
| **What it does** | Pulls data from your sales, inventory, accounting and other systems into one place, applies your business rules, and shows one dashboard with alerts and a daily briefing. From the dashboard, staff can act, such as creating a purchase order, adjusting stock or sending a payment reminder, and the action goes back to the right system through its API |
| **Best for** | Product and e-commerce businesses, wholesalers and distributors running on three or more systems, for example Shopify, Fishbowl and QuickBooks |
| **Typical first version** | 6–10 weeks for three systems and a first set of actions |
| **Worked example** | $20,000 to build; pays back in 15.2 months on time saved, or 6 months if reorder alerts keep $5,000 of sales a month that would have been lost to stockouts |

## Signs you need it

- Someone spends Monday morning exporting orders, stock and invoices into a spreadsheet so the team can see last week.
- The numbers don't match across systems, and nobody is sure which one is right.
- You find out a best seller is out of stock when customers complain, not before.
- Acting on what you see means logging into another system: spot a low stock level in one place, raise the purchase order in another, check the supplier's bill in a third.

## How it works

1. **Connectors** read from each system on a schedule, and instantly where the system can send notifications (webhooks) when something changes, such as a new order. They only fetch what's new since the last run.
2. The data is **cleaned and joined** in one database: the same product, customer and supplier are matched across systems, so a Shopify order, the Fishbowl stock it used and the QuickBooks invoice all line up.
3. **Business rules**, written with you and run in code, work out what matters: stock below its reorder point, days of stock left at the current sales rate, margin by product and channel, overdue invoices, orders stuck in fulfilment.
4. The **dashboard** shows those numbers and alerts, filtered to what each person needs: owner, operations, finance.
5. An **AI assistant** writes a short daily briefing ("Three best sellers will run out within 10 days; two invoices over $5,000 are 30 days overdue"), answers questions in plain English ("Which products lost margin last month?") from the joined data, and explains what's behind a number.
6. When someone wants to **act**, the dashboard offers set actions: raise a draft purchase order for the suggested quantity, adjust stock, pause a product online, send a payment reminder. The AI can suggest an action and fill it in, but a person confirms it.
7. An **action service** checks the person's permissions and the rules, asks for approval where needed, calls the right system's API, records the result, and refreshes the dashboard.

## Architecture

<figure>
<img src="/knowledge-base/ai-for-business/images/connected-operations-dashboard.svg" alt="Diagram: Shopify, Fishbowl and QuickBooks feed a sync step that cleans and joins the data into one database. Business rules work out KPIs and alerts for the dashboard. An AI assistant writes briefings and answers questions for the dashboard. Actions taken on the dashboard go through an action service that checks permissions and approvals, calls the source system's API and records everything in an audit log.">
<figcaption>Rules in code decide the numbers; the AI explains and suggests; a person confirms every action, and the action service makes the API call.</figcaption>
</figure>

| Part | What it does | Typical options |
|---|---|---|
| **Connectors** | Read orders, products, stock, purchase orders, invoices and bills | Shopify's GraphQL Admin API and webhooks; Fishbowl Advanced's REST API; the QuickBooks Online API; the APIs of your CRM, warehouse or shipping tools |
| **Sync and matching** | Fetches changes, matches records across systems, keeps history | Scheduled jobs plus webhook handlers; a mapping table for product codes and customers |
| **Database** | One joined copy of the data, built for reporting | PostgreSQL or a small cloud data warehouse |
| **Business rules** | KPIs, reorder points, margins, alerts | SQL and code you can read and test, not hidden in the AI |
| **Dashboard** | Charts, tables, alerts and action buttons, with a login | A custom web app, or a BI tool for the charts plus a small app for actions |
| **AI assistant** | Daily briefing, plain-English questions, explanations, suggested actions | A mid-size model with read-only access to the reporting database |
| **Action service** | The only part allowed to change anything in your systems | A small API with a fixed list of actions, permission checks, approvals, retries and an audit log |

## What it costs and what it saves

**Assumptions**

| | |
|---|---|
| Business | About 25 people, selling online and wholesale, running Shopify, Fishbowl and QuickBooks |
| Time spent on reports today (operations, finance and owner combined) | 12 hours a week, about 52 hours a month |
| Time saved on reports | 75% (39 hours a month) |
| Time saved by acting from the dashboard instead of switching systems | 6 hours a month |
| Fully loaded staff cost | $40 an hour |
| Hosting and database per month | $150 |
| AI usage per month (daily briefing and about 1,000 questions) | About $30 |
| Upkeep per month (connector changes, new rules) | $300 |
| One-time build | $20,000 |
| *Stock scenario:* sales kept each month because reorder alerts prevent stockouts | $5,000 |
| *Stock scenario:* gross margin on those sales | 40% |

**Why these numbers.** Twelve hours a week is a typical mix: a weekly stock and sales report, month-end margin and receivables reports, and ad-hoc questions that need an export. Reports that build themselves remove most of that time, but someone still reviews them. At current prices a question to the assistant costs about 2 cents, so AI is a small part of the running cost. Most of the cost is building and maintaining reliable connectors.

**Result**

| | Time saved only | With the stock scenario |
|---|---|---|
| Monthly benefit | 45 h × $40 = **$1,800** | $1,800 + $5,000 × 40% = **$3,800** |
| Monthly running cost | $150 + $30 + $300 = **$480** | **$480** |
| Net per month | **$1,320** | **$3,320** |
| Payback | **15.2 months** | **6.0 months** |
| First-year ROI | **−21%** | **+99%** |

On time alone this pays back slowly. It earns its keep when the alerts change decisions: reordering before a best seller runs out, chasing a large overdue invoice sooner, or spotting a product that's losing money. If stockouts and late decisions don't cost you much today, a simpler report or a BI tool on exported data may be enough.

**What's not counted.** One agreed set of numbers instead of arguments about whose spreadsheet is right; faster month-end; fewer data-entry mistakes when staff act from one place; and a dashboard you can show a lender or investor.

## How to start

1. **List the ten questions** you most often need answered and the five actions you most often take afterwards. That's the first version's scope.
2. **Check each system's access**: which API or export it offers, what it costs, and who holds the admin login. This decides the connector work.
3. **Agree the definitions**: what counts as "in stock", which date a sale belongs to, how margin is calculated. Write them down before building.
4. **Start read-only.** Ship the dashboard and the daily briefing first. Add actions one at a time, starting with low-risk ones such as draft purchase orders and payment reminders.
5. **Measure** hours spent on reports, stockouts of top products, and days sales outstanding, before and after.

## What to watch out for

- **Actions change real records.** Only the action service can write to your systems, and only from a fixed list of actions. Each one checks permissions, asks for approval above set limits (for example purchase orders over $2,000), prevents double submissions, and is logged. The AI suggests; it never calls a system on its own.
- **API limits and fees.** Shopify limits each app by the cost of its queries, and writes cost more than reads. QuickBooks Online allows 500 requests a minute per company, and Intuit now meters read calls: its free developer tier includes 500,000 read calls a month and blocks calls above that. Syncing only what changed keeps you well inside both.
- **Self-hosted systems.** Fishbowl Advanced often runs on the business's own server, so its API is reachable only on your network. Plan a secure connection, such as a small sync agent on that network, rather than opening the server to the internet.
- **Matching records.** Product codes and customer names rarely match perfectly across systems. Budget time for a mapping table and a way to fix mismatches.
- **The AI's answers.** It reads the joined data, so its answers are only as good as the sync and the rules. Show the numbers and the query behind every answer, and keep the KPIs themselves in code.
- **Access control.** Not everyone should see margins or payroll-related costs. Give each role its own view and set of actions.

## Sources

- Shopify GraphQL Admin API rate limits by query cost: [Shopify](https://shopify.dev/docs/apps/build/apis/graphql-admin/rate-limits)
- Fishbowl Advanced REST API: [Fishbowl](https://help.fishbowlinventory.com/advanced/s/apidocs/introduction.html); served from the customer's own server: [Supergood](https://supergood.ai/api-report-card/fishbowl)
- QuickBooks Online request limits and Builder tier read-call limit: [Intuit Developer](https://developer.intuit.com/app/developer/qbo/docs/learn/limits-and-throttles)
- Intuit App Partner Program, Core and CorePlus calls: [Intuit Developer](https://developer.intuit.com/app/developer/qbo/docs/get-started/partner-faq)
- AI model prices: [Claude API models and pricing](https://platform.claude.com/docs/en/about-claude/models/overview), January 2027
