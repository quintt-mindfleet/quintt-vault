---
title: "Academy Calculation Specification — Paid-unit weighting and threshold arithmetic"
version: "0.1"
status: draft
---

# Paid-unit weighting and threshold arithmetic

**Working calculation/operation specification.** Controlled sources: [[academy-four-programme-credit-weight-proposals-v1.2]]; [[academy-founder-clock-credit-and-exception-decisions-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Approved scoped weight basis
| Versioned programme basis | Equal paid-unit denominator | Conditions |
|---|---:|---|
| AG learner | 23 | Approved scoped paid-unit allocation includes three applied-project/Professional Review stages; first two lessons free. |
| FDE learner | 34 | Source contains 36 lessons less first two free; formal evidence is not duplicated as extra units. |
| AG or FDE FQP, single faculty/assessor pathway | 6 | Conditional on the actual eligible paid sponsored offer and applicable paid-unit mapping. |
| AG or FDE FQP, combined pathway | 8 | Same conditions; actual offer and paid unit mapping must be confirmed. |

Map each counted completion to the relevant versioned paid-unit definition, count each eligible unit at most once, preserve evidence/cutoff and do not infer completion from practice or AI feedback. Before affected sale confirm source-to-released-version mapping and all applicable offer conditions. FQP study units do not replace independent supervised qualification/role decisions.

## Exact band decision
For equal unit counts `n` of `d` qualifying units, apply **integer comparison**: `5*n <= d` → full; otherwise `2*n <= d` → half; otherwise none. This is a mathematical expression of approved thresholds, not a new decision; validate `0 <= n <= d` and avoid rounded percentages. For non-equal future weights use exact rational equivalent, only if a later approved version permits them.

**Unexecuted fixtures:** AG 4/23 full, 5/23 half, 11/23 half, 12/23 none; FDE 6/34 full, 7/34 half, 17/34 half, 18/34 none; FQP single 1/6 full, 2/6 and 3/6 half, 4/6 none; combined 1/8 full, 2/8 and 4/8 half, 5/8 none. These are not credit issuance absent eligible removal and other conditions. Open: qualifying evidence, disputed/corrected basis and actual offer.
