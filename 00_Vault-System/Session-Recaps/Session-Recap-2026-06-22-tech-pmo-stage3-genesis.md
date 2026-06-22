---
title: "Session Recap — 2026-06-22 — Tech PMO (R33) authored & active; Stage-3 genesis + Phase-0 begun"
type: session-recap            # follows existing recap convention; normalize in the VMA type-enum pass
status: locked
version: v1.0
last_updated: 2026-06-22
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-22-tech-pmo-stage3-genesis.md
tags: [session-recap, edu-os, continuity, tech-pmo, stage-2, stage-3]
---

# Session Recap — 2026-06-22 — Tech PMO (R33) authored & active; Stage-3 genesis + Phase-0 begun

> Holds only what the PMO/register cannot. R33 owns the build tasks + status; R01/Master Index owns design-doc status. This recap owns session intelligence: decisions + reasoning, operating lessons, anomalies, where to resume.

## 1. RESUME HERE
- **Stage state.** Stage 2 (Tech PMO authoring) is **COMPLETE**. Stage 3 (Development) is **CURRENT** — but build work overran into this window past the stage boundary (see §3). The new window = Stage 3 proper, PK narrowed to the Edu-OS vertical.
- **Next action (recommended).** Before resuming deeper build, close the residual DESIGN gaps so the plan is genuinely locked: author **R34** (lesson ingestion) + **R35** (multimodal) and resolve the **R29 curriculum-grain gap** (T-2.10) — all triggered by AG sending the **EPUB**. The build track can proceed in parallel; it is dependency-clean up to T-0.3.
- **Build state.** Phase 0 — **T-0.0 genesis ✓**, **T-0.1 drift-freeze ✓**, **T-0.2 Half-1 ✓** (local: from-zero migrate = 22 base tables + 2 views + 44 policies; RLS suite **6/6 pass, 0 skips**). **Resume the build at T-0.2 Half-2** (hosted dev+staging in `ap-south-1` — AG's cloud lever; local-loop green ≠ deployed parity) → then T-0.3 (LiteLLM→Bedrock seam).
- **Vault HEAD:** `6e38796` — R33 v1.2, status `active`, PUSHED.
- **Code repos (LOCAL only — no GitHub remote by design):**
  - `edu-os-platform` HEAD `860a1d7` (genesis `72b5260` → `903c076` orphan-removal → `dca341e` conditional-SSL → `860a1d7` AGENTS.md). Local `.env` exists (gitignored, uncommitted). T-0.2 Half-1 evidence = run-output only — not a committed artifact yet (persistence is T-0.6/infra).
  - `edu-os-api` `c3a0f7f`, `edu-os-tutor` `117c97c` (branch `development`), `edu-os-frontend` `6ca2048` — cloned, untouched since genesis.
  - `edu-os-infra` — greenfield init (README commit).
  - `EDU OS/AGENTS.md` — instance operating model at the parent root; NOT committed (container, not a repo).

## 2. Decisions & Ratifications (this window)

**Portfolio architecture (the analogy).** This Claude project = the PORTFOLIO. Each chat = ONE stage (a "project"). Instructions = two layers: **Part A permanent** (verbatim every stage) + **Part B active** (swapped per transition). Memory + Part B reconfigured at each boundary. Reasoning: prevents context/memory collapse; destination stays visible from any stage; each transition is a one-layer swap, not a full rewrite.

**Six-stage map.** (1) Vault [done] (2) Tech PMO [this window] (3) Development (4) Commercial/GTM (5) Outreach (6) Finance-minister proposal.

**Pressure-test boundary (hard line).** Implementation/execution only. Runway, finance, resourcing, human/emotional risk are OUT — AG owns them, has backups. Sequence is dependency-driven, never runway-driven.

**Stage-2 deliverable — Tech PMO (R33) — AUTHORED & ACTIVE.** Homed in `08_Build-Guides`, `type: vertical-kb`. 43 task rows across Phases 0–6 (T-0.0–T-6.5) + §12 Execution Risks & Checkpoints. R33 = EXECUTION register (tasks/sequence/test-evidence); distinct from R01 = DESIGN register (frozen-doc status). R33 consumes the vault, never re-decides design.

**Method spine = the vault's locked disposition vocabulary** (R28): **KEEP / WIRE / EXTEND / REBUILD / FRESH**. Retired the Aligned/Migrate/Wire/Net-new labels — the vault's vocabulary was already locked.

**Definition of "green" (migration-aware).** Every task carries a definition-of-done + a dependency edge + a named test/evidence artifact. Evidence is a first-class column, not a Stage-3 afterthought. The B2G proof apparatus (infra repo) is itself a build lane and a hard Phase-0 exit. The `/proof` standard is the floor.

**Build order — backend-first, frontend-last** (affirmed; matches locked R31 Phase-6). Refinements: (1) design contracts against consumer journeys even before frontend code; (2) bake contract-freeze into each repo's DoD (no separate freeze phase); (3) a contract-validation pass before freeze; (4) frontend consumes a **curated** (not minimal) contract surface — hide plumbing, not capability. Frontend = migrate/wire/extend of a BUILT shell, not greenfield. Rejected the walking-skeleton (its only real benefit — early contract validation — is captured by the refinements; its payoff is an early demo, out of scope to Stage 6).

**Codebase genesis (Locked #5 restated for execution).** CLONE the academy repos (full git history) into new edu-os-named repos; academy repos stay UNTOUCHED and LIVE as the Phase-1 substrate + `/proof` deployment — clone, do NOT rename in place. Resolved the apparent Locked-#5 ("repos not renamed") conflict: #5 protected the live substrate; cloning honours it. **Genesis source = LOCAL working copies** (canonical), NOT the GitHub remotes. Branches: platform/api/frontend = `main`, tutor = `development` (audit-confirmed). Frontend genesis from LOCAL (deployed superseded). Repos live at `…/In-house/Edu OS/edu-os-{platform,api,tutor,frontend,infra}`.

**Lesson-module keystone (the "add-on" that opened the deep dive).**
- *Content model:* course-wise → **official-textbook-per-subject** (one-time config). The corpus boundary becomes the official state curriculum — cleanest boundary for a grounded/abstaining tutor, and zero content-authoring liability (you serve the government's own published book to its own students). Reinforces the moat.
- *Format (decisive, from the real 328-page Class-11 CS artifact):* PDF→MD is **disqualified** (dropped all 202+ images, 228 orphaned figure-refs, hierarchy flattened to ~1,006 same-level headings, reading order scrambled, character corruption). **PDF = canonical provenance (hashed); EPUB = ingestion source (clean reading order + hierarchy + pre-separated images with anchors); corpus = a structured chapter→section→concept tree (chunked + embedded + figure-linked + provenance-traced) — NOT a flat MD.**
- *Governance line — "render, never invent"* extract **authentic** figures; generate **only** retrieval descriptions for the index. Teaching content = 100% authentic figures + official text. Voice/video = transforms of the governed, cited turn output — present grounded content, never generate curriculum (protects R12 §7 grounding = the moat).
- *The backend is largely already DESIGNED in the locked vault* — AG's "new MD format / model-not-a-constraint / two-panel render" vision is mostly a rediscovery of locked design: SPEC-P003 (content-as-data), R08 §4 (LiteLLM L3 plane — config-driven, ap-south-1-pinned), R12 (grounded concept-level tutor). The genuinely net-new = the two architecture gaps.
- *Dual population path (architectural rule):* ingest-from-existing-PDF/EPUB (works today, zero government buy-in) AND native-authored-structured-format (future) both converge on the ONE locked corpus schema. Do NOT couple the engine to the government adopting a new format (chicken-and-egg B2G adoption blocker).

**Two architecture gaps (vault design, registered as prerequisites).** **Gap-A → R34** (content ingestion; vault deferred it in SPEC-P002 §6); **Gap-B → R35** (multimodal: figure/equation corpus elements + voice/video governed modality + lesson-playback manifest; the figure-corpus extension touches R12/R21/R22 → amendment-discipline). Both gate the lesson lane and T-2.7's real-corpus. Authored next, triggered by the EPUB.

**Demo data (deferred PMO task).** Synthetic by default (Q-A2-2); comprehensive at the institution/fiduciary level (student→guardian→teacher→school); the **minister surface is aggregate-only, k-floored, comprehension-only, base-table-denied** (ADR-P001/P002, RLS §5). Narrate the boundary AS the moat — the rich data exists; the government channel only ever sees governed aggregates, never a single student record. (Pick demo chapter at seed time — 11th uploaded vs the vault's 12th-CS reference.)

**Phase-specific build decisions (in R33).**
- **CapBAC seam (C14)** built at first-consumption as **T-3.1** (Phase 3) — its real consumers are the Phase-3 reasoners/Orchestrator; crypto deferred (seam-now, interface stable).
- **M2 split:** additive backfill (T-1.2) vs gated-destructive `users.role` drop (T-1.3).
- **Signals behavioural-exclusion gate = its own row (T-2.2)** — Locked #2 enforced at the write boundary, not by downstream filtering.
- **Retrieval reconciliation (T-2.7):** R28 "KEEP" = design unchanged; the un-mock is a WIRE. KEEP+WIRE; production-corpus depends on R34.
- **Phase-3 grain = split** (data-layer rows vs reasoner rows); structural invariants captured as **schema-level assertions** (no faculty perf-score; append-only ledgers; no-individual-lane; HITL admission decisions; boolean-only eligibility; no predictive columns).
- **Phase 6 authored FLAGGED** — every row `disposition: deferred (§7)` + `status: blocked — frontend-scoping session`; one-repo-vs-two surfaced; lesson/multimodal surfaces gated on R34/R35.

**Disposition-reconciliation amendment (R33 v1.1, pre-genesis §12 gate).** Validated R28's map against the 2026-06-19 audit. Folded in: **T-2.10** (FRESH curriculum grain chapters/sections/concepts — gates concept-level remediation; **VAULT GAP on R29**); **T-1.4 expanded** (remove api `rls.ts` hardcoded-UUID tenant fallback + ephemeral/default-key JWT fallbacks, not just user_metadata); **T-2.6 expanded** (api must add `POST /v1/tutor/audit` (404 today) + real audit_ref); **T-2.7 expanded** (`chunks` EXTEND with chapter_id/section + remove grounding/litellm stubs); **placement_outcomes** corrected (phantom — KEEP dropped).

**Codify-instance governance.**
- *Per-repo isolation:* five SOVEREIGN repos under a non-repo parent. Every git op scoped to one named repo; a **toplevel commit guard** (`basename $(git rev-parse --show-toplevel) == <target>` → abort) is mandatory; explicit-path staging only; one atomic, component-scoped commit per repo; each repo keeps its own refs for independent GitHub push.
- *Packet naming:* **VAULT PACKET** (→ Quintuple KB) vs **CODIFY PACKET** (→ a named edu-os-* repo). Header declares the target.
- *Config layering:* instance `AGENTS.md` at the EDU OS parent root (operating model; uncommitted) + a per-repo `AGENTS.md` committed into each repo (identity, stack, role, disposition map, DoD pointers — travels to GitHub). OpenCode `/init` writes repo mechanics; Brain adds the Edu-OS governance layer. `opencode.json` not yet created (defaults + AGENTS.md sufficient).
- *Tooling split (durable, cross-stage):* **Emergent = design-only** (frontend visual design; works only off a GitHub repo, cannot access local; credit-metered ≈₹16.5/credit — must receive a CLEAN, BUILDABLE package, TS errors pre-cleared in OpenCode, so credits buy design not setup). **OpenCode = ALL coding/integration/error-clearing (local).** **GitHub = handoff medium.** Frontend Phase-6 loop: clear 37 TS errors in OpenCode → push clean package → Emergent designs → push → OpenCode pulls + completes integration.

## 3. Patterns & Operating Lessons

- **Boundary discipline (this window's headline failure).** R33 was complete after the reverse-brainstorm + reconfigure; we then bled into Stage-3 build in the SAME window, after context was already heavy. **Stop-doing:** running the next stage's build payload inside the authoring window. **Keep-doing:** one stage per window — complete → reverse-brainstorm → reconfigure Part B + memory → **OPEN A FRESH WINDOW** for the next stage. The portfolio architecture exists to prevent this collapse; honour it.
- **Author from VERBATIM source, never a summary (most expensive recurring lesson).** Brain built edit anchors from Hands' paraphrased summaries → a non-greedy Phase-2 regex (`.*?[tasks to populate]`) forward-matched across the Phase-3 bullet and **ate it** (placeholder tokens were non-uniform: `[tasks to populate]` vs `[tasks]`); the count-assert passed because it counts tokens, not identity. **Fix (permanent):** read exact bytes (`sed`/`grep`) before authoring any anchor; mechanical raw-dump, not "read and report"; **exact-string, next-heading-bounded replacement** that fails safe (no match → abort), never forward-spanning regex.
- **Validate ALL preconditions across ALL files BEFORE any write (multi-file atomicity).** The close-out packet wrote R33 first, then tripped an IDX assert → a non-atomic partial write. Check every precondition first; only then write.
- **Verify by reading, not by trusting the dashboard.** When Hands returned a status summary instead of raw output, Brain re-demanded literal output and folded integrity re-checks into the next packet's asserts. Related: Hands occasionally pasted **stale prior output** (shell history) instead of running the new block — caught by checking for expected headers.
- **Prove tests actually RAN (silent-skip = false green).** The platform RLS suite skips silently if Supabase is unreachable or `SERVICE_ROLE_KEY` is unset. The final run initially produced empty `.env` values because `eval "$(supabase status -o env)"` and the file write ran in **separate shell invocations** → empty expansion → silent skip. Fixed by single invocation. Always run a skip-check.
- **Hands handled failure correctly — keep this.** On an assert failure Hands did NOT force the broken write; it located the real bytes, re-did the edit verbatim, and reported the deviation transparently.
- **Register/commit hygiene.** Batch register status-transitions to real checkpoints (no commit per micro-step). Explicit-path staging only; never `git add -A`. The Master Index is a DOCUMENT register, not a task tracker — don't mirror task counts; it transitions once (draft→active) at authoring completion.
- **The `.env`-per-repo pattern is a feature.** No clone carried a `.env` → each repo gets a fresh local `.env` (gitignored). Nothing sensitive in git; this is the recurring shape of T-0.4.

## 4. Anomalies & Drifts Surfaced

- **"23 tables" overcount.** Audit said 23; reality is **22 base tables + 2 views + 44 policies** (confirmed by the from-zero migrate proof). R33 §12 + the v1.2 changelog still carry "23". **HOUSEKEEPING:** correct to "22 + 2 views" at the next vault touch.
- **R29 curriculum-grain gap (vault gap).** `chapters/sections/concepts` designed in R13, absent from R29's FRESH-DDL inventory AND the BUILT substrate. Concept-level remediation (Locked #6) + M5 concept-regrain depend on them. Captured as **T-2.10**; needs an **R29 amendment** (coupled to R34).
- **Disposition staleness confirmed.** Retrieval tagged KEEP but **mocked** (VectorService/KeywordService/RrfEngine commented out, `MOCK_RETRIEVAL=true` default, `tenant_id` extracted but unused) → T-2.7. corpus-boundary = intent-only. `placement_outcomes` = **phantom** (in no migration).
- **Security: hardcoded-tenant fallback (audit-summary missed it).** `api/src/middlewares/rls.ts` resolves tenant via `decoded.tenant_id → app_metadata → user_metadata → a hardcoded UUID` — a no-valid-claim request silently lands in a fixed tenant = cross-tenant leak. Plus ephemeral/`default-key` JWT fallbacks. All folded into T-1.4.
- **Tutor audit-write posts into the void.** `AuditClient` POSTs to `/v1/tutor/audit` (api does not serve it → 404), with a faked `audit_ref` and a `console.error` DLQ. T-2.6 expanded.
- **`migrate.ts` is destructive** (`DROP SCHEMA public CASCADE`); a clone could have carried academy's `DATABASE_URL`. Resolved: the clone carried **no `.env`**. `pipeline/check_db.ts` still hardcodes SSL (same footgun pre-fix) — flagged for local use.
- **BUILT ingestion pipeline exists.** `pipeline/parser.ts` + `upsert.ts` = markdown → 512-token/76-overlap chunks → embed (Nomic/Ollama) → `chunks`. Relevant to T-2.7 / R34 — extend it, don't start fresh.
- **`@academy/contracts`** package name is legacy inside `edu-os-platform` — rename is a later Migrate decision.

## 5. Open Threads

- **§12 critical-path long-lead dependencies (start in parallel from Stage-3 day one):**
  - **R26/R27 counsel sign-off** — gates T-2.9 content (lawful-basis matrix, framework crosswalk, AI-risk register), P3-Compliance, government-lane reality. External; AG's lever.
  - **Frontend-scoping session** — gates ALL of Phase 6 + one-repo-vs-two. The Emergent design-only constraint is now a concrete input (leans toward one repo; "clear 37 TS errors" is a hard gate before Emergent opens the repo).
  - **R34/R35 + R29 curriculum-grain resolution** — the residual DESIGN work; gates the tutor lesson lane and T-2.7's real-corpus. **Pending AG's EPUB.** A one-chapter ingestion spike (Ch. 2 Number Systems — worst case: spatial math + tables + figures + its own evaluation items) validates Gap-A/Gap-B on real content.
- **T-0.2 Half-2** — hosted dev + staging in **ap-south-1** (residency pin), config at parity, as the deploy target for backend-green + the infra-green Phase-0 exit. AG's cloud lever. T-0.2 is NOT done in R33 until this lands.
- **Concept-decomposition uncertainty** — textbooks give chapter→section (recoverable from numbering) but not "concepts"; deriving concept boundaries + mapping each to teaching content + the right assessment items is the highest-uncertainty piece of the lesson lane. (The textbook ships its own Evaluation/Workshop/Activity items — native assessments; map them, don't author them.)
- **Per-repo `AGENTS.md`** authored for `platform` only; api/tutor/frontend/infra created lazily when first worked.
- **`opencode.json`** for the codify instance not yet created (defaults + AGENTS.md sufficient).
