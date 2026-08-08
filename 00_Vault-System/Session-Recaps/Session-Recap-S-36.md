---
title: "Session Recap — S-36"
type: session-recap
session_id: S-36
date: 2026-06-29
stage: 3
phase: 6
status: draft
version: v1.0
owner: Anand Ganesan (Founder & MD)
commits_this_window: 4
heads: { platform: 4ef9a33, api: f2ed852, tutor: d8cb63c, infra: 57e10a2, frontend: 6ca2048, vault: 4cc5ed6 }
push_state: vault 0 unpushed (all S-35 commits + the T-6.6/6.7/6.8 Phase-6 fold-fix 4cc5ed6 already on origin/main; this S-36 recap commit pends push). code — 4 commits this window (a2772ba/f2ed852 api · b453be9/4ef9a33 platform), push to remotes if live.
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-Lessons-Learned-Register-v0.1]]"
  - "[[Session-Recap-S-35]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-S-36.md
tags: [session-recap, s-36, edu-os, phase-6, gate-0-backend, t-6.7, t-6.8]
---

# Session Recap — S-36

## RESUME-HERE
**Next window = T-6.6, the rostering chokepoint — the security-critical, adversarial-proof write-path deliberately deferred to its own fresh window.**
`provision_membership()` admin-scoped DEFINER + `POST /v1/admin/roster` + Admin-API pre-confirmed `createUser`. **R38 / ADR-P005 is the LOCKED contract**: substitute-not-drop predicate (`has_role('institution-admin') AND own-tenant`), adversarial proof obligation (non-admin refused, cross-tenant refused, *by the DB*, both substrates). `resume S-36` → STEP-0 on edu-os-platform + edu-os-api.
Then: T-6.2 contract-freeze ∥ T-6.1 decontaminate → T-6.3 Tier-1 wire → T-6.4 tiers → T-6.5 harden → Emergent.

## DONE THIS WINDOW (mapped to R33)
This was **Gate-0 backend** — the contract-surface-completing reads/seams that must land before T-6.2 freeze. Both tasks **build-complete + live-DB-green**; **neither is an R33 gate flip** (Phase-6 rows stay `planned`; green only at the Phase-6 gate).

### T-6.7 (GAP-25) — escalation_queue conformed to the governed audit model [api a2772ba]
Conformed the API to the governed `escalation_queue` (platform 0005: `user_id/status/reason`), replacing never-executed Academy helpdesk-ticket scaffolding (`session_id/state/assigned_mentor` — columns that did not exist; provably never ran). **+36/−284** (8:1 decontamination). `appendEscalation` now sources owner identity from the RLS session GUC (`current_user_id()/current_tenant_id()`) → 0011 insert WITH CHECK passes by construction; writes `reason = abstention_reason`. Queue read kept (`getQueue`, status-conformed, RLS `is_trainer()/is_admin()`-gated). Shed B2C helpdesk (claim/resolve/reopen + routes, getBySessionId + route, Claim/Resolve schemas — session forensics live in `audit_log`). openapi.yaml conformed; 3 dead paths + 2 dead schemas removed (contract-correctness for T-6.2). `requireRole(['trainer'])` held, pinned in-code → T-6.8 governed-role remap. **GAP-25 build-closed** (skipped test un-skipped + green); R33 ledger flip at the Phase-6 gate.
Founder ruling: B2C helpdesk shed — "with B2G the support and escalation works differently." The governed `escalation_queue` (abstain → row → status lifecycle) **is** the B2G escalation model; human-action surface, if ever needed, is a Tier-2 representative page (not built now).

### T-6.8 — GET /v1/me + my_roles() seam [platform b453be9 + 4ef9a33 · api f2ed852]
Identity-context endpoint for frontend tier/route branching. **EXTEND, two repos:**
- **platform 0057 `my_roles()`** (b453be9, +42): DEFINER `text[]` seam, twin of `my_tenants()`; reads `memberships` with owner rights (authenticated holds zero grant). **Tenant-scoped** (`current_tenant_id()` filter — the cross-tenant role-bleed fix). Grant tightened vs 0018: explicit `REVOKE FROM PUBLIC` + `GRANT authenticated` (anon gets zero).
- **api `/v1/me`** (f2ed852, +95): `MeRepository.getRoles` → `my_roles()`; returns `{user_id, tenant_id, roles[]}`; **never 404s** (membership-less authed user → `roles: []`); decoupled from `/v1/profile` (which 404s pre-provision) so faculty see roles before any profiles row. `roles[]` = governed memberships vocab, **not** the JWT claim.
- **platform adversarial suite** (4ef9a33, +93): positive (`['faculty']`), non-vacuous empty (`[]`), and the **same-user-two-tenant tenant-scope proof** (U holds faculty in A + student in B; in A sees only faculty, in B only student — isolates the tenant variable; a user-scoped-only function would fail this).

