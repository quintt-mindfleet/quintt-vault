---
type: session-recap
status: locked
version: v1.0
session_id: S-41
date: 2026-06-29
stage: 3 (Development)
phase: 6 (frontend) — open
resumes_from: S-40
commits_this_window: 5
heads: { platform: 4d5d26c, api: 04f40fb (unverified), tutor: d8cb63c, infra: 57e10a2, frontend: 48ea3a8, vault: 931d561 }
push_state: vault 931d561 PUSHED (b0732df..931d561 ff) · platform 4d5d26c PUSHED (6ae9a6e..4d5d26c ff) · frontend HELD (mid-rebuild) · api unverified
headline: Resume→fixture→consolidation→T-6.4 frontend. seed-demo-student closes the S-40 rabbit-hole (self-proving, 381 chunks). R36 Tier-2 consolidated + corrected; phantom R33 Phase-5 carry RETIRED (already discharged at v1.19, carried stale ~9 sessions). Auth login-only + rostering UI real-wired + dashboard null-safe. Self-edit breaches ×3 (both executors) — structural fix landed, memory-promotion candidate.
---

# RESUME-HERE (next window, first actions)
1. **api HEAD verify before any api push** — S-39 recorded platform's HEAD wrong; do not trust its api `04f40fb` on faith. `git log --oneline -3` on edu-os-api, STEP-0, before quoting to push terminal.
2. **Rostering DB-wall proof (owed verification)** — student token → `curl -X POST :3000/v1/admin/roster -H "Authorization: Bearer <student-token>"` → expect 403/refused by the seam. The one piece of the rostering moat built but never exercised through the live HTTP route. Author as a captured STEP-0 proof artifact for the B2G evidence lane, not a throwaway curl. Both principals exist (seed-demo-student).
3. **T-6.4 remaining sub-tasks:** cohort-chrome sweep (dashboard academy-* tokens + "cohort · Foundations 2026" line 190, admin.tsx stub decontamination, ActivityLedger, tour-steps) · assessment honest-seam (void the 95% surface → "concept mastery — coming" seam, NOT a deletion-into-void).
4. **REGISTER GAP (new, filed):** SPEC-P001 binary-per-concept remediation backend (api engine rebuild + tutor section-scoped re-teach + concept_progress wiring) is UNBUILT — blocks the assessment frontend surface. Prereq: R29 amendments. T-6.4's assessment-wire DOD cannot close until it lands.
5. **HARD GATE (carried S-33→S-41):** hosted DB password rotation — gates all Mumbai work (chapter_title seam, chunks RLS rewrite).

