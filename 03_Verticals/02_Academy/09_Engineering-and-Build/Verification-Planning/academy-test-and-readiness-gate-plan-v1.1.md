---
title: "Academy — Test and Readiness Gate Plan"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-test-and-readiness-gate-plan-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, chropod, pmopod]
related: ["[[academy-authoring-completeness-and-readiness-register-v0.1]]", "[[academy-development-tracker-v0.1]]", "[[academy-pmo-master-index-v0.1]]", "[[academy-inherited-technical-decision-review-v1.0]]", "[[academy-cross-system-service-contracts-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/00_PMO-and-Control/05_Development-and-Gates/academy-test-and-readiness-gate-plan-v1.1.md"
tags: [academy, pmo, testing, readiness, release, locked]
---

# Academy — Test and Readiness Gate Plan

> **Founder-approved initial gate structure; no gate has been passed.** A Founder-approved specification is not an executed test, operational control, compliance finding or permission to build. [[academy-authoring-completeness-and-readiness-register-v0.1|Completeness Register]] tracks unfinished authoring; [[academy-development-tracker-v0.1|Development Tracker]] remains planning-only. No database, system, test environment, learner record or provider was accessed for this plan.

## 1. Gate sequence and evidence

| Gate | Purpose and required evidence | Human decision / current status |
|---|---|---|
| G-A — Authoring coverage | Confirm applicable Founder decisions and locked-source clauses traced to precise requirements and acceptance cases; reconcile current-source conflicts across A11, programme sources, charters, data, operation contracts and open policies; old Academy legacy is historical by default (D-435). Show excluded/superseded decisions with rationale, not merely counts. | Founder reviews/accepts the agreed authoring scope. **Not passed**: trace is selective, the initial A11 map and persona coordination are approved with conditions, and wider source, data and contract detail remains incomplete. |
| G-D — Development readiness | For each proposed local-build slice, demonstrate approved requirements, applicable data and independently enforced PostgreSQL/file/tool policy design, identity and error contracts, synthetic test approach, risk/technical reconciliation, accountable human and viable capacity. | Founder separately authorises development after agreeing the gate. **Not passed; no development authorised.** |
| G-I — Implementation verification | Execute approved positive and negative tests on the actual implementation, collect expected/actual, environment/version, evidence and human review. Include permission and cross-organisation, assessment protection, trace failure, pause/restart, idempotency and recovery. Defects in required safety tests block the affected capability until corrected, retested and approved. | Qualified review where appropriate; accountable human and release approval process to be assigned. **Not executed.** |
| G-P — Production readiness | Verify actual provider terms/data flow and India handling, financial controls, privacy/legal obligations and notices, accessibility, human support/assessor capacity, cost/credit eligibility, incident response, backup/restore evidence and approved change/deployment plan. Audio is prepared, QC-reviewed and rights checked. | Qualified reviews and separate Founder/authorised production decision as required. **Not assessed/passed.** |
| G-R — Release and ongoing oversight | Confirm all applicable requirements, unresolved risks and implementation/operational evidence, authorised production conditions, incident contacts, monitoring and human oversight. Failed critical tests block affected capability until fix, retest and approval. | Separate release approval; rollback/recovery and post-release change review required. **Not passed or authorised.** |

These are Founder-approved initial working gates; individual gate criteria, evidence and decisions still need to be agreed and accepted. Decisions about physical deployments, real data, migration, purchases and release remain separate even if a planning document is approved.

## 2. Test coverage matrix

All entries are **proposed or inherited requirements, not executed evidence**. Each future case must reference an approved requirement, fixture/setup, actor and scope, expected result, actual result, system/version/environment, evidence, reviewer, disposition and retest where applicable. Synthetic users, organisations, content and transactions are preferred; real data requires separate authorisation and privacy safeguards. The exact suite and acceptance authority must be agreed.

| Area | Representative boundaries / references | Minimum expected evidence to design | Status |
|---|---|---|---|
| Human and AI identity | [[academy-identity-account-access-detailed-specification-v1.7|IA-T01–T21]], [[academy-postgresql-enforcement-policy-design-v1.0|EP-T01–T03, T11–T12]] | Valid/invalid identity, separate accounts, stale/reused context, verified emails, role/assignment revocation, privileged database bypass and independent file checks. | Cases drafted; not executed. |
| Organisation, seats and money | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-T01–T20]], [[academy-payments-communications-detailed-specification-v1.1|PC-T01–T13]] | Verification, seat count, duplicate reservation, payment failure/retry, suspension vs removal, exact credit bands and authorised financial review. | Cases drafted; open clocks, weights and terms. |
| Learning/content/audio | [[academy-content-learning-delivery-detailed-specification-v1.2|CD-T01–T19]], [[academy-ai-teaching-knowledge-detailed-specification-v1.4|TK-T01–T15]] | Free FDE preview vs full AG gate, content/version lineage, audio QC and no overwrite, accessible reading, teaching entitlement, privacy, uncertainty and untrusted instructions. | Cases drafted; provider/audio and individual content evidence open. |
| Persona, tools and safety | [[academy-persona-tool-contract-batch-v1.0|TC-T01–T10]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-T01–T13]] | Allowed/denied, no inherited privileges, each denied request and retries, trace failure, least-data tool output, kill switch by capability/persona/all, safe stop/restart, human route. | Cases drafted; no tools, queue or switch implemented. |
| Assessment, FQP and certificate | [[academy-assessment-faculty-certificate-detailed-specification-v1.7|AF-T01–T16]] | Assignment and independence, protected assessment, AG/FDE FQP distinctions, real FDE run/test evidence, interruption, challenge, pending certificate and pre-expiry submission. | Cases drafted; programme-level trace and operational processes open. |
| Cross-system and continuity | [[academy-cross-system-service-contracts-v1.0|SC-T01–T13]], [[academy-infrastructure-operations-detailed-specification-v1.0|IO-T01–T14]] | End-to-end actor attribution, denied data/file paths, duplicate callbacks, authorised data residency, incident and separately authorised restore/recovery. | Proposed; no environment or recovery evidence. |

