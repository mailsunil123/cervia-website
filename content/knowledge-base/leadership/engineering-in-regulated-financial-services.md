---
title: "Engineering in regulated financial services"
section: organisation
order: 4
summary: "In wealth management and banking, a fast release that breaks an audit trail, leaks client data or can't be explained to an examiner is worse than no release at all."
updated: 2027-01-01
---

## Signs you need it

- Compliance sees engineering as a risk, and engineering sees compliance as a blocker.
- Audit evidence is gathered by hand, in a rush, every year.
- Nobody can quickly show who changed what in production, and who approved it.
- AI tools are in use, but nobody has written down how they're supervised.

## What regulators expect, in engineering terms

This is a practical overview, not legal advice; your compliance and legal teams decide what applies to your firm.

- **Protecting client information.** SEC Regulation S-P, amended in 2024, requires broker-dealers, investment companies and registered investment advisers to have a written incident response programme, oversee their service providers, and tell affected customers as soon as practicable and within 30 days of learning that sensitive customer information was, or was likely, accessed without authorisation. Larger firms had 18 months to comply and smaller firms 24, so both deadlines have now passed.
- **Supervision and records for AI.** FINRA's 2026 oversight report says its rules are technology neutral: using generative AI can bring in the rules on supervision, communications, recordkeeping and fair dealing, and firms should expect human oversight and testing of AI tools they rely on.
- **Model risk in banks.** In April 2026 the Federal Reserve, OCC and FDIC replaced their long-standing model risk guidance (SR 11-7) with revised, more principles-based and risk-based guidance (SR 26-2). Models, including AI and vendor models, still need governance, validation proportionate to risk, and monitoring.
- **Change management and access**: every production change reviewed, approved and traceable; least-privilege access with regular reviews; separation between those who write and those who approve changes.
- **Vendor and third-party risk**: due diligence, contracts with security and notification terms, and ongoing monitoring of the vendors that hold client data, including AI providers.
- **Resilience**: tested backups, disaster recovery, and incident response exercises.

## Build compliance into the platform

1. **Make the pipeline the control.** Required code review, automated tests and security scans, and approvals recorded automatically. Then the audit evidence is a report, not a project.
2. **Log everything that matters** in a tamper-resistant store: access to client data, production changes, admin actions and AI decisions, with retention that matches your record-keeping obligations.
3. **Classify data** and apply controls by class: encryption, masking in test environments, and strict access to sensitive client information.
4. **Bring compliance in early.** A short review at design time is far cheaper than a finding after launch. Give compliance a seat in planning, not just a veto at the end.
5. **Keep an AI inventory**: each AI tool or model, what it's used for, its owner, how it's tested, and how people supervise its output.

## What to watch out for

- **Don't let controls become theatre.** A control that slows every change without reducing risk will be worked around. Tier controls by risk.
- **Communications rules** can apply to AI-drafted client emails and chat. Check with compliance before AI writes anything a client sees.
- **Rules change.** Assign someone to track regulatory updates and translate them into engineering work.

## Sources

- Regulation S-P amendments, incident response and 30-day notice: [SEC press release](https://www.sec.gov/news/press-release/2024-58); compliance periods: [Harvard Law School Forum on Corporate Governance](https://corpgov.law.harvard.edu/2024/06/03/cybersecurity-amendments-to-reg-s-p)
- Generative AI and FINRA rules: [FINRA 2026 Annual Regulatory Oversight Report](https://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai)
- Revised model risk management guidance replacing SR 11-7: [Federal Reserve SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm)