### Join-point run (local Supabase, OrbStack) — all residuals cleared green
Migrated through 0057. **Platform `npm test`: 47 pass / 0 fail / 3 ARMED-PENDING skip** — `my_roles()` adversarial green AND no regression to the 44 prior assertions. **API `vitest`: 24 pass / 2 skip (GAP-23) / 0 fail** — `/v1/me` governed-roles green; **T-6.7 abstain→write→audit-chain green** (the `appendEscalation` WITH CHECK proof, now fact not inference); queue-200 green.

## COMMITS THIS WINDOW (4, code repos)
| Commit | Repo | What | Delta |
|---|---|---|---|
| a2772ba | api | T-6.7 GAP-25 escalation conform | +36/−284 |
| b453be9 | platform | T-6.8 0057 my_roles() DEFINER seam | +42 |
| f2ed852 | api | T-6.8 GET /v1/me governed roles | +95 |
| 4ef9a33 | platform | T-6.8 my_roles() adversarial suite | +93 |

*Note: api window-open HEAD was `fd55dd0`, two commits past S-35's recorded `fde9d8b` — interim Fly-deploy work (55416ae gitignore, fd55dd0 Mumbai deploy artifacts), not escalation-touching. Vault carried an S-35 fold-fix `4cc5ed6` (T-6.6/6.7/6.8 seated correctly in the Phase-6 table) — current vault HEAD pre-this-recap.*

## LESSONS (R36 Tier-1)
- **Absorbed copy is always the less-governed one** — verify dispositions against migration bytes, not R28 labels. T-6.7's "complete" escalation API referenced columns that never existed. (a2772ba)
- **Identity-from-GUC in SQL > param-threading** — sourcing `user_id` from `current_user_id()` is more governed (caller can't spoof owner) and passes WITH CHECK by construction; proven live. The "every repo passes user.sub" pattern was habit, not necessity. (f2ed852)
- **New DEFINER seams don't inherit the PUBLIC-default gap** — explicit `REVOKE FROM PUBLIC` + `GRANT authenticated`; tenant-scope role reads to kill cross-tenant bleed. (b453be9)
- **Adversarial cross-tenant proof must isolate ONE variable** — same user / two tenants. The two-different-users construction would pass a broken (user-scoped-only) function — a false-green on the exact property under test. (4ef9a33)
- **rls.ts mechanism confirmed** (load-bearing for the whole api lane): api connects as owner (RLS-exempt), sets `sub`+`tenant_id` GUCs, then `SET LOCAL ROLE authenticated` per-transaction → RLS evaluates; reverts at COMMIT.

## CARRIES
**New this window (local-env hygiene — not code; green achieved via inline override):**
- **Local `.env` JWT-secret drift** — `.env` `SUPABASE_JWT_SECRET` != the CLI stack's demo secret; the suite only passes when overridden on the command line. Latent "magic env" failure for the next clean run. Reconcile `.env` to the stack secret (or document the override in the runner). Does not affect code or hosted Mumbai.
- **API test-env Redis dependency** — suite floods `ioredis` + a request hung ~32s until LRU fallback; cleared with `REDIS_URL=''`. Test runner needs `REDIS_URL` unset or a test Redis.

**Updated:** GAP-25 **build-closed** via T-6.7 (R33 ledger flip at Phase-6 gate). GAP-23 now precisely characterized (api queries `user_id/program`; governed `enrollments` is `student_id/status='enrolled'`, no program column) — the next GAP-25-style conform candidate; 2 api tests skip on it.

**Unchanged → terminal-deploy-prep unless noted:** GAP-10/31/32/35/36; GAP-6 closure-path via T-6.6 (next window); T-1.4b half-2; tutor development→main reconcile; AWS Bedrock bearer-token rotation; controller-500 standing-reds; R29 amendments (concept_progress, section_ref pin, inconclusive-state); I=MC2 TAM 7x school-count error → UDISE+ reconciliation before any Stage-4 deck.

## NEXT ACTION
1. **AG**: push vault from Quintuple KB terminal — this S-36 recap commit. Push the 4 code commits to remotes if remotes are live.
2. **Next window**: `resume S-36` → T-6.6 rostering chokepoint STEP-0 (R38/ADR-P005 contract; adversarial proof binding, both substrates).

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-29 | Initial S-36 recap — Gate-0 backend: T-6.7 (GAP-25 escalation conform) + T-6.8 (/v1/me + my_roles() seam) build-complete & live-DB-green; 4 commits, 2 repos; 2 new env-hygiene carries. | Hands (via Brain instruction) |
