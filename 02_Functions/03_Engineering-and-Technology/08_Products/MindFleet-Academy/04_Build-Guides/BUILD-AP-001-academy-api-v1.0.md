---
title: "BUILD-AP-001 — Academy API (academy-api) Build Guide"
type: build-guide
status: living
version: v1.0
last_updated: 2026-06-04
owner: "Anand Ganesan"
classification: internal
agent_scope: internal-exclude
related:
  - "[[SPEC-AP-001-Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[SPEC-AE-001-Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[ADR-P-005-Assessment-Integrity-Model-v1.0]]"
  - "[[SPEC-DM-001-Academy-Platform-Data-Model-v1.2]]"
  - "[[SPEC-PL-001-Academy-Platform-Spec-v1.0]]"
  - "[[ADR-P-006-API-Contract-Discipline-v1.0]]"
  - "[[BUILD-TU-001-academy-tutor-v1.0]]"
  - "[[BUILD-PL-001-academy-platform-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/04_Build-Guides/BUILD-AP-001-academy-api-v1.0.md"
tags:
persona_routing:
  - ctopod
  - masterpod
  - pmopod
  - build-guide
  - academy-api
  - backend
  - rest-api
  - governance
  - multi-tenant


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# BUILD-AP-001 — Academy API (academy-api) Build Guide

## §0 Quick-Start

> **PROPOSED ITEMS** — Cells marked `[PROPOSED — team confirm]` are engineering
> choices not yet locked by the platform spec. Nothing in this guide invents
> architecture decisions; all locked items cite their source. The team
> resolves PROPOSED items before the relevant epic starts.

### Directory Tree

```
academy-api/
├── src/
│   ├── middleware/
│   │   ├── auth.ts            # C9 — JWT verification + tenant resolution
│   │   └── rls.ts             # C9 — RLS context injection (set_config)
│   ├── routes/
│   │   ├── onboarding.ts      # /v1/users/*
│   │   ├── enrollment.ts      # /v1/enrollments/*
│   │   ├── payments.ts        # /v1/payments/*
│   │   ├── curriculum.ts      # /v1/curriculum/*
│   │   ├── progress.ts        # /v1/progress/*
│   │   ├── assessment.ts      # C1 relay → AE  (SPEC-AE-001 §4, §5)
│   │   ├── certificates.ts    # AE-D3 cert issuance (SPEC-AE-001 §6)
│   │   ├── escalation.ts      # C7 receive / G3 state machine
│   │   ├── gamification.ts    # /v1/gamification/*
│   │   └── tutor.ts           # C2 relay — POST /v1/tutor/turn
│   ├── services/
│   │   ├── jwt-mint.ts        # G1 scoped-JWT (TTL 5 min, retrieval-read-only)
│   │   ├── audit.ts           # G2 hard-stop audit write
│   │   └── escalation-sm.ts   # G3 state machine (open→assigned→resolved→reopened)
│   ├── contracts/             # Generated types from openapi.yaml (post PL-D4)
│   └── index.ts
├── openapi.yaml               # Contract source — PL-E5-S1 upstream dependency
├── supabase/
│   └── migrations/            # DB migrations — SPEC-DM-001 v1.2 §7
└── package.json
```

> **Grounding note:** Directory tree reflects SPEC-AP-001 §3 Endpoint Surface
> and §4 Runtime Flows. Layout is PROPOSED; team may restructure. The service
> boundaries (auth middleware, G1 mint, G2 audit) are locked.

### Tech Stack (pinned)

| Component | Version / Value | Locked? | Source |
|---|---|---|---|
| Runtime | Node.js / TypeScript | [PROPOSED — team confirm] | SPEC-AP-001 §1 Scope & Placement |
| HTTP framework | [PROPOSED — Hono or Fastify; team confirm] | No | SPEC-AP-001 §1 Scope & Placement |
| Auth | Supabase Auth (RS256 JWT) | Yes — JWT issuer locked | SPEC-AP-001 §4 Auth/Tenant Enforcement (C9) |
| JWT signing library | [PROPOSED — team confirm] | No | SPEC-AP-001 §4 Scoped-JWT Mint (G1) |
| OpenAPI type generation | openapi-typescript (PL-D4, reversible) | No | ADR P-006 AP6.2; SPEC-PL-001 §4 |
| Supabase client | [PROPOSED — team confirm] | No | SPEC-DM-001 v1.2 §3 |
| Assessment Engine | academy-assessment (service boundary) | Yes — server-side scoring | SPEC-AE-001 §4 Formative Path; AE-D1 |
| Tutor relay target | academy-tutor via C2 contract | Yes | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2) |
| Audit persistence | Supabase Postgres (PL-E7-S1 substrate) | Yes — G2 hard-stop | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2) |
| Observability | Langfuse (C4 co-emit) | Yes | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2) |

