---
title: "Edu OS — Contract Registry"
type: vertical-kb
status: locked
version: v0.1.1
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/06_Contracts/Edu-OS-Contract-Registry-v0.1.md
tags: [edu-os, contracts, openapi, inter-service, registry]
---

# Edu OS — Contract Registry

> The authoritative index of every inter-module/inter-service contract in Edu OS. The BUILT
> Academy contract surface (C1–C10, G1–G3) is restated here tagged `BUILT`; the Edu OS expansion
> (persona invocation, orchestrator coordination, government aggregate, capability tokens,
> guardian/consent, authz admin, cross-domain audit) is `FRESH`. Registry only — endpoint **bodies**
> are finalised in the consuming specs (R12–R20), as Academy's were in its API spec.

## §1 — Purpose & Scope
R24 fixes the contract surface: the catalog, each contract's provider/consumer/shape/status/tag,
the shared-type set, and the change discipline. It **defers** endpoint bodies → R12–R20; data
contracts' enforcement → R21/R22; auth/coordination/government rulings → ADR-P002/P003/P001.
Coverage `BOTH`. OpenAPI-first is inherited `BUILT`.

## §2 — Registry Conventions (`BUILT`)
`openapi.yaml` is the SSOT; types are generated, not hand-kept. A provider MUST NOT ship a
breaking change without a MAJOR bump recorded here **and** a green contract-test in CI; any
contract change = a registry edit + this doc's version bump + CHANGELOG. Drift between code and
contract = build fail. The registry is `living`; individual contracts carry their own status.

## §3 — BUILT Contract Catalog (absorbed; tagged `BUILT`)
| ID | Contract | Layer | Provider → Consumer | Shape (summary) | Status |
|---|---|---|---|---|---|
| C1 | Student API | L1 OpenAPI | api → frontend | profile (thin institutional)/signals/consents/enrollment/modules/progress/mastery/assessment/certificate (institution-issued)/gamification/escalation — **`payments` VOID, B2C self-onboarding fields VOID** (ADR-P004 D2/D6) | bodies in P1 specs |
| C2 | Tutor Invocation | L1 OpenAPI | tutor → api | `POST /v1/tutor/turn` → `{decision: respond\|abstain\|error, answer?, citations?, abstention_reason?, audit_ref, escalation_triggered}` | Specified |
| C3 | Tutor↔Vector Retrieval | L3 | tutor → pgvector (scoped JWT) | HNSW+BM25→RRF (k=60, top_k=8, floor=0.70, min=2); `agent_scope='tutor'` gate | Specified |
| C4 | Audit Trace | L1+L2 | api/tutor → audit_log + Langfuse | `AuditEvent`; write-before-respond (G2) | Specified |
| C5 | Ingest / Corpus | L3 | platform `/ingest` | Two-Consumer Split; canon chunk shape; allowlist `agent_scope=='tutor'` fail-closed; MANIFEST | canon LOCKED |
| C6 | Cross-Tenant Read | L3 SQL/RLS | platform → command (above RLS) | aggregate metrics (adoption/engagement/outcomes/governance-proof/unit-economics); `quintuple_command_ro` + `command_read_log` | Specified |
| C7 | Escalation | L1+L2 | tutor → api → human | emit `{session_id, turn_id, abstention_reason, query_hash, ts}`; G3 state machine; 24h SLA | Specified |
| C8 | Shared Types | L2 JSON Schema | platform → all | `AuditEvent, Citation, Chunk, TenantContext, ErrorEnvelope, Manifest, AssessmentItem` | LOCKED set |
| C9 | Auth / Tenant Propagation | L1+L3 | platform → all | Supabase Auth → `tenant_id` bound → RLS before any read/write | LOCKED |
| C10 | api ↔ admin | L1 OpenAPI | api → admin portal | trainer/college portal, tenant-scoped | Phase-2 seam |
| G1 | Scoped-JWT (per turn) | rule | api → tutor | `retrieval-read-only`, TTL minutes, tenant+uid claims | LOCKED |
| G2 | Audit-Before-Respond | rule | api/tutor | audit-write failure ⇒ `decision: error` hard-stop (no response) | LOCKED |
| G3 | Escalation State Machine | rule | api | open→assigned→resolved→reopened; SLA breach → alert | LOCKED |

> **ADR-P004 C1 conformance:** the `payments` contract surface is **VOID** (B2C/Razorpay; D6 — removed from C1, no replacement). The `profile` contract is the **thin institutional** shape (`first_name`, `last_name`, `tenant_id`, `id→users`; `dob` per ADR-P002 §8) — the B2C self-onboarding fields (`email`, `onboarding_completed`, `onboarding_data`, the profile-quiz set) are **not** in the Edu OS contract (D2). `enrollment` is the institutional rostering surface (status `active`/`completed`; B2C `pending_payment` void). `certificate` is retained as the **institution-issued** completion record (D4 fork-B). Endpoint bodies → R12–R15.

