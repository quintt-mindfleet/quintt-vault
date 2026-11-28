---
title: "Academy — Approved Gap Requirements Integration Register"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-approved-gap-integration-register-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-authoring-completeness-and-readiness-register-v0.1]]", "[[academy-decision-trace-batch-361-406-v1.0]]", "[[academy-test-and-readiness-gate-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/academy-approved-gap-integration-register-v1.0.md"
tags: [academy, pmo, requirements, integration, locked]
---

# Academy — Approved Gap Requirements Integration Register

> **Founder-approved initial planning register: no amendment to an existing locked document is approved by this register.** The nine linked gap batches are approved at their stated initial scope, but they have not been integrated into the relevant locked detailed specifications. The destinations below are *candidate impact points*, not a claim of exhaustive mapping, completed amendment, implementation or readiness. Review exact source clauses, conflicts, tests and dependent artefacts; propose versioned amendments with previous versions preserved, obtain applicable Founder approval and only then update downstream links. No tests have been run.

## 1. Candidate integration by group

| Approved requirement group | Candidate primary impact points | Essential dependencies and review | Status |
|---|---|---|---|
| [[academy-programme-entry-assessment-gaps-specification-v1.0|GAP-01–03]] faculty bundles and payment eligibility | [[academy-organisation-programme-entitlement-detailed-specification-v1.1|Organisation/entitlement]], [[academy-payments-communications-detailed-specification-v1.1|Payments]], [[academy-assessment-faculty-certificate-detailed-specification-v1.2|Assessment/faculty]]. | Commercial terms, eligibility, privacy and FQP sources; no invented price or discount. | Approved separate requirements; integration proposal not authored. |
| [[academy-programme-entry-assessment-gaps-specification-v1.0|GAP-04–07]] FDE scenarios/ZIP and online content | [[academy-content-learning-delivery-detailed-specification-v1.1|Content/delivery]], Assessment/faculty. | Pack inventory, version/evidence and FDE programme clauses; online-only does not resolve accessibility. | Same. |
| [[academy-programme-entry-assessment-gaps-specification-v1.0|GAP-08–10]] review window, assignment, FDE audit | Assessment/faculty, Content/delivery. | Human assignment before collection, local authorised audit, protected evidence and actual run/test. | Same. |
| [[academy-onboarding-governance-gap-requirements-v1.0|OG-01–06]] onboarding, role home, readiness and support | [[academy-identity-account-access-detailed-specification-v1.0|Identity]], Organisation/entitlement, Assessment/faculty, [[academy-support-governance-trace-safety-detailed-specification-v1.0|Support/governance]]. | Decide onboarding information only after full requirements; review privacy, eligibility and verification ordering. | Same. |
| [[academy-onboarding-governance-gap-requirements-v1.0|OG-07–15]] accountability, privacy, exceptions, seat and concerns | Support/governance, Identity, Organisation/entitlement, Assessment/faculty, [[academy-infrastructure-operations-detailed-specification-v1.0|Infrastructure/operations]]. | Qualified legal/privacy advice, authority, independent assessment, seat-credit and evidence retention; no guessed periods. | Same. |
| [[academy-identity-learning-session-gap-requirements-v1.0|IG-01–04]] email, administrative authority, exports and suspension | Identity, Organisation/entitlement, Support/governance, Payments. | IG-04 restates existing OE-16; avoid duplicate/conflicting requirements. Maintain protected Founder and scoped exports. | Same. |
| [[academy-identity-learning-session-gap-requirements-v1.0|IG-05–10]] Tutor milestones, review, progression and teaching style | [[academy-ai-teaching-knowledge-detailed-specification-v1.0|AI teaching]], Assessment/faculty, Content/delivery. | Map milestones and assessment rules to each programme, distinguish faculty-reviewed session from Professional Review; test styles where relevant. | Same. |
| [[academy-assessment-delivery-gap-requirements-v1.0|AD-01–07]] entry, review, certificate, save and FQP | Assessment/faculty, Content/delivery, Organisation/entitlement. | Programme prerequisites, authorised AG completion verification, review capacity, safe certificate verification and accessibility. | Same. |
| [[academy-faculty-persona-review-gap-requirements-v1.0|FP-01–05]] FQP, cost and human review | Assessment/faculty, AI teaching, Support/governance, [[academy-persona-workforce-coordination-detailed-specification-v0.1|Persona coordination draft]]. | Trace role-specific FQP sources and supervised real demonstration safeguards; aggregate costs without chats; reviewer doesn't inherit data. | Same; coordination remains draft. |
| [[academy-persona-disclosure-coordination-gap-requirements-v1.0|PD-01–05]] disagreement, classification, pause, expiry and handoff | Support/governance, AI teaching, Identity, Persona coordination draft, [[academy-cross-system-service-contracts-v1.0|Service Contracts]]. | Independent permission/trace, human escalation, stop only affected entitlement access; Founder restart. | Same; policy and contracts require impact review. |
| [[academy-persona-review-incident-gap-requirements-v1.0|RI-01–08]] denial review, incidents and test reviewers | Support/governance, Persona coordination draft, [[academy-persona-tool-contract-batch-v1.0|Tool Contracts]], [[academy-test-and-readiness-gate-plan-v1.0|Gate Plan]]. | Every denied request to Founder; withdrawn action stops but review retained; minimise evidence; no assumed operational queue. | Same. |
| [[academy-persona-memory-support-continuity-gap-requirements-v1.0|MC-01–07]] backlog, memory, support fallback and uncertainty | AI teaching, Support/governance, Persona coordination draft, Service Contracts. | Memory purpose/permission and lawful basis; failure blocks required checks, no false human availability. | Same. |
| [[academy-shared-persona-tool-governance-gap-requirements-v1.0|ST-01–08]] Founder decision, pause and cross-vertical governance | Persona coordination draft, Tool Contracts, Service Contracts, [[academy-postgresql-enforcement-policy-design-v1.0|Enforcement design]]. | Shared/Academy policy conflict blocks, no automatic vertical data transfer, separate decisions and human authority. | Same. |

The groups above enumerate **75 requirement IDs in nine approved initial gap documents**; this is an inventory count, **not an authoring-completeness percentage**, implementation count or proof that every requirement is unique. IG-04 is explicitly a restatement of OE-16. Confirm all enumerated IDs and tests against underlying sources; some may already be sufficiently covered, and an amendment may not be needed in every listed document.

## 2. Proposed controlled integration procedure

1. Start with a bounded affected-source group; compare exact existing clauses and approved gap requirements, identify duplicates, unresolved contradictions, later decisions, impacted interfaces, test cases, programme and persona sources. Flag material teaching/curriculum impacts for the applicable approval process.
2. Draft a clearly scoped amendment with proposed requirement wording, migration of existing requirement/test IDs or stable crosswalk, added acceptance cases and necessary downstream impact. Preserve existing approved decision scope; do not infer new commercial terms, provider choices, retention periods, privileges or human appointments.
3. Present grouped amendment and unresolved questions/trade-offs for appropriate Founder and qualified human review. Approval of gap documents or of this register is **not** approval of a future specific amendment. Preserve prior locked files and link the approved new versions under the vault lifecycle.
4. Recheck document links and decision mirror, update trackers and dashboard with evidence and status. No authored check is a passed implementation test; no release or development gate passes merely from integration.

## 3. Other blockers and evidence

- Complete programme-artifact and underlying architecture clause trace, including earlier decisions modified by later ones; the row-level review does not settle full requirements coverage.
- A11 and persona coordination remain drafts. Reconcile P001/P002/P003 and legacy RLS individually before incompatible technical choices; reviews are not source amendments. No model/provider, production database, migration/cutover, audio delivery or rights evidence is proven by billing.
- Agree actual schema, API fields, state/timing, trustworthy context, enforcement, synthetic test fixtures and operational capacity; obtain qualified privacy/security/legal and financial review where applicable.
- Before any build, obtain the separately authorised development decision and applicable gate evidence; before production and release, obtain distinct approvals. No database, external system, learner data, audio or infrastructure action occurred in this planning step.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Inventoried approved initial gap requirements and proposed destination/controlled integration workflow; no source amendment. |
| v1.0 | 2026-11-23 | Founder approved this initial document at its stated scope; prior draft preserved. Clause trace, individual amendments, tests and development authority remain separate. |
