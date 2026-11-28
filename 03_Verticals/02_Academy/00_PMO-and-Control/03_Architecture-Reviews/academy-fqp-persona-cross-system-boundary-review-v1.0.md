---
title: "Academy — FQP and Persona Cross-System Boundary Review"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-fqp-persona-cross-system-boundary-review-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]", "[[academy-persona-workforce-coordination-detailed-specification-v1.0]]", "[[academy-cross-system-service-contracts-v1.0]]", "[[academy-logical-data-lifecycle-specification-v1.0]]", "[[academy-postgresql-enforcement-policy-design-v1.0]]", "[[academy-persona-tool-contract-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/03_Architecture-Reviews/academy-fqp-persona-cross-system-boundary-review-v1.0.md"
tags: [academy, cross-system, fqp, personas, contracts, review, locked]
---

# Academy — FQP and Persona Cross-System Boundary Review

> **Founder-approved selected authoring review (D-428), not an amendment or implementation.** Following D-427, compare selected newly approved FQP and persona-coordination requirements with the existing initial logical service, tool, data and enforcement designs. Findings identify where further explicit contract design or a controlled amendment may be needed; they do not declare a conflict where a logical design is simply higher-level. The check scenarios are proposals and have not been executed. No real candidate/learner access, database, external service, build or release is authorised.

## 1. Sources and review method

- Current requirements: [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment v1.8]] AF-30–35 and [[academy-persona-workforce-coordination-detailed-specification-v1.0|Persona Coordination v1.0]] PW-01–22. They are approved at their stated logical scope, not proven operational controls.
- Compared starting points: [[academy-cross-system-service-contracts-v1.0|Service Contracts v1.0]] (SC-01–12), [[academy-persona-tool-contract-batch-v1.0|Tool Contracts v1.0]] (TC-01–07), [[academy-logical-data-lifecycle-specification-v1.0|Data Lifecycle v1.0]] (LD-09–12), [[academy-postgresql-enforcement-policy-design-v1.0|Enforcement Policy v1.0]] (EP-05–08) and [[academy-authorization-architecture-v1.2|Authorization v1.2]]. These remain approved, unchanged sources. Their candidate tests are unexecuted.
- **Covered principle** below means the named source expresses the general boundary. **Detail gap** means the selected contract does not expressly define the later requirement's operational pathway or evidence. It does not assert absence from every other source. Check all affected source clauses and resolve inherited ADRs before implementation-specific choices.

## 2. FQP qualification: selected handoffs

| ID / requirement | Existing boundary and assessment | Follow-on candidate check — not executed |
|---|---|---|
| CB-01 — AF-30 selection, entry and role stages | LD-10 distinguishes selection, prerequisite verification, study, qualification and assignment; SC-08 describes learner assessment/completion, not the complete candidate FQP pathway. **Detail gap:** per-role candidate selection, fictional readiness and demonstration outcomes need an explicitly authorised operation and dependable stage evidence. Keep AG completion and experienced FDE entry distinct. | One both-role candidate has faculty readiness but no assessor evidence: no assessor qualification or access; do not confuse learner FDE eligibility with FDE FQP selection. |
| CB-02 — AF-31 candidate disclosure and assistance | SC-08 protects disclosed learner assessment and EP-05 scopes formal evidence. **Detail gap:** candidate-specific disclosure/version, authorised evidence collection and programme-specific permitted assistance are not explicitly defined there. Acknowledgement is not consent or lawful basis. | Attempt candidate evidence submission before required task/assistance/evidence-use notice: do not count it until applicable safeguards are met; do not invent a legal basis. |
| CB-03 — AF-32 fictional evidence and decisions | LD-09 preserves learner evidence and decision/version; LD-10 identifies candidate qualification. **Detail gap:** candidate task/standard versions, fictional source material, observed versus planned work and human reasoning need their own scoped evidence contract, without turning a planning field into proof. | A pre-check cites an AI claim and a planned test: retain the distinction; an authorised human assesses evidence, no automatic pass or claim of execution. |
| CB-04 — AF-33 supervised demonstration | EP-05 protects assessment assignment and SC-02 independently checks access. **Detail gap / access reconciliation:** candidate-specific bounded access, learner notice/choice where required, suitable supervisor, intervention and fallback need explicit design against Authorization before real evidence is accessed. Formal learner decision remains with separately assigned approved human. | Supervisor unavailable or candidate seeks private chat: defer affected demonstration and deny unauthorised access; do not delay or automate the learner's formal outcome. |
| CB-05 — AF-34–35 qualification records and review | LD-09 and LD-10 distinguish learner and candidate record concepts; EP-05 protects formal evidence. **Detail gap:** candidate-specific feedback/challenge, separate role decision and reviewer-guidance access/retention need explicit lifecycle and enforcement detail. | Learner outcome is settled but candidate qualification is challenged: restrict evidence by purpose, preserve independent records and route candidate challenge to an authorised human. |

## 3. Persona coordination: selected handoffs

| ID / requirement | Existing boundary and assessment | Follow-on candidate check — not executed |
|---|---|---|
| CB-06 — PW-01–06/18 independent handoff | SC-01/02/09, TC-01–05 and EP-07 cover identity, independent authorisation and task-needed context. **Detail gap:** exact trust context, user-facing failed-handoff status, recipient unavailability, consent where applicable and safe retry need operation-level detail; a sender's access never passes to the recipient. | Recipient lacks access or handoff fails: no unauthorised transfer, explain non-completion, preserve minimum trace and offer appropriate available route. Every actual persona denial still goes to Founder. |
| CB-07 — PW-07–10/19/20 denial queue and continuity | SC-10, TC-06/07, LD-12 and EP-08 cover denial routing, retention of events, specific decision and fresh checks. **Detail gap:** durable recovery during queue/trace failures, context change, withdrawal, backlog and honest human-support status need explicit failure and ownership design. A technical outage is not automatically an actual denial. | Queue fails after an actual denial, user withdraws and Founder later approves: affected action remains blocked, review obligation persists, withdrawn action is not executed, and available support status is truthful. No unapproved bypass. |
| CB-08 — PW-13–17/21–22 oversight and shared capabilities | SC-12, LD-11–12 and EP-07/08 cover minimal trace, authorised audit and pause; IA-27–30 and SG-33–35/42–44 govern later shared-use and incident directions. **Detail gap:** shared-change impact mapping, incident reporting scope, trace persistence and safe pause/restart propagation require contract and operational review. Nex may recommend a pause; authorised humans activate it; Founder approves restart. | A persona flags possible multi-organisation harm as trace storage fails: treat it as a flag, block affected protected work, do not grant broad data access or let the persona activate pause; authorised human assesses and rechecks before restart. |

## 4. Proposed next authoring sequence

1. Draft a **bounded FQP candidate/learner boundary contract amendment** covering CB-01–05 against exact SC, LD and EP clauses. Separate policy requirements from eventual schema, endpoints and fields. Review programme sources and candidate access against Authorization before suggesting any controlled source changes.
2. Draft a **bounded persona coordination/continuity contract amendment** for CB-06–08 against SC/TC/LD/EP and the approved current PW/SG/IA rows. Preserve every actual denial and independent enforcement; avoid inventing queue guarantees, storage technology or availability promises.
3. Present exact proposed additions and tests in a coordinated Founder review. Until specifically approved, this review does **not** modify any locked contract or policy. Separately address other system journeys, P001–P003/RLS, qualified privacy/security/accessibility review, staffing, test evidence and readiness.

These eight findings are a selected cross-system pass, not an all-contract audit, new authority, implemented mechanism or complete progress percentage. Qualified review, execution on synthetic fixtures, real access, development and release remain separate decisions.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected FQP and persona boundary review across existing logical contracts, data lifecycle and policy design; identified eight follow-on findings and unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved this selected review and directed the next contract proposal; prior draft preserved. No amendment, execution or release is authorised. |