### Bootstrap

1. Confirm `openapi.yaml` from PL-E5-S1 is published before consuming types (PL-D4 unblocks codegen).
2. Apply DB migrations from SPEC-DM-001 v1.2 §7 before any endpoint test.
3. Wire C9 middleware before all routes — no route is reachable without it.
4. Implement G2 audit write (AP-E5) before wiring any tutor relay call — hard-stop is non-negotiable.
5. G1 JWT mint (AP-E2) must be deployed before academy-tutor can be integration-tested.

---

## §1 Intent

Build the `academy-api` REST backend that serves all client surfaces (academy-frontend, and future mobile). Its responsibilities:

- Enforce multi-tenant isolation on every request via C9 auth middleware (RLS context injection, JWT validation).
- Mint short-lived scoped JWTs (G1) for each tutor turn, consumed by `academy-tutor`.
- Relay tutor requests (C2) and co-emit immutable audit records (G2 / C4) before returning any response.
- Integrate the assessment engine (C1) for formative and summative assessment delivery.
- Accept C7 escalation emits from `academy-tutor` and drive the G3 escalation state machine.
- Serve the full CRUD endpoint surface defined in SPEC-AP-001 §3 Endpoint Surface.

Source of truth: SPEC-AP-001 v1.0. All decisions in this guide derive from that spec or are explicitly flagged PROPOSED.

---

## §2 Scope

Eight epics cover the `academy-api` build. The scope table below maps each epic to its governing source.

| Epic | Name | Source |
|---|---|---|
| AP-E1 | Foundation & C9 Auth Middleware | SPEC-AP-001 §4 Auth/Tenant Enforcement (C9) |
| AP-E2 | G1 Scoped-JWT Mint | SPEC-AP-001 §4 Scoped-JWT Mint (G1) |
| AP-E3 | Core CRUD APIs | SPEC-AP-001 §3 Endpoint Surface (Onboarding, Enrollment, Curriculum, Progress & Mastery, Gamification) |
| AP-E4 | Assessment Engine Integration (C1) | SPEC-AE-001 §4 Formative Path; §5 Summative Path; §6 Certificate Issuance; §7 Finalised C1 Assessment Endpoint Bodies; ADR P-005 Decision |
| AP-E5 | Tutor Invocation Relay (C2 / G2 / C4) | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2) |
| AP-E6 | Escalation Queue (G3 / C7) | SPEC-AP-001 §4 Escalation Queue (G3); §3 Escalation (C7 / G3) |
| AP-E7 | Payments & Certificate Issuance | SPEC-AP-001 §4 Payment Verification; SPEC-AE-001 §6 Certificate Issuance (Program-Tiered, AE-D3) |
| AP-E8 | Observability, Hardening & Launch | SPEC-AP-001 §6 Failure Modes & Guards; ADR P-006 AP6.4 |

Detailed story breakdown: [[PMO-academy-api-v1.0]]

---

## §3 Non-Goals

The following are explicitly out of scope for `academy-api`:

- Assessment scoring logic — owned by `academy-assessment` service (SPEC-AE-001).
- Vector embedding, indexing, or retrieval — owned by `academy-tutor` (SPEC-TU-001 §4 G1 JWT Consumption + C3 Invocation).
- Frontend rendering or UI — owned by `academy-frontend` (BUILD-FE-001).
- Infrastructure provisioning, CI/CD pipelines — owned by `academy-infra` (BUILD-IN-001).
- Curriculum content authoring — owned by ops / `02_MindFleet-Academy`.
- The tutor's 5-stage governance cycle — implemented in `academy-tutor` (SPEC-TU-001 §3).

---

## §4 Architecture

### 4.1 Runtime Model

`academy-api` is a stateless HTTP service. All state is persisted in Supabase Postgres. Multi-tenancy is enforced via Postgres RLS — every request sets `app.tenant_id` and `app.user_id` via `set_config` before any query executes (C9 contract, SPEC-AP-001 §4 Auth/Tenant Enforcement (C9)).

The service holds no in-memory session state. JWTs are RS256-signed by Supabase Auth; the G1 scoped-JWT is independently signed by `academy-api` with a short TTL (5 min) and passed to `academy-tutor` per turn.

### 4.2 Endpoint Surface

Full endpoint surface per SPEC-AP-001 §3 Endpoint Surface:

