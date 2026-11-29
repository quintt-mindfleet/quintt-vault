---
title: "Academy — Developer design — shared conventions"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-developer-design-shared-conventions-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-postgresql-enforcement-policy-design-v1.2]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-build-design-discussion-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-developer-design-shared-conventions-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Developer design — shared conventions

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Scope and reading rules

This file is the entry point for a **10-file approved design cohort**. It proposes five PostgreSQL-oriented record designs and four operation-contract designs, plus these conventions. The cohort is not a completeness certification: exact legal retention, staffing, providers, infrastructure, adoption of any transport and several timing decisions remain open. PostgreSQL is the approved fresh-local direction, not a one-database mandate. Use synthetic examples only if a later test is authorised.

| Data design | Contract design |
|---|---|
| [[academy-data-design-identity-organisation-v1.1|Identity and organisation]] | [[academy-contract-design-identity-policy-v1.1|Identity and policy]] |
| [[academy-data-design-entitlement-payment-v1.1|Entitlements and payment]] | [[academy-contract-design-organisation-payment-v1.1|Organisation and payment]] |
| [[academy-data-design-content-learning-v1.1|Content and learning]]; [[academy-data-design-assessment-qualification-v1.1|Assessment and qualification]] | [[academy-contract-design-learning-assessment-v1.1|Learning and assessment]] |
| [[academy-data-design-persona-safety-v1.1|Persona and safety]] | [[academy-contract-design-persona-safety-v1.1|Persona and safety]] |

## Data conventions — proposals, not executable migrations

- `uuid` is a proposed opaque internal identifier, not proof of permission or a guarantee of anonymity. `text` is a conceptual bounded string; lengths and normalisation need decision. `timestamptz` records instants in UTC; exact business-zone, calendar and inclusive/exclusive policy remain open. `numeric` avoids binary floating point for quantities; precision, money scale and rounding are not selected. `bool` is a boolean. `jsonb` is mentioned only for explicitly bounded structured evidence, not arbitrary sensitive payloads.
- `!` means required for that record at the stated state; `?` means nullable/conditional; `PK`/`FK`/`UQ` mean proposed primary/foreign/unique key. Composite scopes and status checks are mandatory invariants to implement with suitable constraints/transactions, not permission to create schema. Version, provenance, correction and authorised disposal must be documented per category; append-only audit does not mean legally indefinite storage.
- Scope is not universally an organisation: a direct account has no organisation. Every protected row is scoped via its account/organisation/case/task relationship, and every read/write checks actual actor, purpose, action, relevant relationships and current constraints. Model, persona, human and service are separate.
- Where PostgreSQL holds protected data, applicable policy is independently enforced there. File, action, service and tool access have separate checks. RLS policy expressions and trusted context propagation are not approved or implemented here. Database owner, superuser, `BYPASSRLS`, connection pooling, background jobs and administrative paths must be controlled and verified; never rely on user-supplied session variables, UI or prompts as authority.
- File references must not embed public credentials or grant access by possession. Store only necessary, approved references; object access is independently checked. India learner-data storage/AI processing remains the governing target, with US/EU exception only for fictional projects.

## Shared supporting records — proposed

These cross-cutting records fill dependencies referenced by the five data proposals; their presence here does not choose a separate service or imply a working schema. All references are opaque and require independently authorised resolution.

| Proposed record | Fields / keys | Constraints and boundary |
|---|---|---|
| `actor_identity` | `id uuid PK!`; `actor_kind text!` (human/persona/service); `state text!`; `source_ref text?` | An actor is attributable but not necessarily an account or tenant. Identity-provider mapping and human-to-account relations need design; a model is not an actor credential. |
| `object_reference` | `id uuid PK!`; `storage_class text!`; `location_ref text!`; `content_category text!`; `owner_scope_ref uuid?`; `version text?`; `state text!` | Do not embed credentials; object possession is not access permission. Storage/data location and independent file checks are required; actual bucket/provider unselected. |
| `operation_receipt` | `id uuid PK!`; `actor_id uuid!`; `operation text!`; `scope_ref uuid?`; `idempotency_key text!`; `payload_fingerprint text!`; `state text!`; `outcome_ref uuid?`; `created_at timestamptz!` | Proposed uniqueness over actor, operation, relevant scope and key; define null-scope handling so uniqueness cannot be bypassed. Fingerprint excludes secrets and full content. Expiry and disclosure require review. |
| `dispatch_intent` | `id uuid PK!`; `purpose text!`; `source_event_ref uuid!`; `target_class text!`; `state text!`; `attempt_count integer!`; `last_outcome text?` | Potential transactionally recorded dispatch intent is not proof of external delivery or queue durability. Independent target permission, recovery, retention and trace checks still apply. |