## 3. Fresh-baseline retrieval and evaluation

Under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]], old Academy P003 is historical by default: its numeric chunking, retrieval and evaluation thresholds, no-reranker rule and every-build gate are not fresh requirements solely because that legacy source states them. Assess any independently adopted current requirement separately; no replacement values are selected here. Preserve independently approved fresh permission, privacy, protected-assessment, trace and critical safety controls. Determine actual evaluation scope, fixtures, calibration and human review before claiming a pass; investigate automation if full scenario testing is pursued.

## 4. Evidence record and defect rules

A future evidence item should identify: stable case ID and linked approved requirement/source; owner and authorised reviewer; data classification; synthetic fixture and environment; operation and preconditions; expected and actual result; logs/evidence reference with sensitive material minimised; pass/fail/blocked/not-run; issue and impact; correction, regression/retest result; and human acceptance decision. Unknown or unrun is **not passed**. Capture only lawful, necessary evidence; do not log full conversations merely to prove a test or compute cost.

A failed required permission, cross-organisation, protected-assessment, trace or pause/restart test blocks the affected capability; fix, retest and obtain release approval. A single pass is not proof of complete safety, legal compliance or real-world learner outcomes. Model, tool, policy or charter changes require impact assessment and relevant retest before approval. Incident response and legal notification must be proportionate and reviewed by qualified people; no unverified statutory deadlines are invented.

## 5. Decisions and dependencies still open

- Agree the full requirement and gate inventory and acceptance responsibilities; no defensible overall percentage is available. Full decision-by-decision and programme-artifact trace remains incomplete.
- Trace current approved Academy requirements and applicable non-legacy canonical obligations; old Academy legacy sources are historical by default (D-435). Preserve historical records and use controlled amendments for changes to locked fresh sources.
- Determine review capacity, actual test environments, synthetic fixtures, programme-specific standards, accessibility criteria, audit retention, data migration plan, recovery objectives, provider terms/costs and prepared audio evidence.
- Author storyboards and traceable stories/epics/tasks in the development tracker only as planning, with real capacity and dependencies. No sprint, estimate, deployment or coding is authorised by this plan.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted separate authoring/development/implementation/production/release gates, test coverage and evidence rules; no gates passed. |
| v1.0 | 2026-11-23 | Founder approved the initial document at its stated scope; earlier draft preserved. Implementation-specific detail, unexecuted checks and separate readiness decisions remain. |
| v1.1 | 2026-11-23 | Applied approved AC current-source consistency corrections under [[academy-a12-current-source-legacy-consistency-controlled-proposal-v1.0|controlled proposal]] (D-442); other requirements and unexecuted checks retained. |
