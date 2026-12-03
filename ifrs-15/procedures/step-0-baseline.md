# Step 0: Baseline Detection (DRAFT v0.1)

> Status: draft, awaiting expert review.
> The agent must complete Step 0, and the auditor must confirm the baseline, before any five-step procedure runs.

## Why

The same transaction means different things depending on the books' starting framework. Revenue recognised on invoice date in Turkish statutory (VUK) books is a *conversion adjustment* when preparing IFRS figures, but an *error* in books already kept under IFRS. The agent must know which situation it is in.

## Detection

1. **Engagement context note:** statutory framework of the books and the reporting target (e.g. "VUK books, IFRS group reporting package").
2. **Signals in the data:**
   - 3-digit TDHP account codes (600, 120, 340, 380, 480 …) → VUK or BOBİ FRS books likely
   - Discount (reeskont) accounts 122/322 → VUK practice
   - Contract asset / contract liability accounts present → IFRS/TFRS or US GAAP practice
   - A separate IFRS/TFRS adjustment ledger or journal series → company already converts
   - ASC 606 / ASC 340-40 terminology, US GAAP chart of accounts → US GAAP
3. **Documents:** framework statement in prior-year audited financial statements, accounting policy manual.
4. **Output:** a proposed baseline with the evidence for it. Status "awaiting auditor confirmation". No further procedure runs until confirmed.

## Baselines and modes

| Baseline | Mode | What the agent does |
| --- | --- | --- |
| VUK / TDHP statutory books | Conversion | Builds the IFRS 15 adjustment layer from scratch using `baselines/vuk-to-ifrs15.md`; produces a VUK → IFRS profit and equity reconciliation |
| VUK books + company's own IFRS adjustments | Conversion test | Tests the company's adjustments for completeness and accuracy; proposes missing ones; checks prior-year adjustments are reversed or rolled forward |
| BOBİ FRS | Conversion | Same flow as VUK, using `baselines/bobi-frs-to-ifrs15.md` |
| TFRS / IFRS | Compliance test | Runs the five-step procedures directly |
| US GAAP (ASC 606) | GAAP-difference test | Runs the five-step procedures and checks `baselines/us-gaap-asc606-to-ifrs15.md` |
| Other / unclear | Stop | Reports the gap and asks the auditor |

## Effect on outputs

- Conversion mode: adjustments are labelled "IFRS conversion entry".
- Compliance mode: adjustments are labelled "error correction (AJE)".
- The WTB shows conversion entries and AJEs in separate columns.
- Account mapping is chosen by baseline (TDHP, US GAAP chart, or the company's own chart).

## Cross-cutting flag

For Turkish entities, hyperinflation accounting (IAS 29 / TMS 29) also changes reported revenue amounts. The agent flags whether restatement has been applied, but testing IAS 29 is outside this agent's scope.
