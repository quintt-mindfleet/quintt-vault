---
title: "Academy — A11 Fresh-Baseline Journey and Boundary Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-a11-fresh-baseline-journey-and-boundary-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-cross-system-service-contracts-v1.1]]", "[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.1]]", "[[academy-a11-component-requirements-and-dependency-trace-v0.1]]", "[[academy-fresh-build-legacy-applicability-decision-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-a11-fresh-baseline-journey-and-boundary-review-v1.0.md"
tags: [academy, a11, fresh-build, journey, boundary, authoring, locked]
---

# Academy — A11 Fresh-Baseline Journey and Boundary Review

> **Founder-approved selected current-source review (D-438), not final A11 closure.** This follows D-437's controlled correction of [[academy-system-and-component-architecture-v1.1|A11 v1.1]], Infrastructure v1.1 and AI Teaching v1.5. It traces eight principal journeys to approved fresh Academy contracts and boundaries. It does not assess every source clause, decide open choices, execute tests or authorise implementation. Old Academy legacy is historical by default (D-435), not a review prerequisite.

## 1. Summary

The current logical contracts cover the principal handoffs needed for A11's 11-system map: each journey identifies its relevant account and purpose, distinguishes knowledge or status from authority and points to the system responsible for the next step. **This is selected coverage, not proof that every exception is fully specified.** Focus remaining authoring on open current-source details rather than reconciling void legacy defaults. A12 registry authoring proceeds alongside this work.

## 2. Current-source journey checks

Contract IDs below are in [[academy-cross-system-service-contracts-v1.1|Service Contracts v1.1]]; policy IDs are in [[academy-postgresql-enforcement-policy-design-v1.1|Enforcement v1.1]]; lifecycle IDs are in [[academy-logical-data-lifecycle-specification-v1.1|Data Lifecycle v1.1]]. References identify relevant existing obligations, not new approvals or executed tests.

| ID / journey | Source chain and expected boundary | Remaining authoring to inspect |
|---|---|---|
| JF-01 — Identity and account context | SC-01/02, EP-01/02, LD-01/02: verify actual human or service context; direct and each organisation account remain separate; each protected boundary checks purpose and operation. No persona, model or role title self-grants access. | Account recovery and identity-provider choice, context expiry/reuse and independently enforced checks need further detailed design under current rules. |
| JF-02 — Organisation invite and departure | SC-03/04, LD-03–05, EP-02: verified organisation actor uses scope, invitation reserves one seat with selected entitlements, expiry/cancellation releases it; accounts remain separate. | Confirm concurrent reservation/expiry and formal departure vs suspension; apply approved per-programme credit bands and independently retainable certificates. Do not infer field-level or transaction implementation. |
| JF-03 — Payment and learning eligibility | SC-05/06, LD-05/06/13, EP-03/09: trusted payment facts are distinct from entitlement; verify account, programme, lesson and current rules at access. First two AG/FDE lessons are free text/prepared audio without teaching Tutor. | Delayed activation and duplicate payment events need concrete reconciliation design. Later FDE study requires verified full AG completion including formal requirements; a certificate may be pending. |
| JF-04 — Content, audio and Lumi | SC-06/07, EP-04/06/07, LD-07/08: serve approved versions only to permitted users and purposes; distinguish English authoritative text, scripts and prepared audio; optional relevant memory is not an automatic profile or cross-account transfer. | Review catalogue and release/QC lineage, applicable learner controls, provider/location assessment and safe outage handling. No model, asset or audio generation is selected by this review. |
| JF-05 — Formal assessment and certificate | SC-08, EP-05, LD-09/10 and [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment v1.8]] AF-01–10: protect evidence and keys; an assigned qualified authorised human makes the formal decision. Qualification, completion and certificate are distinct. | Trace programme-specific AG/FDE standards and evidence; FDE certificate requires at least one actual run/test and no mandatory live demo. Preserve challenge, accommodation and privacy. Do not introduce old capstone/viva or 95% rules. |
| JF-06 — FQP candidate and supervision | SC-13–17, EP-10/11, LD-15–17 and Assessment AF-30–35: selection, prerequisites, study, qualification and assignment remain distinct; independently authorised human reviews evidence and safeguards any separately approved real-learner demonstration. | Validate candidate-specific programme source coverage, permitted evidence, supervision and unavailable-reviewer route; AG FQP and experienced-entry FDE FQP remain different paths. |
| JF-07 — Persona handoff and denial | SC-09/10/18/19, EP-07/12, LD-11/12/18: check each actor/recipient and purpose independently, minimise shared context, preserve every actual denial and route via Nex to Founder. Request-specific approval requires fresh execution/privacy/organisation/consent checks. | Clarify distinction between actual denial and unavailable check, grouping related retries and queue recovery. No privilege is inherited or self-granted. |
| JF-08 — Trace, pause and recovery | SC-11/12/20, EP-08/12, LD-12: trace participants, purpose, permission and outcome with scoped access; safely stop or flag unstoppable/completed work; Founder approves restart. Support and human routes remain distinct. | Define proportionate retention/correction, failure communication and recovery without assuming full-chat logging or an outage bypass. Operational tests remain separate. |

## 3. Scope and next action

- Review the selected journey sources and unresolved current-baseline exceptions with the component trace and [[academy-a11-closure-work-plan-v0.1|A11 closure plan]]. Where a real current-source gap exists, propose a targeted controlled addition; do not reopen already decided programme policy or old legacy files.
- Complete the remaining original current-source/decision coverage before recommending final A11 authoring closure. This eight-journey review and the 26-component reference inventory are not complete programme-clause trace or independent human/security review.
- Maintain A12 authoring in parallel. Technical implementation, real data, infrastructure, deployment and release remain separately authorised and are not prerequisites to drafting this review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Traced eight principal A11 journeys to current approved fresh contracts, policy and lifecycles; identified remaining authoring boundaries. |
| v1.0 | 2026-11-23 | Founder approved the selected journey review; scope, unresolved work and unexecuted checks unchanged (D-438). |
