---
title: "Session Recap — S-08 — Phase-0: T-0.6 step 2b (orchestrator deploy/health/rollback) + step 3 (RLS-causal isolation: grant-posture rebuild) + hosted grant convergence"
type: session-recap
session_id: S-08
status: locked
version: v1.0
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal
supersedes: none
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"   # R33 — plan (untouched this window)
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"          # R36 — provenance (promotes at the Phase-0 gate)
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"  # R27 — audit chokepoint (0013)
  - "[[Session-Recap-S-07]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-08.md
tags: [session-recap, edu-os, stage-3, phase-0, t-0.6, orchestrator, rls-causal, grant-posture, security-definer, hosted-convergence, false-green]
heads: { platform: 801110b, api: 89d6d49, tutor: 9844c21, infra: bae6b85, vault: a79794a, frontend: 6ca2048 }
---

# S-08 — Phase-0 / T-0.6 step 2b + step 3 + hosted grant convergence

> Per-window operative payload. R33 owns plan/status (rows flip at phase gates only). R36 owns
> build-provenance (promotes at the gate). This recap owns the live ledger + root-causes +
> decisions + resume pointer for THIS window only.

## 1. RESUME-HERE
- **State:** Phase-0 / T-0.6 ~75%. Plan mode. Clean close at the step-3-complete + hosted-posture-
  converged seam. 2b + full step 3 done; hosted Mumbai grant posture corrected non-destructively.
- **HEADs:** platform `801110b` (98d0884→7826295 3-i→aa9ffcf 3-ii→801110b 3-iii+0016) ·
  infra `bae6b85` (ac8cb04→bae6b85 2b) · api `89d6d49` (untouched) · tutor `9844c21` (untouched) ·
  frontend `6ca2048` (genesis) · vault `a79794a` (pre-this-recap-push). Code repos LOCAL only, no remotes.
- **NEXT (T-0.6 close, ordered):**
  - **step 4** — tutor RAGAS gate authored harness-wired + ARMED-PENDING (NOT a live >=0.90 vs mock
    retrieval; real retrieval is T-2.7).
  - **step 5 (GATE-CLOSER)** — hosted ap-south-1 run. Folds in **Phase-B destructive RLS suite run**
    (from-zero migrate.ts rebuild + full rls.test.ts against hosted) — GATED on founder synthetic-only
    confirm for `qniqpsjebxeiahpgswcn`. RLS + integration MUST pass (Option-A close).
- **Phase-0 gate:** NOT closed. Closes when full orchestrator green + hosted pass. At the gate, ONE
  VAULT packet flips all Phase-0 rows (T-0.0..T-0.6) to done + promotes the R36 Phase-0 segment.
- **Tutor health micro-task (carry):** tutor `/v1/health` reported DOWN against a live proxy during
  2b probe — proxy `/health` (all-models) likely auth-gated or a model not entitled. Resolve before
  step-5 (health must be green under --live). tutor-lane, Brain-owned.

## 2. Completed-action ledger (R33 rows flip at the gate, not here)
| Task/step | Done | Commit |
|---|---|---|
| T-0.6 step2b — orchestrator | deploy.sh (dry-run build+tag→deploy-state pointer; --live loud-aborts→step5), health.sh (per-service map: litellm /health/liveliness, api /health=ok, tutor /v1/health=UP, platform n/a), rollback.sh (current↔previous involution), orchestrate.sh (ci→deploy→health + --selftest-rollback). Rollback B→A→B proven. §4 health-path resolved: external liveness probe ≠ tutor-internal all-models healthCheck (distinct-by-design) | infra `bae6b85` |
| T-0.6 step3-i — migrate.ts grant strip | removed post-migration GRANT ALL + ALTER DEFAULT PRIVILEGES to authenticated/anon; schema grants→USAGE only. Migrations = single grant SSoT. Closes anon-DML-incl-TRUNCATE hole at apply path. Proven: client roles 0 DML; service_role retains 0012/0014 | platform `7826295` |
| T-0.6 step3-ii — migration 0015 | is_admin/is_trainer/is_student→SECURITY DEFINER+pinned search_path (users ungranted to authenticated; no staff-directory leak, no RLS recursion); JWT-claim readers stay INVOKER. anon REVOKE ALL (22 tables). authenticated minimal matrix: SELECT×18, INSERT×7, UPDATE×1. Proven: helpers + grant table == intended matrix cell-for-cell; anon zero; no DELETE | platform `aa9ffcf` |
| T-0.6 step3-iii + 0016 | 0016: GRANT SELECT,INSERT,UPDATE enrollments TO service_role (provisioning class w/ 0014; DELETE withheld) → sr footprint = {tenants,users,chunks,enrollments}. rls.test.ts rebuild: anon subtests→grant-causal denial (closes S-07 false-green class); RLS-causal isolation PAIR on chunks (agent_scope) + enrollments (ownership; cross-tenant AND cross-user); immutability unchanged; 3 compliance subtests armed-pending. Proven: 7 pass / 0 fail / 3 skip, both pairs live-green | platform `801110b` |
| T-0.6 hosted grant convergence | Mumbai `qniqpsjebxeiahpgswcn`: anon-DELETE-on-all-22 hole CLOSED non-destructively (grant DDL only, no schema drop, no rows). Final state HOSTED-POSTURE-OK: anon zero, authenticated == matrix, service_role == {tenants,users,chunks,enrollments} SELECT/INSERT/UPDATE, NO DELETE anywhere. Took 3 passes (A: anon+auth; A-fix: sr on 18; A-fix2: sr DELETE on allowed-4) | hosted state (non-repo) |

