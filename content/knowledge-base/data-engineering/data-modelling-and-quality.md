---
title: "Data modelling and data quality"
section: modelling
order: 1
summary: "The data is in one place, but every report calculates revenue or margin slightly differently, and bad records quietly flow into the numbers."
updated: 2027-01-01
---

## Signs you need it

- Two reports show different totals for the same month.
- Every new question needs someone who understands the raw tables.
- Duplicates, blanks and test records turn up in reports.

## Model the data for the questions

- **Keep layers**: raw data as it arrived, cleaned data (renamed, typed, de-duplicated), and reporting tables built for people.
- **Facts and dimensions**: fact tables hold events you count or sum, such as orders, invoice lines and stock movements. Dimension tables describe them: products, customers, dates, locations. This "star schema" keeps reports simple and fast.
- **Define each metric once**, in one place, with a written definition: what counts as revenue, which date a sale belongs to, how margin is calculated.
- **Treat transformations as code**: in version control, reviewed and tested. Tools such as dbt are popular for this.

## Catch bad data early

- **Test the data on every run**: IDs unique and never empty, amounts within sensible ranges, every order linked to a customer, row counts in line with yesterday.
- **Check freshness**: alert when a source hasn't updated.
- **Quarantine, don't guess**: send records that fail checks to a review table instead of silently dropping or "fixing" them.
- **Agree data contracts** with the teams and systems that produce data: which fields, what format, and warning before changes.

## What to watch out for

- **Don't over-model.** Build the tables today's reports need, and grow from there.
- **History matters.** When a product's price or a customer's region changes, decide whether old reports should show the old or new value.
- **Access control**: margins, salaries and personal data need restricted views.
