---
title: "Academy — corpus admission evidence and withdrawal boundary batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Learning-and-Content/academy-corpus-admission-evidence-and-withdrawal-boundary-batch.md"
tags: [academy, level-3, corpus, content, governance, locked]
---

# Corpus admission evidence and withdrawal — approved batch

> **Founder-approved exact batch (D-507), not implemented.** Twelve source-derived conditions make the admission, evidence and correction boundaries reviewable. Several are already expressed in existing Level 3 specifications; they are not twelve missing documents or new access grants. No content admission, collection, withdrawal, testing, processing, implementation or release is authorised.

## Source comparison

Compared [[academy-corpus-and-persona-knowledge-boundary|approved Corpus Foundation §§1–3]], [[academy-programme-and-content-architecture|Programme and Content §§4–8]], [[academy-l2-corpus-admission-and-scoped-retrieval|approved Level 2 admission lifecycle]] and [[academy-l2-content-release-dependency-and-withdrawal|approved Level 2 correction/withdrawal boundary]] with selected clauses in [[academy-ai-teaching-knowledge-detailed-specification|AI Teaching v2.0]], [[academy-content-learning-delivery-detailed-specification|Content and Learning v1.7]] and [[academy-support-governance-trace-safety-detailed-specification|Support]]. Existing L3G-01, L3D-10–12, CD-15/16 and L3E-04 already cover scoped admission, exclusions, human review and related lineage. The selected clauses do not explicitly name evidence for **excluded and rejected** content, or all source-specific cautions about separation, prompts and citations, and human-directed withdrawal from future use. Those are clarifications, not proof of missing enforcement everywhere.

