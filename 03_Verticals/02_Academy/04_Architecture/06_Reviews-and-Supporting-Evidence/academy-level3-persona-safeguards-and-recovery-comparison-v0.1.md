---
title: "Academy — Level 3 persona safeguards and recovery comparison"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-persona-safeguards-and-recovery-comparison-v0.1.md"
tags: [academy, level-3, persona, coverage, review, draft]
---

# Persona safeguards and recovery — selected comparison

Compared the twelve remaining groups PER-13–20 and PER-22–25 against [[academy-persona-foundation-architecture-v1.0|Persona Foundation §§2–8]], the approved Level 2 boundaries linked in the [[academy-level3-grouped-coverage-inventory-v0.1|group queue]], and selected clauses in [[academy-persona-workforce-coordination-detailed-specification-v1.2|Persona Workforce]], [[academy-identity-account-access-detailed-specification-v2.4|Identity]], [[academy-support-governance-trace-safety-detailed-specification-v1.9|Support]], [[academy-ai-teaching-knowledge-detailed-specification-v1.8|AI Teaching]] and [[academy-organisation-programme-entitlement-detailed-specification-v1.3|Organisation]]. C means the named grouped wording matches, not every underlying obligation or any implemented control; U includes partial comparison and does not assert a gap. Candidate tests and actual privacy, security and release review remain outstanding.

| Group | Selected Level 3 evidence | Finding | Status |
|---|---|---|---|
| PER-13 | PW §1; TK-08 | Personas and handoffs are disclosed as AI; role and nickname are not separate authority. | C |
| PER-15 | IA-01, IA-17; SG-07; OE-03 | Sensitive human-support exceptions are separately controlled and do not automatically grant AI access; sponsor/private-data and account boundaries remain. | C |
| PER-16 | TK-02, TK-03, TK-05; SG-05 | Approved content and scoped governance sources govern, general explanation is not approved policy and uncertainty is acknowledged. | C |
| PER-17 | TK-06, TK-07, TK-22 | Optional memory is relevant and revisable, can be stopped, does not automatically retain sensitive context or cross personas/accounts and is distinct from formal records. | C |
| PER-18 | PW-06; SG-08 | Handoffs minimise independently authorised context; recipient and resulting action require separate checks and linked trace. | C |
| PER-19 | PW-07, PW-09 | Every actual denial remains blocked and routes to Founder; retries retain events, withdrawal stops work and execution requires fresh checks. | C |
| PER-20 | PW-11, PW-12; PW-05 | Tool and action authority and managed credentials are separate; invalid or uncertain results are handled without asserting completion. | C |
| PER-22 | PW-15; SG-11 | Founder may pause scoped capability/persona/all; others require separate authorisation and Founder approves restart. | C |
| PER-24 | PW-17; SG-13 | Synthetic data preferred; allowed/denied, cross-org, assessment, trace and pause cases and blocking failure are stated, without claiming executed tests. | C |
| PER-14 | IA-15; PW-14; L3G-01 | Default-deny and failed checks are covered; classification is explicit for corpus admission, but its complete application to all persona actions still requires comparison. | U |
| PER-23 | PW-02, PW-16, PW-21; SG-37, SG-43 | Charter changes, model assessment and shared-capability impact review are covered; explicit version/history and test controls for every model, permission and tool change require further comparison. | U |
| PER-25 | PW-21, PW-22; SG-33, SG-34; IA-29 | Incidents and shared-rule conflicts reach human review; complete treatment of source reconciliation and outstanding charter decisions requires further comparison. | U |

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared twelve remaining persona groups: nine grouped matches and three partial comparisons. |
