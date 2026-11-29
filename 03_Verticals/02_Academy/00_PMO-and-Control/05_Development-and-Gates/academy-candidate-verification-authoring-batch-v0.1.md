---
title: "Academy — Candidate Verification Authoring Batch"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-test-and-readiness-gate-plan-v1.1]]", "[[academy-a11-selected-exception-review-batch-v1.0]]", "[[academy-a11-component-flow-authoring-batch-v1.0]]", "[[academy-a11-closure-work-plan-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/05_Development-and-Gates/academy-candidate-verification-authoring-batch-v0.1.md"
tags: [academy, verification, candidate-checks, batch-review, draft]
---

# Academy — Candidate Verification Authoring Batch

> **Authoring only: 30 selected candidate cases across five draft files; no case was run.** These examples turn selected approved requirements and failure boundaries into observable expectations for future design and authorised verification. They are not a complete test plan, operational readiness evidence or approval to develop, access real systems or release.

| Draft | Selected focus | Number of cases |
|---|---|---:|
| [[academy-candidate-verification-identity-v0.1|Identity and address boundaries]] | Account separation, secondary-address lifecycle, invitations and current persona context. | 6 |
| [[academy-candidate-verification-entitlement-v0.1|Seats, credits and eligibility]] | Invitation reservations, AG/FDE gate, programme validity, credit and certificate distinctions. | 6 |
| [[academy-candidate-verification-teaching-v0.1|Teaching, memory and model boundaries]] | Free preview, authorised retrieval, memory, milestone review, models and cost evidence. | 6 |
| [[academy-candidate-verification-assessment-v0.1|Assessment and qualification boundaries]] | Human decisions, FDE evidence, challenge, expiry and safeguarded FQP progression. | 6 |
| [[academy-candidate-verification-safety-v0.1|Support, denials and safety boundaries]] | Direct human route, denials, trace, pause, disclosure and outages. | 6 |

## Review and next action

Review each case against the linked approved source and its qualifications. The cases are **examples**, not a coverage percentage: other requirements, negative cases, source exceptions and integrated journeys remain to be traced. Their expected outcomes do not prove technical feasibility. Before any future execution, define independently authorised actors, environment, fixtures, source versions and reviewers; use synthetic data where possible, separately authorise real data, and record expected versus actual, human review, corrections and retest. Failed required safety checks block the affected capability until fixed, retested and separately approved.

A11 authoring closure and A12 authoring are distinct from development, security and release decisions. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment controlled amendment]] remains separately pending and is not part of this batch. The [[academy-test-and-readiness-gate-plan-v1.1|current gate plan]] governs later release evidence; no gate has passed through this document.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Indexed 30 selected candidate cases without executing tests or declaring readiness. |