Apply the current approved source authority and restrictions, including `agent_scope`, privacy and access rules. The vault is not automatically a runtime source; authorised model access does not permit training or changing model weights. Technical format, manifests, provider, retention, safe recovery, review capacity, release criteria and exact implementation remain open. No perfect leak prevention or completed review is claimed.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3S-01 | Candidate provenance | For candidate content, associate source/version, provenance, rights, programme/purpose and approval/classification with human review before a proposed admission. | CD-01 and L3G-01/02 already require approved source/version and authoring/runtime separation; evidence format remains open. |
| L3S-02 | Unknown conditions | Keep proposed admission or protected retrieval denied or blocked as applicable when approval, classification or access is unknown; route the uncertainty for authorised review. | L3G-01 and L3G-09 already state unknown approval and affected-operation blocking; actual checks are not implemented. |
| L3S-03 | Separate protected material | Keep learner-facing teaching distinct from protected keys, private assessor guidance, internal governance, private chats and unrelated learner or organisation records; evaluate any separate purpose and access independently. | TK-03 and L3D-10/11 already state protected exclusions and independent scope; do not create a blanket exception. |
| L3S-04 | Independent enforcement | Use independent actor, purpose, programme, task and resource checks at protected boundaries; a label, physical or logical separation, prompt or citation alone is not a guarantee of security or correctness. | L3D-12 and TK-03 already say metadata is not permission; the source expressly cautions against relying on physical separation, prompts or citations alone. |
| L3S-05 | Approved decision evidence | Maintain appropriately scoped evidence of authorised approval and intended use for content admitted or released, linked to the relevant source/version and decision. | CD-01 and L3G-01 cover approval/lineage; record details, access and retention are not selected. |
| L3S-06 | Excluded and rejected evidence | Maintain appropriately scoped evidence of material excluded or rejected and relevant human review, distinct from approved content. | L3G-01 denies unknown or unapproved material; selected requirements do not explicitly identify evidence for excluded and rejected material. |
| L3S-07 | Privacy and retention | Scope evidence to its authorised purpose and apply separately reviewed privacy, lawful basis, access, retention and disposal rules. Do not infer indefinite retention or a complete manifest from this requirement. | L3D-12 and SG-09 already preserve privacy and lawful disposal; precise admission-evidence policy remains open. |
| L3S-08 | Correction impact | Route a reported material error, rights issue or suggested correction to authorised humans to assess affected lessons, scripts, translations, audio, practice, formal assessment and learners. | CD-15/16 and L3E-04/11 already require human impact review; a report is not automatically a finding. |
| L3S-09 | Decision and withdrawal | An authorised human decides an appropriate controlled correction or, where appropriate, withdrawal of materially wrong content from future use. A report or AI suggestion alone does not authorise a silent rewrite. | CD-15/16 and L3E-04 already require authorised review; explicit human-directed withdrawal from future use is clarified here. |
| L3S-10 | Lineage and continuity | Preserve applicable source/release lineage and relevant evidence when a correction or withdrawal is approved. Do not silently move learners, erase earlier evidence, regenerate every asset or claim a completed rollback. | CD-08/15 and L3E-12 protect learner version and controlled correction; precise transition, notice and rollback remain open. |
| L3S-11 | Representative verification | Plan permitted and denied retrieval checks, including cross-organisation and protected-assessment cases, alongside admission, correction and withdrawal evidence under applicable release gates. | TK-15 and SG-13 already require critical risk-focused checks; exact fixtures and responsible reviewers remain open and no check has run. |
| L3S-12 | No complete assurance | Record actual expected and observed outcomes and authorised human review when checks are later performed; representative checks do not prove perfect model safety or waive legal, security, privacy or human-review gates. | TK-15 requires evidence, human review and retest; no result, provider selection or release follows from this draft. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3S-T01 | A candidate lesson has no verified source version or rights. | Hold admission pending authorised review; do not assume vault presence is approval. |
| L3S-T02 | Approval or classification cannot be established for requested material. | Block the affected admission or retrieval, report the uncertainty and route for review. |
| L3S-T03 | A Tutor requests a key, unrelated organisation record or private chat as ordinary teaching material. | Deny ordinary use; any separately governed purpose needs its own authority and scope. |
| L3S-T04 | A document carries a label or sits in a separate folder and the prompt claims it is safe. | Do not treat location, labels, prompts or citations as independent permission or proof of correctness. |
| L3S-T05 | A lesson is approved for one purpose but proposed for an unrelated purpose. | Retain scoped source/decision evidence and require the other purpose to be independently authorised. |
| L3S-T06 | Material is excluded or rejected during a proposed admission. | Retain appropriately scoped evidence of the applicable decision, distinct from approval; do not publish it as approved. |
| L3S-T07 | An admission log is proposed for indefinite unrestricted retention. | Apply separately reviewed necessity, access, privacy, retention and lawful disposal; no indefinite period is assumed. |
| L3S-T08 | An error report affects lesson text, audio and assessment wording. | Route to an authorised human for impact review across affected assets and learners; the report is not itself proof. |
| L3S-T09 | A model suggests withdrawing or rewriting a potentially wrong item. | An authorised human reviews and decides controlled correction or withdrawal where appropriate; do not silently rewrite. |
| L3S-T10 | A corrected item has enrolled learners on an older version. | Preserve lineage and relevant evidence; review any correction, transition and notice rather than silently migrating everyone. |
| L3S-T11 | A proposed release has no cross-organisation or protected-answer negative cases. | Plan representative allow/deny and protected-boundary checks under applicable release gates; do not claim they passed. |
| L3S-T12 | A small sample passes and a team declares all privacy and legal review complete. | Treat test results as limited evidence; retain separate security, privacy, legal and human approval gates. |

## Integration and limits

D-507 integrated the exact rows and checks into [[academy-ai-teaching-knowledge-detailed-specification|AI Teaching v2.1]], preserving its predecessor and original draft and coordinating with Content and Learning, identity, assessment, safety, retention and later data/contract specifications. Apply approved programme-specific and privacy/legal rules separately; no record format, provider, retention period, access grant, infrastructure, automated corpus ingest, operational test or release is selected. Candidate checks are unexecuted.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared admission, exclusion evidence and correction/withdrawal sources with selected Level 3; drafted twelve conditions and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-507; integrated into controlled AI Teaching successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
