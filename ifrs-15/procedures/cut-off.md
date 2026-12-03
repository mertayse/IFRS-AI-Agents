# Cut-off Procedures (DRAFT v0.1)

> Status: draft, awaiting expert review.

## Automated scans

1. Match invoices issued within N days (default 10) before and after period end to delivery notes / proof of delivery.
2. List items where invoice date and delivery date fall in different periods.
3. Returns, cancellations and credit notes in the first weeks of the next period (occurrence risk).
4. Unusual items near period end: large or round amounts, weekend/holiday postings, manual journals.
5. Customer-level concentration of sales near period end (channel-stuffing indicator).

## Parameters to confirm (expert input needed)

- Default window (days) by sector
- Sample size logic and alignment with ISA 530
- Thresholds for "large" and "round" amounts relative to performance materiality

## Follow-up

Risky items get a counterparty question (see `../templates/counterparty-questions.md`). Each reply is tracked as pending / confirmed / difference. Differences become findings and proposed AJEs.
