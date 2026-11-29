---
title: "Academy — Detailed operation contracts — learning and assessment"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-contract-design-learning-assessment-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operation-contracts-learning-assessment-v1.0]]", "[[academy-data-design-assessment-qualification-v1.1]]", "[[academy-developer-design-shared-conventions-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-contract-design-learning-assessment-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Detailed operation contracts — learning and assessment

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Scope, types and envelope

The approved [[academy-operation-contracts-learning-assessment-v1.0|logical operation contract]] remains authoritative. The [[academy-developer-design-shared-conventions-v1.1|shared conventions]] define the proposed envelope, status meanings, trusted context, privacy and retry rules. `!` means required for the operation; `?` conditional. `uuid`, `instant`, `text`, `uuid[]` and enum values describe candidate shape only. Transport, routes, versioning and status mappings remain open. `idempotency_key` applies to state-changing operations under those conventions even where not repeated in the row.

| Operation | Proposed payload (untrusted) | Sender → recipient and independent checks | Proposed result / effect | Failure / retry boundary |
|---|---|---|---|---|
| `lesson.access` | `account_id uuid!`, `lesson_version_id uuid!`, `delivery_type text!` | Learner → SYS-05/06; current identity, programme, entitlement and prerequisite. | Scoped access to approved content reference after independent data/file checks. | First two AG/FDE lessons under verified-email free rules, text/prepared audio, no teaching Tutor; later FDE needs full verified AG completion. SC-06. |
| `content.retrieve` | `content_version_id uuid!`, `purpose text!`, `task_id uuid?` | Authorised learner/persona → content boundary; check actor, version, task and content category. | Minimum permitted content and provenance; no blanket access to keys/unpublished material. | `denied` for actual policy refusal; failed required check → `unavailable`; metadata alone grants nothing. SC-07. |
| `progress.record` | `account_id uuid!`, `lesson_version_id uuid!`, `activity_ref text!`, `status text!`, `idempotency_key text!` | Learner or separately authorised process → progress; verify account/context and permitted update. | Scoped progress fact, not formal assessment result. | Prevent duplicate effect; authorised corrections retain reason; do not transfer cross-account or assert unsaved position. OE-11/20. |
| `assessment.submit` | `case_id uuid!`, `evidence_ref uuid!`, `programme_version_id uuid!`, `idempotency_key text!` | Eligible learner → assessment; authorised evidence scope and disclosed rules. | Receipt with server-observed submission time and revision; not a pass. | Failed upload outcome `uncertain` until reconciled; pre-expiry evidence may be assessed later; interruption not auto-failure. SC-08. |
| `assessment.decide` | `case_id uuid!`, `assignment_id uuid!`, `outcome text!`, `reason_ref uuid!`, `idempotency_key text!` | Assigned authorised human → assessment; current assignment, conflict and relevant evidence checks. | Attributed human decision; completion verification is separate and minimum necessary. | AI scores/advice not final decision; missing authority/evidence blocks. Retrying must not create duplicate decisions. AF-03/05. |
| `fqp.route_demonstration` | `candidate_path_id uuid!`, `role text!`, `case_ref uuid!`, `supervisor_ref uuid!`, `safeguard_ref uuid!` | Authorised Quintuple reviewer → FQP; confirm role, suitable case, supervision and independent learner protections. | `confirmed` only for authorised bounded route; separate candidate and learner outcomes. | Missing supervisor/safeguards → defer, no real learner access. FDE experienced-entry pre-check not learner-certificate actual test. SC-16. |
| `certificate.issue_or_challenge` | `decision_id uuid!`, `action issue/challenge!`, `reason_ref uuid?`, `idempotency_key text!` | Authorised issuer or eligible subject → certificate/challenge; operation-specific scope. | Issuance or challenge reference; verified completion and qualification are not synonymous with certificate. | Challenge routes to authorised human; no automatic decision/revocation. Post-departure certificate remains independently retainable. AF-08/14/34. |

## Examples, boundaries and verification

**Request example:** `{"operation":"lesson.access","request_id":"<uuid>","payload":{"account_id":"<uuid>","lesson_version_id":"<uuid>","delivery_type":"written"}}`. A `confirmed` result returns only authorised content access/reference; an object key itself must never bypass file permission. Placeholders are shape examples, not real users or assets.

**Boundary:** evidence and files require their own storage permissions, not just database row access. AI-created observations remain separate from human decision. Actual FDE learner-certificate run/test and ZIP remain required; AG formal standards remain unchanged. Rights, retention, challenge mechanics and transport remain open.

**Unexecuted checks:** free FDE preview then third lesson; stale entitlement mid-session; pre-expiry submission reviewed later; AI advisory score cannot certify; no real FQP demo without supervisor. SC-T07–09/17.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
