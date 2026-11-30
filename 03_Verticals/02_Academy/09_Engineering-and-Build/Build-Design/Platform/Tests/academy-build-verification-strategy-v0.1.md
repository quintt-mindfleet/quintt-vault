---
title: "Academy Build Design — Verification and evidence strategy"
version: "0.1"
status: draft
---

# Verification and evidence strategy

> **Working draft, not approved design or implementation.** This expands the D-557 working-design cohort and prior approved requirements. It does not authorise code, services, database changes, test execution, production data or release. All candidate tests are unexecuted.

## Purpose and status

Translate approved requirements and subsequent decisions to planned automated and human checks with traceable evidence; candidate tests are **not executed or passed**. Existing [[academy-test-and-readiness-gate-plan-v1.1|gate plan]], [[academy-candidate-verification-entitlement-v1.3|entitlement candidates]] and domain-specific verification documents are inputs, not proof of complete coverage. Design test cases against authorised synthetic data first; release and real-data access have separately controlled gates.

## Test layers and accountable evidence

| Layer | Candidate coverage | Evidence needed |
|---|---|---|
| Module | Domain transitions, calculations, content/version handling, permission boundaries | Requirement/decision reference, deterministic inputs, expected/actual outcome, environment and version. |
| Contract and integration | Auth → API → modules; persona → tools; org/entitlement/payment; assessment/qualification | Provider/consumer version, negative isolation checks, independent DB/file/tool enforcement results. |
| Reliability and concurrency | Duplicate/reordered provider events, seat/expiry and half-credit races, worker crash, external unknown outcomes | Fault injected, trace and reconciliation evidence; do not claim atomicity for remote systems. |
| End-to-end and accessibility | Learner, organisation, Founder, faculty/reviewer and persona-assisted journeys | Relevant role, context, device/accessibility checks and safe failure paths; Founder participates in frontend design. |
| Security / governance | Direct DB and privileged paths, cross-account access, protected corpus, denied persona routing, audit tampering, pause/restart | Test identities and controlled evidence; independent human assessment remains required where specified. |
| Recovery and operations | Migration/restore, backup, queues, event replay, provider outage | Restored permissions and continuity validated, not just successful backup command. |

## Gates and change response

Tech PMO completion and Founder approval precede development. Planned test failures are investigated and resolved; if an approved design or approved sequence needs to change, use the agreed ADR process and obtain appropriate approval before changing it. A routine defect fix does not automatically require an ADR. Failed required safety or permission checks prevent the affected capability from release; separate product, legal, security, operational and human review gates still apply. Optional independent external assurance is deferred per D-550 without waiving legal duties or human assessments. Decisions about tools, test environments, evidence storage, ownership and execution sequence remain open.