| Group | Key Endpoints | Notes |
|---|---|---|
| Onboarding & Profile | `/v1/users/*` | User registration, profile read/update |
| Enrollment | `/v1/enrollments/*` | Program enrollment, cohort placement |
| Payments | `/v1/payments/*` | Payment verification (§4 Payment Verification flow) |
| Curriculum | `/v1/curriculum/*` | Module / chapter read (RLS-gated) |
| Progress & Mastery | `/v1/progress/*` | Per-student mastery state; attempts append-only (AE-D2) |
| Assessment | `/v1/assessments/*` | C1 relay to AE; delivery strips correct_option (AE-D5) |
| Certificates | `/v1/certificates/*` | Program-tiered cert issuance (AE-D3) |
| Escalation | `/v1/escalations/*` | C7 receive from tutor; G3 state machine |
| Gamification | `/v1/gamification/*` | Badges, streaks, leaderboards |
| Tutor relay | `POST /v1/tutor/turn` | C2 relay entry point |

### 4.3 Runtime Flows

#### Auth/Tenant Enforcement (C9)
Every inbound request passes through C9 middleware before any route handler executes. Flow:
1. Verify RS256 JWT (Supabase Auth issuer).
2. Extract `tenant_id` and `auth.uid()` from claims.
3. Inject via `set_config('app.tenant_id', ...)` and `set_config('app.user_id', ...)`.
4. RLS policies on every Postgres table enforce isolation automatically.

No route bypasses C9. Source: SPEC-AP-001 §4 Auth/Tenant Enforcement (C9).

#### Scoped-JWT Mint (G1)
Called at the start of each tutor turn before C2 relay. The minted JWT:
- TTL: 5 minutes.
- Scope claim: `retrieval-read-only`.
- Claims: `tenant_id`, `auth.uid()`.
- Consumed exclusively by `academy-tutor` (see BUILD-TU-001 §4.3).

Mint failure → HTTP 500; no tutor response is returned. Source: SPEC-AP-001 §4 Scoped-JWT Mint (G1).

#### Tutor Invocation + Audit (C2 / C4 / G2)
Sequence on `POST /v1/tutor/turn`:
1. Mint G1 JWT (above).
2. Forward request to `academy-tutor` via C2 contract with G1 JWT in header.
3. Receive tutor response.
4. **Before returning response:** write audit record to `audit_log` table in its own committed transaction (G2 hard-stop). Failure here → 500, Founder alert, no response surfaced.
5. Co-emit C4 trace to Langfuse.
6. Return response to client.

Source: SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2); AGF Rule 1 (immutable audit log hard stop).

#### Escalation Queue (G3)
`academy-tutor` emits C7 fire-and-forget to `academy-api`'s escalation endpoint. On receipt:
1. Create escalation record (state: `open`).
2. Drive G3 state machine: open → assigned → resolved → reopened.
3. 24-hour SLA; breach triggers Founder alert.
4. Student response is never blocked by C7 (fire-and-forget on tutor side).

Source: SPEC-AP-001 §4 Escalation Queue (G3).

#### Payment Verification
Payment provider webhook confirms payment → `academy-api` unlocks enrollment. Source: SPEC-AP-001 §4 Payment Verification. Provider integration is PROPOSED — team confirm.

### 4.4 Test Lanes

| Lane | Coverage | Blocker |
|---|---|---|
| Unit | G1 JWT mint (TTL, scope, claims, expiry); G2 hard-stop trigger; G3 state machine transitions | AP-E2, AP-E5, AP-E6 |
| Integration | C9 enforcement end-to-end; C1 AE relay (formative + summative); C2 tutor relay; C7 escalation receive | AP-E1, AP-E4, AP-E5, AP-E6 |
| Contract | OpenAPI validator against SPEC-AE-001 §7 Finalised C1 Assessment Endpoint Bodies | ADR P-006 AP6.4; PL-E5-S1 upstream |
| E2E | Full turn: auth → G1 mint → C2 relay → G2 audit write → C4 emit → response | AP-E1–AP-E5 complete |

---

## §5 Interfaces

Contract Registry references for `academy-api`. All contract headings are exact; never assume numeric IDs absent the registry.

