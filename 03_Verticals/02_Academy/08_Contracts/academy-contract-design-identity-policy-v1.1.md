---
title: "Academy — Detailed operation contracts — identity and policy"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-contract-design-identity-policy-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operation-contracts-identity-policy-v1.0]]", "[[academy-data-design-identity-organisation-v1.1]]", "[[academy-developer-design-shared-conventions-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-contract-design-identity-policy-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Detailed operation contracts — identity and policy

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Scope, types and envelope

The approved [[academy-operation-contracts-identity-policy-v1.0|logical operation contract]] remains authoritative. The [[academy-developer-design-shared-conventions-v1.1|shared conventions]] define the proposed envelope, status meanings, trusted context, privacy and retry rules. `!` means required for the operation; `?` conditional. `uuid`, `instant`, `text`, `uuid[]` and enum values describe candidate shape only. Transport, routes, versioning and status mappings remain open. `idempotency_key` applies to state-changing operations under those conventions even where not repeated in the row.

| Operation | Proposed payload (untrusted) | Sender → recipient and independent checks | Proposed result / effect | Failure / retry boundary |
|---|---|---|---|---|
| `context.establish` | `account_id uuid!`; `requested_role text?`; `purpose text!` | Authenticated human/service → identity; verify account ownership, applicable organisation and current role assignment independently. | `context_ref uuid`, `account_id uuid`, applicable `organisation_id uuid?`; reference is not authority for later use. | Missing/mismatched context → `needs_context` or `denied`; check outage → `unavailable`. Re-establish on each use; reset pooled connections. SC-01. |
| `policy.evaluate` | `resource_ref uuid!`, `action text!`, `purpose text!`, `account_id uuid?`, `organisation_id uuid?` | Trusted service → independent policy; determine actual actor, assignment, entitlement, restrictions and applicable privacy/consent. | `decision allow/deny` and minimum authorised reason; no extra resource content. | Explicit denial → `denied`, actual persona denial routed; unavailable facts → `unavailable`, never allow. SC-02. |
| `address.add.begin` | `account_id uuid!`, `new_address text!`, `active_proof_ref uuid!` | Secure signed-in account → identity; current A proof first, B2B org approval where applicable; check address association. | `pending`, `proof_ref uuid` only after active A proof and policy; B must prove control. | Address conflict uses non-enumerating response; do not send B code before A proof. Exact code lifetime/attempts open. IA-05/12. |
| `address.verify` | `proof_ref uuid!`, `proof_code text!` | Actual user → identity; verify target, current proof stage, organisation approval and account scope. | `confirmed`, scoped address state; never return proof code or credentials. | Invalid/expired/reused proof → generic refusal; repeated calls cannot duplicate association. Verify maximum-two and global association under transaction. IA-05/07. |
| `address.switch` | `account_id uuid!`, `address_id uuid!` | Secure signed-in account → identity; verify target is already verified and eligible. | `confirmed`, active address reference; ordinary notices use active address. | Unverified/expired/revoked target blocked; no fresh code for ordinary verified toggle; concurrent changes must preserve one active. IA-04/09. |
| `address.recover` | `account_hint text!`, `eligible_secondary text!`, `proof_code text!` | User → recovery; independently verify previously verified, unexpired B and applicable conditions. | `confirmed` only after proof, with limited recovery outcome. | Expired B cannot recover; generic error without account disclosure; no support override. Additional check required before removing A; methods open. IA-08. |
| `role.change` | `organisation_id uuid!`, `target_actor_id uuid!`, `role text!`, `action grant/revoke!`, `scope_ref uuid?` | Verified owner → organisation authority; check current authority and restriction. | Attributed scoped assignment/revocation. | Admin cannot appoint peer by default; owner replacement needs verified Quintuple process. Concurrent revocation must affect next protected use. IA-14/15. |

## Examples, boundaries and verification

**Request example (illustrative, synthetic):** `{"operation":"policy.evaluate","request_id":"<uuid>","payload":{"resource_ref":"<uuid>","action":"read","purpose":"lesson","account_id":"<uuid>"}}`. These markers are illustrative shape descriptions, not usable credentials or actual records; trusted actor is injected separately. A response might be `{"outcome":"denied","error":{"code":"POLICY_DENIED"}}` with appropriate `request_id`; external errors do not expose protected reasons.

**Retries and failures:** state changes use scoped idempotency and authorisation under shared conventions. Proof attempts must not be replayed into extra associations; protect against brute-force without inventing limits. Secure session, canonicalisation, exact code policy, actor identity provider and policy mechanism remain open.

**Unexecuted checks:** pooled prior context cleared; forged org rejected; first B proof cannot precede A; expired secondary cannot recover; explicit denial distinct from unavailable check. SC-T01–03, IA-T06–09.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
