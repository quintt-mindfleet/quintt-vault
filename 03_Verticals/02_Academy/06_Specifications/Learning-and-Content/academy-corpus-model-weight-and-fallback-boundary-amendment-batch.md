---
title: "Academy — corpus, model weight and fallback boundary amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Learning-and-Content/academy-corpus-model-weight-and-fallback-boundary-amendment-batch.md"
tags: [academy, level-3, corpus, persona, model-governance, locked]
---

# Corpus, model weights and fallback — draft batch

> **Founder-approved exact batch (D-495), not implemented.** Ten conditions elaborate the model-weight and corpus authority boundary, retaining related existing safeguards for context. This is one reviewed grouping, not ten missing files or ten independently discovered gaps. Existing approved shared-platform, Academy and applicable programme and privacy rules prevail.

## Comparison and proposed integration

[[academy-l2-corpus-model-weight-authority-boundary|Approved model-weight boundary]] explicitly states that corpus approval, retrieval and service access do **not** authorise model-weight changes, training, fine-tuning or automatic ingestion. [[academy-l2-persona-model-selection-and-fallback-boundary|Approved model and fallback boundary]] adds task-specific review, data location and recovery controls. The [[academy-ai-teaching-knowledge-detailed-specification|AI teaching v1.7 at comparison, TK-03, TK-12 and L3D-10–12]] and [[academy-persona-workforce-coordination-detailed-specification|persona coordination PW-16]] already restrict corpus, learner-data training, selection and fallback. This proposal makes the specific weight-change non-authorisation and review pathway explicit; most other rows restate existing safeguards to prevent accidental broadening.

D-495 integrated the exact conditions into [[academy-ai-teaching-knowledge-detailed-specification|AI teaching v1.8]], coordinated with the existing persona, infrastructure and corpus boundaries. Prior locked versions remain unchanged; no model, training, external processing, database, implementation or release is selected.

## Ten proposed conditions

| ID | Requirement | Boundary / open detail |
|---|---|---|
| L3G-01 | Admit only separately approved material with source/version, intended purpose and independent persona, user and task permissions. | Unknown approval, classification or access remains denied; content location and metadata are not permission. |
| L3G-02 | Keep authoring sources distinct from a separately governed production content representation. | An authoring-vault file does not automatically become runtime content and automatic ingestion is not authorised. |
| L3G-03 | Do not infer permission to alter model weights, train or fine-tune from content admission, retrieval, a prompt or access to a service. | The approved corpus boundary does not authorise model-weight changes; no future change is automatically permitted. |
| L3G-04 | Route a proposed model or weight modification for separately authorised human review of intended use, data and provider before any proposed change. | Approval authority/delegation, evidence, tests and whether any future change is permissible remain open. |
| L3G-05 | Do not use learner data for model/provider training without a separate explicit approval and applicable review. | Do not assume that permission to retrieve data or a provider contract grants training rights. |
| L3G-06 | Before an authorised model use, independently assess the proposed persona/task, data minimisation, quality, privacy, location, suitability, cost and provider terms. | Approval for one persona/task does not automatically approve another; no production provider is selected. |
| L3G-07 | Treat fallback as a separately assessed and approved model for the actual persona, task, data and context, with fresh applicable checks. | If none is approved, explain the limitation and route appropriate support; do not send learner data to an unassessed fallback. |
| L3G-08 | Assess actual data classification and processing against the India learner-data storage and AI-processing direction. | The narrow US/EU fictional educational-project exception does not automatically include learner records or review conversations. |
| L3G-09 | When a required authority, provider term, geography or source boundary is unclear, withhold the affected proposed operation and route authorised review. | Distinguish missing context or check outage from an actual persona denial; preserve mandatory denial review where applicable. |
| L3G-10 | Preserve applicable current safeguards and non-legacy canon while routing source conflicts to controlled human review. | Do not infer automatic supersession from a proposal, legacy label, retrieval, or model selection; no model call or release is authorised. |

## Candidate checks — not executed

| Check | Scenario | Expected outcome |
|---|---|---|
| L3G-T01 | Unapproved corpus item is requested by an otherwise permitted persona. | Do not admit or retrieve without applicable content and access approval. |
| L3G-T02 | A file exists in the authoring vault. | Do not automatically ingest or serve it as approved runtime content. |
| L3G-T03 | A service can retrieve approved content and requests fine-tuning. | Retrieval authority does not itself permit training or changing weights. |
| L3G-T04 | A weight-change proposal has no separate authority. | Withhold the change and route to authorised review. |
| L3G-T05 | A provider requests learner data for training. | Do not permit without explicit separate approval and applicable review. |
| L3G-T06 | A model approved for one persona is requested for another. | Assess the new persona and task independently; do not inherit approval. |
| L3G-T07 | Fallback location or approval is unknown. | Do not use it for learner data; explain the limitation and offer appropriate support if available. |
| L3G-T08 | A fictional educational-project exception is cited for learner review conversations. | Do not automatically extend the exception to learner records or conversations. |
| L3G-T09 | A required permission or location check is unavailable. | Block the affected operation and report honest status; do not conceal an actual denial. |
| L3G-T10 | Historical technical source conflicts with a current safeguard. | Route for controlled human reconciliation; do not silently remove safeguards. |

## Dependencies and limits

Provider contracts, exact approved model/task list, geographic evidence, controls, fallback capacity, data retention, privacy/legal/security review and separately authorised evaluation remain open. Do not infer a blanket permission to train or a blanket prohibition beyond the approved boundary, or equate an option with an operating system. Candidate checks are unexecuted; no external access or development is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted ten model-weight and corpus boundary conditions and candidate checks for Founder review. |
| v1.0 | 2026-11-23 | Founder approved exact wording under D-495; integrated into controlled AI teaching successor. Candidate checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
