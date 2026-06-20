---
title: "Edu OS — Master Orchestrator (SPEC-P010)"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-8-Layer-Mapping-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-SPEC-P004-Gamification-Viva-Capstone-Anti-Piracy-v0.1]]"
  - "[[Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1]]"
  - "[[Edu-OS-SPEC-P006-Faculty-Operations-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P007-Institutional-Compliance-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P008-Management-Decision-Intelligence-v0.1]]"
  - "[[Edu-OS-SPEC-P009-Admissions-and-Student-Lifecycle-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P010-Master-Orchestrator-v0.1.md
tags: [edu-os, spec, orchestrator, coordination, layer-7, routing, dispatch]
---

# Edu OS — Master Orchestrator (SPEC-P010)

> The coordination plane at Layer 7 — instantiation of ADR-P003 D-1 (orchestrator-worker pattern).
> Routes persona invocations deterministically, manages capability tokens, dispatches evaluator-seam
> background tasks for P3/P4, enforces scope isolation and the fail-closed invariant, and publishes
> the C12 coordination contract. **Not a persona vertical** — the Orchestrator coordinates across
> personas without owning any domain.

## §1 — Scope & Placement
The Master Orchestrator lives at Layer 7 (Coordination) of the 8-layer architecture
([[Edu-OS-8-Layer-Mapping-v0.1]]) and instantiates ADR-P003 decisions D-1 through D-9. It is not a
vertical domain persona — it is the cross-cutting coordination service that routes invocations to
P1–P5, manages capability-token issuance for each worker, and enforces the deterministic-routing
invariant (D-2). MVP co-located in the `tutor` layer-repo behind a hard module boundary (D-6, D-7);
in a dedicated Layer-7 service in Phase 2 (non-breaking). Never in the per-student tutor turn path
(D-8).

## §2 — Component Model
The Orchestrator comprises four internal components, each with a distinct CapBAC scope:

**2.1 Router** — determines target persona from the invocation intent and request envelope.
Deterministic: intent→persona mapping is governed by a static routing table (config-file, not model).
No free-form routing. Routing decisions are logged to the append-only audit before dispatch.

**2.2 Token Manager** — issues the per-worker CapBAC capability token scoped to the target persona's
permitted actions (ADR-P002). The Orchestrator's own token (D-3) has broader scope than any
individual worker; least-privilege per worker. Token TTL-bound; refreshed per invocation.

**2.3 Dispatch** — forwards the invocation to the target persona's governed-inference runtime
(5-stage governed cycle per R10). For synchronous personas (P1, P2, P5): await-response with
timeout. For evaluator-seam personas (P3/P4, §5): background dispatch with callback.

**2.4 Conflict-Resolution** — handles the case where P3 (Compliance) and P4 (Management) produce
conflicting outputs. Deterministic priority: if compliance flags a violation, the compliance
determination prevails and management output is suppressed pending escalation. Human-escalable for
non-deterministic conflicts. Every conflict resolution is logged to the append-only audit.

## §3 — C12 Coordination Contract
The C12 contract defines the request/response envelope between the Orchestrator and each persona.

**Request envelope:**
- `invocation_id` — UUIDv7, logged to audit before dispatch.
- `target_persona` — enumerated {P1, P2, P3, P4, P5}.
- `intent` — structured intent key from the static routing table.
- `payload` — persona-specific input, shaped by the persona's D-4 contract (ADR-P003 §Decision D-4).
- `capability_token` — CapBAC token issued by Token Manager for this invocation.
- `trace_id` — propagation ID for observability.
- `ttl_ms` — maximum wall-clock time before fail-closed.

**Response envelope:**
- `invocation_id` — echoes the request (for audit correlation).
- `status` — {success, fail, abstain, escalate}.
- `result` — persona output, shaped per the persona's output grain (D-4 §3.8).
- `evaluator_result` — present only for P3/P4 background seams (evaluator-optimizer output).
- `audit_ref` — pointer to the append-only audit record for this invocation.
- `error` — structured error if status ≠ success.

## §4 — Per-Persona Invocation Contracts
Each persona registers its invocation contract with the Orchestrator's static routing table:

| Persona | Intent Key | Sync/Async | Max TTL | Evaluator Seam |
|---|---|---|---|---|
| P1 (Assessment & Remediation) | `assess` | Sync | 30s | None |
| P2 (Faculty Operations) | `faculty-intel` | Sync | 15s | None |
| P3 (Compliance Intelligence) | `compliance-check` | Async | 60s | D-5 (mandatory) |
| P4 (Management Decision) | `management-synth` | Async | 60s | D-5 (mandatory) |
| P5 (Admissions & Lifecycle) | `lifecycle-intel` | Sync | 20s | None (by design, R19 §5) |