**Proposed policy catalogue:** EP-01 identity-self; EP-02 org delegation; EP-03 entitlement/progress; EP-04 content; EP-05 assessment; EP-06 preferences; EP-07 persona/tool; EP-08 trace; EP-09 payment/privilege; EP-10–12 candidate/demo/handoff. Each record design identifies applicable scope, but no complete SQL policy set or privileged-bypass design has been approved. Before implementation define per-action allow/deny rules and trusted context for each table, controlled service/maintenance roles, fail-closed behaviour, pool reset and independent file/action enforcement; neither a same-organisation match nor a security-definer function alone proves access is safe.

## Contract conventions — proposed, transport-neutral

Each operation has an **untrusted request** and **trusted context** established by a service after authentication. Client-supplied actor/role/org/entitlement claims never become trusted by copying them into an envelope. Suggested logical request fields: `operation` (text), `request_id` (uuid), `payload` (operation-specific object); `idempotency_key` (opaque text, only for applicable state-changing operations). Trusted context is injected separately: actual actor identity/type, service credential identity, purpose, current account/org/assignment and task as applicable. Its transport and mechanism remain open.

Suggested response fields: `request_id`, `outcome`, and one of `result` or minimised `error`; `outcome` is one of `confirmed`, `pending`, `denied`, `needs_context`, `unavailable`, `uncertain`. `confirmed` means receiver verified the named effect, not that every downstream effect or notification completed. Error codes are **proposed**: `INVALID_INPUT`, `CONTEXT_REQUIRED`, `POLICY_DENIED`, `DEPENDENCY_UNAVAILABLE`, `CONFLICT`, `IDEMPOTENCY_MISMATCH`, `OUTCOME_UNCERTAIN`. An internal actual policy denial must remain distinguishable from an unavailable check; external wording must not disclose whether an account exists.

## Transaction, retries and failure

- Correlation links events; it is **not** an idempotency key or authority. For a chosen state-changing command, scope an idempotency key to the authenticated actor, operation and relevant account/organisation; bind a request fingerprint. Identical retries return the recorded outcome only after current authorisation to view it; changed payload for the same key returns a conflict. Scope, expiry and technical implementation require approval. A new authorised attempt must not bypass a prior actual denial.
- Within one database, an approved design must atomically protect uniqueness and coupled effects. A database transaction cannot atomically guarantee an external payment, email, S3 or model call: persist the intended operation and reconcile separately; do not claim delivery or payment success without confirmation. Timeouts after submission produce `uncertain` until verified; never blindly repeat non-idempotent effects.
- Each actual denied persona request stays denied and must route through Nex/Masterpod for Founder review. Group only related retries while retaining each event. Missing context or a failed check is not automatically an actual denial. If required permission or trace is unavailable, block affected interaction absent separately approved safe process; safe persistence/recovery must be designed, not assumed.
- Logs contain minimum actor, purpose, scope, permission and factual outcome, not default full conversations. Prevent personas from editing/deleting their own events. Separately authorised lawful corrections and disposal remain possible. Do not promise durability, event delivery or immediate human support until supported and tested.

## Verification needed before use

Implement only after separate authority and agreed design. Test cross-account/cross-org isolation, pooled-context reset, owner/`BYPASSRLS` paths, file/tool checks, idempotency collisions, concurrent last seat, payment uncertainty, actual-denial routing, withdrawal, required trace outage and Founder-approved restart. Prefer synthetic data. Record expected/actual, independent human review and remediation; none is executed here.


## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