## 3. Bugs/defects cleared — root-cause (promote to R36 Tier-1 at gate)
1. **mktemp self-caused selftest false-fail (2b).** orchestrate.sh --selftest-rollback used `mktemp`
   (macOS CREATES the file) → ensure_state no-op'd on empty file → JSON parse crash. Fix: `mktemp -d`
   (guaranteed-absent path). Assert-gate blocked the commit; nothing false-green landed. STANDING:
   macOS mktemp creates the file; use mktemp -d when a guaranteed-absent path is needed.
2. **enrollments seed 42501 (3-iii).** rls.test.ts enrollments isolation seed hit permission-denied:
   service_role had no DML on enrollments (0012=chunks, 0014=tenants/users only). NOT a test bug — a
   real provisioning omission the posture work exposed: the backend genuinely can't enroll a student.
   Fix at source (0016), NOT a test workaround. Assert-gate caught it pre-commit.
3. **Hypothesis reversal — local grant-masking (3 discovery passes).** Brain hypothesized migrate.ts
   broad grants were masking the isolation test; local probe FALSIFIED it — local authenticated had
   ZERO SELECT (too tight, not too loose). The two "passing" anon subtests were green for the wrong
   reason (grant-absence 42501, not RLS denial) — the S-07 false-green class, live. Reversed openly.
4. **Hosted sr over-grant survived two passes.** Phase-A revoked only anon/authenticated → sr kept
   broad ALL on 18 tables. A-fix revoked sr on 18 non-allowed → allowed-4 kept legacy DELETE. A-fix2
   (REVOKE all-22 → re-grant minimal) cleared it. Root: forward-only convergence on a pre-existing DB
   must REVOKE before re-grant on EVERY table, incl. exception tables (legacy grants persist invisibly).

## 4. Anomalies & drifts surfaced (→ disposition at the Phase-0 gate / Phase-1)
- **api connects as postgres OWNER (RLS-bypass-by-ownership).** api uses pg Pool on DATABASE_URL =
  postgres owner role, NOT service_role — bypasses RLS by ownership, holds unrestricted DB access
  regardless of the grant model. All 14 api write-paths work as owner. REGISTER GAP (api lane / Phase 1):
  scope api onto a least-privilege application role. Documented in 0016 rationale. NOT Phase-0.
- **Hosted ≠ migration-fixes.** Managed Supabase grant state does not inherit local migration
  corrections; the hosted DB carried the old broad GRANT ALL (from the original migrate.ts deploy) until
  actively converged this window. Local-green ≠ hosted-green for GRANTS, same class as the pgvector/SSL
  divergences. Tripwire for step-5.
- **command_read_log INSERT-yes/SELECT-no** asymmetry in 0015 = the aggregate-only posture encoded as
  grants (authenticated may write its own read-log entry, never read the log back). Intentional.

## 5. Decisions & ratifications (this window)
- **migrate.ts = single grant SSoT (3-i).** Provisioning layer must equal migration-documented posture;
  no broad post-migration grants. anon-incl-TRUNCATE on audit_log was a live ledger-wipe surface — RLS
  does NOT filter TRUNCATE and the 0005 immutability trigger does NOT fire on TRUNCATE.
- **anon = zero table privileges (standing product rule).** Every table is tenant-scoped, minor-adjacent
  data; no public-read surface in this product. Founder-checkable, ruled by Brain.
- **authenticated grant matrix (0015) — Brain ruled, agent over-proposal overruled.** SELECT×18; excluded
  users (mediated via hardened helpers), tenants, system_errors, command_read_log-SELECT by design.
  INSERT policy-matched (7); excl audit_log (append_audit_log chokepoint) + system_errors (backend-only).
  UPDATE escalation_queue only; users UPDATE withheld.
- **Role-check helpers → SECURITY DEFINER (0015).** is_admin/is_trainer/is_student read users; DEFINER +
  pinned search_path lets the CHECK run while the user holds no users grant. JWT-claim readers stay INVOKER.
- **service_role footprint = {tenants,users,chunks,enrollments} × {S,I,U}, no DELETE (0012/0014/0016).**
  Every grant traces to a named provisioning path. enrollments added (onboarding) — should have been in 0014.
- **Data-fiduciary write model (informed, not a deviation).** Students never write admin-ALL-policy tables
  directly; the governed backend writes for them. Shapes Phase-1 api wiring.
- **Window discipline: hosted Phase-B (destructive RLS run) GATED on synthetic-only confirm**, deferred to
  step-5 (which rebuilds hosted anyway). Phase-A (non-destructive grant convergence) closed the urgent hole
  without the confirm — decoupled an urgent security fix from an unrelated approval.

## 6. Patterns & operating lessons (also R36 Tier-2)
- The assert-gate earns its cost: caught enrollments 42501 + the mktemp false-fail pre-commit; both
  forced root-cause fixes, neither false-greened. A self-inflicted shortcut (drop enrollments) was
  available and refused.
- Discovery-before-author held under pressure: 5 discovery passes this window, 3 reversed a Brain
  hypothesis. The 15-line behavioral probe (JWT→GUC→RLS) saved a 200-line wrong-shaped test.
- Verify-don't-infer on the irreversible: the hosted destructive reset stayed gated behind a flag the
  packet never set; the urgent hole-fix was re-routed to a non-destructive path instead of waiting.
- Machine-checked posture assertions (cell-for-cell grant table == intended matrix) are the DD evidence,
  not "migration ran." Three separate assertions: grant-posture (3-i), matrix (3-ii), sr-footprint (0016).

## 7. R33
No row flips. T-0.6 in-progress as of v1.6 (S-06), advanced to ~75% this window. Phase-0 rows flip
together at the gate (full orchestrator green + hosted pass), one VAULT packet alongside the R36
Phase-0 segment. Step 4 + step 5 remain.
