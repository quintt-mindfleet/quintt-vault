---
title: "MindFleet Academy Platform — Tech PMO & Execution Register"
type: vertical-kb
status: living
version: v1.32
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
governs: "Consolidated cross-repo epic-level execution status for all 5 MAP repos (academy-platform, academy-api, academy-tutor, academy-infra, academy-frontend), reconciled against FULL-STACK-AUDIT-2026-08-12.md as ground truth, with RAG status and completion metrics for at-a-glance readiness."
related:
  - "[[Academy-Platform-PMO-and-Master-Index-v1.0]]"
  - "[[PMO-academy-platform-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[PMO-academy-tutor-v1.0]]"
  - "[[PMO-academy-infra-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
  - "[[AP-S8-Blocker-and-Screen-Tracker]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
vault_path: "Quintuple-KB/07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Academy-Platform-Tech-PMO-and-Execution-Register-v1.0.md"
tags: [academy-platform, tech-pmo, execution-register, build-state, rag-dashboard]
---

# MindFleet Academy Platform — Tech PMO & Execution Register

> The EXECUTION register. Consumes the 5 per-repo PMOs (the epic/story source of truth —
> IDs, KB-cites, acceptance criteria) and never re-decides scope. Answers one question the
> 5 separate files cannot: **what is the true build state of the whole vertical, right now,
> at a glance.** Mirrors [[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]] (R33)'s two-register
> model: [[Academy-Platform-PMO-and-Master-Index-v1.0]] = design register, this = execution
> register.

---

## §0 — RAG Status Dashboard

**As of 2026-08-12, this register is reconciled against FULL-STACK-AUDIT-2026-08-12.md,
not session-recap inference.** Prior Session-Evidence methodology is superseded for all
rows covered by the audit. Every color below is the audit's own classification mapped to
the four-state model — nothing is inferred, nothing is guessed.

**Legend (four-state model)**
- 🟢 **Green** = **Done** — audit says `BUILT-MATCHES`, story/epic AC fully met, no open bug.
- 🟡 **Amber** = **Done (bug open)** OR **Built, not spec-aligned** — audit says
  `BUILT-DEVIATES` with a confirmed bug, or a reasonable implementation deviation.
- 🔴 **Red** = **Not Started** — audit says `ARCH-ONLY` / `PMO-ACCURATE` (confirmed absent).

### Overall

| | 🟢 Green | 🟡 Amber | 🔴 Red | Total | % Green |
|---|---|---|---|---|---|
| **MAP vertical** | **38** | **3** | **15** | **56** | **67.9%** |

```
🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢 🟡🟡🟡 🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴
```

### By repo

| Repo | 🟢 | 🟡 | 🔴 | Total | % Green | Scan |
|---|---|---|---|---|---|---|
| academy-api | 7 | 1 | 0 | 8 | 88% | 🟢🟢🟢🟢🟢🟢🟢🟡 |
| academy-tutor | 7 | 1 | 0 | 8 | 88% | 🟢🟢🟢🟢🟢🟢🟢🟡 |
| academy-platform | 7 | 1 | 0 | 8 | 88% | 🟢🟢🟢🟢🟢🟢🟢🟡 |
| academy-infra | 4 | 0 | 4 | 8 | 50% | 🟢🟢🟢🟢🔴🔴🔴🔴 |
| academy-frontend | 13 | 0 | 11 | 24 | 54% | 🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🟢🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴🔴 |

**Read this, not the individual PMOs, for "how much is done."** The audit confirms the
back three repos (api, tutor, platform) have shipped substantial real, deployed work that
their own PMO `Status` columns still show as `Not Started`. **The rise in Amber vs v1.1 is
expected and truthful**: the four-state model strictly moves every confirmed-deviation
epic out of Green — e.g. the relay G3 bug (AP-E5), the style-mode 4-of-6 bug (TU-E4), the
audit-substrate bugs (TU-E6) are now Amber where session evidence once guessed Green.

**Note on the count:** academy-infra is now tracked as 8 discrete epics (IN-E1…E8) per the
audit's per-epic classification — previously grouped as 3. Total went 35 → 40 solely from
that granularity change. **Phase-3 partial close 2026-08-13:** IN-E1, IN-E3, IN-E4 flipped
→ Green (CI live across 3 repos; secrets rotation policy + grep verified; leakage-grep in
CI adversarially verified). academy-infra 0 → 3 Green (38%); IN-E2/E5/E6/E7/E8 remain Red.
academy-frontend row corrected 2026-08-15 (AP-S8): **13/24 screens real, E2E-verified** —
full list and evidence in [[AP-S8-Blocker-and-Screen-Tracker]] §3; 11 not built (Faculty 4,
Utility 4, public cert-verify, assessor consoles, lesson-player protection layers). The
previously-flagged **"blocking two-diverged-checkouts" condition is RESOLVED** — confirmed via
git-topology analysis (merge-base ancestor check + route-inventory diff) as a stale/superseded
local checkout, not a live fork (see [[PMO-academy-frontend-v1.0]]). Per-repo unit now differs
from the other four repos — see tracking-unit note below.
**RAG counts scale of tracking, not effort.**

**§0 2026-11-06 AUDIT RECONCILIATION — FULL-STACK-AUDIT-2026-11-06.md:** A fresh audit was run across all 5 repos on 2026-11-06. Key findings vs the August baseline:
- **Live deployment confirmed:** Frontend at `4d774590` (r26), API at `4ad482c` (m6-backend). Both healthy on EC2. All public pages return HTTP 200.
- **Migration chain:** Now through `0102` + timestamped files (`20261104141849`, `20261104225141`, etc.) — nearly tripled from the August `0001-0033` claim.
- **Frontend:** Materially beyond "13/24 screens." Route groups present: auth (login/signup/forgot/reset/onboarding), learning (dashboard/my-learning/programmes/courses/modules/lessons/assessments/progress), settings (account+preferences+billing+token), credentials, faculty, utility, public. The screen-level count is stale; the app is materially more complete.
- **API:** 95+ endpoints confirmed. New since August: analytics (7 endpoints), mastery, activity save/retrieve, per-item assessment feedback. All public endpoints return 200.
- **Deploy path:** Fly.io confirmed decommissioned. EC2 (15.252.127.16) is the active target. Caddy reverse proxy. Docker compose for frontend + API.
- **`public.offers` table:** Still missing from migrations — highest-priority platform gap. Not found in any migration file.
- **Enrollment status mismatch:** Still open — TS union and DB check constraint drift persists.
- **INC-001:** Unverified — needs admin context to test.
- **AP-053 (Bedrock DPA):** Not proven complete — no evidence of hard DPA gating in code.
- **TU-E8 (RAGAS):** Needs latest report verification — not re-run in audit.
- **OpenAPI CI lane:** Still not wired — schema generation behind code.
- **A full epic-level re-classification is needed to recompute exact RAG counts.** The 2026-11-06 audit is high-level (no SSH access, no auth-required API checks, no test suite re-run). Updates below reflect what the audit confirms; remaining rows need the deep audit for re-classification.

**§0 2026-11-07 FDE PROGRAMME INTEGRATION — PARTIALLY BUILT, NOT REGISTERED:** The FDE programme integration exists in three of five repos but was never registered as a standalone epic or build packet in either PMO tracker. Confirmed state:

- **Platform (schema):** DONE. Migration `20261104141849` applied to production. `enrollments_program_check` and `certificates_program_check` now `('ai_governance','fde')`. `payments.sku` nullable with `('ai_governance','fde','bundle')`. `modules.programme` column added. `coupons_program_check` dropped. (N-373, N-374)
- **API:** PARTIAL. Programme constants, scoped access, 402 gate, bundle ledgering built per BUILD-CATALOGUE-021. Committed at `9a715b9`. (N-380)
- **Frontend:** PARTIAL. `/programmes`, `/programmes/fde`, `/programmes/fde/enrol` routes committed at `2c2f9c6` (N-386) but undeployed — r11 excluded them (N-397). 36-lesson FDE syllabus as static JSON in `fde-syllabus.ts`.
- **Content packs:** NOT STARTED. 36-lesson syllabus is static JSON in code, not a DB content pack.
- **Completion tracker I-04:** was "NOT STARTED" — updated to "PARTIALLY COMPLETE" on 2026-11-07.
- **BUILD-CATALOGUE-021:** not registered in Master Index. Registered as open item 14.

**§0 2026-11-07 AWS ACTIVATE CREDIT + SUPABASE MIGRATION — APPROVED:** Founder has secured $1,000 AWS Activate credit (ID 10070096768, valid 2026-11-01 through 2028-12-01). Credit already consumed ~$0.89 in Oct 2026 (EC2, VPC, S3, Secrets Manager, KMS, Data Transfer). At current usage, credit lasts ~25 months. Founder has approved migrating the database from Supabase to AWS RDS PostgreSQL — overturning the v1.0 ADR-ENG-002 rejection. Rationale: (1) credit covers all infrastructure; (2) eliminates Supabase as dependency; (3) accelerates 18 of 87 enterprise readiness tasks; (4) enables RDS features Supabase free tier cannot provide (PITR, Multi-AZ, read replicas, encryption at rest, connection pooling). Five-phase migration plan: database (Weeks 1-2), storage (Week 3), auth (Weeks 4-5), observability (Week 6), cache (Week 7). See `02_Functions/03_Engineering-and-Technology/AWS-Activate-Credit-and-Supabase-Migration-v1.0.md` for full analysis. ADR-ENG-002 updated to v1.5.

**§0 2026-11-07 ENTERPRISE READINESS PLAN — M43:** A comprehensive enterprise production readiness plan was authored (87 tasks, 13 areas, 4-phase 32-week roadmap). Covers SOC 2, OWASP ASVS, 12-Factor App, GDPR/DPDP, ISO 42001, NIST AI RMF. Key finding: the platform has strong functional code (101 endpoints, 47 routes, 105 migrations) but lacks enterprise-grade engineering controls (secrets management, SAST, observability, CI/CD automation, compliance documentation, AI governance). Registered as M43 in Master Index. See `Enterprise-Production-Readiness-Plan-v1.0.md`.

**§0 2026-11-06 DEEP AUDIT — DEEP-AUDIT-2026-11-06.md:** A deep, repo-by-repo audit was executed. Exact counts from the live code:

