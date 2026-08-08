---
type: session-recap
status: locked
version: v1.0
session_id: S-40
date: 2026-06-29
stage: 3 (Development)
phase: 6 (frontend) — open
resumes_from: S-39
headline: Student-surface backend chain VERIFIED LIVE end-to-end (login→JWT→/me→/profile→18-chapter curriculum); S-39 curriculum wire VINDICATED on screen (false-green was landing-card chrome only); provision_profile() cross-tenant refusal proven adversarially; 3 frontend findings banked. ZERO commits / ZERO pushes this window.
---

# RESUME-HERE (next window, first actions)
1. **VERIFY PLATFORM HEAD before any push** (carried-unresolved from S-39 discrepancy 2a): `git log --oneline -8` on edu-os-platform. The R34 corpus arc (6d54d01→9dc2b8d→6cd68c8) may sit ON TOP of 355a95a, making true HEAD 6cd68c8. Pushing "355a95a" would strand the R34 corpus arc. NEVER run this window — gates the push.
2. **FIRST SMALL BUILD: `seed_demo_student.ts`** (edu-os-platform pipeline) — Admin-API create → provision_membership() → provision_profile(), one command. This is the real fix for the 8-layer fixture rabbit-hole; the Stage-3 bar (fresh engineer, founder absent) currently requires re-walking tonight's entire night.
3. PUSH BACKLOG (founder terminal, UNCHANGED from S-39 — nothing pushed this window): vault 023c526 (R34 v1.0 lock, HIGHEST) · platform (HEAD per #1) · api 04f40fb · frontend ed4febb.
4. Phase-5 gate consolidation (Brain-owed, deferred): R33 T-5.1 status-cell reconcile + R36 Tier-2 (S-26→S-40).
5. Frontend-REBUILD scoping (distinct from the S-35-concluded S2): /auth + /module are academy-IA rebuilds, not string fixes (see findings). Scope before T-6.4 execution.

# HEADS (local, unpushed — NO commits this window)
- edu-os-platform: **355a95a per S-39 — UNVERIFIED this window** (see RESUME-HERE #1; true HEAD may be 6cd68c8)
- edu-os-api: 04f40fb (confirmed via STEP-0 this window)
- edu-os-frontend: ed4febb (confirmed via STEP-0 this window)
- vault (Quintuple KB): 023c526 (unchanged; this S-40 recap commit pends)

# COMPLETED LEDGER (this window — verification + fixture, no commits)
**Backend student-surface chain — PROVEN LIVE (real token, every layer a live API call, not a unit test):**
- Login `test@edu-os.local` → GoTrue mints ES256 JWT carrying app_metadata.tenant_id=Tenant-A. PROVEN via REST /token.
- GET /v1/me → {student, Tenant-A}. GET /v1/profile → governed row via provision_profile() seam. GET /v1/curriculum/chapters → 18 chapters, real TN SCERT titles (Ch5 "Working with Windows Operating System").
- **provision_profile() REFUSED cross-tenant write (42501) under real `authenticated` RLS** — moat invariant ("the database makes it impossible") proven adversarially, by accident, via a wrong-GUC call. B2G evidence artifact.

**Frontend curriculum surface — RENDERS REAL CORPUS ON SCREEN (localhost:5173/module/1):**
- Right sidebar = live API: 18 chapters, real section titles, governed. Center = real chapter detail (Ch1, 13 sections, real section rows). S-39's curriculum wire is REAL AND WORKING.
- **S-39 false-green RE-SCOPED**: the "AI Governance Foundations / XP 1,240 / 95% mastery" I flagged was the landing-card's hardcoded CHROME on a not-yet-drilled route — NOT a broken wire. Drilling into a chapter renders real data. S-39 wire vindicated; rot is localized to chrome.

**Local DB fixture provisioned (NOT committed — local Supabase Docker-volume state, persists across restarts):**
- test@edu-os.local: password `EduOS-Demo-2026`; repointed to Tenant-A (33333333-…); aud='authenticated'; 8 GoTrue token columns + phone + 4 timestamps NULL→default; student membership (Tenant-A, active); profile row via provision_profile() seam.
- frontend .env.local (gitignored, NEW): VITE_API_URL=http://localhost:3000, VITE_SUPABASE_URL=http://127.0.0.1:54321, VITE_SUPABASE_ANON_KEY.
- Both dev servers LEFT RUNNING: api :3000, vite :5173.

# DECISIONS (this window)
- **Vite on :5173, NOT :3001** — :5173 is already in the api's CORS allow-list (app.ts defaultOrigins); :3001 is not. Used the existing contract rather than editing the api allow-list (zero code change, zero commit). The :3001 CORS failure earlier this window was self-inflicted by the port choice, not an S-39 defect.
- **Profile seeded via provision_profile() DEFINER seam, NOT raw INSERT** — the seam is the governed write path PUT /v1/profile uses; a raw insert would be the less-governed-copy anti-pattern. Bonus: proved the seam works under real RLS + refuses cross-tenant.
- **Test user seeded by hand was the WRONG TOOL** (Brain owns this) — should have pivoted to Admin-API+seams after the 2nd auth-column failure. 8 layers of whack-a-mole = signature of a missing seed script, not 8 problems. → seed_demo_student.ts owed (RESUME-HERE #2).
- **assessment surface stub = correctly out of scope** — the Ch1 "Assessment" node is academy assessment scaffolding; vault re-grained assessment to concept-level remediation (not 95% mastery-gate). Not part of T-6.3 curriculum-read; a later assessment-wire (T-6.4). Founder-flagged, correctly.
- **chunks_select_policy stale-memory correction**: LOCAL policy IS already tenant-scoped ((tenant_id=current_tenant_id()) AND (agent_scope='global' OR is_admin() OR is_trainer())), FORCE RLS on. S-39's "roles=public, no tenant predicate" belief is stale FOR LOCAL. Carry re-scoped: satisfied on local; **hosted Mumbai still unverified** before 2nd tenant.

# OPEN THREADS / TRACKED DEBT
**New this window (3 findings — R36 Tier-1, worth more than the screenshot):**
- **seed_demo_student.ts owed** — no repeatable "stand up a test student" path exists (the night's real cost).
- **Frontend has no onboarding-provisioning step** — reads /v1/profile, 404s, redirects to /auth, no create-path. For institution-rostered students this is by-design (admin rosters), but the frontend doesn't reflect the flow. T-6.4.
- **/auth + /module are academy-IA REBUILDS, not string hygiene** — confirmed on screen: /auth = B2C self-onboarding + Google/GitHub + cohort upsell (S-10 VOID); /module landing = hardcoded course chrome + voided 95% mastery-gate; Learning IA = Modules/Viva/Capstone. T-6.4/6.5 DOD correction (re-scope from "string hygiene" to "Learning-surface rebuild").

**Carried UNCHANGED from S-39 (nothing pushed/consolidated this window):**
- Push backlog: 4 surfaces (platform HEAD UNVERIFIED — RESUME-HERE #1).
- R33 T-5.1 phase-gate cell reconcile + R36 Tier-2 (now S-26→S-40).
- chapter_title() DEFINER seam — urgent (CHAPTER_TITLES in platform structure.ts + api repo + proof).
- chunks RLS tenant-policy rewrite — **hosted Mumbai only** (local confirmed scoped this window).
- **password rotation HOSTED_DB_URL — HARD GATE before any hosted work** (carried S-33→S-40; the chapter_title seam + chunks-rewrite arcs are hosted, so this gates them).
- S-26 recap backfill; hosted Mumbai S-30-contaminated; golden-set expansion Stage-4+.
- Brand strings ("Mindfleet/Academy" header, "© Mindfleet" footer on vertical surfaces) — T-6.5.

# R36 TIER-1 LESSONS (recap-captured, zero packet cost)
- **Hand-seeding a Supabase auth+profile user by SQL is whack-a-mole** — GoTrue + the seams encode dozens of invariants (aud, ~13 token/timestamp columns NULL→'', tenant GUC 4-part path, profile FK chain). 8 sequential failures this window. Correct fixture = Admin-API create → provision_membership() → provision_profile(). Brain should have pivoted at failure #2.
- **The browser fetch fails for ENV reasons while the API is provably fine** — recurred 3× this window (CORS :3001, then "backend unavailable" stub masking, then hydration noise). apiStub() swallows the real cause into "backend unavailable"; read the Network tab status, not the wrapper message.
- **A `tsc`-green frontend renders real data inside fake chrome** (re-confirmed) — but ALSO: a not-yet-drilled landing route shows chrome-only and reads as "wire broken" when it isn't. Verdict requires drilling to the data route, not judging the landing card. (Corrects my own mid-window over-conviction.)
- **provision_*() seams are adversarially self-proving** — a wrong-GUC call accidentally ran the cross-tenant-refusal test and passed (42501). Impersonate-via-GUC + SET LOCAL ROLE authenticated is a reusable governance-proof harness.
- **current_tenant_id() reads the 4-part GUC `request.jwt.claim.app_metadata.tenant_id`** — NOT 3-part `app_metadata` JSON. (Memory-flagged class; recurred at the seam call.)

# PROTOCOL NOTE
Clean window on the gate discipline — all DB writes assert-gated with abort guards, all reverted-safe. The drift to watch: this window consumed ~all its budget on a fixture rabbit-hole that a 30-line seed script prevents. Verify succeeded (screenshot + live proof + 3 findings), but the lesson is to build the seed FIRST next time a test principal is needed. NO push, NO commit — frontend mid-rebuild; pushing now would create a "looks-done-isn't" HEAD on origin.