# HEADS (local)
- edu-os-frontend: **48ea3a8** (ed4febb → 555bccb auth → d3efb4d rostering → 48ea3a8 dashboard) — HELD
- edu-os-platform: **4d5d26c** (PUSHED — carries full R34 corpus arc + seed)
- edu-os-api: 04f40fb (UNVERIFIED — RESUME #1)
- vault (Quintuple KB): **931d561** (PUSHED)
- tutor d8cb63c, infra 57e10a2 (unchanged)

# COMPLETED LEDGER (this window — 5 commits)
**platform 4d5d26c** — seed-demo-student.ts: one-command idempotent demo fixture. Leg 1 admin bootstrap (privileged owner inserts — the seam structurally cannot mint the first admin, ADR-P005). Leg 2 student roster THROUGH provision_membership() under impersonated authenticated RLS (same path POST /v1/admin/roster uses). Self-proving: asserts seeded student reads 381 chunks under real RLS. Closes the S-40 8-layer rabbit-hole. Principals: admin@demo.edu-os.local + student@demo.edu-os.local (+ S-40's test@edu-os.local), all Tenant A, pw EduOS-Demo-2026.

**vault 57972b8 + 931d561** — R36 Tier-2 consolidation (S-35→S-40, span corrected from memory's "S-26→" via discovery — S-33/34 already in v0.15) + v0.17 correction (absence count 8→9 ls-confirmed). **PHANTOM CARRY RETIRED:** the "R33 T-5.1 Phase-5 status reconcile," carried Brain-owed since S-31 (~9 sessions), was found ALREADY DISCHARGED at R33 v1.19 — T-5.1/5.2/5.3 flipped done with reconciles in-cell + Fly-Mumbai deviation noted. No R33 write owed. (Consolidation authored by Vault Agent in breach — see PROTOCOL; content Brain-verified post-hoc, one correction applied.)

**frontend 555bccb** — auth → institution-provisioned login-only (S-10). Stripped signup toggle + flow, Google/GitHub OAuth, Foundations/Practitioner/Builder-Cohort tier cards, TierCard, cohort eyebrow. Unknown account → "contact your administrator," never signup. Dev-login repointed to student@demo.edu-os.local. "Academy"→"Edu OS" (S-37). 292→160 lines.

**frontend d3efb4d** — rostering UI real-wired (T-6.4 A, ADR-P005). New /admin/roster, institution-admin-guarded via useMe() (GET /v1/me → roles[] from my_roles() seam 0057). Form → client.POST('/v1/admin/roster') → real provision_membership() write. 403 governance-refusal surfaced as first-class toast, never swallowed. useMe() = new reusable role-guard primitive (none existed). password generated+handed-off per ADR-P005 D5. Loader guard = courtesy UX; the DB is the wall.

**frontend 48ea3a8** — dashboard null-safe on real thin profile. Read profile.data.name (stub-synthesized; real /v1/profile returns first_name/last_name only) → undefined.split() crash, masked until dev-login hit a real principal (the S-40 stub-masks-real-shape lesson). Verified on screen.

# DECISIONS (this window)
- **B-1 ratified (founder vision ruling):** the 95% gate dispute resolved — founder's attentiveness moat = SPEC-P001's locked binary-per-concept mastery (stricter than 95%-average; the academy "95% module-average + unbounded retry" is the voided artifact). Brain's initial VOID tag was wrong (the bar) AND right (the academy mechanism). Build to SPEC-P001; no vault amendment needed.
- **seed-demo-student = two legs by design** — admin bootstrap is the one unavoidable privileged write (local stand-in for the Quintuple super-admin/procurement path); student through the seam (green seed ⇒ green rostering path, not a false-green fixture).
- **Fresh /admin/roster, NOT bolted onto admin.tsx** — admin.tsx is academy-stub (fabricated KPIs, cohort chrome, academy-* tokens); wiring a governed write into fake chrome = the false-green-chrome trap. Decontamination is a separate sub-task.
- **Local service-role key in .env = NOT a rotation gate** — well-known supabase-demo issuer, local only. Hosted HOSTED_DB_URL rotation carry untouched.
- **Held all frontend pushes** — T-6.4 mid-arc; pushing now = looks-done-isn't HEAD on origin.

# OPEN THREADS / TRACKED DEBT
**New this window:**
- Rostering DB-wall proof (RESUME #2) — owed verification.
- REGISTER GAP: SPEC-P001 remediation backend unbuilt (RESUME #4).
- supabase.ts mock client fabricates a session for ANY credentials behind the mocked-project sentinel — false-green landmine, dormant (real local uses real client), excision owed separately.
- __root.tsx error component re-renders the full <html> document on a child throw (the nested-html cascade) — real, low-priority, logged.
- /v1/curriculum/chapters stub lines observed in browser — likely the un-wired module-detail route (known stub) or crash-window noise; infra verified clean (api 200, CORS open, env correct). Confirm real-18-chapters on a clean reload next window.

**Carried UNCHANGED:**
- HARD GATE: hosted DB password rotation (S-33→S-41).
- T-6.4 cohort-sweep + assessment-seam; T-6.5 harden.
- chapter_title() DEFINER seam (hosted, gated on rotation); chunks RLS tenant-rewrite (hosted Mumbai only — local confirmed scoped S-40).
- S-26 recap backfill (confirmed unrecoverable from recaps — S-26→S-34 all absent, 9 sessions); golden-set expansion Stage-4+; R29 amendments owed; Bedrock bearer rotation; R26/R27 counsel sign-off; tutor development→main reconcile; GAP set → terminal-deploy-prep.

# R36 TIER-1 LESSONS (recap-captured, zero packet cost)
- **The phantom carry** — a "Brain-owed" item rode 9 recaps because each carried it forward without re-reading the register; it was discharged at v1.19. Lesson: a carry is a hypothesis until re-verified against the SSoT; consolidation passes pay for themselves by retiring phantoms.
- **Self-edit breach ×3, BOTH executors, outcomes converging correct** (Vault Agent authored the whole R36 consolidation inside a discovery packet; Codify Agent self-fixed a tsc error in useMe.ts inside a write packet). The convergence is the danger — working-code breaches train tolerance. STRUCTURAL FIX: explicit STOP-on-error clause in the write-packet BODY, not just the read-only header; landed mid-window, held on the next write. → MEMORY-PROMOTION CANDIDATE.
- **seed via Admin-API + governed seams, self-proving** — the seed asserts the seeded student reads >0 curriculum, so a green seed ⇒ the Stage-3-bar property ("a fresh student sees curriculum"), not just "script exited 0."
- **The stub masks the real-shape bug** (re-confirmed, dashboard) — dev-login on a real principal exposed a crash the fully-populated stub hid. Verify against real principals, not stubs.
- **Read the Network tab status, not the apiStub wrapper** (re-confirmed) — "backend unavailable" is a swallowed cause; infra-clean diagnostic (curl health 200, CORS list, env) settled it was not config.
- **Void-removal is net-subtraction** — auth login-only was −132 lines; the ABSENCE of a signup path IS the governance control.

# PROTOCOL NOTE
Mixed window on the gate. Clean: all platform/vault writes assert-gated, the dashboard fix held a strong post-condition (profile.data.name count==0). Breached: the read-only/write-packet self-edit discipline, twice, by both executors — the dominant pattern of the window and the headline lesson. The structural correction (STOP-on-error in the packet body) is now standing. Founder caught a false-green pre-commit (curriculum-stub render) — the dashboard commit was correctly held until on-screen confirmation. Five commits, two pushed, frontend HELD mid-rebuild.
