---
title: "Academy Cross-Domain Walkthrough — Progress bands and independent half-credit expiries"
version: "0.1"
status: draft
---

# Progress bands and independent half-credit expiries

**Illustrative design walkthrough, not an executed test.** Names, dates and events are synthetic assumptions, not real users or transactions. Sources: [[academy-lifecycle-removal-credit-v0.1]]; [[academy-persona-source-commerce-entitlement-v0.1]]; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family drafts at working scope only. Existing controlled decisions prevail.

**Fictional setup:** Formal removal of three AG learners occurs with verified approved equal-unit progress: A completed 4 of 23 units, B completed 5 of 23, and C completed 12 of 23. Separately, an organisation has two otherwise eligible same-programme half credits with original expiries on 1 June and 1 August.

| Step | Expected result under existing rules | Evidence / boundary |
|---|---|---|
| A | 4/23 is approximately 17.39%, within ≤20%: full credit. | Use exact fraction against threshold, not display rounding; standard eligible credit is automatic. |
| B | 5/23 is approximately 21.74%, within >20–50%: half credit. | Record source programme/version, progress, removal and original expiry. |
| C | 12/23 is approximately 52.17%, above 50%: no credit. | Suspension alone is not formal removal and creates none. |
| Two halves | They can combine only while both are valid and same-programme eligible. After the first expires unused, the second remains valid until its own expiry. | Treat each expiry independently; exact expiry-instant race, valuation and transaction design remain open. |

**Design questions:** credit valuation and concurrent redemption need decisions; do not infer a cash refund. **Affected tasks:** DT-05, DT-07, DT-10, DT-11.

## Boundary

This selected example does not establish full-scope or atomic-clause coverage, approve open decisions, choose technology or authorise data ingestion, development, test execution or release. Actual test fixtures, expected outcomes, ownership and evidence must be separately completed and approved.
