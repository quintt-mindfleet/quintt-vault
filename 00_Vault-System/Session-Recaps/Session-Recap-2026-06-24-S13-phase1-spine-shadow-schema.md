---
title: "Session Recap — S-13 (Phase-1 spine + shadow-schema finding)"
type: session-recap
status: locked
version: v1.0
session_id: S-13
date: 2026-06-24
stage: 3 (Development)
phase: 1 (Security & Data Spine) — OPEN, gate NOT closed
vault_head_at_close: f6f2203
prior_recap: S-12 (2dd0478)
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
---

# S-13 — Phase-1 Security & Data Spine (T-1.1→T-1.4 platform) + T-1.5 probe findings

## RESUME-HERE
Next action: **T-1.5 (re-scoped), SCHEMA-FIRST per decision-B.** Start with shadow-schema
reconciliation STEP-0 — vault cross-ref R21/consent-SPEC for the consents canonical-schema
question — BEFORE any code. Do NOT flip `SET ROLE authenticated` until the 5-table schema
is complete + governed (enforcement goes green as one coherent proof, not a red intermediate).

## DONE THIS WINDOW (edu-os-platform, main, local-green 17/0/3 throughout)
- T-1.1 [done, gate-flip pending]: 0018 — 6 plpgsql SECURITY DEFINER helpers (has_role,
  in_scope, is_guardian_of, teaches, has_skill, my_tenants). b618b7d; suite b56e81d.
  REGISTER-GAP-1: my_tenants = 6th helper beyond 5-DOD (R22-shape-required).
- T-1.2 [done, gate-flip pending]: 0019 authz tables + reachable_scope_mv + backfill;
  0020 backfill_memberships() SSoT. 2e0dde9/129b697.
- T-1.3 [done, gate-flip pending]: 0021 vocab correction -> 0022 flat-helper cutover ->
  0023 gated users.role drop + test reconcile. b42534a/6173e76/2179a26.
  users.role retired; memberships sole role path.
- T-1.4 platform-limb [done; hosted-reconfirm PENDING]: 0024 current_tenant_id() hardening
  (user_metadata fallback dropped). b69ebcb. Third+final forge limb (api df23eab,
  tutor 6b75a03, platform 0024).
- Interim PMO: R33 v1.9 (6c0d9b6, +16/-0, Working Note §11, Status untouched);
  R36 v0.8 (f6f2203, +33/-1, Tier-1 ×3 + Tier-2 ×3). Pushed 2dd0478..f6f2203.

## KEY EVENTS
- VOCABULARY DEFECT (owned): 0019/0020 trainer->teacher/admin->admin diverged from locked
  ADR-P002 §3 (faculty/institution-admin). Caught via vault read; 0021 forward-only fix.
  Founder ruling: retain institution-admin (~23 policies gate is_admin()).
- T-1.5 PROBE — Finding 1: api bypasses RLS entirely. Pool connects as postgres OWNER, no
  SET ROLE; set_config claims inert; isolation app-enforced only (every repo hand-filters
  WHERE tenant_id). Founder ruling: "the database makes it impossible" — DB-layer RLS
  enforcement IN Phase 1. Fix = SET LOCAL ROLE authenticated in the per-request tx; proof =
  deliberately-wrong cross-tenant query RLS-BLOCKED, not app-filtered.
- T-1.5 PROBE — Finding 2: api SHADOW SCHEMA. 5 tables outside platform SSoT
  (audit_logs/consents/student_signals/gamification_events/assessment_attempts; student_signals
  is a phantom — INSERT target, no CREATE TABLE). 4 duplicate governed platform tables with
  WEAKER governance:
    * audit_logs (plural, TEXT, plain INSERT) vs audit_log (UUID FK, append_audit_log() DEFINER
      + immutability trigger) -> api audit path MUTABLE -> breaks C4. Disp: DELETE + rewire DEFINER.
    * gamification_events (user_id) vs gamification (pseudonym_id) -> RE-IDENTIFIES. Disp: DELETE
      + rewire.
    * student_signals (phantom) vs signals (UUID FK -> dpdpa_consents). Disp: rewire.
    * consents (type/action/basis/policy_version) vs dpdpa_consents (consent_given/purpose/version)
      -> POTENTIAL VAULT TOUCH (R21/consent-SPEC; decide at execution, do not pre-amend).
    * assessment_attempts -> no platform equiv -> BUILD migration.
  Disposition-reconciliation finding (R28 sense): absorbed academy KEEP-tags are
  DELETE/REBUILD-onto-seam; the duplicate is always the less-governed copy.

## OPEN — TO CLOSE PHASE 1 (next window)
1. T-1.5(a): SET ROLE + seam reroutes (profiles/enrollments INSERT->service_role;
   AuditRepository->append_audit_log DEFINER; system_errors admin-only).
2. T-1.5(b): shadow-schema reconciliation (4 delete-and-rewire + 1 build) +
   api integration.test.ts fixture drops users.role write (co-fix).
3. T-1.5(c): provision_membership() primitive (backfill_memberships dropped -> no forward
   provisioning path) + rbac.ts -> memberships/has_role.
4. T-1.4 hosted reconfirm: apply 0018->0024 to Mumbai, re-prove RLS isolation under a real
   ES256 token. Local-green != hosted-green divergence risk (pgvector/grants/JWT precedents).
5. Phase-1 gate: verify G5 + destructive-change discipline; flip T-1.1->T-1.5 in one VAULT
   packet; consolidate R36 Phase-1 segment. Fold 3 register-gaps (my_tenants 6th; T-1.4 DOD
   rls.ts->auth.ts; cross-repo fixture sweep on destructive drops).

## DECISION-B (sequencing, founder-confirmed)
Schema-first, THEN SET ROLE. Flipping enforcement against a known-incomplete schema creates a
correct-but-messy red suite; do the spine properly, then turn enforcement on -> one coherent
green proof. "Database makes it impossible" is stronger when ALL tables (esp. consent + audit)
are under the guarantee, not a subset.

## CARRIED (other phases)
tutor development->main; 6 tutor failures->T-2.7; platform npm ci ERESOLVE->T-5.x; T-0.6 step5
deploy wiring; cert rejectUnauthorized->T-5.1; academy naming residue (Phase-1 cosmetic);
MOCK_RETRIEVAL dead switch->T-2.7; R34/R35 vault design deferred.

## CORRECTION CARRIED (not memory)
Vault working-tree basename = "Quintuple KB" (NOT quintt-vault — that's the remote). Vault
guards assert = "Quintuple KB".

## COMMIT LEDGER (this window)
platform: b618b7d 2e0dde9 129b697 b42534a 6173e76 2179a26 b69ebcb (all main, local)
  [also referenced: b56e81d helper suite]
vault: 6c0d9b6 (R33 v1.9) · f6f2203 (R36 v0.8) — pushed origin/main
