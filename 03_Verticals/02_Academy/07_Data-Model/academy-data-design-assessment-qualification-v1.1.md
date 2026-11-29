---
title: "Academy — Physical data proposal — assessment, qualification and certificate"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-data-design-assessment-qualification-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-data-dictionary-assessment-qualification-v1.0]]", "[[academy-developer-design-shared-conventions-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-design-assessment-qualification-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Physical data proposal — assessment, qualification and certificate

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Proposed PostgreSQL-oriented records

Notation, common types and trust boundaries are defined in [[academy-developer-design-shared-conventions-v1.1|shared conventions]]. These are candidate structures, not executable DDL; names, keys and state values are proposals. All references represent relationships, not permission to read. Source authority remains [[academy-data-dictionary-assessment-qualification-v1.0|approved logical dictionary]].

| Proposed record | Fields and types | Key constraints / rules |
|---|---|---|
| `assessment_case` | `id uuid PK!`; `account_id uuid FK!`; `programme_version_id uuid FK!`; `standard_ref text!`; `state text!`; `created_at timestamptz!` | One case belongs to a single account and programme/version; practice, formal evidence and qualification are distinct. |
| `submission` | `id uuid PK!`; `case_id uuid FK!`; `revision integer!`; `evidence_ref uuid!`; `submitted_at timestamptz!`; `state text!`; `UNIQUE(case_id,revision)` | Preserve actual submission time; authorised pre-expiry work may be assessed after expiry; interruption not automatic fail. Evidence reference requires independent file access. |
| `review_assignment` | `id uuid PK!`; `case_id uuid FK!`; `assessor_actor_id uuid!`; `scope text!`; `state text!`; `assigned_at timestamptz!`; `conflict_ref uuid?` | Explicit authorised human assignment; faculty role alone is insufficient; no self-assessment, review conflicts. |
| `assessment_decision` | `id uuid PK!`; `case_id uuid FK!`; `assignment_id uuid FK!`; `decision_actor_id uuid!`; `outcome text!`; `reason_ref uuid!`; `decided_at timestamptz!`; `supersedes_id uuid FK?` | Authorised assigned human decides; AI observations separate. Controlled correction references prior decision; do not infer final outcome from submission or AI. |
| `fqp_candidate_path` | `id uuid PK!`; `candidate_account_id uuid FK!`; `pathway text!`; `programme_version_id uuid FK!`; `role text!`; `stage text!`; `eligibility_ref uuid?` | AG FQP requires verified full AG completion; experienced FDE entry uses separate application/pre-check. Each candidate role is separate; stages do not auto-grant assignment. |
| `fqp_evidence` | `id uuid PK!`; `path_id uuid FK!`; `task_version_ref text!`; `kind text!`; `evidence_ref uuid!`; `submitted_at timestamptz?`; `reviewer_actor_id uuid?`; `review_ref uuid?` | Distinguish fictional exhibit, submitted evidence, observed work and AI interpretation; factual run not inferred from fictional pre-check. |
| `supervised_demo` | `id uuid PK!`; `path_id uuid FK!`; `case_ref uuid!`; `role text!`; `supervisor_actor_id uuid!`; `safeguard_ref uuid!`; `state text!`; `review_ref uuid?` | Real learner case and independently authorised scope/safeguards/supervision required before access. Defer if missing; learner formal decision remains separate. |
| `certificate` | `id uuid PK!`; `account_id uuid FK!`; `programme_version_id uuid FK!`; `decision_id uuid FK!`; `issuer_actor_id uuid!`; `issued_at timestamptz!`; `version integer!`; `status text!`; `previous_id uuid FK?` | Issuance distinct from verified completion; earned certificate independently retainable after sponsorship; correction/revocation controlled. |
| `challenge` | `id uuid PK!`; `subject_ref uuid!`; `requester_actor_id uuid!`; `state text!`; `reviewer_actor_id uuid?`; `resolution_ref uuid?`; `created_at timestamptz!` | Separate learner and candidate cases; different reviewer where feasible, otherwise disclosed conflict-managed escalation. |

## Transactions, access and validation

**Transitions and integrity:** verify authorised assignment and conflicts at decision time; evidence, AI interpretation, human decision and certificate issuance remain separate. Candidate qualification needs role-specific evidence and human decision; no automatic assignment. An actual FDE learner-certificate run/test remains required; fictional FQP pre-check is not proof of a run. AG standards remain in locked programme sources, not changed here.

**Access / retention:** enforce learner/candidate/assessor-specific purpose, account, organisation and assignment at PostgreSQL and file boundaries. Sponsor gets only separately authorised status/outcomes, not raw evidence, chats or faculty notes by default. Lawful retention, disclosures, evidence immutability and accessibility require qualified review.

**Unexecuted checks:** AI score cannot decide; pre-expiry submission can be human-reviewed later; missing supervisor blocks demo; candidate assessor and faculty roles do not merge; post-departure certificate remains independently retainable. SC-T09/14–18.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
