---
type: session-recap
status: locked
version: v1.0
session_id: S-42
date: 2026-06-30
stage: 3 (Development)
phase: 6 (frontend) — open
resumes_from: S-41
window_type: VAULT-ONLY (no code — documentation/authoring window)
commits_this_window: 7 (all vault, all pushed)
heads: { vault: 1dfb463 (PUSHED), platform: 4d5d26c (unchanged), api: 04f40fb (UNVERIFIED, unchanged), tutor: d8cb63c (unchanged), infra: 57e10a2 (unchanged), frontend: 48ea3a8 (HELD, unchanged) }
push_state: vault all 7 Arc-2 commits PUSHED (931d561..10f7964 then 10f7964..1dfb463). Code lanes untouched — S-41 state intact.
headline: Founder ruled the moat must be LIVE for the minister (NOT honest-seamed) + multi-subject-capable, and corrected the access model — the SCHOOL allocates class→textbook, the student never enrolls (S-10 reaffirmed). Authored Arc-2 (curriculum-access) across 5 design docs + R33 build rows T-6.9/T-6.10. Arc-1 vault work collapsed to NIL — SPEC-P001 already locks the moat loop, tables already built. FOUR memory-phantoms corrected by the SSoT. Standing rule ratified + memory-promoted: Brain reads vault + recap, NEVER memory alone.
---

# RESUME-HERE (next window, first actions)
1. **Vault-first rule is STANDING (S-42, memory-promoted):** before asserting ANY fact about design/plan/build-state, read it from the vault (project_knowledge_search) and/or the session recap — never from memory. Memory = orient only; vault = SSoT for design+plan; recap = SSoT for volatile build-state (overrides vault on conflict). project knowledge can lag the working tree → live Vault/Codify STEP-0 is final word for byte-exact/just-pushed.
2. **Build order S-43+ (dependency-pinned by Arc-2 design):** T-6.9 (curriculum-access — local build + adversarial DB-refusal proof; hosted half waits on rotation) → T-6.10 (binary-per-concept moat loop — DEPENDS ON T-6.9: re-teach must read curriculum-scoped) → T-6.4 remediation surface wires against T-6.10's engine.
3. **Cheap bank-early (S-41 owed, ungated):** rostering DB-wall proof — student token → POST /v1/admin/roster → expect DB-refusal. T-6.6 built but NEVER exercised through the live HTTP route; both principals exist (seed-demo-student). Capture as B2G evidence. Adjacent to T-6.9's proof obligation.
4. **Still live from S-41:** api HEAD verify before any api push (S-39 recorded a HEAD wrong; do not trust 04f40fb). T-6.4 cohort-chrome sweep.
5. **Password rotation: re-scoped (D-2).** No longer per-window — ALL rotations batched to final hardening stage. T-6.9 hosted chunks-RLS apply waits behind it; local proceeds.

# HEADS
- vault (Quintuple KB): 1dfb463 (PUSHED) — Arc-2 complete on remote
- platform 4d5d26c, api 04f40fb (UNVERIFIED), tutor d8cb63c, infra 57e10a2, frontend 48ea3a8 (HELD) — ALL unchanged (no code this window)

# COMPLETED LEDGER (7 vault commits — the Arc-2 curriculum-access arc)
- R29 v0.1.3 (aa7ccd3 + f38f734) — §4.1 curriculum_allocations FRESH authz-binding (class org_unit → curriculum_source). FK → R34. Admin-scoped DEFINER write. The noun.
- R22 v0.1.2 (ca15115) — RATIFIED. §3 can_read_source() helper + §5 Curriculum-Access SBAC overlay (incl. tutor-plane boundary → SPEC-P002 §6) + §6 chunks reassigned S1 → S1-base + overlay + agent_scope. The load-bearing isolation control.
- ADR-P002 v0.3 (db8d17d) — D4 subject-domain Scope instantiated. No new axis.
- R34 v1.0.1 (795c2d3) — §1 forward-ref to the access control (content vs access split). Patch-within-lock.
- R21 v0.1.2 (10f7964) — §4 registered curriculum_allocations in authz inventory. Closes the cross-doc loop.
- R33 v1.22 (1dfb463) — 2 NEW rows born planned: T-6.9 (curriculum-access enforcement) + T-6.10 (binary-per-concept moat loop). T-6.4 reconcile-annotated (DOD unchanged) → remediation points at T-6.10. Phase 6 = 10 rows.

# DECISIONS (this window)
- D-1 (founder vision): the moat must be LIVE for the minister, NOT honest-seamed. Inverts Brain's recommendation.
- D-2 (founder): all password rotations deferred to the final hardening stage, batched. S-33→S-41 hard gate re-scoped.
- D-3 (founder vision correction, LOAD-BEARING): the SCHOOL allocates class→textbook; the student NEVER self-enrolls (S-10 reaffirmed). Surfaced the genuine vault gap Arc-2 closes.
- D-4 (founder scope): engine corpus-general from day one; demo = one textbook on multi-subject-capable engine (Reading B); post-demo = 50+ class-11; moat = 7th-12th. R34 already anticipated ~51 books — no reshape.
- D-5 (founder sequencing): vault FIRST, then R33.
- D-6 (Brain technical, founder-aware): curriculum-access = instantiation of the deferred ADR-P002 D4 subject-domain Scope. Not a new axis.
- D-7 (founder ratification): R22 v0.1.2 chunks-RLS amendment ratified.
- D-8 (founder STANDING rule, MEMORY PROMOTED): Brain reads vault + recap before asserting; never memory alone. Memory authoritative for nothing.

# OPEN THREADS / TRACKED DEBT
Phantoms killed: "R29 amendments owed" — concept_progress + section_ref pin BOTH built+documented at R29 v0.1.2. SPEC-P001 already locks the full moat loop. No spec/DDL amendment owed.
Carried unchanged from S-41: frontend HELD 48ea3a8; api 04f40fb UNVERIFIED; T-6.4 sweep + T-6.5 harden; chapter_title() seam; chunks hosted rewrite = T-6.9 (hosted half gated on rotation); S-26→S-34 recap gap (unrecoverable, 9 sessions); R26/R27 counsel; tutor dev→main; Bedrock bearer (batched per D-2); GAP set; golden-set Stage-4+.
Pre-existing R21↔R34 gap: R21 C2 lacks R34 curriculum-grain tables — flagged R21 v0.1.2, separate reconciliation owed.

# R36 TIER-1 LESSONS
- The four-phantom window: memory carried 4 wrong facts, all corrected by the SSoT. A carry is a hypothesis until re-verified. Direct cause of D-8.
- Discovery SAVES work, isn't overhead: Arc-1 collapsed to nil because the design already existed.
- Two false-aborts, both Brain's arithmetic, caught before write, neither loosened to pass. Fix the count, never relax the guard.
- Cite sections not versions in changelog cross-refs (durable vs rots-on-bump).
- Read the doc's OWN changelog cadence before imposing one (patch vs minor vs rollup).

# PROTOCOL NOTE
Clean vault arc: 7 commits, every write SHA-pinned + assert-gated + anchor-counted + toplevel-guarded + explicit-path-staged + one atomic commit. R22 (load-bearing) authored→held→ratified before lock. Executor STOP-after-discovery breached intermittently (plan-dumps, post-STOP greps, one mid-packet compaction) — bytes verbatim each time, re-armed per packet, no miswrite. Dominant discipline: Brain reading live bytes over memory — paid for itself four times.
