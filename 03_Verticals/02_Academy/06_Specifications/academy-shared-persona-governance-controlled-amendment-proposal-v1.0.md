---
title: "Academy — Shared Persona Governance Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-shared-persona-governance-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-shared-persona-tool-governance-gap-requirements-v1.0]]", "[[academy-approved-gap-integration-register-v1.0]]", "[[academy-gap-integration-progress-count-v0.1]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-identity-account-access-detailed-specification-v1.7]]", "[[academy-persona-tool-contract-batch-v1.0]]", "[[academy-persona-foundation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-shared-persona-governance-controlled-amendment-proposal-v1.0.md"
tags: [academy, persona, shared-governance, controlled-amendment, locked]
---

# Academy — Shared Persona Governance Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to controlled next versions of the two specifications.** This batch covers the remaining eight IDs in the initial gap integration inventory: ST-01–08. It does not create tools, services, another vertical or repository, grant access, run tests, authorise development or pass a release gate.

## 1. Recommendation and comparison

**Approved:** integrate all eight shared-persona governance requirements and candidate checks into the support and identity specifications. Alternatively rely on the approved gap document, logical tool contracts and foundations without integration; that avoids new versions but leaves essential cross-vertical and decision-recording rules less explicit in the detailed specifications. Founder approved this specific proposal. The [[academy-gap-integration-progress-count-v0.1|progress count]] covers only the initial 75 gap IDs, not all authoring or readiness.

| Source | Existing coverage / proposed additions |
|---|---|
| **D-343/345, ST-01–02**; [[academy-support-governance-trace-safety-detailed-specification-v1.7-archived-2026-11-23|Support v1.7]] SG-06/11/29/32; [[academy-persona-tool-contract-batch-v1.0|Tool Contracts]] TC-06 | Existing rules reserve all denial decisions and restart to Founder, with independent execution and safe pause. SG-41–42 add authenticated decision recording and Nex's advisory pause recommendation; no tool or operator is created. |
| **D-351–354/360, ST-03–05**; [[academy-identity-account-access-detailed-specification-v1.6-archived-2026-11-23|Identity v1.6]] IA-01/15 and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] | Existing boundaries keep context distinct and prevent inherited privilege. IA-27–28 make intended reusable design and separate cross-vertical authorisation explicit; SG-43 requires impact assessment, tests and approval before a shared change is used. No other vertical is deployed or data transferred. |
| **D-356–359, ST-06–08**; Identity IA-15/16; Support SG-10/32 | Existing default-deny and no unapproved fallback apply. IA-29–30 and SG-44 clarify shared/Academy policy composition, missing context and unavailability; actual persona denials still route to Founder and failed required trace or permission checks block affected interaction. |
| [[academy-cross-system-service-contracts-v1.0|Logical Service Contracts]], [[academy-postgresql-enforcement-policy-design-v1.0|PostgreSQL Enforcement Design]], [[academy-persona-workforce-coordination-detailed-specification-v0.1|Persona Coordination draft]] | Dependencies need later source-clause, contract and enforcement impact review; they are not silently amended here. PostgreSQL and other boundaries must independently enforce applicable controls. No schema, tool grant or production selection follows. |

## 2. Exact approved additions

These rows and checks were appended to controlled next versions of the two named detailed specifications; existing rows and IDs were preserved, IDs checked, prior versions archived and active links repaired.

### Support, Governance, Trace and Safety — SG-41–44

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| SG-41 | An authorised tool records the Founder's approval, rejection or request for more information linked to the specific denied request; Nex cannot represent its own recommendation as the Founder's decision. **D-343**, ST-01. | CMP-19/20; SG-T41 | Authenticate and attribute the human decision; a more-information request grants no access. Denials remain blocked pending authorised decision, execution is separate and conditional, and review evidence minimised. No tool or queue is implemented. |
| SG-42 | Nex may alert Founder and recommend a persona pause; activation is reserved to Founder or separately authorised named people, and restart requires Founder approval. **D-345**, ST-02. | CMP-19/21; SG-T42 | No persona may activate its own pause under this decision; no other operator is appointed. Define notification, scope, safe stop, completed/unstoppable actions and human support. |
| SG-43 | Assess a shared capability change's impact on every affected persona and vertical, and test and approve before use. **D-354**, ST-05. | CMP-12/19/20/21; SG-T43 | Define dependency map, owners, regression evidence and human approval; no future vertical is assumed deployed. Changes to locked sources remain controlled; implementation is separate. |
| SG-44 | If a shared capability is unavailable, do not bypass required safeguards; the affected protected interaction remains unavailable unless a separately authorised alternative applies. **D-359**, ST-08. | CMP-03/12/20/21; SG-T44 | No alternative is approved by this decision. Preserve required permission and trace checks, Founder denial routing and authorised human support; define failure and recovery without inventing a fallback. |

