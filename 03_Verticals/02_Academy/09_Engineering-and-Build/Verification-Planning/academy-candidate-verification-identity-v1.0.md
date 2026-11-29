---
title: "Academy — Candidate Verification: Identity and Address Boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-candidate-verification-identity-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-identity-account-access-detailed-specification-v1.8]]", "[[academy-test-and-readiness-gate-plan-v1.1]]", "[[academy-a11-selected-exception-review-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/05_Development-and-Gates/academy-candidate-verification-identity-v1.0.md"
tags: [academy, verification, candidate-checks, authoring, locked]
---

# Academy — Candidate Verification: Identity and Address Boundaries

> **Founder-approved selected planning (D-448); none of the cases below has been executed.** These selected examples translate approved source clauses to reviewable expectations, without choosing tooling or inventing operational test data. They are not exhaustive, implementation evidence, an amendment, a release gate pass or permission to build.

## Sources and interpretation

[[academy-identity-account-access-detailed-specification-v1.8|Approved detailed specification]] provides the referenced IA requirements and its own candidate checks. The [[academy-test-and-readiness-gate-plan-v1.1|gate plan]] governs later evidence; the [[academy-a11-selected-exception-review-batch-v1.0|selected exception reviews]] provide additional boundaries. Approved current sources prevail if a shorthand below omits a qualification.

## Selected cases — not run

| Case | Source requirement / candidate check | Setup | Expected boundary | Evidence and remaining design |
|---|---|---|---|---|
| ID-01 | IA-01/T01–02 | Same person has a direct account and a sponsored account; one tries to view the other's history. | Keep accounts and records distinct; deny unrelated access even if the person is the same. | Current account/context, independently checked action and scoped outcome; no real identity data. |
| ID-02 | IA-05/T06 | Secure user adds secondary B while active A has not completed its required verification. | Do not complete first addition of B; verify A first, then B, with B2B approval as applicable. | Order of verification and organisation approval; attempts, code lifetime and reservation remain open. |
| ID-03 | IA-06–07/T07–08 | Secondary B has been unused for 30 days; then its 15-day renewal period is exercised. | Verification expires after 30 days; within renewal it may receive direct verification, but cannot recover until reverified. | Synthetic clock and separate verification/recovery outcomes; exact boundary/timezone and qualifying-use detail remain open. |
| ID-04 | IA-08/T09–10 | Active A inaccessible; B is verified and unexpired, then A is removed after recovery. | B can receive recovery code and become active; removing A requires a secure session and extra verification through B. | Recovery eligibility and recorded verified outcome, no invented support override. |
| ID-05 | IA-12–13/T14–15 | Invitation address is expired but still associated, or seat was reserved by another valid invitation. | Reject associated address without revealing account information; prevent duplicate confirmed reservation. | Address association and current seat facts; never-verified association and concurrency still require design. |
| ID-06 | IA-15–16/30/T17–19/33 | Persona makes request with absent organisation context; separately, a real denial occurs. | Missing context blocks dependent action without being mislabeled; each actual denial remains denied and routes via Nex to Founder. | Context status, distinct decision outcomes and minimal event linkage; no blanket assumption that every outage is a denial. |

## Before future execution

Specify authorised actors, concrete prerequisites, realistic fixtures and current version; prefer synthetic data and separately authorise real data. For each run record expected and actual outcome, source/version, reviewer, defects, fixes and retest evidence under appropriate access and retention controls. A failed required safety check blocks the affected capability pending correction, retest and separate approval. Independent privacy, legal, security and human-capacity review remain separate; no system or provider was accessed here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted six selected source-anchored candidate cases; no execution. |
| v1.0 | 2026-11-23 | Founder approved selected planning scope (D-448); cases remain unexecuted and further review and authority are separate. |