| Metric | Count | Breakdown |
|--------|-------|-----------|
| Commits since Aug 16 | **465** | platform 131, api 102, tutor 13, infra 22, frontend 197 |
| Files (repo root) | **1,659** | platform 557, api 556, tutor 88, infra 38, frontend 420 |
| Frontend route files | **47** | (was "13/24 screens" in August) |
| API route registrations | **101** | (was "95+" in August) |
| Migration files | **105** | head: `20261106120000_me_analytics_foundations.sql` |
| Tables implied | **42** | (from migration chain + schema) |
| Frontend tests | **91/91 passing** | 7 test files |
| API tests | **Blocked** | pnpm gate (`ERR_PNPM_IGNORED_BUILDS`) |
| Tutor tests | **Blocked** | same pnpm gate |
| Platform tests | **1/1 passing** | rls.test.ts |

Frontend route groups confirmed: auth (login/signup/forgot/reset/onboarding), learning (dashboard/my-learning/programmes/courses/modules/lessons/assessments/progress), settings (account+preferences+billing+token), credentials (certificate/capstone/viva/verify), faculty (escalation/review), admin (overview/analytics/students/capacity/coupons/orgs), public (landing/pricing/programmes). `faculty/review` is placeholder. Duplicate `/preferences` and `/account/preferences` still need canonicalization.

