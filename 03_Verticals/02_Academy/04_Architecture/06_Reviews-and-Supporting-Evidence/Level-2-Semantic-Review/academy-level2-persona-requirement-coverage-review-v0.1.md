---
title: "Academy — Persona Foundation Level 2 requirement coverage review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-level2-completion-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-persona-requirement-coverage-review-v0.1.md"
tags: [academy, architecture, level-2, review, requirement-coverage, draft]
---

# Persona Foundation — Level 2 coverage review

Working source-to-Level-2 review of [[academy-persona-foundation-architecture-v1.0]]. Requirements are **reviewer-defined grouped concerns**, not canonical atomic requirements; grouped statements can mask material subclauses and can overlap other foundations. A finer-grained completeness check is still needed. A means a preliminary match in the named approved, locked Level 2 evidence at its stated scope; U means further comparison is needed, not a proven gap. No claim of implementation, test execution, independent specialist review or release readiness follows. Later approved decisions and controlled amendments take precedence where applicable; no locked source is silently rewritten.

| ID | Source | Requirement grouping | Level 2 evidence | Status |
|---|---|---|---|---|
| PER-01 | §1 | Persona is a distinct AI identity, not a human, model, service credential or independent legal authority. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-02 | §1 | Identify actor, user, purpose, task, vertical and organisation; shared infrastructure and models do not share authority or records. | [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|approved Level 2 evidence]]; [[academy-l2-current-context-and-revocation-v1.0|approved Level 2 evidence]] | A |
| PER-03 | §1, §3 | Human-approved charter defines purpose and bounds; read, advise, request and act are separate independently checked operations. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-04 | §1, §3 | Resources and recipients are individually authorised; no inherited handoff privileges or unrestricted credentials. | [[academy-l2-persona-tool-admission-and-action-boundary-v1.0|Level 2 boundary]] | A |
| PER-05 | §1–2 | Accountable human oversight applies; routine authorised responses need not individually be preapproved, while formal decisions remain human. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-06 | §1, §6 | Record minimised linked evidence of actor, context, decision and outcome; tracing does not grant full conversation access. | [[academy-l2-trace-access-correction-and-disposal-v1.0|Level 2 boundary]] | A |
| PER-07 | §1 | Wider workforce numbers and historical persona directories describe vision or legacy, not automatic Academy grants or a build commitment. | [[academy-l2-persona-vision-and-legacy-source-boundary-v1.0|approved Level 2 clarification]] | A |
| PER-08 | §2 | Lumi teaches entitled learners without access to protected keys or independent formal decisions; free preview has no teaching Tutor. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-09 | §2 | Orbi offers routine support and human handoff without automatic refunds, account changes or Tutor-entitlement bypass. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-10 | §2 | Pris advises on scoped disclosure or audits; it neither enforces access nor monitors all private conversations. | [[academy-l2-support-disclosure-and-human-review-v1.0|Level 2 boundary]] | A |
| PER-11 | §2 | Nex prepares denied requests for Founder review without inherited permissions or self-approval. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-12 | §2 | Founder is current human reviewer; future dedicated reviewer unavailability routes through Masterpod to Founder; human access is independently checked. | [[academy-l2-persona-charter-change-and-review-v1.0|approved Level 2 evidence]] | A |
| PER-13 | §2 | Identify personas as AI and clarify their roles; a short name is not a separate authority or permission. | [[academy-l2-persona-charter-change-and-review-v1.0|approved Level 2 evidence]]; [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|approved Level 2 evidence]]; [[academy-l2-persona-authority-and-handoff-v1.0|approved Level 2 evidence]] | A |
| PER-14 | §3 | Apply default-deny with current task, role, relationship, account, organisation, entitlement and classification; block when required context or checks fail. | [[academy-l2-current-context-and-revocation-v1.0|Level 2 boundary]] | A |
| PER-15 | §3 | Sensitive human-support exceptions are independently controlled and do not automatically give personas access; B2C/B2B and sponsor limits persist. | [[academy-l2-sensitive-support-access-and-review-v1.0|Level 2 boundary]] | A |
| PER-16 | §4 | Use appropriate approved persona knowledge and permitted general explanation without treating model knowledge as approved policy. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Level 2 boundary]] | A |
| PER-17 | §4 | Optional relevant memory can be inspected, corrected, removed or stopped; sensitive material is not automatically retained or shared, and records have separate purposes. | [[academy-l2-learner-memory-and-record-boundaries-v1.0|Level 2 boundary]] | A |
| PER-18 | §5 | Collaboration passes minimum necessary context to independently authorised recipients; resulting actions remain independently checked and traced. | [[academy-l2-persona-authority-and-handoff-v1.0|Level 2 boundary]] | A |
| PER-19 | §5 | Every actual denial stays blocked and goes through Nex to Founder; retries retain each event, withdrawal stops action without removing review, and approval requires rechecks. | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Level 2 boundary]] | A |
| PER-20 | §6 | Tools have separate authority and managed credentials, action approval and safe failure; report uncertain outcomes honestly. | [[academy-l2-persona-tool-admission-and-action-boundary-v1.0|Level 2 boundary]] | A |
| PER-21 | §6 | Assess model/fallback by task, privacy, geography and approval; no learner-data training approved; India target and fictional-project exception apply. | [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|Level 2 boundary]] | A |
| PER-22 | §6 | Founder can pause a capability, persona or all personas; separately authorised people may pause and Founder approves restart after review. | [[academy-l2-trace-pause-and-recovery-v1.0|Level 2 boundary]] | A |
| PER-23 | §7 | Charters, permissions, models and tools require human-controlled changes, impact assessment, tests and version history. | [[academy-l2-persona-charter-change-and-review-v1.0|Level 2 boundary]] | A |
| PER-24 | §7 | Prefer synthetic tests; assess allowed/denied, cross-org, assessment, trace and pause cases; failure of required safety tests blocks affected release pending correction and approval. | [[academy-l2-persona-charter-change-and-review-v1.0|approved Level 2 evidence]] | A |
| PER-25 | §7–8 | Route incidents and governance conflicts to authorised humans; reconcile sources and open scope or charter decisions without silently amending locked material. | [[academy-l2-incident-triage-containment-and-recovery-v1.0|approved Level 2 evidence]]; [[academy-l2-persona-charter-change-and-review-v1.0|approved Level 2 evidence]] | A |

## Working counts

| Measure | Count |
|---|---:|
| Reviewer-defined groupings | 25 |
| Preliminary approved coverage matches | 25 |
| Further verification needed | 0 |
| Missing | Not established |
| Needs change | Not established |

Only the listed groupings have been compared; U items and a finer-grained source pass remain open. Approved coverage is a document-scope judgment, not evidence of a functioning control or a guarantee that all subclauses are covered. Do not add grouping counts across foundations as unique requirements. No separate decision or approval follows from this draft.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Began source-to-Level-2 requirement grouping review; outstanding comparisons and completeness remain open. |
| v0.1 | 2026-11-23 | Compared selected outstanding groupings to named approved Level 2 text; atomic and cross-source verification remains open. |
| v0.1 | 2026-11-23 | Mapped PER-02 to approved evidence after direct grouped comparison; individual conditions remain subject to finer-grained review. |
| v0.1 | 2026-11-23 | Mapped PER-25 to approved evidence after direct grouped comparison; individual conditions remain subject to finer-grained review. |
| v0.1 | 2026-11-23 | Linked PER-07 to its approved Level 2 clarification (D-490); full atomic verification remains open. |