| Contract | Direction | Heading in Registry | Counterpart |
|---|---|---|---|
| C1 | API ↔ Assessment Engine | C1 — Assessment Endpoint Contract | academy-assessment |
| C2 | API → Tutor | C2 — Tutor Turn Contract | academy-tutor (BUILD-TU-001) |
| C4 | API → Langfuse | C4 — Audit Trace Contract | Langfuse (PL-E7-S3) |
| C7 | Tutor → API | C7 — Escalation Emit Contract | academy-tutor (TU-E7) |
| C8 | Shared types | C8 — Shared Type Contract | openapi.yaml (PL-E5-S1) |
| C9 | API middleware | C9 — Auth/Tenant Contract | All clients |
| G1 | API → Tutor (per turn) | G1 — Scoped-JWT Governance Rule | academy-tutor (TU-E3) |
| G2 | API (audit) | G2 — Audit-Before-Respond Rule | PL-E7-S1 substrate |
| G3 | API (escalation SM) | G3 — Escalation State Machine Rule | Escalation ops |

Cross-repo dependencies:
- **PL-E5-S1** — openapi.yaml skeleton with C8 shared types. AP-E3 onwards consumes generated types.
- **PL-E7-S1** — audit_log immutability substrate. AP-E5-S2 (G2) is blocked until PL-E7-S1 is complete.
- **PL-E7-S2** — system_errors table + Founder alert. AP-E8-S1 wires to this.
- **TU-E3** — `academy-tutor` G1 JWT consumption. AP-E2-S3 integration test requires TU-E3 deployed.
- **TU-E7** — C7 escalation emit from tutor. AP-E6-S2 integration requires TU-E7 deployed.

---

## §6 Failure Modes

| Failure | Trigger | Behaviour | Source |
|---|---|---|---|
| C9 auth bypass attempt | Invalid or missing JWT | 401; no RLS context set; no query executes | SPEC-AP-001 §6 Failure Modes & Guards |
| G2 audit commit failure | DB write error before response | Hard stop; 500 returned; Founder alert (PL-E7-S2); no response surfaced | SPEC-AP-001 §4 Tutor Invocation + Audit (C2 / C4 / G2); AGF Rule 1 |
| G1 JWT mint failure | Signing key unavailable | 500; tutor call aborted; no partial state | SPEC-AP-001 §4 Scoped-JWT Mint (G1) |
| AE downstream unavailable | academy-assessment unresponsive | 503; no attempt record created; retry policy PROPOSED | SPEC-AE-001 §8 Failure Modes & Guards |
| C7 queue full / tutor emit bounce | Escalation endpoint unavailable | Tutor: fire-and-forget bounded retry (TU-D3); student response still returned | SPEC-TU-001 §8 C7 Escalation Emit — TU-D3 |
| G3 SLA breach (24 h) | Escalation unresolved >24 h | Founder alert; record stays open | SPEC-AP-001 §4 Escalation Queue (G3) |
| RLS misconfiguration | set_config missing | Query returns empty set; no data leak | SPEC-DM-001 v1.2 §4 |

---

## §7 Performance Budget

Targets are Phase-1 guidance. Instrument via Langfuse C4 traces.

| Endpoint class | p95 target | Notes |
|---|---|---|
| CRUD endpoints (GET) | ≤ 150 ms | RLS overhead included |
| CRUD endpoints (POST/PATCH) | ≤ 200 ms | Single-row writes |
| C1 assessment relay | ≤ AE service SLA + 20 ms overhead | AE SLA [PROPOSED — team set] |
| C2 tutor relay | ≤ tutor service SLA + 50 ms overhead | Includes G1 mint + G2 write |
| G1 JWT mint | ≤ 10 ms | Synchronous, in-process |
| G2 audit write | ≤ 20 ms | Committed before response; hard-stop on timeout |

---

## §8 Security and RLS

Per SPEC-AP-001 §4 Auth/Tenant Enforcement (C9) and SPEC-DM-001 v1.2 §4:

- **No service-role bypass** in production read paths. Service role is for migrations only.
- **C9 is non-negotiable** — every route, no exceptions.
- **G1 TTL enforcement** — tutor must reject expired G1 JWTs. API does not extend TTL mid-turn.
- **Escalation data isolation** — G3 records are RLS-gated by tenant_id; cross-tenant reads impossible.
- **AE-D5 delivery stripping** — `correct_option` and `canonical_answer` never leave `academy-api` in delivery responses (enforced at API layer, not AE). Source: SPEC-AE-001 §9 Out of Scope / Forward Refs; AE-D5.
- **Rate limiting** — [PROPOSED — team confirm] per tenant per endpoint class.

---

## §9 Observability