API route modules confirmed: health, profile, consents, modules, lessons, progress, moduleProgress, mastery, events, assessments, capstone, viva, assessor, relay, escalations, payments, coupons, enrollments, programmes, offers, me, orgs, certificates, signals, admin/*, webhooks. All M6 endpoints verified present: analytics (7), mastery, activities (GET/POST), assessments/submit, preferences (GET/PUT), billing, consents, enrollments.

**`public.offers` confirmed still missing:** `academy-api/src/routes/offers.ts` queries `FROM public.offers`. Frontend calls `apiClient.getOffers()`. No migration creates it. Highest-priority platform gap.

**TU-E8 RAGAS confirmed still failing:** v3 report: 32 total, 30 answered, 1 abstained, 1 insufficient, 3 passed / 28 failed. faithfulness 0.971 ✅, contextRecall 0.872 ✅, contextPrecision 0.656 ❌ (0.80), answerRelevancy 0.831 ❌ (0.85). Still waivered, NOT passing.

**Tutor source structure confirmed:** `src/generation/` (prompt builder, style router, LLM providers), `src/pipeline/` (abstention, audit, escalation, grounding, hashing, sanitization, scope-out classifier), `src/retrieval/` (auth, DB, keyword search, RRF engine, vector service), `src/golden/`, `src/ragas/`, `src/api/`. 6 style modes: standard, simple, conversational, eli5, exam, quiz. Scope-out classifier in `src/pipeline/scope.out.classifier.ts` with dedicated tests.

**DPA gate:** No evidence of hard DPA gating in code. Still "not proven closed."

**Untracked work:** The deep audit confirms the active code contains work materially beyond the stale PMO register. The frontend route inventory (47 files) and the migration chain (105 files) are the strongest examples. No work was found that is completely absent from both the build packets AND the code — the build packets accurately capture what exists, but the PMO registers were never updated to reflect it.

**§0 2026-11-06 FE-E ROW UPDATES (from audit §5):**
- **FE-E1 (App shell & stack):** → **BUILT-MATCHES.** App shell deployed and live. M1 geometry fix (r18) verified. Diverged checkouts resolved (confirmed dead branch in August). Design system tokens all present (`--ink`, `--accent`, `--warn`, `--danger`, etc.).
- **FE-E4 (Core learning surfaces):** → **BUILT-MATCHES.** Dashboard, my-learning, programmes, courses, modules, lessons, assessments all present and live. M6 lesson screen (phase stepper, 6 activity types, CodeMirror 6, embedded assessment) deployed and verified at 1280px + 390px.
- **FE-E2 (Auth/tenant session):** BUILT-DEVIATES — auth flows exist (login/signup/forgot/reset/onboarding). Still not fully verified for tenant isolation.
- **FE-E3 (Contract consumption layer):** BUILT-DEVIATES — frontend consumes API via hand-typed client. Still not SSOT but functional.
- **FE-E5 (Governance-UI rendering):** BUILT-DEVIATES — tutor UI still mock. Citation/abstention components exist but not on live chat surface.
- **FE-E6 (Tutor chat + style selector):** BUILT-DEVIATES — tutor.tsx still mock.
- **FE-E7 (Assessment/mentor surfaces):** BUILT-DEVIATES — faculty surfaces partial/placeholder.
- **FE-E8 (Accessibility & mobile):** ARCH-ONLY — not verified.

**Epic-vs-screen tracking unit — FLAGGED for masterpod/Founder decision (2026-08-15), not resolved here.**
The academy-frontend row now tracks at **screen level (24 screens)** while the other four repos
stay at **epic level (8 epics each)** — the vertical total mixes units. Per the AP-S8 close-out,
the old 8-epic FE-E1…E8 model (all "Built, not spec-aligned") is stale relative to screen-level
reality. Two options pending decision: **(a)** adopt a screen-level tracking unit for
academy-frontend going forward (matching how the other 4 repos are tracked per-epic, per-epic
unit) or **(b)** explicitly record that FE-E* epic classifications are superseded by
[[AP-S8-Blocker-and-Screen-Tracker]] until a full epic-level re-audit happens. Also pending:
within the 13 "real" screens, strict four-state reclassification of qualified screens (Payment
blocked-downstream, Viva/Certificate honest-empty-state, Lesson-player/Capstone partial) may
shift Green→Amber — left for that same decision, not silently resolved here.

**§0 reconciliation (v1.14):** verified the dashboard count logic contains **no "93.75%"
input** — that figure (30/32) was the error-share of the crashed pre-run, never a scored
pass rate, and never entered the epic-count RAG totals; the 23/11/6/40 (57.5%) recompute
stands unchanged. Flagged for ctopod review (exact prior computation of the 93.75%-adjacent
narrative isn't traceable from this correction packet).

**§0 AP-S9 cross-post (2026-08-16):** academy-api **payment activation path closed** —
blocker #2 done: `POST /v1/admin/payments/{id}/verify` live (commit `b939881`, live E2E
13/13, `scripts/e2e-admin-verify.ts`; reuses shared verifyPayment transition — status
`succeeded`, the spec's `verified` wording confirmed stale); blocker #1 downgraded to
in-progress: RAZORPAY_KEY_ID/RAZORPAY_KEY_SECRET set (2026-08-16), RAZORPAY_WEBHOOK_SECRET
pending exact event-type confirmation (AP-S9-P4) — config-only, no engineering gap. Evidence:
[[AP-S8-Blocker-and-Screen-Tracker]] §2 #1/#2 + §6. §4 audit epic table (AP-E7 payments row)
untouched — frozen historical audit classification, not a live-status line.

**§0 AP-S9 cross-post #2 (2026-08-16):** academy-platform **curriculum seeding now in
progress** — blocker #3 downgraded 🔴→🟡. Full 25-session curriculum (10 Tier 1 + 15 Tier 2)
built, seeded, and verified in **DEV database only** (AP-S9 P8-P22); every session verified
via SQL + API GET. Remaining to close: (1) production seeding — deliberate decision not yet
made; (2) frontend lesson-player rendering verification — API confirmed correct, UI
unconfirmed. Content defects caught/fixed during build (P15, P22 template placeholders; P16
DPDPA factual correction). No §0 totals change — counts track epics, not blocker status.
Evidence: [[AP-S8-Blocker-and-Screen-Tracker]] §2 #3 + §7.

---

## §0.5 — Critical Path Sequence (authoritative build order)

> **Rule: work items are picked in phase order. Do not start a Phase N+1
> item while any Phase N item remains open, except where explicitly marked
> parallel-safe within a phase.** This section is the single source of
> truth for "what's next" — if it conflicts with a verbal instruction from
> a prior session, this section wins unless Brain explicitly supersedes it
> here with a version bump.

> **The one fact that reorders everything:** AP-E5, AP-E6, and TU-E7 are the
> same bug (relay G3 reason-string mismatch, tracked once at
> `AP-E5-S1-T-BUG1`). Fixing it once flips all three epics Green
> simultaneously. This is why it leads Phase 1.

> **TOP PRIORITY (elevated 2026-08-13, decision now RESOLVED 2026-08-13): the
> LiteLLM/Bedrock-host decision.** **Founder ruling 2026-08-13 resolves the
> model-family half: ADR P-001 v1.0.3 — AWS Bedrock Mantle open-weight (GLM-5,
> GPT-OSS-20b, Qwen) via the existing academy-litellm gateway is PERMANENT for
> launch (classic bedrock-runtime/Claude NOT available on this AWS account
> entitlement). This closes the ADR P-001 canonical-vs-reality deviation. The
> hosting half is likewise settled as Fly.io Mumbai (bom) per AP-S3 (academy-litellm
> live, inference-tested).** What remains is ENGINEERING, not decision: (1) the
> RAGAS harness / TU-E8 generation path now produces real scored runs — three real
> scored runs committed (`ragas-report-AP-S5{,-v2,-v3}.json`); latest v3 gate FAIL:
> faithfulness 0.971 ✅, contextRecall 0.872 ✅, answerRelevancy 0.831 ❌ (0.85),
> contextPrecision 0.656 ❌ (0.80) — the two failures are quality-polish gaps (not
> safety; faithfulness/hallucination protection passes); (2) a clean TU-E8
> 32/32-attempted pass is the eventual close condition, but **soft launch is not
> blocked on it — Founder WAIVER 2026-08-13 (see §4 item 1 / TU-E8 row): accepted
> as launch baseline with conditions (IN-E7 unwired, precision/relevancy first
> post-launch patch, user-facing tuning flag at launch)**; (3) full E2E scope_out
> proof through real generation still pending. TU-E8 stays Amber (waivered, NOT
> Green); IN-E7 stays Red (unwired per waiver condition 1).

> **Standing rule — verify live, not committed:** a `git push` is not
> evidence a fix is active. Twice in this build (citation-heading fix,
> AP-E5-S1-T-BUG1) a fix was verified against stale deployed code because
> deployment wasn't confirmed before testing. Every fix packet from here
> forward must include an explicit deploy-version check
> (`flyctl releases` / equivalent, confirm a NEW version exists with
> today's timestamp) as its own step, before any live-behavior test runs
> against that fix. This is not optional discovery — it is the
> precondition for a live test meaning anything.

> **The one cross-phase dependency that cannot be skipped:** PL-E5 (contracts
> codegen) in Phase 2 must complete before Phase 8 (frontend) FE-E3 begins.
> Building frontend against types that get regenerated later is exactly the
> rework this sequence exists to prevent. Do not defer PL-E5 to "whenever
> frontend needs it."

### Phase 1 — Independent bug fixes (parallel-safe within phase)

| Item | Ref | Closes | Status |
|---|---|---|---|---|
| Relay G3 reason-code fix | AP-E5-S1-T-BUG1 | AP-E5, AP-E6, TU-E7 → Green | ✅ Closed 2026-08-12 — both halves verified live (row evidence in PMO-academy-api-v1.0.md) |
| Model field + audit_ref UUID | TU-E6-S1-T-BUG1/T-BUG2 | TU-E6 → Green | ✅ Closed 2026-08-12 — live-verified model 'bedrock-sonnet' + monotonic ULID 01jvrqh8e1020DQHE0KPHHQVRQ (commit 5554207) |
| Style-mode naming | TU-E4-S1-T-BUG1 | TU-E4 → Green | ✅ Closed 2026-08-12 — template names exam-prep/quiz-me; live-verified distinct exam-prep/quiz-me responses (commit 2c573ce) |
| schema.sql cleanup | AP-E8-S3-T-BUG1 | AP-E8 partial | ✅ Closed 2026-08-12 — init-db derives from migration chain (0001-0031), no deploy needed (commit 15cac3f) |
| PL-E3 migration-numbering doc correction | — | PL-E3 → Green | Open — deferred (reference-only zone, BUILD-PL-001 §4.1; separate authorized pass required) |

No infra dependency. **Phase 1 est. revised: 20–28h (was 15–20h) — AP-E5-S1-T-BUG1 required a schema migration, not just a code fix.**

> **Phase 1 status 2026-08-12: 5 of 6 items closed.** All 5 closed with verified evidence — 3 with live-verified behavior (relay G3, TU-E6 model/audit_ref, TU-E4 style modes), 2 as code/doc fixes requiring no live verification (AP-E8 schema.sql cleanup — local dev tooling; relay G3 unit-tested). **The single remaining open item is PL-E3 (BUILD-PL-001 §4.1 row-0008 migration-numbering doc correction), explicitly deferred as a separate authorized pass — NOT confirmed done. Phase 1 is not fully closed; Phase 2 (Platform hygiene) may proceed per §0.5 sequence once PL-E3 is either completed or explicitly waived.**

### Phase 2 — Platform hygiene (parallel-safe within phase)

| Item | Note | Status |
|---|---|---|
| PL-E5 contracts codegen + conformance test | **Blocks Phase 8 FE-E3 — do not defer** | ✅ Closed 2026-08-12 — SSOT consolidated (10 paths), codegen + real consumption, conformance script drift-tested (commits 84af166/72dd443) |
| PL-E6 command lane (C6) | Independent | ✅ Closed 2026-08-12 — G5 self-audit live-verified (commit dae2ace); Founder sign-off pending (see §4) |
| PL-E4 leakage-grep + swap scripts | Script authoring only — automated CI trigger is Phase 3, not this | ✅ Closed 2026-08-12 — scripts authored+tested (commit 7eb8aa8); CI wiring = Phase 3/IN-E4 |
| AP-045 golden set expansion beyond 5 cases | Curriculum-ops content work — start in parallel, no eng blocker | ✅ Closed 2026-08-12 — 32 cases, 100% chapter coverage (30/30), live-verified (commits 2ea0c61/025c1db) |

Est. 30–40h.

> **Phase 2 complete 2026-08-12.** All four items closed with evidence (commit SHAs above). Next: Phase 3 — Infra foundation (IN-E1/IN-E3 first).

> **Standing note — golden-set chunk-ID drift risk:** any re-ingest that changes chunk
> boundaries can invalidate golden-set citations silently (confirmed empirically 2026-08-12
> — 3/58 IDs drifted from a single re-ingest). TU-E8's harness build (Phase 4) must validate
> `verified_citation_chunks` resolve against the live index as a pre-check, not assume they
> are static.

### Phase 3 — Infra foundation (sequential: IN-E1/IN-E3 first)

| Item | Depends on | Status |
|---|---|---|
| IN-E1 CI/CD platform | — (foundational) | ✅ Closed 2026-08-13 — CI live across all 3 repos (lint/build/test on push; PAT-authenticated for private @academy/contracts). Evidence: api `10f8c9b`/`02977a7`, tutor `6619dbf`, platform pre-existing ci.yml. Staging/prod env tiers + RAGAS lane remain per IN-E1-S2/S3 |
| IN-E3 secrets management | — (foundational, pairs with IN-E1) | ✅ Closed 2026-08-13 (engineering scope) — rotation-policy doc (`academy-infra/runbooks/secrets-rotation-policy.md`, `c6ec627`) + secrets-grep verified. One pending Founder action: repo-admin PAT/secrets verification (token-scope wall) — non-blocking |
| IN-E2 deploy targets formalization | IN-E1 + IN-E3 | Open — decision RESOLVED 2026-08-13 (ADR P-001 v1.0.3, Fly.io Mumbai permanent per §3 IN-E2 row); remaining scope is deploy-target-map formalization, engineering not decision |
| IN-E4 CI-trigger wiring (automation only) | IN-E1 + Phase 2's leakage-grep script | ✅ Closed 2026-08-13 — leakage-grep workflow in academy-platform (`b5c307f`), adversarially verified (trip fails / clean passes); swap manual Founder-gated (`7eb8aa8`). Auto-HNSW build lane + rollback runbook remain Phase 6/IN-E4 long-tail |
| IN-E6 E2E + contract-conformance (correct repo per ADR P-004) | IN-E1 | Open — tutor CI (`6619dbf`) landed a first test-lane slice 2026-08-13; full E2E + infra-hosted contract-conformance still open |

Est. 35–50h. Real prerequisites — cannot be shortcut.

### Phase 4 — RAGAS pipeline (strictly sequential, no parallelism)

1. TU-OPEN-005 framework decision (Brain-owned, not Codify)
2. TU-E8 harness build (consumes Phase 2's expanded golden set)
3. IN-E7 CI gate (wires TU-E8 into IN-E1's CI)

Est. 35–50h. Each step requires the prior step's output — do not attempt
to parallelize.

### Phase 5 — Observability + remaining infra

| Item | Depends on | Status |
|---|---|---|
| IN-E5 Langfuse/Metabase/Grafana | IN-E1 + IN-E3 | **Split:** Metabase ✅ CLOSED 2026-08-13 (live, verified real data — see §3 IN-E5 row); Langfuse DEFERRED to post-launch (IN-D8 v1.0.2); Grafana DEFERRED to post-launch (IN-D8 v1.0.3) — metrics exposition (prom-client + `/metrics` on both services) ✅ DONE + banked, only last-mile Cloud wiring deferred |
| IN-E8 pre-launch gates | IN-E5 | Open |

Upgrades AP-E5-S3/TU-E6-S3 from partial to fully aligned. Est. 20–30h.

### Phase 6 — Platform swap closure

Wire Phase 2's swap script into Phase 3's CI trigger → PL-E4 full Green.
Est. 4–6h.

### Phase 7 — Launch gate

**✅ CLOSED 2026-08-13 — Phase-1 ratified as COMPLETE (Founder: Anand Ganesan).** PL-E8 full closure: AP-048 runbook ratified, AP-049 amendment done, launch checklist locked. This phase confirmed Phases 1–6 passed. Est. 15–20h eng.

**AP-053 (Bedrock DPA) — SCOPED FEATURE GATE (2026-08-13 Founder ruling), not whole-launch-blocking.** Gates only the tutor's live-generation surface (Bedrock inference on live student queries per ADR P-001 FIX-3). Enrollment/payment/onboarding proceed independent of DPA. Legal track (AWS DPA via AWS Artifact + DPDPA read) runs in parallel with the frontend rebuild. Engineering: DPA-status flag + honest pre-DPA in-product state ("your AI tutor activates within [X]...") folds into frontend rebuild scope, alongside the TU-E8 "in active tuning" flag. See §4 item 2.

### Phase 8 — Frontend (explicit last priority, strictly sequential)

> **AP-S8 reconciliation note (2026-08-15):** the FE-E2…FE-E8 sequence below is stale relative
> to shipped reality — the Learning group (Progress, Course overview, Module overview, Lesson
> player, Assessment) and Credentials group (Capstone, Viva, Certificate) screens are real and
> E2E-verified, while Faculty and Utility groups remain unbuilt. Screen-level tracking lives in
> [[AP-S8-Blocker-and-Screen-Tracker]] §3. Per packet scope, this phase structure is **not**
> rewritten here — full Phase 8 reconciliation is deferred pending the §0 tracking-unit
> decision (flag, not fix).

1. Canonical-checkout decision (Brain-owned, blocking prerequisite)
2. FE-E2 auth isolation
3. FE-E3 SSOT contract client — **consumes Phase 2's PL-E5 output**
4. FE-E4 core surfaces reconciliation
5. FE-E5 governance UI wired to real chat surface
6. FE-E6 tutor.tsx wired to backend (needs FE-E3 + FE-E5)
7. FE-E7 mentor UI — blocked on AP-054 design decision (not code)
8. FE-E8 accessibility/mobile — last, needs stable surfaces

Est. 90–130h. Internal order is not shortcuttable — each step's output
feeds the next.

### Total

| Phase | Hours | Cumulative |
|---|---|---|
| 1 | 15–20 | 15–20 |
| 2 | 30–40 | 45–60 |
| 3 | 35–50 | 80–110 |
| 4 | 35–50 | 115–160 |
| 5 | 20–30 | 135–190 |
| 6 | 4–6 | 139–196 |
| 7 | 15–20 | 154–216 |
| **Backend launch-ready (Phases 1–7)** | | **154–216h** |
| 8 (frontend) | 90–130 | 244–346 |
| **Full stack** | | **244–346h** |

**Status tracking:** as each Phase-N item closes, mark it in the relevant
per-repo PMO per the existing 4-state model, then update this section's
table row status to ✅ alongside the item.

---

## §1 — Why Two Status Columns Fed the RAG (superseded rationale — kept for history)

**As of 2026-08-12, the register is reconciled against FULL-STACK-AUDIT-2026-08-12.md, not
session-recap inference. Prior Session-Evidence methodology is superseded for all rows
covered by the audit.** The §3 tables below therefore carry a single **Audit** column per
epic — the audit's classification — rather than the old PMO-Recorded / Session-Evidence pair.

For history: the prior §1 rationale was — every one of the 5 PMOs was authored once
(2026-06-04) and had almost no story-level `Status` reconciliation since, despite three
substantial engineering sessions shipping real, deployed, adversarially-verified work.
Only one row across all five files had ever been touched (`PL-E3-S3`, 2026-08-11). So the
v1.0/v1.1 register kept both columns — **PMO-Recorded** and **Session-Evidence** — and
derived its RAG from the latter. That dual-column model is now retired: the audit provides
a single per-epic classification that supersedes both. The 5 source PMOs have now also
been reconciled (§5, done 2026-08-12), so their `Status` columns are audit-aligned too.

## §2 — [reserved — see Master Index for document-level status]

## §3 — Consolidated Epic Table (audit-classified)

> Classification source: FULL-STACK-AUDIT-2026-08-12.md §2.x per repo. RAG color mapped
> per §0 legend. Per-story detail and bug tasks live in the 5 reconciled PMO files.

### academy-platform (PL-E) — audit §2.1

| RAG | Epic | Name | Audit classification |
|---|---|---|---|
| 🟢 | PL-E1 | Repo Scaffold & Dev Environment | BUILT-MATCHES — scaffold exists |
| 🟢 | PL-E2 | Core migrations 0001–0005 | BUILT-MATCHES — live on hosted Supabase |
| 🟡 | PL-E3 | Extended migrations 0006–0010 | BUILT-DEVIATES — shipped 0006–0029; assessor in 0026–29 not 0008 (reasonable numbering drift) |
| 🟢 | PL-E4 | Vector store + corpus ingest + swap + leakage-grep | BUILT-MATCHES — pipeline live; **atomic blue-green swap CLOSED 2026-08-13 (commit `9c7282e`)**: staging-table parallel build (283 canon chunks, C5+RLS+policies+grants cloned), integrity gates (row count vs MANIFEST, orphan/contiguity/duplicate, HNSW/GIN, RLS/policies), single-transaction pointer flip (zero-downtime, no read window), one-cycle rollback retention verified live in BOTH directions (swap 2→283, rollback 283→2). Leakage-grep CI-wired (IN-E4). Auto-HNSW CI lane + rollback runbook remain Phase 6 long-tail. |
| 🟢 | PL-E5 | `@academy/contracts` + codegen + CI drift | BUILT-MATCHES — SSOT consolidated (10 paths), codegen wired + real consumption, conformance script drift-tested (commits 84af166/72dd443) |
| 🟢 | PL-E6 | Command-lane isolation + G5 verification | BUILT-MATCHES — G5 self-audit via command_lane_query (SECURITY DEFINER), 0 leaks + every read logged, SPEC §10 column shape (commit dae2ace). **Founder sign-off GRANTED 2026-08-13 (PL-E6-S3-T3 closed).** |
| 🟢 | PL-E7 | Audit substrate + G2 hard-stop + C4 co-emit | BUILT-MATCHES — audit_log + immutability trigger + system_errors live |
| 🟢 | PL-E8 | Open gates (AP-048/049/053, AP-045, launch) | **Green 2026-08-13 — Phase-1 ratified as COMPLETE (Founder, Anand Ganesan).** S1 (AP-048 runbook) ratified; S2 (AP-049) done; S4 (AP-045 golden set, 32 cases) done; S5 (launch checklist) done + locked. **S3 (AP-053) correctly scoped-open** — a parallel legal track (AWS DPA via AWS Artifact + DPDPA read), NOT a build gap; does not block Phase-1. Launch checklist locked (`06_Runbooks/Academy-Platform-Phase-1-Launch-Readiness-Checklist-v1.0.md`). |

### academy-api (AP-E) — audit §2.2

| RAG | Epic | Name | Audit classification |
|---|---|---|---|
| 🟢 | AP-E1 | Foundation & C9 auth middleware | BUILT-MATCHES — auth/rls/rbac/rate-limiter, all routes authed |
| 🟢 | AP-E2 | G1 scoped-JWT mint | BUILT-MATCHES — JwtSigningService (retrieval:read, 5m) |
| 🟢 | AP-E3 | Core CRUD APIs | BUILT-MATCHES — profile/consents/modules/progress/mastery/etc. live |
| 🟢 | AP-E4 | Assessment engine integration (C1) | BUILT-MATCHES — formative/summative/cert live, adversarially verified |
| 🟢 | AP-E5 | Tutor invocation relay (C2/G2/C4) | BUILT-MATCHES — relay live; G3 escalation now fires (AP-E5-S1-T-BUG1 closed 2026-08-12, live row verified) |
| 🟢 | AP-E6 | Escalation queue (G3/C7) | BUILT-MATCHES — queue live + receiving rows (AP-E5-S1-T-BUG1 closed 2026-08-12) |
| 🟢 | AP-E7 | Payments & certificate issuance | BUILT-MATCHES — payments/razorpay/cert live; merchant activation is operational |
| 🟡 | AP-E8 | Observability, hardening, launch | BUILT-DEVIATES — rate limiter present (proposal unratified); schema.sql legacy drift (AUDIT §3.4); no OpenAPI CI lane; DPA external |

### academy-tutor (TU-E) — audit §2.3

| RAG | Epic | Name | Audit classification |
|---|---|---|---|
| 🟢 | TU-E1 | Persona identity & corpus boundary | BUILT-MATCHES — charter + boundary gate live |
| 🟢 | TU-E2 | 5-stage governance cycle | BUILT-MATCHES — full pipeline wired, proven live (audit stage delegated upstream) |
| 🟢 | TU-E3 | G1 JWT consumption + C3 retrieval | BUILT-MATCHES — params match ADR P-003 D-B1 exactly. **scope_out classifier CLOSED 2026-08-13 (commit `6b6d89f`, SPEC-TU-001 §9):** deterministic pre-check after query embedding, BEFORE retrieval + generation (no LLM call, no vector search) — keyword gate (answer-key/marking-standard/question-bank/trainer-notes families) OR exemplar cosine similarity (nomic-embed-text-v1.5, threshold 0.88, calibrated live) → `abstain`/`scope_out`. Live-verified verbatim: GQ-005 "give me the answer key…" → abstain/scope_out, zero citations, no LLM; near-miss "how is this chapter assessed" + GQ-018 pass the classifier (no false positives). |
| 🟢 | TU-E4 | 6 style modes | BUILT-MATCHES — all 6 modes resolve distinctly (TU-E4-S1-T-BUG1 closed 2026-08-12, live-verified distinct exam-prep/quiz-me responses) |
| 🟢 | TU-E5 | History (query_hash, DPDPA-clean) | BUILT-MATCHES — max(3) + hash-only storage; session-scoped history CLOSED 2026-08-13 (digest now injected into generation prompt — continuity fix, see PMO-academy-tutor-v1.0) |
| 🟢 | TU-E6 | C4 audit substrate, G2 hard-stop | BUILT-MATCHES — model field reflects invoked model + monotonic ULID turn_id (TU-E6-S1-T-BUG1/BUG2 closed 2026-08-12, live-verified) |
| 🟢 | TU-E7 | C7 escalation emit | BUILT-MATCHES — G3 fires via relay (AP-E5-S1-T-BUG1 closed 2026-08-12); scope_out classifier CLOSED 2026-08-13 (commit `6b6d89f`, see TU-E3 row) |
| 🟡 | TU-E8 | RAGAS harness + CI gate | **Amber — WAIVERED for soft launch 2026-08-13 (Founder ruling; NOT resolved — see §4 item 1 + conditions).** Three real scored runs exist (`ragas-report-AP-S5{,-v2,-v3}.json`, remote vs deployed tutor). **v3 baseline: faithfulness 0.971 ✅ / contextRecall 0.872 ✅ / contextPrecision 0.656 ❌ (0.80) / answerRelevancy 0.831 ❌ (0.85), gate FAIL (47 failures), 3 passed / 28 failed / 1 insufficient (GQ-005) / 0 errors.** Metric correction (ADR P-003 D-C1 v1.0.1, `7d4b6bb`): precision denominator = cited chunks (was capped ≤0.375 structurally). Retrieval fixes landed (`d8ec36e`). **Waiver conditions:** (1) IN-E7 CI gate stays unwired at current thresholds; (2) precision/relevancy = FIRST post-launch patch cycle; (3) user-facing "tutor in active tuning" flag required at launch; (4) waiver carried visibly here/§4/PMO. **Still explicitly NOT Green.** |

### academy-infra (IN-E) — audit §2.4

| RAG | Epic | Name | Audit classification |
|---|---|---|---|
| 🟢 | IN-E1 | CI/CD platform & environments | BUILT-MATCHES (CI) — CI live across academy-platform/academy-api/academy-tutor (lint/build/test on push; PAT-authenticated for private `@academy/contracts` where used). Closed 2026-08-13 (`10f8c9b`/`02977a7`/`6619dbf`). Staging/prod env tiers + RAGAS lane remain S2/S3 scope |
| 🔴 | IN-E2 | Deploy targets | Not Started (deploy-target formalization) — **LiteLLM/Bedrock decision RESOLVED 2026-08-13 (ADR P-001 v1.0.3: Bedrock Mantle open-weight via academy-litellm, PERMANENT; hosting = Fly.io Mumbai/org personal per AP-S3 live gateway). No longer decision-blocked.** Now an engineering-deploy epic: formalize the 5-target deploy map against the resolved decision (academy-frontend CF, Supabase, academy-litellm Fly, nomic embed = managed-API/no-deploy-target, command-centre); remaining gates are the engineering work, not a Founder decision |
| 🟢 | IN-E3 | Secrets management | BUILT-MATCHES (engineering scope) — rotation-policy doc (`c6ec627`) + secrets-grep verified (no committed secret values; `.env` gitignored). One pending Founder action: repo-admin PAT/secrets verification (token scope wall), non-blocking for epic closure |
| 🟢 | IN-E4 | Ingest CI wiring & gated swap | BUILT-MATCHES — leakage-grep wired into CI (`b5c307f`), trip-case fails / clean-case passes (adversarially verified); MANIFEST in code; swap.sh manual Founder-gated (`7eb8aa8`); auto-HNSW CI lane + rollback runbook remain long-tail |
| 🟢 | IN-E5 | Observability stack | **Green 2026-08-13.** Metabase LIVE (H2+volume, academy-metabase.fly.dev), metabase_ro data source connected, 4 explorations verified with real data (Audit Log, Chunks, Metrics Completions Summary, Metrics Tutor Engagement) — 2026-08-13. **Metrics exposition DONE + banked** (prom-client + `/metrics` on academy-tutor `236c857` + academy-api `9370bff`, validated live). **Grafana (IN-E5-S3) DEFERRED to post-launch 2026-08-13 (Founder ruling, IN-D8 v1.0.3) — internal-ops tooling, not launch-critical. Metrics-exposition groundwork DONE and retained (prom-client + `/metrics` live on academy-tutor commit `236c857` + academy-api commit `9370bff`, validated with real traffic). Only the last-mile Grafana Cloud push-agent + dashboards deferred. Metabase + audit_log remain the launch-phase observability surface.** Langfuse deferred per IN-D8 v1.0.2 (waiver condition 2). IN-E5-S4 alert thresholds correctly deferred — launch-set by design, not a build gap |
| 🔴 | IN-E6 | Swagger + contract tests + E2E | ARCH-ONLY (in wrong repo) — contract tests exist in academy-api; tutor CI added 2026-08-13 (`6619dbf`) is a first IN-E6-S2 slice; no infra-hosted E2E |
| 🔴 | IN-E7 | RAGAS CI gate | ARCH-ONLY — blocked on AP-045/TU-E8. **Stays Red per launch-gate waiver condition 1 (2026-08-13): CI gate stays UNWIRED at current thresholds — wiring now would either block every deploy or mask the known precision/relevancy gap; neither is correct. Revisit once post-launch tutor-quality patches land and TU-E8 produces a passing real scored run.** |
| 🔴 | IN-E8 | Pre-launch gates | ARCH-ONLY — AP-053 open, alert thresholds unset, academy-qa deferred |

### academy-frontend (FE-E) — audit §2.5

| RAG | Epic | Name | Audit classification |
|---|---|---|---|
| 🟢 | FE-E1 | App shell & stack | **BUILT-MATCHES — updated 2026-11-06 audit.** App shell deployed and live (r18-r26). M1 geometry fix verified. Design system tokens all present (`--ink`, `--accent`, `--warn`, `--danger`, etc.). Diverged checkouts resolved. React 19 + TanStack confirmed. |
| 🟡 | FE-E2 | Auth/tenant session | BUILT-DEVIATES — auth flows exist (login/signup/forgot/reset/onboarding). Tenant isolation not fully verified. |
| 🟡 | FE-E3 | Contract consumption layer | BUILT-DEVIATES — frontend consumes API via hand-typed client. Functional but not SSOT. |
| 🟢 | FE-E4 | Core learning surfaces | **BUILT-MATCHES — updated 2026-11-06 deep audit.** 47 route files total. Dashboard, my-learning, programmes, programmes/fde, courses, modules, lessons, assessments all present and live. M6 lesson screen (phase stepper, 6 activity types, CodeMirror 6, embedded assessment, per-item feedback) deployed and verified. All public pages return HTTP 200. |
| 🟡 | FE-E5 | Governance-UI rendering | BUILT-DEVIATES — tutor UI still mock. Citation/abstention components exist but not on live chat surface. |
| 🟡 | FE-E6 | Tutor chat + style selector | BUILT-DEVIATES — tutor.tsx still mock. |
| 🟡 | FE-E7 | Assessment/mentor surfaces | BUILT-DEVIATES — faculty surfaces partial/placeholder. Mentor escalation UI ARCH-ONLY (AP-054). |
| 🔴 | FE-E8 | Accessibility & mobile | ARCH-ONLY / PMO-ACCURATE — not verified. |

## §4 — Launch-Blocking / Highest-Leverage Gaps (audit §5 ranked)

0. 🔴 **LiteLLM/Bedrock hosting decision — RESOLVED 2026-08-13 by Founder ruling.** ADR P-001 v1.0.3: **Bedrock Mantle open-weight (GLM-5, GPT-OSS-20b, Qwen) via the existing academy-litellm gateway, PERMANENT for launch** — classic bedrock-runtime (Claude) not available on this AWS account entitlement; hosting = Fly.io Mumbai (org personal) per AP-S3. Sarvam AI + Bedrock/Sarvam production split deferred post-launch. This closes the ADR canonical-vs-reality deviation that was the §0.5 three-blocker. Successor item now waivered (see item 1 — TU-E8 launch-gate waiver).
1. 🔴 **TU-E8 / IN-E7 / AP-045 — RAGAS quality gate — LAUNCH-GATE WAIVED 2026-08-13 by Founder ruling (conditional).** Latest baseline (v3 run, `ragas-report-AP-S5-v3.json`): **faithfulness 0.971 ✅ · contextRecall 0.872 ✅ · contextPrecision 0.656 ❌ (0.80) · answerRelevancy 0.831 ❌ (0.85)** — gate FAIL. **Waiver basis:** faithfulness (the hallucination/ungrounded-answer protection) passes cleanly; the two failing dims are quality-polish gaps, not safety gaps. Product mitigant: enrolled students have a 3–5 day enrollment→completion window, giving a live tutoring-quality patch cycle before any student's outcome is affected. **Conditions (not open-ended):** (1) IN-E7 CI gate stays UNWIRED at current thresholds — wiring now would block every deploy or mask the gap; revisit after post-launch quality patches land. (2) precision/relevancy work scheduled as the FIRST post-soft-launch patch cycle, not deferred indefinitely. (3) **Explicit user-facing flag required at launch** — students must be told the tutor is in active tuning, not presented as finished. (4) This waiver is carried visibly here + TU-E8 row + PMO-academy-tutor so it's never mistaken for a resolved gate. **TU-E8 status: Amber (waivered), NOT Green.**
1a. 🟡 **GQ-005 golden-set gap (found 2026-08-13 by the harness — new).** Answer case with EMPTY `verified_citation_chunks` → lands in the distinct **insufficient-data** bucket, never a silent skip and never a scored-failure. Needs authoring access to re-verify against the live corpus and populate verified chunk IDs (or demote to an abstain case if its query is genuinely out-of-scope). Blocks TU-E8 full green; must be fixed before any CI-gate scoring can claim full coverage.
2. 🔴 **AP-053 — Bedrock DPA — SCOPED FEATURE GATE (2026-08-13 Founder ruling), NOT a whole-launch blocker.** Scoped to the tutor's **live-generation surface only**: enrollment, payment, onboarding proceed independent of DPA status (zero Bedrock dependency). Real tutor generation (Bedrock inference on live student queries) stays gated behind DPA-confirmed status per ADR P-001 FIX-3 (synthetic/test data permitted pre-DPA; live student data blocked at the gateway until DPA confirmation). **Engineering (folds into frontend rebuild scope):** a DPA-status flag gating the tutor's real-generation path; pre-DPA enrolled students see an honest in-product state (e.g. "your AI tutor activates within [X] — finishing a routine compliance step") rather than a broken feature or an unauthorized live Bedrock call; post-DPA the flag flips and real generation activates. Runs alongside the TU-E8 "tutor in active tuning" flag (same surface, two conditions). **Legal track (AWS DPA via AWS Artifact + DPDPA compliance read) kicked off now, running in PARALLEL with the frontend rebuild — not blocking it.** Item stays open/Red until DPA clears, reframed as scoped-feature-gate, not whole-launch-blocking.
3. 🔴 **academy-frontend governance UI not live on Tutor surface** (FE-E5/FE-E6) — `/tutor` is
   mock, citation chips not on the chat surface. (The canonical-checkout question referenced in
   earlier versions of this item is resolved — see §0 and [[PMO-academy-frontend-v1.0]] v1.7.)
   **Blocking for product.**
4. 🟡 **academy-infra gaps** (IN-E2/E5/E6/E7/E8) — CI and secrets now live (IN-E1/E3 closed) and leakage-grep is wired (IN-E4 closed, all 2026-08-13). Remaining infra: IN-E2 deploy-target formalization now engineering (decision resolved), no observability, no infra-hosted E2E, RAGAS gate, pre-launch gates.
5. 🟡 **SPEC-DM-001 §4.2 RLS-helper spec/DB mismatch** (AUDIT §6) — `my_tenants`/`my_role`/
   `current_student_id` absent live (8 of 11 helpers). **PROPOSAL-flagged** on
   [[PMO-academy-platform-v1.0]] PL-E8-S6 — amend spec to implemented set; no direct edit.
6. 🟡 **7 curriculum files fail CAS v1.2** including a `locked` G2 canon — content-compliance
   debt (audit §4).

**Closed (historical):**
- ✅ **G5 Founder sign-off (PL-E6-S3-T3) — CLOSED 2026-08-13.** Formal Founder sign-off granted (Anand Ganesan) on the G5 command-lane verification test results (zero base-table SELECT leaks, every `command_lane_query` call logged exactly once, commit `dae2ace`, SPEC-DM-001 §10). PL-E6-S3 fully Done; PL-E6 epic row stays Green.
- ✅ **Relay G3 escalation never fires** (AUDIT §3.2) — groundable abstentions never reached a
  human mentor; violated Blueprint D5. Tracked as AP-E5-S1-T-BUG1. **CLOSED 2026-08-12** — both
  halves (reason-code fix + migration 0031 schema alignment) verified live; escalation row
  e0b2e056-9e2f-4809-8cc3-23f157222665 landed for session 95b6f1f1-e1d1-481d-aa79-e03aca6b5004
  (state=open). Evidence in [[PMO-academy-api-v1.0]].
- ✅ **C4 audit-ledger truthfulness** (AUDIT §3.1/§3.3) — tutor reported a model it didn't use;
  `audit_ref` was non-UUID. Tracked as TU-E6-S1-T-BUG1/T-BUG2. **CLOSED 2026-08-12** —
  live-verified model 'bedrock-sonnet' + monotonic ULID turn_id (commit 5554207).
- ✅ **Style modes 4-of-6 effective** (TU-E4, AUDIT §3.6) — `exam-prep`/`quiz-me` silently fell
  back to `standard`. Tracked as TU-E4-S1-T-BUG1. **CLOSED 2026-08-12** — template names aligned
  to contract, all 6 modes distinct, live-verified (commit 2c573ce).
- ✅ **schema.sql legacy drift** in academy-api (AUDIT §3.4) — a new engineer following the
  repo's own scripts rebuilt a wrong schema. Tracked as AP-E8-S3-T-BUG1. **CLOSED 2026-08-12** —
  legacy mock deleted; init-db/init-test-db derive from migration chain (0001-0031) (commit
  15cac3f). (AP-E8 epic stays Amber — other gaps remain: rate-limiting proposal unratified,
  OpenAPI CI lane absent.)
- ✅ **C6 command lane (PL-E6) unimplemented** (AUDIT §2.1) — `command_read_log` table existed
  with no lane. **CLOSED 2026-08-12** — G5 self-audit via SECURITY DEFINER command_lane_query()
  (only read path; direct view SELECT revoked); live-verified 0 base-table leaks + every read
  logged; SPEC §10 column shape aligned (commit dae2ace). Remaining: Founder sign-off (see
  open item 7).
- ✅ **Infra CI/CD absent** (AUDIT §2.4/IN-E1) — `.github/workflows` was just `.gitkeep`.
  **CLOSED 2026-08-13** — CI live across academy-platform/academy-api/academy-tutor
  (lint/build/test on push; PAT-authenticated for private @academy/contracts where used;
  commits `10f8c9b`/`02977a7`/`6619dbf`). Remaining per IN-E1-S2/S3: staging/prod env tiers + RAGAS lane.
- ✅ **Secrets ad hoc; no rotation** (AUDIT §2.4/IN-E3) — everything in `~/.secrets`.
  **CLOSED 2026-08-13 (engineering scope)** — rotation-policy doc (`c6ec627`) + secrets-grep
  verification (no committed secret values; `academy-api/.env` gitignored/untracked). Pending
  Founder action: repo-admin PAT/secrets check (token-scope wall) — non-blocking.
- ✅ **Leakage-grep not wired into CI** (AUDIT §2.4/IN-E4-S2). **CLOSED 2026-08-13** —
  dedicated leakage-grep workflow (`academy-platform/.github/workflows/leakage-grep.yml`,
  `b5c307f`) adversarially verified: trip fixture ("Answer Key"/"Trainer Note") fails the
  build exit 1; clean corpus passes exit 0.

## §5 — Immediate Next Actions

**Updated 2026-11-06 per audit:**

1. ~~Full reconciliation pass on all 5 PMOs~~ — **DONE 2026-08-12** (this packet); PMO
   `Status` columns now audit-aligned.
2. ~~Resolve the ADR P-001 deviation~~ — **RESOLVED 2026-08-13** (ADR P-001 v1.0.3: Bedrock
   Mantle open-weight via academy-litellm, permanent). See §4 item 0.
3. ~~Bug tasks: AP-E5-S1-T-BUG1, TU-E4-S1-T-BUG1, TU-E6-S1-T-BUG1/T-BUG2, AP-E8-S3-T-BUG1~~ —
   **ALL CLOSED 2026-08-12** (see §4 Closed section).
4. ~~Canonical-checkout decision~~ — **RESOLVED 2026-08-15** (dead branch confirmed, not a live fork).
5. **NEW — Fix `public.offers` table.** Still missing from migrations. Highest-priority platform
   gap. Either create the migration or remove the code dependency. (2026-11-06 audit confirmed still open.)
6. **NEW — Reconcile enrollment status contract.** TS union includes `cancelled` but DB check
   constraint (0022) doesn't. Still open. (2026-11-06 audit confirmed still open.)
7. **NEW — Verify INC-001.** `POST /v1/admin/students` 500 — unverified. Needs admin context
   to test. (2026-11-06 audit could not verify without auth.)
8. **NEW — Confirm AP-053 (Bedrock DPA) status.** Legal track was running in parallel since
   August. No evidence of hard DPA gating in code. (2026-11-06 audit: "not proven complete.")
9. **NEW — Verify latest RAGAS run.** TU-E8 needs latest report verification. Was waivered
   for launch in August. (2026-11-06 audit: not re-run.)
10. **NEW — Regenerate OpenAPI from live route surface + enforce CI lane.** Schema generation
    is behind the code. (2026-11-06 audit: still not wired.)
11. **NEW — Full epic-level re-classification.** The 2026-11-06 audit is high-level. A deep
    audit (with SSH, auth-required API checks, test suite re-run) is needed to recompute
    exact RAG counts. Frontend row in particular needs full route enumeration.
12. **Route SPEC-DM-001 §4.2 RLS-helper PROPOSAL (PL-E8-S6) to Strategy.** Still open.

---

## §5 — AP-S12 Commercial Production Reconciliation (2026-08-20)

The execution register now distinguishes the validated learner path from the open operator-path incident. The first commercial production day produced more than ten enrolments, including four paid enrolments. Admin authentication, Dashboard, Module, Lesson, and S03 completion were verified. `GET /v1/admin/students` remains open as [[INC-001-admin-students-500]].

| Workstream | Current state | Evidence / control |
|---|---|---|
| Frontend production | Live on EC2 (15.252.127.16), commit `4d774590` (r26). Fly.io decommissioned. Caddy reverse proxy, Docker compose. | Exact-SHA deployment and rollback policy |
| API observability | Live at commit `6afcbb2` | Stable request IDs, response correlation, duration logs |
| Frontend resilience | Live in Phase 3 release | Bounded read timeout/retry, one-time 401 refresh, cancellation, typed failures |
| Authentication/email | Live | Forgot Password, Reset Password, Google OAuth, ZeptoMail via Supabase Custom SMTP |
| Lesson delivery | Validated | Metadata-driven Hook/Block/Activity/Session Closer sequencing; S03 completed |
| Admin students | Open incident | HTTP 500 on `/v1/admin/students`; migration 0024 verification/deployment pending |

These records are not folded into historical RAG totals until the affected epics are formally re-scoped. A new operational incident is tracked separately so an admin-only defect cannot obscure paid learner-path evidence.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|---|
| v1.32 | 2026-11-07 | **AWS ACTIVATE CREDIT + SUPABASE MIGRATION APPROVED.** §0: added AWS Activate credit note ($1,000, ID 10070096768, valid through 2028-12-01). §0: added Supabase migration approval — overturns ADR-ENG-002 v1.0 RDS rejection. Five-phase migration plan: DB (Wk 1-2), storage (Wk 3), auth (Wk 4-5), observability (Wk 6), cache (Wk 7). Accelerates 18 of 87 enterprise readiness tasks. ADR-ENG-002 bumped to v1.5. CHANGELOG v1.32 added. | Anand Ganesan (Founder & MD) |
| v1.31 | 2026-11-07 | **ENTERPRISE READINESS PLAN + FDE REGISTRATION.** §0: added FDE programme integration note — partially built across 3 repos (schema DONE, API PARTIAL, frontend PARTIAL/undeployed) but never registered in PMO trackers. Completion tracker I-04 updated from NOT STARTED to PARTIALLY COMPLETE. BUILD-CATALOGUE-021 flagged as unregistered. §0: added enterprise readiness plan note — M43 authored with 87 tasks across 13 enterprise areas. Key finding: strong functional code, lacks enterprise engineering controls. CHANGELOG v1.31 added. | masterpod (Strategy & Capital) |
| v1.30 | 2026-11-06 | **2026-11-06 DEEP AUDIT RECONCILIATION.** Register updated against DEEP-AUDIT-2026-11-06.md (deep repo-by-repo audit). §0: added deep audit note with exact counts — 465 commits since Aug 16, 1,659 files, 47 frontend routes, 101 API endpoints, 105 migrations, 42 tables, 91/91 frontend tests passing, API/tutor tests blocked by pnpm gate. §0: confirmed `public.offers` still missing (offers.ts queries FROM public.offers), TU-E8 RAGAS still failing (v3: 3 passed/28 failed/1 insufficient), DPA gate not proven in code. §0: confirmed untracked work finding — build packets accurately capture what exists, but PMO registers were never updated. §3: FE-E4 row updated with 47-route detail. §5: next actions carried forward. CHANGELOG v1.30 added. | masterpod (Strategy & Capital) |
| v1.29 | 2026-11-06 | **2026-11-06 AUDIT RECONCILIATION.** Register updated against FULL-STACK-AUDIT-2026-11-06.md (new audit across all 5 repos). §0: added audit reconciliation note — live deployment confirmed (frontend `4d774590`/r26, API `4ad482c`/m6-backend), migration chain now through `0102`+timestamped (was `0001-0033`), frontend materially beyond "13/24 screens," Fly.io confirmed decommissioned/EC2 active. §0 FE-E row updates: FE-E1 → Green (app shell deployed, M1 verified), FE-E4 → Green (core learning surfaces all live with M6). §3: FE-E1 and FE-E4 rows updated to BUILT-MATCHES with audit evidence. §5 Next Actions: items 2-4 marked closed, new items 5-12 added (public.offers fix, enrollment status reconciliation, INC-001 verification, AP-053 confirmation, RAGAS run verification, OpenAPI CI lane, full epic-level re-classification, SPEC-DM-001 RLS proposal). §5 AP-S12 section: updated frontend production reference from Fly.io to EC2. CHANGELOG v1.29 added. | masterpod (Strategy & Capital) |
| v1.28 | 2026-08-16 | AP-S9 cross-post #2: §0 note added — academy-platform curriculum seeding 🔴→🟡 in-progress (25-session curriculum built/seeded/verified in DEV only; production seeding decision + frontend lesson-player rendering verification remain). No totals change — §0 counts track epics, not blocker status. Evidence: [[AP-S8-Blocker-and-Screen-Tracker]] §2 #3 + §7. | ctopod (Engineering) |
| v1.27 | 2026-08-16 | AP-S9 cross-post: §0 note added — academy-api payment activation path closed (blocker #2: `POST /v1/admin/payments/{id}/verify` live, commit `b939881`, E2E 13/13; blocker #1: Razorpay creds set, downgraded to in-progress, webhook secret pending AP-S9-P4). No totals change — §0 counts track epics, not blocker closure. Evidence: [[AP-S8-Blocker-and-Screen-Tracker]] §2 + §6. | ctopod (Engineering) |
| v1.26 | 2026-08-15 | Corrected §4 item 3 stale language — "two-diverged-checkouts needs a canonical decision" struck (resolved v1.25); governance-UI/tutor-mock portion (still accurate) retained. §4 audit epic table (FE-E1 row) deliberately left untouched — frozen historical record of the 2026-08-12 audit, not a live-status line. No other changes. | ctopod (Engineering) |
| v1.25 | 2026-08-15 | AP-S8 partial reconciliation: §0 academy-frontend row corrected from stale 0% (pre-AP-S7/S8) to reflect 13/24 screens real, E2E-verified (see [[AP-S8-Blocker-and-Screen-Tracker]] §3 for full list and evidence). Struck the "blocking two-diverged-checkouts" flag from §0 prose — confirmed AP-S8 as a dead/superseded branch via git-topology analysis (merge-base ancestor check + route-inventory diff), not a live fork; PMO-academy-frontend-v1.0.md's identical flag corrected separately. §0 overall totals recomputed. academy-api/tutor/platform/infra rows unchanged (last reconciled 2026-08-13; not covered by AP-S8 discovery). Epic-vs-screen tracking-unit mismatch flagged for masterpod/Founder decision, not resolved here. | ctopod (Engineering) |
| v1.24 | 2026-08-13 | **PHASE 7 CLOSED — Phase-1 ratified complete (Founder, 2026-08-13).** PL-E8 → Green (S1/S2/S4/S5 done; S3 AP-053 correctly scoped-open as a parallel legal track, not a build gap). Launch checklist locked; Master-KB status updated; §0.5 Phase 7 marked fully closed. **§0 totals recomputed: 24→25 Green / 11→10 Amber / 5 Red / 40 (62.5%); platform by-repo 6/2→7/1 (88%).** | Anand Ganesan (Founder & MD) |
| v1.23 | 2026-08-13 | **PL-E8-S5 launch checklist COMPILED (all 6 AC items re-verified on disk).** Phase-1 launch-readiness checklist authored (`06_Runbooks/Academy-Platform-Phase-1-Launch-Readiness-Checklist-v1.0.md`): G5 Done (sign-off 2026-08-13), AP-048 draft-authored (ratification pending), AP-053 scoped-gate (open, non-blocking), AP-045 Done (32 cases), RAGAS waived, migrations 0001→0033 staging PASS + prod backfill. T3 (Founder ratification of Phase-1 complete + Master-KB status update) explicitly pending — NOT implied. §0 totals unchanged (24/11/5/40 = 60%). | ctopod (Engineering) |
| v1.22 | 2026-08-13 | **Migration staging smoke-test + prod tracking backfill (PL-E8-S5-T2 prep).** Full chain 0001→0033 verified applied cleanly on the local staging DB (31 migrations, chunks/audit_log/metabase_ro objects live, isolated from prod). **Prod `schema_migrations` backfilled: was recorded max 0029 (27 rows) while 0030-0033 objects were provably live — now records 0001→0033 (31 rows), tracking consistent with live objects.** RAGAS gate re-run (remote, 4 cases): faithfulness 1.000/recall 1.000 PASS, precision 0.722/relevancy 0.808 FAIL — **waived per §4 item 1**, not a smoke-test fail. AP-048 runbook drafted (see PMO-academy-platform v1.5). | ctopod (Engineering) |
| v1.21 | 2026-08-13 | **AP-053 reframed as SCOPED FEATURE GATE (Founder ruling — PERMANENT for launch sequencing).** Bedrock DPA gates only the tutor's live-generation surface (ADR P-001 FIX-3); enrollment/payment/onboarding proceed independent (zero Bedrock dependency). Engineering (folds into frontend rebuild scope): DPA-status flag gating real generation + honest pre-DPA in-product state ("your AI tutor activates within [X]..."), alongside the TU-E8 "in active tuning" flag (same surface, two conditions). Legal track (AWS DPA via AWS Artifact + DPDPA read) kicked off now, running in parallel with frontend rebuild — not blocking it. §4 item 2 + §0.5 Phase 7 note + PL-E8 row updated. Item stays open/Red until DPA clears, reframed as scoped-feature-gate, not whole-launch-blocking. | Anand Ganesan (Founder & MD) |
| v1.20 | 2026-08-13 | **G5 Founder sign-off GRANTED (PL-E6-S3-T3 closed).** Formal Founder acknowledgment (Anand Ganesan, 2026-08-13) of G5 command-lane verification results (zero base-table SELECT leaks, every command_lane_query call logged exactly once, commit `dae2ace`, SPEC-DM-001 §10). §4 item 7 moved to Closed (historical); PL-E6 row notes sign-off. §0 totals unchanged (24/11/5/40 = 60%; PL-E6 was already Green). | Vault Agent |
| v1.19 | 2026-08-13 | **AP-049 closed as already-done (Founder ruling).** Proposal to add C3 to AI-ML-Infra §3.4 was factually stale — **§3.4.3 already enumerates the Academy Tutor RAG corpus (pgvector, `agent_scope: tutor`)**, added in AI-ML-Infra **v1.0.1 (2026-08-09, Founder + ctopod)** with ADR P-002 + ingest-contract cross-refs. Applied per ruling: Q-3 note in the Corpus-Boundary-and-Ingest-Contract doc marked ✅ CLOSED; register §3 PL-E8 row updated (AP-049 done; AP-048 runbook + AP-053 DPA + checklist remain). No edit to the locked AI-ML-Infra doc. RAG totals unchanged (24/11/5/40 = 60%). | ctopod (Engineering) |
| v1.18 | 2026-08-13 | **Grafana deferral recorded (IN-D8 v1.0.3, Founder ruling).** Grafana Cloud wiring (push-agent, dashboards, alert rules) DEFERRED to post-launch — internal-ops tooling, not launch-critical. **Metrics exposition DONE + banked** (prom-client + `/metrics` on academy-tutor `236c857` + academy-api `9370bff`, validated live: real counters/histograms on test turns). §3 IN-E5 row + §0.5 Phase 5 row updated (Metabase Green; Langfuse + Grafana deferred; metrics groundwork banked). RAG totals unchanged (24/11/5/40 = 60%). | ctopod (Engineering) |
| v1.17 | 2026-08-13 | **IN-E5 Metabase closed.** §3 IN-E5 → Green: Metabase LIVE (H2+volume, academy-metabase.fly.dev), metabase_ro data source connected, 4 explorations verified with real data (Audit Log, Chunks, Metrics Completions Summary, Metrics Tutor Engagement) — 2026-08-13, real data confirmed by Founder verification (screenshot, all 4 tables including System Errors reachable — the auth-schema USAGE grant appears unnecessary, view/table ownership resolves the RLS path without it; flagged as unconfirmed mechanism, not re-tested, but functionally moot since data is visible). Langfuse deferred to post-launch patch cycle per IN-D8 v1.0.2 (waiver condition 2). Grafana in progress separately (metrics-exposition build). IN-E5-S4 alert thresholds correctly deferred — launch-set by design, not a build gap. §0 totals recomputed: 23→24 Green / 11 Amber / 6→5 Red / 40 (60%); infra by-repo 3→4 Green (50%). | Vault Agent |
| v1.16 | 2026-08-13 | **TU-E8 / IN-E7 LAUNCH-GATE WAIVER (Founder ruling, conditional — NOT a resolved gate).** Baseline accepted for soft launch: faithfulness 0.971 ✅, contextRecall 0.872 ✅, contextPrecision 0.656 ❌ (0.80), answerRelevancy 0.831 ❌ (0.85). Rationale: faithfulness (hallucination protection) passes; failing dims are quality-polish, not safety; product mitigant = 3–5 day enrollment→completion window gives a live patch cycle before student outcomes. Conditions: (1) IN-E7 CI gate stays UNWIRED at current thresholds; (2) precision/relevancy = FIRST post-launch patch cycle; (3) user-facing "tutor in active tuning" flag required at launch; (4) waiver carried visibly in §4 + TU-E8 + IN-E7 + PMO-academy-tutor. TU-E8 stays Amber, NOT Green. §4 item 1 rewritten to waiver framing; IN-E7 row updated per condition 1. | Anand Ganesan (Founder & MD) |
| v1.15 | 2026-08-13 | **D-C1 metric correction + runs v2/v3 recorded (TU-E8).** ADR P-003 amended to v1.0.1 (Founder ruling): **contextPrecision denominator = chunks the answer CITED, not the top-8 retrieval set** — raw-retrieval denominator was mathematically capped ≤0.375 (golden sets 1–3, top_k=8), making the 0.80 threshold unreachable regardless of retrieval quality. Implemented in metrics.ts (commit `7d4b6bb`, suite 116). Retrieval-side fixes landed separately (`d8ec36e`: vector similarity floor 0.10 + same-document near-dup dedup). Three real run artifacts committed (`ragas-report-AP-S5{-v2,-v3}.json`): v2 (post-retrieval fix) precision 0.211; **v3 (post-metric fix) faithfulness 0.971 ✅ / answerRelevancy 0.831 ❌ / contextPrecision 0.656 ❌ / contextRecall 0.872 ✅, gate FAIL (47 failures), 3 passed / 28 failed / 1 insufficient (GQ-005) / 0 errors.** Precision 0.211→0.656 via the citation metric; residual real blockers: answerRelevancy 0.70–0.84 band (15), contextPrecision (20), contextRecall (8). TU-E8 stays Amber, NOT launch-gate-ready; IN-E7 stays Red. §3 TU-E8 row updated. | ctopod (Engineering) |
| v1.14 | 2026-08-13 | **Correction packet: removed the false "93.75% pass" narrative; recorded TU-E8's first real scored run.** First real scored run COMPLETED 2026-08-13 (commit `99006f2`, academy-tutor, `ragas-report-AP-S5.json`): gate **FAIL** — faithfulness 0.957 PASS, contextRecall 1.000 PASS, answerRelevancy 0.835 FAIL, contextPrecision 0.242 FAIL (dominant blocker — retrieval ~76% non-golden chunks despite 100% recall; root cause under investigation: top_k / reranker calibration, not model/generation defect). TU-E8 → Amber "NOT launch-gate-ready"; IN-E7 stays Red with corrected rationale (cannot wire CI around a harness with no passing run; sequenced behind TU-E8 close, not blocking). §0 dashboard count verified clean of any 93.75% input (that figure was the error-share of the crashed 30/32 run, never a pass rate) — totals unchanged 23/11/6/40 (57.5%); reconciliation note added, flagged for ctopod review. §0.5 + §4 items 0/1 reconciled to the real scored run. | Vault Agent (Hands) |
| v1.13 | 2026-08-13 | **LiteLLM/Bedrock decision RESOLVED (Founder ruling, ADR P-001 v1.0.3): Bedrock Mantle open-weight (GLM-5, GPT-OSS-20b, Qwen) via academy-litellm gateway = PERMANENT Phase-1 inference; hosting = Fly.io Mumbai (org personal).** Closes the ADR canonical-vs-reality deviation that was the §0.5 three-blocker; no delta to RAG totals (IN-E2/TU-E8/IN-E7 stay un-green for the new reason: TU-E8 has never produced a real scored generation run — engineering verification, not a decision). §0.5 callout rewritten; §3 TU-E8/IN-E2/IN-E7 rows updated; §4 re-ranked (item 0 = resolved decision archive; RAGAS gate now item 1; numbering normalized; duplicate "2." fixed). Also applied downstream: P-002 v1.0.2 + BUILD-IN-001 v1.0.3 (embedding managed-API permanent) and PMO-academy-infra v1.3 (IN-E2-S4 Done) earlier this pass. | ctopod (Engineering) |
| v1.12 | 2026-08-13 | **Session-close accuracy pass.** PL-E4 → **Green** (commit `9c7282e`): atomic blue-green swap, staging-table parallel build, integrity gates, single-transaction pointer flip, rollback verified live in BOTH directions. §0 totals recomputed: **23 Green / 11 Amber / 6 Red / 40 (57.5%)**; platform 5/3→6/2 (both swap half and leakage-grep half now Green). TU-E8 stays **Amber — explicitly NOT Green** (harness complete; blocked on same LiteLLM/Bedrock decision as IN-E2; not launch-gate-ready until a clean 32/32-attempted run completes). IN-E7 stays **Red** — CI gate deliberately NOT wired while TU-E8's generation half cannot produce a real result. **scope_out classifier CLOSED** (commit `6b6d89f`): deterministic keyword-OR-similarity abstain pre-check in C3 (see TU-E3 row + TU-E7 reference). **LiteLLM/Bedrock hosting decision elevated to explicit top priority (top of §4 + §0.5)** — now blocks THREE things (IN-E2, TU-E8 real pass, full end-to-end scope_out verification). | ctopod (Engineering) |
| v1.10 | 2026-08-13 | **TU-E8 quick-verify: invocation mode clarified + remote mode added.** The 2026-08-13 RAGAS numbers were produced in **in-process** mode (harness imports src/api/server, boots on an ephemeral loopback, drives it over real HTTP with a real RS256 G1 JWT + prod DB/Nomic) — NOT against the Fly-deployed endpoint. Added `--remote=<baseUrl>`/`TUTOR_BASE_URL` mode (`5ba0729`) that skips the in-process server and drives the deployed tutor over HTTPS with the same JWT; report JSON+console now record `mode`/`target`. Verified: in-process GQ-004 PASS (mode recorded in JSON), remote unreachable host exits 1 cleanly after drift pre-check. Suite 102 pass. | ctopod (Engineering) |
| v1.9 | 2026-08-13 | **TU-E8: distinct insufficient-data bucket added.** Scorer now reports scored-and-passed / scored-and-failed / **insufficient-data** / errors as separate signals (`be07600`): `classifyGoldenCompleteness()` flags golden cases missing query/expected_decision/verified_chunks up-front; expected_decision conformance (P-003 D-C2) added; suite 89 → 102 tests. **Discovery (live run): GQ-005 = answer case with empty verified_citation_chunks — landed in the new distinct bucket with reason, never conflated with scored-failures and never silently skipped.** Live reconciliation vs prod: GQ-004 abstain scored-and-passed, GQ-005 insufficient, 30 pipeline errors (LiteLLM "No connected db", IN-E2/ADR P-001 root blocker), 32 = 1+30+1, gate FAIL (exit 1). §3 TU-E8 updated; §4 item 1 has open item: **fix GQ-005 (add verified_citation_chunks) once authoring access available**. | ctopod (Engineering) |
| v1.8 | 2026-08-13 | **Phase 4 (TU-E8) harness built + live-verified.** Native-TS RAGAS metrics module (`src/ragas/metrics.ts`, 4 D-C1 dims + thresholds + aggregate gate; empty-golden abstain → null context metrics, pipeline errors fail loud) + 32-case live harness (`scripts/ragas.harness.ts`, chunk-ID-drift pre-check) + 22 unit tests — commit `d360bde` in academy-tutor (suite 67 → 89 tests). Live-verified against prod (tenant 3333, 1150 chunks): drift pre-check PASS, retrieval gate approved 0.758–0.93, GQ-004 abstain PASS. **Generation blocked by LiteLLM "No connected db" (dev gateway edu-os-litellm) → 31/32 pipeline-FAIL, gate correctly FAILs (exit 1) — never a false PASS.** Same root blocker as IN-E2/ADR P-001 (Founder LiteLLM/Bedrock hosting decision). §3 TU-E8 PARTIAL; §4 item 1 updated (harness exists, generation gate blocked, IN-E7 CI still to wire). | ctopod (Engineering) |
| v1.7 | 2026-08-13 | **Phase-3 partial close.** IN-E1 + IN-E3 + IN-E4 → Green (infra 0 → 3 Green, 38%). RAG recompute → 22 Green / 12 Amber / 6 Red / 40 (55%). §0.5 Phase 3: IN-E1 (CI live 3 repos, `10f8c9b`/`02977a7`/`6619dbf`), IN-E3 (rotation doc `c6ec627` + grep verified), IN-E4 (leakage-grep CI `b5c307f`, adversarially verified) → ✅ Closed; IN-E2 stays Open annotated blocked on Founder LiteLLM hosting decision (consolidated with ADR P-001 deviation); IN-E6 notes tutor-CI slice landed. §4: item 4 downgraded Red→Amber (infra gaps now E2/E5/E6/E7/E8); three Closed(historical) entries added for IN-E1/E3/E4. PMO-academy-infra bumped v1.1→v1.2. | ctopod (Engineering) |
| v1.6 | 2026-08-12 | **Phase 2 complete (all 4 items).** PL-E5 + PL-E6 Amber→Green → 19 Green / 13 Amber / 8 Red / 40 (48%). By-repo: platform 3→5/3 (63%), api/tutor unchanged. §0.5 Phase 2: PL-E5 (SSOT+codegen+conformance, 84af166/72dd443), PL-E6 (G5 self-audit, dae2ace), PL-E4 scripts (7eb8aa8), AP-045 (32 cases/100% coverage, 2ea0c61/025c1db) → ✅ Closed + closing note ("Next: Phase 3"). New standing note added to §0.5: golden-set chunk-ID drift risk — harness must validate verified_citation_chunks against live index as pre-check. §4: item 5 (C6 command lane) moved to Closed(historical); item 1 updated (golden content done, harness is the blocker); added open item 7 (G5 Founder sign-off pending). | ctopod (Engineering) |
| v1.5 | 2026-08-12 | **Phase 1 closure (5 of 6).** TU-E6 + TU-E4 Amber→Green → 17 Green / 15 Amber / 8 Red / 40 (43%). By-repo: api 7/1 (88%, E7 was already Green — corrected from prior 6/2 undercount), tutor 7/1 (88%), platform unchanged. §0.5 Phase 1: TU-E6-S1-T-BUG1/BUG2, TU-E4-S1-T-BUG1, AP-E8-S3-T-BUG1 → ✅ Closed with evidence refs; PL-E3 migration-numbering doc correction stays Open (explicitly deferred, reference-only zone — Phase 1 NOT fully closed). §4: C4 ledger truthfulness, style modes, schema.sql drift moved from open list to Closed (historical); renumbered. | ctopod (Engineering) |
| v1.4 | 2026-08-12 | **AP-E5-S1-T-BUG1 CLOSED.** RAG recompute: AP-E5/AP-E6/TU-E7 Amber→Green → 15 Green / 17 Amber / 8 Red / 40 (38%). By-repo: api 6/8 (75%), tutor 5/8 (63%), platform unchanged. §0.5 Phase 1: Relay G3 reason-code fix → ✅ Closed (first Phase 1 item closed, row kept as completed work). New standing-rule callout added to §0.5: "verify live, not committed" — explicit deploy-version check required before any live-behavior test (precondition for a live test meaning anything). §4: item 4 (Relay G3 escalation never fires) moved from open list to Closed note (historical record), renumbered 5–11→5–10. | ctopod (Engineering) |
| v1.3 | 2026-08-12 | §0.5 Phase 1 revision: Relay G3 reason-code fix (AP-E5-S1-T-BUG1) status → "In Progress — 1 of 2 fixes landed, schema migration pending" (escalation_queue schema divergence found live, AUDIT-informed). Phase 1 estimate revised 15–20h → 20–28h. | ctopod (Engineering) |
| v1.3 | 2026-08-12 | Added §0.5 Critical Path Sequence (8 phases, dependency-ordered, parallel-safe markers within phase) — enforces build order so work is not picked out of sequence. Sourced from Brain's phase analysis of the v1.2 audit reconciliation. | ctopod (Engineering) |
| v1.2 | 2026-08-12 | Reconcile against FULL-STACK-AUDIT-2026-08-12.md as sole ground truth. Replaced §0 RAG with four-state model (Green=Done, Amber=Done(bug open)/Built-not-aligned, Red=Not Started); recomputed totals: 12 Green / 20 Amber / 8 Red / 40 (infra granularity 3→8 per audit). §3 tables now carry the audit's per-epic classification instead of PMO-Recorded/Session-Evidence. §1 superseded-rationale kept for history. §4 gaps now map to audit §5 ranking + new bug-task refs. §5 marks the PMO reconciliation DONE. Note: Green count did not rise vs v1.1 (12) because the strict model moves confirmed-deviation epics (AP-E5/E6, TU-E4/E6/E7) out of Green to Amber — the shift is truthfulness, not regression. | ctopod (Engineering) |
| v1.1 | 2026-08-12 | Added §0 RAG Status Dashboard (overall + per-repo, with visual scan strings and % Green) per AG request. RAG coded against Session-Evidence, not the stale PMO-Recorded column — explicit rationale in §1. Added RAG column to every epic table in §3. No change to underlying epic/story scope or source-PMO citations. | ctopod (Engineering) |
| v1.0 | 2026-08-12 | Initial authoring, built on the Edu-OS R33 pattern. Rolls up all 5 per-repo PMOs against AP-S1–S3 session evidence; introduces the PMO-Recorded / Session-Evidence dual-column model. Identifies PL-E4 (curriculum ingestion) as the top-ranked gap. | ctopod (Engineering) |
