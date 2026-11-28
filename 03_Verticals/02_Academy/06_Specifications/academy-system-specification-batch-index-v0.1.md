---
title: "Academy — System Specification Batch Index and Open Questions"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-pmo-master-index-v0.1]]", "[[academy-development-tracker-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-system-specification-batch-index-v0.1.md"
tags: [academy, specifications, architecture, traceability, questions, draft]
---

# Academy — System Specification Batch Index and Open Questions

> **Founder-approved initial batch, not a completed specification set or a build-ready approval.** The Founder approved the eleven initial logical system architectures and eleven initial system-level specifications, covering all 26 currently inventoried component IDs; the reviewed drafts are preserved. The open decisions and later detailed work remain open. Approved foundations and existing decision history remain authoritative. This is not proof that every recorded decision, programme lesson, user journey, data contract, persona charter, ADR or release obligation has been individually traced or independently verified. Approved initial documents may contain omissions or source conflicts; identify them and use controlled amendments before implementation.

## 1. Cross-system boundaries

- **Actor and context:** SYS-01 identifies the actual human, persona/agent and technical service; SYS-03 supplies the current account/organisation relationship; SYS-04 supplies current entitlement. SYS-01 independently enforces protected access at the relevant path, rather than relying on model prompts or an untrusted client.
- **Governed AI work:** SYS-02 coordinates persona tasks and independently checked handoffs; SYS-06 accesses authorised content in SYS-05 and approved model interfaces via SYS-11. SYS-08 handles human support, Pris advice and the Nex/Founder denial process. The four current persona identities are not automatically four deployments.
- **Learning and assessment:** SYS-05 delivers approved written material and prepared audio; SYS-06 assists eligible learning; SYS-07 controls assessment evidence, assigned human decisions, faculty qualification and certificates. SYS-10 handles payment confirmation and communications, not human assessment or automatic permission grants.
- **Evidence and safety:** SYS-09 records minimised linked events and governs pause/incident responsibilities; systems preserve purpose and privacy. Required check or trace failure blocks the affected work; no approved alternative exists. SYS-11 supports storage and operations without deciding the number of databases or AWS products.

These are logical relationships, not physical service topology or an API design. Full data lifecycles, contract details, exception handling and operational tests remain downstream.

## 2. Review register

| System | Approved initial architecture | Approved initial specification | Primary components |
|---|---|---|---|
| SYS-01 — Identity and Access | [[academy-sys-01-identity-access-architecture-v1.0|Architecture v1.0]] | [[academy-sys-01-identity-access-specification-v1.0|Specification v1.0]] | CMP-01–03 |
| SYS-02 — Persona Workforce | [[academy-sys-02-persona-workforce-architecture-v1.0|Architecture v1.0]] | [[academy-sys-02-persona-workforce-specification-v1.0|Specification v1.0]] | CMP-11–12 |
| SYS-03 — Learner and Organisation | [[academy-sys-03-learner-organisation-architecture-v1.0|Architecture v1.0]] | [[academy-sys-03-learner-organisation-specification-v1.0|Specification v1.0]] | CMP-04–05 |
| SYS-04 — Programme and Entitlements | [[academy-sys-04-programme-entitlements-architecture-v1.0|Architecture v1.0]] | [[academy-sys-04-programme-entitlements-specification-v1.0|Specification v1.0]] | CMP-06–08 |
| SYS-05 — Content and Delivery | [[academy-sys-05-content-delivery-architecture-v1.0|Architecture v1.0]] | [[academy-sys-05-content-delivery-specification-v1.0|Specification v1.0]] | CMP-09–10, CMP-26 |
| SYS-06 — AI Teaching and Knowledge | [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|Architecture v1.0]] | [[academy-sys-06-ai-teaching-knowledge-specification-v1.0|Specification v1.0]] | CMP-13–14 |
| SYS-07 — Assessment, Faculty and Certification | [[academy-sys-07-assessment-faculty-architecture-v1.0|Architecture v1.0]] | [[academy-sys-07-assessment-faculty-specification-v1.0|Specification v1.0]] | CMP-15–17 |
| SYS-08 — Support and Governance | [[academy-sys-08-support-governance-architecture-v1.0|Architecture v1.0]] | [[academy-sys-08-support-governance-specification-v1.0|Specification v1.0]] | CMP-18–19 |
| SYS-09 — Trace and Safety | [[academy-sys-09-trace-safety-architecture-v1.0|Architecture v1.0]] | [[academy-sys-09-trace-safety-specification-v1.0|Specification v1.0]] | CMP-20–21 |
| SYS-10 — Payments and Communications | [[academy-sys-10-payments-communications-architecture-v1.0|Architecture v1.0]] | [[academy-sys-10-payments-communications-specification-v1.0|Specification v1.0]] | CMP-22–23 |
| SYS-11 — Infrastructure and Operations | [[academy-sys-11-infrastructure-operations-architecture-v1.0|Architecture v1.0]] | [[academy-sys-11-infrastructure-operations-specification-v1.0|Specification v1.0]] | CMP-24–25 |

## 3. Consolidated open decisions and design work

These are grouped questions, not invitations to reopen established foundations. Do not infer that the Founder has already selected an answer merely because a recommendation appears here.

1. **Existing AWS resources and identity:** after separately authorised read-only inventory, should we reuse, adapt or replace the existing Cognito resources for human sign-in, and how should persona/agent identity be authenticated and propagated? Compare an existing pool, separate pool or service identity while preserving distinct actor attribution and no shared credentials to models. Resource ownership, region, risk and cost need evidence; no product decision is made in the draft.
2. **Existing learner continuity and AG completion evidence:** which trustworthy records can establish AG completion and map existing sponsored or paid accounts, and how should missing or conflicting evidence be resolved? Recommend an authorised human-reviewed verification route, no automatic merge and no access beyond the preview until verification succeeds. Exact evidence and transition remain open.
3. **Denial queue and check failures:** what counts as an actual denial rather than missing context or a permission-check outage; how are grouped retries, urgency, queue outage and recovery handled? Recommend distinguish these honestly without excluding any actual denial from Nex/Founder review, and keep protected actions blocked during required check or trace failures.
4. **Free Orbi allowance and human-support capacity:** choose the daily amount, counting/reset, exhaustion notice, urgent path and support capacity. Recommend maintain the existing direct human route and set response windows only after capacity is known; no charge or extra-credit product is selected.
5. **Model, retrieval and technical ADRs:** reconcile P001, P002, P003 and applicable inherited canon individually, then evaluate models, APIs, storage and retrieval based on governance, India processing, approved corpus, cost and test evidence. Recommend no technology selection solely on available credit and no automatic supersession of older protections or thresholds.
6. **Persona and tool charters:** define distinct Lumi, Orbi, Pris and Nex responsibilities, tool access, human reviewers, sampling and controlled changes; review relevant legacy persona sources. Recommend batched authoring, not inherited privileges or unrestricted database credentials.
7. **Privacy, trace and retention:** what fields, legal basis, notices, audit-access roles, retention/correction and incident-handling rules are appropriate for each category? Recommend qualified review and minimum necessary metadata, not full-chat logging by default or indefinite retention.
8. **Operations, audio and release:** verify AWS resources and costs, recovery objectives, prepared-audio production/rights, accessibility evidence, human assessor/support capacity and release tests. Recommend an evidence-based readiness checklist; no completion percentage or deployment deadline is assumed.

Separate later decisions include pricing, fractional credit accounting, payment integration mechanics, onboarding fields, certificate verification and governance of any future vertical. Programme content changes require their own impact review and approval.

## 4. Review and sequencing

The Founder approved the coordinated first-pass batch; the 22 documents are locked as initial system-level authorities. Validate their coverage against exact source clauses and dependent programme material, then propose controlled corrections where necessary. This approval does not settle the open decisions in §3. Specifications must not finalise a conflicting system decision before relevant ADR reconciliation. Data models, API/tool contracts, persona charters, individual work items, safety and release evidence follow the agreed design gates. No database, AWS resource, code, audio, learner record or release is changed by this documentation batch.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Indexed coordinated first-pass drafts for all eleven systems and 26 components, with cross-system responsibilities and consolidated open questions. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the initial 22-document batch; detailed completeness, open decisions and later delivery gates remain. |
