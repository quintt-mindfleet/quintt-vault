---
title: "Academy — A11 Organisation, Payment and Entitlement — Selected Exception Trace"
type: vertical-kb
status: locked
version: v1.2
supersedes: "Prior approved v1.1 revision; retained in Git history."
last_updated: 2026-12-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-payments-communications-detailed-specification]]", "[[academy-cross-system-service-contracts]]", "[[academy-a11-fresh-baseline-journey-and-boundary-review-v1.0]]", "[[academy-fresh-build-legacy-applicability-decision]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-a11-organisation-payment-exception-trace.md"
tags: [academy, a11, fresh-build, source-trace, locked]
---

# Academy — A11 Organisation, Payment and Entitlement — Selected Exception Trace

> **D-541 clock reconciliation:** controlled successor applies the approved clock rules at stated scope. Other source approvals and unresolved options remain; no implementation or test is authorised. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs.

> **Founder-approved selected current-source authoring review (D-441); not an amendment or evidence of operation.** References identify existing approved logical requirements, not implemented controls. Scenarios are candidate checks, **not executed tests**. This is not an exhaustive source audit or independent legal, privacy or security review. D-435 treats old Academy legacy as historical by default; applicable non-legacy canon and approved fresh requirements remain. Build, live use and release require separate authority.

## Selected source and scope

JF-02/03 are reviewed against [[academy-organisation-programme-entitlement-detailed-specification|Organisation and Entitlement v1.3]] (OE), [[academy-payments-communications-detailed-specification|Payments v1.1]] (PC), and [[academy-cross-system-service-contracts|Service Contracts v1.1]] (SC). Credits are programme-specific, not cash refunds or newly selected commercial terms.

| ID / selected exception | Source-backed boundary | Draft synthetic check / authoring follow-up |
|---|---|---|
| OPR-01 — competing invitations | OE-04–06 and SC-03/T04: a currently authorised actor reserves one learner seat with selected entitlements; expiry/cancellation releases the reservation and duplicate invitations are prevented. | Two simultaneous valid requests compete for the final seat: do not confirm both or duplicate effects. Exact transaction, retry and reconciliation design remains open. |
| OPR-02 — suspend versus remove | OE-13–16: suspension does not automatically calculate credit or pause validity; formal programme removal calculates credit from that programme's completed paid-content progress. | At 20% give one full programme credit; above 20% through 50% half; above 50% none. One seat with another active entitlement remains allocated. Progress weights, evidence and implementation need specification. |
| OPR-03 — payment pending activation | PC-01/04/05 and SC-05/T06 distinguish trusted confirmation from entitlement and activation, prevent duplicate effects and route delayed activation for investigation. | Duplicate notification or uncertain activation must not double-grant or demand another payment. Define trusted state, reconciliation and support handoff without choosing refund policy. |
| OPR-04 — free preview and FDE eligibility | OE-08/09, PC-06, SC-06/T07: first two AG/FDE lessons under verified-email rules are written/prepared audio without teaching Tutor; later FDE study needs verified full AG completion and applicable entitlement. | A bundle buyer with no verified AG completion may use otherwise authorised free preview but not later FDE study; pending certificate alone does not block after completion is verified. Purchase is not qualification. |
| OPR-05 — departure and expiry | OE-10/14/16/17, PC-07: direct AG validity begins at purchase; sponsored AG at learner acceptance; bundle FDE when learner starts FDE; free preview does not start validity; earned certificates remain independently retainable under applicable rules after sponsorship. | Remove a final entitlement while preserving separately authorised certificate access, not sponsor access to learning records. Define verified identity, access, notices and any exceptions. |

**Finding:** Principal directions and initial logical checks already exist; the open work is safe detail and evidence, not a new payment provider, clock, credit value, refund rule or automatic renewal. No credit calculation or payment was executed.

## Next action

Trace remaining current-source clauses and cross-system exceptions; propose controlled changes only when required. Do not infer final A11 closure or A12, implementation or release approval from this selected review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted a selected fresh-baseline exception trace with candidate scenarios and open authoring dependencies. |
| v1.0 | 2026-11-23 | Founder approved this selected review at its stated scope (D-441); unresolved work and unexecuted checks remain. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and independent design/review gates. |
| v1.2 | 2026-12-20 | Consolidated the approved v1.1 content and prior trace into a stable unversioned filename; removed the duplicate v1.0 copy. No trace findings or architecture decisions changed. |


## Filename consolidation record

Canonical filename standardized while retaining the approved in-file version metadata. Superseded copies, where present, remain available in Git history; this naming change does not alter approval scope or authority.
