---
title: "Academy — Physical data proposal — identity and organisation"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-data-design-identity-organisation-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-data-dictionary-identity-organisation-v1.0]]", "[[academy-developer-design-shared-conventions-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-design-identity-organisation-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Physical data proposal — identity and organisation

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Proposed PostgreSQL-oriented records

Notation, common types and trust boundaries are defined in [[academy-developer-design-shared-conventions-v1.1|shared conventions]]. These are candidate structures, not executable DDL; names, keys and state values are proposals. All references represent relationships, not permission to read. Source authority remains [[academy-data-dictionary-identity-organisation-v1.0|approved logical dictionary]].

| Proposed record | Fields and types | Key constraints / rules |
|---|---|---|
| `account` | `id uuid PK!`; `kind text!` (direct/sponsored); `organisation_id uuid FK?`; `state text!`; `created_at timestamptz!` | Sponsored requires org; direct must not reference org. No global person join grants account access. Status values are proposed, not selected. |
| `address_association` | `id uuid PK!`; `account_id uuid FK!`; `address_raw text!`; `address_key text!`; `status text!`; `is_active bool!`; `verified_at timestamptz?`; `last_qualifying_at timestamptz?`; `released_at timestamptz?` | Unique `address_key` among associated, not released, addresses globally; at most two associated per account and one active. Active must meet verified/eligible conditions. Canonicalisation, pending reservation and exact release authority open. |
| `organisation` | `id uuid PK!`; `status text!`; `verified_at timestamptz?`; `verification_id uuid FK?` | Status does not by itself authorise a person; no automatically required PAN/GST. Verified state only through authorised decision. |
| `org_verification` | `id uuid PK!`; `organisation_id uuid FK!`; `requester_actor_id uuid!`; `reviewer_actor_id uuid?`; `state text!`; `submitted_at timestamptz?`; `decided_at timestamptz?`; `evidence_ref uuid?` | Decision and reviewer required when verified/rejected; collect minimum suitable evidence and restrict reference. 24 working hours is direction not auto-approval. |
| `role_assignment` | `id uuid PK!`; `actor_id uuid!`; `account_id uuid FK?`; `organisation_id uuid FK?`; `role text!`; `scope_ref uuid?`; `state text!`; `granted_by uuid!`; `effective_at timestamptz!`; `ended_at timestamptz?` | At least one applicable scope; verify relationship and delegated authority independently; overlapping assignments/ownership and revocation mechanics to design. No role alone grants entitlement. |
| `address_proof` | `id uuid PK!`; `account_id uuid FK!`; `address_id uuid FK?`; `phase text!`; `state text!`; `created_at timestamptz!`; `expires_at timestamptz?`; `completed_at timestamptz?` | First verify active A before adding/sending proof to B; B2B approval where applicable. Store no plaintext code in trace. Code protection, attempts and expiry open. |
| `account_request` | `id uuid PK!`; `account_id uuid FK!`; `kind text!`; `state text!`; `requester_actor_id uuid!`; `decision_actor_id uuid?`; `reason_ref uuid?`; `resolved_at timestamptz?` | Correction/deletion/release requires identity verification and authorised human review. No automatic address release or erasure of legally required records. |

## Transactions, access and validation

**Transitions and concurrency:** account registration or address linking must atomically test associated-address uniqueness and the per-account limit; a partial unique index can guard active uniqueness but two-address maximum also requires transaction-safe locking or equivalent. `is_active` is not proof: verify eligible status at transition. Do not decide whether never-verified pending addresses reserve globally until Founder decides. A verified unused secondary expires after 30 days; remind five days beforehand and apply 15-day post-expiry renewal without extending verification. Exact time boundaries remain open. Recovery needs a verified unexpired secondary; authorised B2B withdrawal notifies and blocks future use, with active/only-address case unresolved.

**Access / retention:** self-scope to the active account; organisation representatives see only independently authorised org information, never other-account histories. Verify role and current purpose per use. PostgreSQL policies must prevent direct reads/writes outside scope, including pooled/privileged paths; sensitive evidence references require further purpose checks. Define legal basis, retention, correction and disposal with qualified review, not perpetual storage.

**Unexecuted checks:** simultaneous address claims cannot create two associations; suspended/expired address cannot support recovery; forged organisation context cannot read another account; address release never transfers historical information. IA-T01/06–12/16, EP-T01–03.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