### Identity, Accounts and Access — IA-27–30

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| IA-27 | Design identity, permission checks, handoffs and trace with potential reuse by future MindFleet verticals, while keeping Academy programme, learner and assessment rules identifiable. **D-351**, **D-353**, ST-03. | CMP-01/03/12/20; IA-T30 | Logical reuse is a direction, not a selected deployment structure, future vertical release, repository creation or permission to build. Source and data boundaries remain distinct. |
| IA-28 | Academy persona approval does not automatically authorise use or access in another vertical. Each vertical and persona use requires approved purpose, information scope and permissions; shared platform membership does not automatically allow transfer of Academy learner data. **D-352**, **D-360**, ST-04. | CMP-03/04/12; IA-T31 | Any sharing requires authorised purpose, applicable privacy/legal and consent checks and separately authorised execution. No cross-vertical transfer or additional vertical is approved. |
| IA-29 | For an Academy persona request, both shared-platform safeguards and applicable Academy rules must be satisfied. If they appear to conflict, do not assume broader permission wins; block affected access and refer the conflict to an authorised human for reconciliation. **D-356–357**, ST-06. | CMP-03/12/19; IA-T32 | Every actual denied persona request still goes via Nex/Masterpod to Founder. Resolve conflicts in locked sources through controlled amendment, not persona override; no universal conflict hierarchy invented. |
| IA-30 | If required vertical or organisation context is absent, establish it before allowing dependent access; do not assume Academy or an organisation. **D-358**, ST-07. | CMP-03/04/12; IA-T33 | Distinguish missing context or check outage from an actual denial without suppressing any Founder review. Define trusted context, safe notice, scope and trace. |

## 3. Candidate checks — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| SG-T41 | Nex recommends approval but Founder asks for more information. | Record the authenticated human decision separately; request remains denied and evidence retrieval requires independent permission. |
| SG-T42 | Nex recommends pausing Lumi. | No persona self-activation; Founder or separately authorised named human may pause, and Founder approves restart after review. |
| IA-T30 | A common handoff design is reused in concept. | Academy-specific assessment and privacy rules remain identifiable; no service or future vertical is automatically created. |
| IA-T31 | Future vertical requests Academy learner data because it shares persona identity. | No automatic transfer; require separate purpose, applicable privacy/consent, permission and execution approvals. |
| SG-T43 | A common policy changes. | Assess every affected persona and vertical, retest relevant cases and obtain applicable human approval before use. |
| IA-T32 | Shared rule appears permissive but Academy rule appears restrictive. | Block affected access and refer conflict for human reconciliation; every actual persona denial goes to Founder. |
| IA-T33 | Request lacks required organisation context. | Do not infer a tenant or allow dependent access; communicate safely and distinguish missing context from a real denial. |
| SG-T44 | Required shared permission or trace service is unavailable. | Block affected interaction without unapproved fallback; preserve separately authorised support where possible. |

## 4. Dependencies and boundaries

Define policy composition, trusted context, human decision attribution, dependencies, notification and regression evidence. Perform impact review against service contracts, policy design and individual locked sources, including legacy ADRs; any additional controlled amendment requires its own authority. Privacy/legal review and independent approval are required before any contemplated cross-vertical use or sharing. All candidate checks are unexecuted; separately authorised tests need expected/actual results and human review. No provider, queue, database, future vertical, repository action, development or release is authorised here. Completing this specific 75-ID inventory would not establish full trace, implementation or build readiness.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed bounded ST-01–08 shared persona governance integration with eight unexecuted candidate checks. |
| v1.0 | 2026-11-23 | Founder approved scoped ST-01–08 amendment; exact rows applied with prior specifications preserved. Candidate checks unexecuted. |
