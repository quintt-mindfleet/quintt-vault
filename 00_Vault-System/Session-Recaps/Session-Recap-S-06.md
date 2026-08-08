---
type: session-recap
status: locked
version: v1.0
session_id: S-06
stage: 3 (Development)
phase: Phase-0 — T-0.6 CI Gate
date: 2026-06-23
heads: { platform: 71815f2, api: 89d6d49, tutor: 9844c21, infra: f9d2c5d, vault: a79794a }
---

# S-06 — Phase-0 / T-0.6 CI Gate

## RESUME-HERE
Phase-0 / W2. Lead grant (migration 0012, chunks ingestion) DONE + proven.
NEXT (5 steps to close T-0.6): (1) audit_log/audit_logs name-mismatch read + tenants
setup-assert test fix + RLS green local; (2) per-repo orchestrator (build->test-gate->
deploy->health->rollback); (3) 4 compliance assertions (RLS live + 3 armed-pending);
(4) RAGAS >=0.90 tutor; (5) hosted ap-south-1 run (RLS + integration MUST pass, Option-A close).

## DONE
- Operating-model ratification -> memory #17 (authority boundary) + #18 (deploy/residency). PART A/B rewritten.
- Render-residency finding: no India region; demo(synthetic)/prod(India) = config-not-rebuild. OPEN: AG optics call (Singapore demo).
- W1a platform 5451f5c; W1b tutor 0bdb3da/35da1de/ceb6a58; W1c api d209cda; W1d platform 802840f + api 6d0333f/89d6d49 + tutor 9844c21 (uniform typecheck+ci; Option-A DB-gating, gate-flip proven both directions).
- W2 LEAD: migration 0012 chunks grant 71815f2 (proven: 42501 clears, tenant-isolation subtests execute).
- Registers: R36 v0.4 (e03f160), R33 v1.6 (a79794a — T-0.6 planned->in-progress; T-0.2/0.3/0.4 stale cells corrected; NO DONE flips).

## CARRY
- W2 residual: audit_log name-mismatch (AuditRepository.ts plural vs migration singular — NOT appended to 0012); tenants setup-assert.
- T-1.4 (JWT fallback, jwt tests, DEFAULT_TENANT_ID); T-2.7 (grounding tests, real retrieval — tutor retrieval MOCK); T-5.1 (cloud-cert, 6 raw-env, 40 eslint, .DS_Store).
- VAULT at W2 gate: AGENTS.md silent-skip override + audit_log finding.

## KEY DECISIONS
- Option A DB-gating: skip-LOUD = gate-incomplete; hosted run MUST pass to close. AGENTS.md silent-skip deliberately overridden for governance tests.
- Migration posture: zero data-table GRANTs by design (RLS-governed). 0012 = the ONE documented exception (chunks ingestion). Broad/DELETE/audit_log grants REJECTED.
- Conditional SSL (db.ts) local->false / cloud->rejectUnauthorized:false (cloud-cert -> T-5.1).

## R33
No row flips. Phase-0 rows flip together at the gate (orchestrator green + hosted pass), one VAULT packet.