Synchronous personas block the Orchestrator's dispatch; async personas are dispatched in the
background and the Orchestrator pools results via callback or poll. The evaluator seam runs as a
second async stage after the persona's primary response (D-5 MVP-stub: pass-through with logging).

## §5 — Evaluator Seam Dispatch
For P3 and P4, the Orchestrator dispatches a second inference step (the D-5 evaluator) after the
primary persona response. MVPs: pass-through evaluator that logs the persona output and returns it
unchanged. Phase 2: rules-based or model-based verification against compliance thresholds (P3) and
decision quality checks (P4).

The evaluator outcome is appended to the response envelope (`evaluator_result`). If the evaluator
flags a violation for P3, the Orchestrator invokes the conflict-resolution component (§2.4) to
suppress the output and escalate. The evaluator invocation carries its own audit trail linked to
the parent `invocation_id`.

## §6 — Error Handling & Resilience
**6.1 Fail-closed.** If any persona invocation times out (TTL expiry), errors, or returns an
unparseable response, the Orchestrator closes in the safe state: the response to the requesting
principal is `{status: abstain, reason: "invocation failed — escalation routed"}`. No partial
output is released.

**6.2 Circuit breaker.** Per-persona error rate tracked; after N consecutive failures (configurable,
default 5 in 60s), the Orchestrator stops dispatching to that persona and escalates to the
operations team. Circuit resets automatically after a cooldown period (default 300s) or on manual
override.

**6.3 Human escalation.** Non-deterministic conflicts, evaluator-flagged compliance violations, and
circuit-breaker trigger events are routed to the human escalation queue. Escalation is always to a
qualified role (ADR-P002): P3 escalates to compliance officer; P4 to management; circuit triggers
to operations. Escalation actions are append-only-audited.

## §7 — Scope-Isolation Invariant (D-7)
The Orchestrator's co-location in the `tutor` layer-repo (MVP, D-6) must not widen the Tutor's scope
nor narrow the Orchestrator's. Verified at build time by:
- **Module boundary**: a hard internal module boundary (`orchestrator/` directory, no cross-import
  with `tutor/` at the dependency-injection level).
- **Separate CapBAC token**: the Orchestrator carries its own token (D-3); the Tutor never inherits
  it.
- **Test gate**: a CI gate that fails if the Tutor module imports any Orchestrator-internal symbol
  or vice versa beyond the contract header.
If in-process isolation cannot be proven, the Orchestrator splits to a dedicated Layer-7 service
from day one (D-7 fallback).

## §8 — Request/Response Shapes (Spec-Grain)
DDL-level schema deferred to R29, with the Orchestrator's dialect published in the Contract Registry
([[Edu-OS-Contract-Registry-v0.1]]). Spec-grain shapes:

```
OrchestratorRequest {
  invocation_id: uuid
  target_persona: enum(P1|P2|P3|P4|P5)
  intent: string         // from static routing table
  payload: json           // persona-specific per D-4
  capability_token: jwt
  trace_id: uuid
  ttl_ms: integer
}

OrchestratorResponse {
  invocation_id: uuid
  status: enum(success|fail|abstain|escalate)
  result: json|null
  evaluator_result: json|null  // present for P3/P4 only
  audit_ref: string
  error: {
    code: string
    message: string
    details: json|null
  } | null
}
```

## §9 — Open Flags
- Evaluator seam implementation (rules vs model-based) → Phase-2 decision, TBD.
- Conflict-resolution priority rules for P3-vs-P4 disagreements — specified at spec grain here
  (§2.4); further detail (e.g. per-regulation escalation matrix) → R27.
- R29 schema & migration detail for `orchestration_log` and `evaluator_results` tables.
- Circuit-breaker thresholds per persona to be tuned post-MVP; defaults recorded here (§6.2).
- Co-location isolation proof (D-7) → tested in CI; fallback decision gated on proof failure.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Master Orchestrator spec. Four-component model (Router, Token Manager, Dispatch, Conflict-Resolution). C12 coordination contract (request/response envelope). Per-persona invocation routing table (sync/async). Evaluator seam dispatch for P3/P4. Fail-closed, circuit breaker, human escalation. Scope-isolation invariant (D-7) with CI-gate verification. Spec-grain request/response shapes. Closes tier-7 persona spec set (P1–P5 + Orchestrator). | Founder (AG) — with Chief Product Architect |
