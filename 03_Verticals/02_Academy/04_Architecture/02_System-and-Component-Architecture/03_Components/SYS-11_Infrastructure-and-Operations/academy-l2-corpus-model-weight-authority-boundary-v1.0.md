---
title: "Academy — Corpus and model-weight authority boundary"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-corpus-model-weight-authority-boundary-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-l2-data-service-and-operational-boundaries-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-11_Infrastructure-and-Operations/academy-l2-corpus-model-weight-authority-boundary-v1.0.md"
tags: [academy, architecture, level-2, requirements, locked]
---

# Corpus and model-weight authority boundary

> **Founder-approved at stated scope (D-490).** Source-derived architecture only; no implementation, completed tests or release is authorised.

## Source and comparison

[[academy-corpus-and-persona-knowledge-boundary-v1.1|Approved Level 1 foundation]]; [[academy-l2-data-service-and-operational-boundaries-v1.0|existing approved Level 2 boundary]].

Corpus Foundation §1 states that it does not authorise learner-data model training, automatic ingestion, provider selection **or modification of model weights**. The existing approved data/service architecture prohibits unapproved provider training on learner data and selects no production provider; [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|corpus admission]] prohibits automatic import. The model-weight non-authorisation is not expressly restated in the checked Level 2 action wording.

| Boundary | Logical handling | Limit |
|---|---|---|
| Source to production | CMP-09 and CMP-14 admit only separately approved material with source/version and purpose; unknown approval or access is denied. | No automatic ingestion or inference that the authoring vault is the production library. |
| Model changes | CMP-24 relates a proposed model or model-weight modification to its intended use, data, provider and independently authorised review before any such change. | The Corpus Foundation and this architecture do not authorise model-weight modification. Do not infer approval to train, fine-tune or alter weights from content admission, retrieval, a prompt or service access. A separately authorised decision and all applicable reviews are necessary; this architecture does not decide whether any future change is permissible. |
| Data and provider | Assess provider, training/data handling, geography and purpose under independently approved constraints, including learner-data protection and the narrow fictional-project processing exception. | No learner-data model training, provider selection, model call, external processing or access to production systems is authorised here. |
| Unresolved | Route insufficient authority, unclear terms or source conflict for authorised review and withhold the affected proposed operation until resolved. | Preserve current canon and ADR review; no automatic supersession. |

Candidate checks, not executed: retrieved content does not authorise fine-tuning; unapproved training is denied; source metadata is not permission; provider processing geography unresolved; locked technical source conflict held for review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived clarification for review; open decisions and proposed checks remain. |
| v1.0 | 2026-11-23 | Founder approved this source-derived Level 2 clarification at its stated scope (D-490); open choices and candidate checks remain. |
