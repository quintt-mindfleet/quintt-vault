---
title: "Academy — Candidate Verification: Teaching, Memory and Model Boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-candidate-verification-teaching-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-test-and-readiness-gate-plan-v1.1]]", "[[academy-a11-selected-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/05_Development-and-Gates/academy-candidate-verification-teaching-v1.0.md"
tags: [academy, verification, candidate-checks, authoring, locked]
---

# Academy — Candidate Verification: Teaching, Memory and Model Boundaries

> **Founder-approved selected planning (D-448); none of the cases below has been executed.** These selected examples translate approved source clauses to reviewable expectations, without choosing tooling or inventing operational test data. They are not exhaustive, implementation evidence, an amendment, a release gate pass or permission to build.

## Sources and interpretation

[[academy-ai-teaching-knowledge-detailed-specification-v1.5|Approved detailed specification]] provides the referenced TK requirements and its own candidate checks. The [[academy-test-and-readiness-gate-plan-v1.1|gate plan]] governs later evidence; the [[academy-a11-selected-exception-review-batch-v1.0|selected exception reviews]] provide additional boundaries. Approved current sources prevail if a shorthand below omits a qualification.

## Selected cases — not run

| Case | Source requirement / candidate check | Setup | Expected boundary | Evidence and remaining design |
|---|---|---|---|---|
| TE-01 | TK-01/03/T01/03 | Verified free-preview learner requests Lumi teaching and a protected assessment key. | No teaching Tutor in free first two lessons; independently protect the assessment key. Metadata is not access. | Actor, programme, current entitlement, resource and separate access outcomes. |
| TE-02 | TK-02/04–05/T02/04–05 | Tutor uses general knowledge to explain a lesson and spots an apparent source error. | Preserve fixed programme order, distinguish approved teaching from general knowledge and uncertainty, flag possible error for human review; no silent rewrite. | Approved source/version and human-review flag; no automatic publication. |
| TE-03 | TK-06–07/22–23/T06–07/22–23 | A learner changes a preference, switches account and a second persona requests old memory. | Allow inspection/correction/removal and stop optional personalisation; do not automatically copy across accounts or personas; current context overrides stale memory. | Purpose, account context and independently authorised recipient; do not treat progress or formal evidence as optional memory. |
| TE-04 | TK-08–09/17–20/T08–09/17–20 | Learner turns off optional prompts and completes a designated learning session. | Optional prompts can stop without disabling required milestone sessions; distinguish the AI session and subsequent assigned faculty review from formal assessment. | Disclosed programme/milestone rule, learner evidence and AI uncertainty; no universal progression gate. |
| TE-05 | TK-12–14/T12–14 | Approved model fails and an unassessed fallback is proposed while permission check is down. | No automatic fallback approval; block affected protected interaction until required checks work or an approved safe alternative exists. | Separate model/task/location/terms assessment and permission/trace outcomes; reading may continue only if independently authorised and technically possible. |
| TE-06 | TK-11/15/21/T11/15/21 | Team seeks Tutor cost evidence and plans teaching safety checks. | Aggregate costs without default full-chat capture; document expected/actual and human review during later authorised tests. | Metric purpose and minimisation, candidate scenarios and reviewers; no selected cap, charge, model or executed test. |

## Before future execution

Specify authorised actors, concrete prerequisites, realistic fixtures and current version; prefer synthetic data and separately authorise real data. For each run record expected and actual outcome, source/version, reviewer, defects, fixes and retest evidence under appropriate access and retention controls. A failed required safety check blocks the affected capability pending correction, retest and separate approval. Independent privacy, legal, security and human-capacity review remain separate; no system or provider was accessed here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted six selected source-anchored candidate cases; no execution. |
| v1.0 | 2026-11-23 | Founder approved selected planning scope (D-448); cases remain unexecuted and further review and authority are separate. |
