---
title: "Academy — Candidate Verification: Seats, Credits and Eligibility"
type: vertical-kb
status: locked
version: v1.3
supersedes: "Prior locked revision v1.2; removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-organisation-programme-entitlement-detailed-specification]]", "[[academy-test-and-readiness-gate-plan]]", "[[academy-a11-selected-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Verification-Planning/academy-candidate-verification-entitlement.md"
tags: [academy, verification, candidate-checks, authoring, locked]
---

# Academy — Candidate Verification: Seats, Credits and Eligibility

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **D-541 controlled clock reconciliation:** this successor applies the approved timing rules at stated scope, preserving earlier history and independent access/review gates. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs; candidate checks are unexecuted.

> **Founder-approved selected planning (D-448); none of the cases below has been executed.** These selected examples translate approved source clauses to reviewable expectations, without choosing tooling or inventing operational test data. They are not exhaustive, implementation evidence, an amendment, a release gate pass or permission to build.

## Sources and interpretation

[[academy-organisation-programme-entitlement-detailed-specification|Approved detailed specification]] provides the referenced OE requirements and its own candidate checks. The [[academy-test-and-readiness-gate-plan|gate plan]] governs later evidence; the [[academy-a11-selected-exception-review-batch-v1.0|selected exception reviews]] provide additional boundaries. Approved current sources prevail if a shorthand below omits a qualification.

## Selected cases — not run

| Case | Source requirement / candidate check | Setup | Expected boundary | Evidence and remaining design |
|---|---|---|---|---|
| EN-01 | OE-04–05/T04–05 | One invitation selects both AG and FDE; it expires before acceptance. | Reserve one learner seat, not two; expiry is 168 elapsed hours from Academy issue/queue, not delivery. Expiry releases reservation and a resend requires fresh checks (D-547). | Entitlements, reservation, trustworthy issue timestamp and independently verified result; exact boundary inclusivity and concurrency remain open. |
| EN-02 | OE-08–10/T08–10 | FDE learner bundle is purchased before full AG completion. | Purchase is not AG completion; first two FDE lessons follow free rules and later FDE study requires verified full AG completion plus applicable entitlement. | Separate purchase, completion, entitlement and lesson facts; certificate may be pending. |
| EN-03 | OE-10–11/T10–11 | A learner views preview, purchases a direct AG + FDE bundle, then starts FDE; a sponsored learner accepts a bundle invitation and later starts FDE. | Preview does not start paid validity. Direct AG begins at purchase, sponsored AG at learner acceptance, and each FDE component when the learner deliberately initiates FDE after eligibility is confirmed (D-546); preserve eligible same-account/version preview progress. Access and completion checks are independent. | Define trustworthy purchase/acceptance/FDE start facts, expiry precision and authorised version transition. D-541. |
| EN-04 | OE-13/T13 | Formal removal at 20%, 50%, and just above 50% paid programme progress. | Respect inclusive boundaries: full credit at 20%, half at 50%, none above 50%. | Authorised per-programme progress and approved paid-content weights; weights and precision remain open. |
| EN-05 | OE-14–16/T14–16 | Learner has two programme entitlements; AG is removed while FDE remains, then learner is temporarily suspended. | Assess AG credit separately while the seat and FDE entitlement remain; suspension does not automatically create credit or pause validity. | Distinct programme entitlements, formal removal and suspension; do not infer that FDE eligibility is waived. |
| EN-06 | OE-17/19/T17/19 | Sponsorship ends after certificate earned; an experienced applicant seeks FDE FQP. | Earned certificate remains independently retainable; experienced FDE FQP follows its separate application and practical pre-check. | Separate learner, qualification and assignment facts; no automatic record transfer or faculty appointment. |

## Before future execution

Specify authorised actors, concrete prerequisites, realistic fixtures and current version; prefer synthetic data and separately authorise real data. For each run record expected and actual outcome, source/version, reviewer, defects, fixes and retest evidence under appropriate access and retention controls. A failed required safety check blocks the affected capability pending correction, retest and separate approval. Independent privacy, legal, security and human-capacity review remain separate; no system or provider was accessed here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted six selected source-anchored candidate cases; no execution. |
| v1.0 | 2026-11-23 | Founder approved selected planning scope (D-448); cases remain unexecuted and further review and authority are separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and separate access, review and verification gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-546 FDE start clarification at stated scope; predecessor and separate review gates preserved. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier files in this version family were deleted after comparison; no duplicate or archive copies remain in the Vault. This filename cleanup does not change the verification scope or decisions.
