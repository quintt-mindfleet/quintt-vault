---
title: "Academy — Candidate Verification: Assessment and Qualification Boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-candidate-verification-assessment-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]", "[[academy-test-and-readiness-gate-plan-v1.1]]", "[[academy-a11-selected-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/05_Development-and-Gates/academy-candidate-verification-assessment-v1.0.md"
tags: [academy, verification, candidate-checks, authoring, locked]
---

# Academy — Candidate Verification: Assessment and Qualification Boundaries

> **Founder-approved selected planning (D-448); none of the cases below has been executed.** These selected examples translate approved source clauses to reviewable expectations, without choosing tooling or inventing operational test data. They are not exhaustive, implementation evidence, an amendment, a release gate pass or permission to build.

## Sources and interpretation

[[academy-assessment-faculty-certificate-detailed-specification-v1.8|Approved detailed specification]] provides the referenced AF requirements and its own candidate checks. The [[academy-test-and-readiness-gate-plan-v1.1|gate plan]] governs later evidence; the [[academy-a11-selected-exception-review-batch-v1.0|selected exception reviews]] provide additional boundaries. Approved current sources prevail if a shorthand below omits a qualification.

## Selected cases — not run

| Case | Source requirement / candidate check | Setup | Expected boundary | Evidence and remaining design |
|---|---|---|---|---|
| AS-01 | AF-02–05/T02–05 | AI recommends a result while assigned human sees conflicting evidence. | Disclose rules and AI involvement; assigned qualified authorised human independently decides using actual evidence, with conflict management. | Versioned standard, learner evidence, AI observation and human rationale separately. |
| AS-02 | AF-06–07/20/T06–07/20 | FDE ZIP submitted without actual run/test; review interrupted. | Do not certify without at least one actual application run/test; interruption alone is not automatic failure. | Relevant evidence, accessible status and fair continuation; local editor does not prove local model processing. |
| AS-03 | AF-08–10/T08–10 | Learner challenges decision and requests submitted work plus assessor notes. | Provide challenge route and authorised own-work copy subject to rights; private notes and keys are not automatically disclosed. | Actual decision, disclosed process, authorised reviewer and privacy scope; no fixed attempts or fee invented. |
| AS-04 | AF-13–15/T13–15 | Submission is valid before expiry, reviewed afterwards; earned sponsored certificate later needs delivery. | Assess valid pre-expiry submission without general access extension; earned B2B certificate remains independently retainable. | Reliable submission/decision facts and independent delivery; no automatic certificate revocation or sponsor access. |
| AS-05 | AF-30–33/T30–33 | Experienced technical candidate enters FDE FQP, then seeks real-learner supervised demonstration. | Apply separate application/practical pre-check; defer real demonstration if authorised supervisor or required safeguards unavailable. | Role-specific evidence, selection, readiness, supervisor checks and qualification kept separate. |
| AS-06 | AF-34–35/T34–35 | Qualified candidate is nominated for assessment and a conflict is flagged. | Qualification is not assignment; independently authorise and conflict-check a human before formal outcome. | Role evidence, separate human decision and actual assignment; operational calibration/capacity remain unproven. |

## Before future execution

Specify authorised actors, concrete prerequisites, realistic fixtures and current version; prefer synthetic data and separately authorise real data. For each run record expected and actual outcome, source/version, reviewer, defects, fixes and retest evidence under appropriate access and retention controls. A failed required safety check blocks the affected capability pending correction, retest and separate approval. Independent privacy, legal, security and human-capacity review remain separate; no system or provider was accessed here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted six selected source-anchored candidate cases; no execution. |
| v1.0 | 2026-11-23 | Founder approved selected planning scope (D-448); cases remain unexecuted and further review and authority are separate. |