| Signal | Mechanism | Owner Epic |
|---|---|---|
| Immutable audit log | `audit_log` table (PL-E7-S1 substrate) | AP-E5 |
| System errors + Founder alert | `system_errors` table (PL-E7-S2 substrate) | AP-E8 |
| Per-turn trace | Langfuse C4 co-emit | AP-E5 |
| G3 state transitions | `escalations` table event log | AP-E6 |
| G1 mint latency | Langfuse span within C4 trace | AP-E2 |
| OpenAPI conformance | CI contract-conformance lane (ADR P-006 AP6.4) | AP-E8 |

---

## §10 Test Strategy

| Epic | Test type | What it proves |
|---|---|---|
| AP-E1 | Integration | C9: unauthenticated request → 401; valid JWT → RLS context set |
| AP-E2 | Unit | G1 mint: correct TTL (5 min), scope=retrieval-read-only, correct claims; expired token rejected |
| AP-E2 | Integration | G1 ↔ TU-E3: tutor accepts minted JWT; rejects expired JWT |
| AP-E3 | Integration | CRUD endpoints: RLS isolation (tenant A cannot read tenant B records) |
| AP-E4 | Contract | C1 bodies conform to SPEC-AE-001 §7 Finalised C1 Assessment Endpoint Bodies |
| AP-E4 | Integration | AE-D5: delivery response contains no correct_option, no canonical_answer |
| AP-E4 | Integration | ADR P-005 Decision: AI-in-capstone flag round-trip |
| AP-E5 | Unit | G2: audit commit failure → 500, no response surfaced |
| AP-E5 | Integration | Full turn: G1 mint → C2 relay → G2 write → C4 emit → response |
| AP-E6 | Unit | G3 state machine: all valid transitions; invalid transitions → error |
| AP-E6 | Integration | C7 ↔ TU-E7: tutor emits C7, API creates escalation record |
| AP-E8 | Contract | OpenAPI validator passes against published openapi.yaml (PL-E5-S1) |

---

## §11 Definition of Done

| Epic | Done when |
|---|---|
| AP-E1 | C9 middleware deployed; all routes return 401 without valid JWT; RLS context injected on every authed request; integration test green |
| AP-E2 | G1 mint service live; JWT carries correct TTL, scope, claims; unit tests green; TU-E3 integration test green |
| AP-E3 | All 5 CRUD endpoint groups deployed; RLS isolation test green; OpenAPI types consumed from PL-E5-S1 |
| AP-E4 | Formative + summative + certificate endpoints live; AE-D5 stripping verified; C1 contract conformance test green; ADR P-005 AI-disclosure flag wired |
| AP-E5 | C2 relay live; G2 hard-stop tested (failure path); C4 Langfuse emit confirmed; full-turn E2E green |
| AP-E6 | G3 state machine deployed; C7 receive from tutor live; 24-h SLA alert wired; integration test green |
| AP-E7 | Payment verification flow live; certificate endpoint live; program-tiered issuance (AE-D3) verified |
| AP-E8 | system_errors wired; OpenAPI CI lane green; rate limiting PROPOSED resolved and implemented; AP-053 Bedrock DPA cleared before `academy-api` routes live student traffic through the tutor relay (AP-E5) — synthetic/test data permitted pre-DPA (ADR P-001 FIX-3); launch checklist signed |

---

## Open Items

| ID | Description | Blocker | Owner |
|---|---|---|---|
| AP-OPEN-001 | HTTP framework selection (Hono vs Fastify) | AP-E1-S1 | Mano |
| AP-OPEN-002 | Payment provider integration (webhook format, retry) | AP-E7-S2 | [PROPOSED — team assign] |
| AP-OPEN-003 | C1 relay: direct service call vs. internal API | AP-E4-S1 | Mano |
| AP-OPEN-004 | AE service SLA (p95 target for formative path) | AP-E7 perf budget | [PROPOSED — team set] |
| AP-OPEN-005 | Rate-limiting strategy (per-tenant, per-endpoint class) | AP-E8-S3 | [PROPOSED — team confirm] |
| AP-OPEN-006 | AP-053 Bedrock DPA — confirm clearance before `academy-api` serves live student traffic triggering tutor→Bedrock calls (AP-E5); summative capstone is human-graded Phase-1 and NOT gated; synthetic/test data permitted pre-DPA (ADR P-001 FIX-3); cross-ref TU-E8-S5 | AP-E8-S4 | Anand |

---

## CHANGELOG

| Version | Date | Author | Change |
|---|---|---|---|
| v1.0 | 2026-06-04 | Build-governance engine | Initial draft — all 8 epics, §0–§11, full citation set; AP-053 launch gate relocated from summative capstone to tutor live-traffic path + api relay launch (AP-E5 / AP-E8-S4); synthetic-pre-DPA noted |
