---
title: "Academy — Physical data proposal — content, learning and memory"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-data-design-content-learning-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-data-dictionary-content-learning-v1.0]]", "[[academy-developer-design-shared-conventions-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-design-content-learning-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Physical data proposal — content, learning and memory

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Proposed PostgreSQL-oriented records

Notation, common types and trust boundaries are defined in [[academy-developer-design-shared-conventions-v1.1|shared conventions]]. These are candidate structures, not executable DDL; names, keys and state values are proposals. All references represent relationships, not permission to read. Source authority remains [[academy-data-dictionary-content-learning-v1.0|approved logical dictionary]].

| Proposed record | Fields and types | Key constraints / rules |
|---|---|---|
| `programme_version` | `id uuid PK!`; `programme_ref text!`; `version text!`; `state text!`; `approved_at timestamptz?`; `UNIQUE(programme_ref,version)` | Approval is distinct from runtime publication and access. Fixed order maintained via approved source version. |
| `lesson_version` | `id uuid PK!`; `programme_version_id uuid FK!`; `lesson_ref text!`; `revision integer!`; `sequence integer!`; `source_ref text!`; `state text!` | Unique `(programme_version_id, lesson_ref, revision)`; enforce one current published sequence position per programme version. Written English authoritative; unapproved draft not published. Reference must not itself grant protected content. |
| `script_version` | `id uuid PK!`; `lesson_version_id uuid FK!`; `script_ref text!`; `version text!`; `state text!` | Script and lesson versions distinct; no silent changes to approved scripts. Common cues/branches require source-specific lineage. |
| `audio_revision` | `id uuid PK!`; `script_id uuid FK!`; `asset_key text!`; `revision text!`; `qc_ref uuid?`; `approval_ref uuid?`; `uploaded_at timestamptz?`; `state text!` | Unique approved non-overwriting asset key; approved output requires separate QC/approval/upload evidence. A planned key is not an actual object. S3/file permissions independent. |
| `learning_progress` | `id uuid PK!`; `account_id uuid FK!`; `lesson_version_id uuid FK!`; `activity_ref text!`; `status text!`; `position_ref text?`; `updated_at timestamptz!`; `correction_ref uuid?` | Scope account/programme/version; preserve free progress on same account/version after purchase; no implicit cross-account history copy. Status is not formal pass. |
| `learning_preference` | `id uuid PK!`; `account_id uuid FK!`; `programme_version_id uuid FK?`; `purpose text!`; `preference_value text!`; `state text!`; `source_ref uuid?`; `updated_at timestamptz!` | Only relevant authorised optional context; per-purpose checks, learner inspection/correction/removal; no automatic sensitive circumstance or full chat memory. |
| `preference_control` | `account_id uuid FK!`; `purpose text!`; `personalisation_enabled bool!`; `changed_at timestamptz!`; `PK(account_id,purpose)` | A stop prevents optional personalisation; removal request handled separately, not automatic deletion of separately required progress/assessment/audit. |

## Transactions, access and validation

**Relationships and transactions:** programme → lesson → script → audio is versioned, never overwritten; activity progress ties to actual account and version. If content references reside outside PostgreSQL, an authorised content service must check the object separately. Unique published positions must accommodate preserved corrected revisions; exact selection and publication transitions remain open. Atomic progress update/correction must not silently rewrite previous evidence; approved progress weights for credit remain separate.

**Access / retention:** preview vs paid content independently checked for learner and Tutor; FDE later study requires verified full AG completion; unrestricted assessment keys/unpublished sources not served. Memory must not cross personal/sponsored accounts or personas automatically. Retention, preference removal, upload workflow, provider terms and object permission remain open.

**Unexecuted checks:** planned path not served as uploaded asset; audio revision preserves predecessor; progress retained only in same account/version; opt-out leaves required assessment/audit untouched. CD-T05/08/13, LD-T07/08.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
