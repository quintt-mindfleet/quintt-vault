---
title: "Academy — Requirements Authoring Inventory Assessment"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-pmo-file-disposition-assessment-v0.1]]", "[[academy-authoring-tracker-v0.1]]", "[[academy-developer-design-shared-conventions]]", "[[academy-system-and-component-architecture-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/07_PMO-Guides/academy-requirements-authoring-inventory-assessment.md"
tags: [academy, requirements, assessment, authoring, draft]
---

# Requirements authoring inventory assessment

> **Proposed working inventory, not a full semantic audit, final scope, development-ready certificate or authorisation to build.** Based on current navigation, approved design cohorts and selected source examples, this identifies concrete authoring to assess and complete. A listed topic can be partly covered already; inspect its linked sources before creating a new file or amending a locked one. No implementation, system access, model calls or tests occurred.

## Purpose and sequence

Academy's product requirements must be sufficiently precise that an implementer can determine what to build, what must be denied, what happens on failure and how to check the outcome. Sequence: **vision/scope → architecture → system/component specifications → data/contracts → infrastructure and operational design → completeness and decisions → development PMO → separately authorised development**. Iterate when later details reveal a genuine conflict; do not treat this as an excuse to repeat completed programme authoring.

The old Academy PMO and Distributor OS provide organisation and process examples, not fresh Academy requirements, architecture, infrastructure, metric thresholds or implementation choices. The approved [[academy-pmo-file-disposition-assessment-v0.1|three-now, one-later PMO model]] is distinct from this draft assessment.

## Starting baseline

- [[academy-product-definition-and-vision|Vision]] and [[academy-product-scope-and-first-release-boundary|scope]] are approved starting points; the initial [[academy-system-and-component-architecture-v1.1|system/component map]] is approved with conditions. Do not equate initial approval with a complete implementation design.
- [[academy-component-specification-authoring-plan|Working cohort]]: 11 component specifications, five logical data dictionaries and four logical contract groups are approved at stated scope. [[academy-developer-design-shared-conventions|Detailed design cohort]] adds five PostgreSQL-oriented data designs, four contract designs and shared conventions, also approved at stated scope. They contain explicit open technical/policy decisions; neither cohort certifies full product completeness.
- AG/FDE programmes and English tutor scripts are complete locked inputs. Reopen only an identified material conflict through controlled decision. Candidate tests and evaluations are unexecuted. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG amendment]] and [[academy-a11-authority-followup-batch-v0.1|#648 review batch]] are not approved by this assessment.

## Candidate remaining product and technical authoring

Priority indicates dependency order, not an authorised build sprint. “Assess / complete” means inspect existing sources and fill real gaps; it is not a requirement to create one document per row. Exact file counts and completion denominator remain to be agreed.

| ID / priority | Area and existing starting point | Specific authoring still to assess or complete | Ready to close this authoring item when… |
|---|---|---|---|
| RA-01 / first | Scope and user journeys: [[academy-product-scope-and-first-release-boundary]], [[academy-user-experience-and-journeys]] | Translate first-release scope into an explicit capability and role inventory; map learner, sponsor, faculty, assessor and operator journeys to current requirements, exceptions and exclusions. Screen/state detail may still be needed. | Each included role/journey has a scoped source, expected outcomes and unresolved decisions visible; gaps are not inferred from counts. |
| RA-02 / first | System and component boundaries: [[academy-system-and-component-architecture-v1.1]], [[academy-system-specification-batch-index]] | Validate that system responsibilities, component interactions, failure boundaries and owners for design are specific enough for the agreed scope; resolve actual material conflicts, not all historical sources by default. | Each scoped capability has identifiable architecture, component specification and handoffs; unresolved conflicts have a named decision route. |
| RA-03 / first | Application and infrastructure design: [[academy-build-design-discussion]], [[academy-infrastructure-operations-detailed-specification]] | Decide repository boundaries, stack and deployable shape, environment separation, trusted identities/secrets and networking at the level necessary for build; local PostgreSQL and AWS-first are directions, not a production topology choice. | Founder accepts required decisions and a traceable design; local setup and infrastructure actions still need separate authority. |
| RA-04 / after RA-03 | Physical data and enforcement: [[academy-developer-design-shared-conventions]], [[academy-postgresql-enforcement-policy-design]] | Resolve approved designs' open keys, status values, constraints, transactions, precision, retention, trusted context, role/pool/admin treatment and independent non-DB enforcement. Specify store placement and migrations as design, without executing SQL. | Each protected data path has an agreed store, schema/constraints, lifecycle, permission model and candidate allow/deny and concurrency checks; legal/privacy decisions remain explicit. |
| RA-05 / after RA-03 | Concrete interfaces and integration: [[academy-contract-design-identity-policy]], [[academy-contract-design-organisation-payment]], [[academy-contract-design-learning-assessment]], [[academy-contract-design-persona-safety]] | Choose transport and define concrete request/response shapes, errors, authentication context, idempotency, retries and timeout/partial-failure outcomes; distinguish external provider contracts from internal ones. | Required operations and versioning map to approved rules, dependencies and independently enforced boundaries; provider choices are not assumed. |
| RA-06 / parallel | Identity, account and organisations: [[academy-component-spec-identity-context]], [[academy-component-spec-accounts-organisations]] | Resolve verification/recovery, separate direct/sponsored identities, context switching, organisation verification and operations for roles/privilege. | Normal, denied, changed-context, revoked and recovery paths are specified without merging accounts or assuming an identity provider. |
| RA-07 / parallel | Entitlements, seats, payment and communications: [[academy-component-spec-invitations-seats]], [[academy-component-spec-enrolment-eligibility]], [[academy-component-spec-payments-operations]] | Detail credit/progress measurement and precision, reservation expiry, concurrent invitations, payment reconciliation and customer notices. Keep purchase, qualification and assignment separate. | Approved credit tiers and gating are testable at boundaries; exact expiry/rounding/provider and uncertainty handling are decided or explicitly blocking. |
| RA-08 / parallel | Experience, content and accessibility: [[academy-component-spec-content-experience]], [[academy-content-learning-delivery-detailed-specification]] | Specify screens/states, accessibility expectations, content delivery/file protection, progress and authorised outage behaviour; derive from locked teaching, not rewrite it. | Each in-scope journey defines inputs, output, state, permissions, error/empty/outage states and acceptance checks; prepared audio remains release-dependent. |
| RA-09 / parallel | Assessment, certificates and FQP: [[academy-component-spec-assessment-qualification]], [[academy-data-design-assessment-qualification]] | Specify evidence collection, independent human reviewer/decision, status, challenges/accommodations, certificate verification and separate FQP pathway; resolve pending material amendment separately. | Human authority and protected evidence are explicit, including AG completion gate, FDE actual run/test and no mandatory live demo; no qualification equals automatic assignment. |
| RA-10 / parallel | Personas, AI, tools and memory: [[academy-component-spec-persona-coordination]], [[academy-component-spec-tutor-retrieval]], [[academy-contract-design-persona-safety]] | Detail authorised personas/actions, model/provider assessment and fallback, retrieval and source access, denied-request routing, safe tools, learner memory and outage flows. | Each action and handoff has independent authorisation, disclosure, minimised evidence and failure behaviour; no provider, model or tool is selected by this assessment. |
| RA-11 / parallel | Security, privacy and governance: [[academy-governance-ethics-privacy-security-requirements]], [[academy-postgresql-enforcement-policy-design]] | Translate protections into implementable access, consent, trace, correction/disposal, privileged access, incident and location controls; retention, legal and qualified review where needed. | Sensitive paths, data and enforcement owners have defined controls and checks; open legal/retention choices are tracked without claiming compliance. |
| RA-12 / after architecture | Academy observability: [[academy-infrastructure-operations-detailed-specification]], [[academy-component-spec-support-safety]] | Assess and define Academy-specific service, learning, payment, persona, security and recovery signals; metric names/units, source, scope, permitted labels, aggregation and retention; alerts, threshold/window, severity, destination, owner, action and runbook. Consider cost and privacy. | Reviewed metric/alert inventory covers agreed risks and actionable response with no blanket chat capture; thresholds and tools are chosen for Academy rather than copied. No monitoring is claimed live. |
| RA-13 / after architecture | Operational readiness: [[academy-sys-11-infrastructure-operations-specification]], [[academy-test-and-readiness-gate-plan]] | Design backup/restore, continuity, incident response, pause/restart, accessibility support, cost controls, capacity and human ownership, environment and release processes. | Procedures and required checks have owners/decision routes and defined evidence; real implementation and rehearsal remain separately authorised. |
| RA-14 / later, before production | Existing users, migration, deployment and release: [[academy-aws-infrastructure-and-credit-evidence]], [[academy-test-and-readiness-gate-plan]] | Specify scope of separately authorised inventory, learner/enrolment continuity, migration, reconciliation, cutover and rollback; audio rights/QC/upload, payment/provider and support readiness. | Plans, approvals and acceptance criteria exist; no claim that migration, audio, access or release has occurred. |
| RA-15 / after requirements | Completeness and development handoff: [[academy-authoring-completeness-and-readiness-register-v0.1]], [[academy-pmo-file-disposition-assessment-v0.1]] | Produce a concise current index and trace of scoped capabilities to authoritative requirements and open decisions; prepare developer guidance and derive the development PMO only after the necessary authoring. | Founder accepts the agreed scope and remaining blockers; task backlog, environment and release remain separate decisions. |

## Suggested first substantive authoring batches — proposal

1. **Resolve the organisation first:** agree file dispositions and establish the three PMO views using existing evidence. No product content is silently altered.
2. **Requirements map and build-design decisions:** reconcile the current approved scope, components, data/contracts and concrete unresolved infrastructure/trust choices against RA-01–05. Produce substantive design only where source inspection shows a gap; do not repeat programme reviews.
3. **Academy operational design:** Academy-specific observability and operational requirements (RA-12–13), then interfaces, access and journey details as dependencies allow. Group 10–15 genuinely related documents per batch where useful; document count is not a target to manufacture.
4. **Complete remaining requirement domains**, decide unresolved policy/commercial/provider matters and assess production/migration authoring. Then prepare the development register and seek separate authority for implementation.

The priority ordering is a recommendation, not approval of a stack, exact new documents or technical choices. It does not waive safety, human review, material conflicts or later production gates.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked candidate authoring inventory and sequencing for Founder review; no execution or completeness claim. |