## §4 — FRESH Contracts (Edu OS expansion)
| ID | Contract | Provider → Consumer | Shape / intent | Governing | Bodies in |
|---|---|---|---|---|---|
| C11 | Persona Invocation (template) | persona reasoner → api/Orchestrator | per-persona turn contract instantiating the ADR-P003 spec-contract template; same `decision/citations/audit_ref` envelope shape as C2, per-domain inputs | ADR-P003 | R16–R19 |
| C12 | Orchestrator Coordination | Orchestrator ↔ persona reasoners | deterministic, bounded, **logged** handoff envelope; explicit routing + conflict resolution; no open-ended agent loops | ADR-P003 | R20 |
| C13 | Government Aggregate | platform → govt-aggregator | extends C6: aggregate-only, k-anonymity + DP release-budget (ε/min-cell), `govt-aggregator` token, every read logged | ADR-P001 | R27 / govt detail |
| C14 | Capability Token | issuer → tutor/govt-aggregator/Orchestrator | CapBAC mint/verify; scoped, verifiable authority; crypto (OAuth2/DID/macaroon) deferred Phase-2 — **seam now** | ADR-P002 D3 | R20 / R27 |
| C15 | Guardian & Consent | frontend/api → consents ledger | extends C1: guardian-consent grant/withdraw, verifiable-consent, age-gate; event-log shape | R09 / R26 | R26 |
| C16 | Authz Admin | api → authz tables | membership/role/skill/scope management (institution-admin surface) | ADR-P002 | R16 / admin |
| C17 | Cross-Domain Audit Event | all personas → audit_log | extends C4/C8: cross-persona, hash-chained event (`actor, hash_prev, hash_self, anchor_ref`) | R10 / R27 | R27 |

## §5 — Shared Types Expansion (`C8` → Edu OS)
Retained LOCKED: `Citation`, `Chunk`, `TenantContext`, `ErrorEnvelope`, `Manifest`,
`AssessmentItem`. **`FRESH`:** `AuditEvent v2` (+`actor, hash_prev, hash_self, anchor_ref`),
`CapabilityToken`, `GuardianConsent`, `Membership`/`OrgUnit`/`ScopeBinding`, and per-persona
`Request`/`Response` envelopes derived from the C11 template. All generated from `openapi.yaml`.

## §6 — Contract → Spec Map (where bodies are finalised)
C1 → R12–R15 (P1) · C2/C3/C4/C7 → R12 · C5 → R12 (corpus) · C6/C13 → R27 · C11 → R16–R19 ·
C12/C14 → R20 · C15 → R26 · C16 → R16/admin · C17 → R27. C8 types are generated platform-side.

## §7 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| C1–C10 + G1–G3 | Yes | — |
| OpenAPI-first + contract-test discipline | Yes | extended to FRESH contracts |
| Shared types | LOCKED set | AuditEvent v2, CapabilityToken, GuardianConsent, authz types, persona envelopes |
| Persona/Orchestrator/Government/CapBAC/Guardian/Authz/X-domain-audit contracts | — | C11–C17 |

## §8 — Cross-References
Depends on: ADR-P002 (authz/CapBAC), ADR-P003 (coordination/persona template), ADR-P001 (govt),
R21/R22 (data + RLS). Feeds: R12–R20 (contract bodies), R26 (consent), R27 (audit/govt).

## §9 — Open Flags
- C11 persona envelope diverges per domain only in inputs; the response envelope is fixed by the C2/ADR-P003 template — pinned when each persona spec is authored.
- C14 token format is a Phase-2 crypto choice; the mint/verify seam and scope claims are fixed now.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance (C1 Student API). `payments` contract VOID (D6). `profile` reduced to the thin institutional shape — B2C self-onboarding fields (`email`/`onboarding_completed`/`onboarding_data`/profile-quiz) excluded from the contract (D2). `enrollment` confirmed institutional rostering (B2C `pending_payment` void). `certificate` retained as institution-issued completion record (D4 fork-B). C2–C17 + G1–G3 unaffected. Patch-bump (Authoring-Protocol §8); this rules the contract the edu-os-api profile/payment conformance executes against. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial Edu OS contract registry. BUILT Academy surface absorbed (C1–C10 + G1–G3) with OpenAPI-first change discipline; FRESH contracts C11 (persona invocation template), C12 (orchestrator coordination), C13 (government aggregate), C14 (capability token), C15 (guardian & consent), C16 (authz admin), C17 (cross-domain hash-chained audit); shared-type expansion (AuditEvent v2, CapabilityToken, GuardianConsent, authz + persona envelopes); contract→spec map routing bodies to R12–R20/R26/R27. | Founder (AG) — drafted with Chief Product Architect |
