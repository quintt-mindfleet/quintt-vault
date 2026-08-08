---
title: "Session Recap — S-15 (Phase-1 close: T-1.5 + hosted convergence + gate)"
type: session-recap
status: locked
version: v1.0
session_id: S-15
date: 2026-06-25
stage: 3 (Development)
phase: 1 (Security & Data Spine) — CLOSED GREEN
vault_head_at_close: c72e7f2
prior_recap: S-13 (f6f2203)
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
---

# S-15 — Phase-1 close (T-1.5 governed-write seam + hosted convergence + gate)

## RESUME-HERE
Next action: open **Phase 2 (tutor lane)** in a fresh window via `resume S-15`. Phase 1 closed; nothing in-flight. Phase-2 opener = T-2.x. First task likely **T-2.7 (real retrieval WIRE)** — MUST build the **Tier-A query-time embedding producer** (memory #16: in-region embedding, NOT a copy of the US Nomic helper; the producer does not yet exist — vector.service.ts only consumes a pre-computed embedding). Also Phase-2 scope: **G1 per-turn scoped-JWT** (T-1.5 DOD deferred it here — tutor-lane), **T-2.6** (api POST /v1/tutor/audit + real audit_ref, currently 404), **RAGAS** gate armed-pending→live. Read this recap + R33 Phase-2 rows + R12/SPEC-P002 before authoring.

## DONE THIS WINDOW
**T-1.5 CLOSED (api + platform) — governance moat live on the api path.** Commits:
- api `f18ce19` — SET LOCAL ROLE authenticated in rls.ts (RLS evaluates; closes S-08/#23 owner-bypass).
- api `b584fbe` — GUC-key fix (middleware set app.tenant_id; current_tenant_id() reads request.jwt.claim.app_metadata.tenant_id — latent NULL-tid defect; the seam was nominal until this line).
- api `0ceb539` — integration fixture: drop users.role INSERT, seed memberships role=faculty, idempotent + teardown.
- api `356e9a6` — ProfileRepository -> provision_profile() DEFINER seam on the request client.
- api `ee5f710` — signals-409 test isolation (consent carryover, latent while suite skipped).
- platform `0947c47` — 0025 provision_profile() SECURITY DEFINER seam (headline).

Shadow-schema reconciliation: audit->append_audit_log DEFINER; gamification/signals/consents->governed; assessment->NOT_IMPLEMENTED_M5. Suite 40/40 under live RLS. Cross-tenant DB-refusal PROOF_OK (positive=1, negative=0/null = RLS-filtered).

**T-1.4b half-1 — hosted Mumbai convergence.** Atomic single-tx apply of 0018->0025, sha-bound to local bytes, all-or-nothing. Hosted was at Phase-0 baseline (22 tables, users.role present, user_metadata forge fallback live). Post-apply proven: authz spine present, users.role dropped, 3 students backfilled, provision_profile present, forge-vector GONE (P1=YES), adversarial PASS, RLS isolation PROOF_OK on real hosted data.

**Phase-1 GATE (vault c72e7f2, pushed f6e7173..c72e7f2).** One atomic commit: R33 T-1.1->T-1.5 planned->done w/ DOD-reconcile per row (DODs not rewritten); R33 v1.8->v1.10 (corrected missed S-13 interim bump); R36 v0.8->v0.9 (Tier-1 T-1.5 + T-1.4-hosted); 9 register gaps folded.

**Memory promotions:** #25 (DEFINER-seam-over-grant rule + read-disposition-first meta-lesson); #26 (proof live local+hosted, atomic-convergence pattern, Phase-2 entry).

## KEY EVENTS / DECISIONS
- **5-oscillation profiles-write saga (teaching case).** profiles 42501 under flip; neither authenticated nor service_role can write it. Resolution: provision_profile() DEFINER seam mirroring append_audit_log — FUNCTION EXECUTE grant (not table grant), body re-imposes the RLS predicate internally, proven adversarially. Meta-lesson: on consent/profile/student-data reconciliation, project_knowledge_search the disposition FIRST.
- **GUC-key NULL-tid finding** — isolation was nominal even after the flip because the middleware wrote a key nothing read. Caught by reading the helper verbatim under the flip.
- **user_metadata forge hole closed on hosted** (identified S-09, remediated S-15, before/after captured = DD evidence).
- **T-1.4b split:** half-1 (RLS-under-correct-claims, hosted) PROVEN; half-2 (api ES256 token-verify vs hosted rotated key) UNPROVEN, carried to terminal-deploy-prep (not a live hole — api connects to hosted only at terminal deploy; legacy HS256 verifier still accepts, #20).

## OPEN THREADS / CARRIES
- T-1.4b half-2 (api ES256 token-verify) -> terminal-deploy-prep; MUST prove before api serves hosted traffic.
- Register gaps (R33 v1.10): GAP-4 rbac.ts legacy JWT vocab -> memberships/has_role; GAP-5 SET-LOCAL-ROLE+pool-reuse contract; GAP-6 audit other api governed writes (enrollments INSERT) vs DEFINER pattern; GAP-7 integration-suite test-ordering fragility; GAP-8 gamification placeholder points; GAP-9 capstone ai_use_disclosure (S-10 STAYS)->M5.
- Process note: Codify Agent ran past a halt once (committed revert + test fix pre-authorization; landed correct). Leash tightened — stop-verify must hold even when the agent is right.
- Prior carries (unchanged): tutor branch development->main; 6 tutor failures->T-2.7; academy naming residue (cosmetic); R34/R35 deferred; M4 consent_events; M5 assessment/capstone.

## DONE-vs-R33
T-1.1..T-1.5 done -> Phase 1 closed. Next: Phase 2 (T-2.x).

## HEADs at close
- vault c72e7f2 (pushed)
- api ee5f710 (local) · platform 0947c47 (local) · hosted Mumbai = full Phase-1 baseline (0018->0025 applied)
