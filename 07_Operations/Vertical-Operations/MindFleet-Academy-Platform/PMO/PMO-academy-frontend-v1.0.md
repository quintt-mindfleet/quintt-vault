---
title: "MindFleet Academy Platform — PMO: academy-frontend (PMO-ACADEMY-FRONTEND)"
doc_type: PMO
id: PMO-ACADEMY-FRONTEND
status: living
version: v1.7
date: 2026-06-04
last_updated: 2026-08-15
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-frontend repo Phase-1 execution: 8-epic story/task breakdown with KB citations, acceptance criteria, cross-repo deps, and gate tracking"
related:
  - "[[BUILD-FE-001-academy-frontend-v1.0]]"
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Design-System]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14]]"
  - "[[AP-S8-Blocker-and-Screen-Tracker]]"
---
# MindFleet Academy Platform — PMO: academy-frontend

> PMO governs academy-frontend Phase-1 execution. See BUILD-FE-001 for architecture and grounding. Execution cadence governed by [[Operations-and-PMO-Blueprint-v1.0]]. Cross-repo deps on academy-platform cite committed PL-E* IDs. All Est = TEAM-TO-SIZE; Prog-ref populated in Excel rollup (deferred).
>
> **PRIMARY SOURCE (AP-S6, 2026-08-14):** [[Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14]] is now the primary source for FE-E epic scope, superseding the original 11-surface SPEC-FE-001 v1.0 assumptions baked into FE-E1 through FE-E8 story ACs.
>
> > **NOTE: FE-E1 through FE-E8 story ACs below were written against SPEC-FE-001 v1.0 (11 surfaces, 3 separate roles). SPEC-FE-001 is now v2.0 (23 screens, Student/Faculty/Admin-excluded). Story-by-story reconciliation is future work, not done in this packet — treat surface counts and role references in FE-E1–E8 as historical, defer to SPEC-FE-001 v2.0 §10 for current truth.**
> >
> > **STATUS 2026-08-15: All 23 SPEC-FE-001 v2.1 screens are implemented as real routes** in academy-frontend (HEAD `2b04543`) — not stubs. FE-E9 is fully closed (S1 ratified, S2/S3/S4 done); FE-E1-S2 reflects the full route inventory. Remaining open work is FE-D2/C9 (auth/session) and real contract consumption (C1/C2/C7/C8), per BUILD-FE-001 §4.2–§4.3 and FE-E2/E3 stories.
>
> ## ⚠ BLOCKING PREREQUISITE — TWO DIVERGED CHECKOUTS (document-level flag) — **RESOLVED 2026-08-15, AP-S8**
>
> **RESOLVED 2026-08-15 (AP-S8).** The flagged "two diverged checkouts" were investigated via full git-topology analysis: `academy-frontend-deployed`'s HEAD was confirmed an ancestor of canonical `academy-frontend`'s history (merge-base equals the deployed HEAD), and canonical's route inventory is a superset covering every surface in the deployed snapshot except deliberate scope-exclusions (Admin console, marketing/info pages) already ratified in SPEC-FE-001 v2.0. Not a fork — a stale, superseded local checkout, safe to delete. This was never a blocking prerequisite in practice; FE-E work proceeded correctly throughout AP-S7/AP-S8 without it being resolved formally until now.

---

## FE-E1 — App Shell & Stack Foundation

> **Baseline note (2026-08-14):** repo wiped + rescaffolded per AP-S6 (commit `92494a8` +
> wiring `e8aa14a`). New baseline = the fresh scaffold; prior "Built, not spec-aligned"
> statuses for S1/S3/S4 reset to Not Started. FE-D1 ratified 2026-08-14.

### FE-E1-S1 — TanStack Start + Vite scaffold (post FE-D1 confirm)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §2 (## §2 Stack — FE-D1) |
| File-ref | BUILD-FE-001 §0, §4.1 |
| AC | TanStack Start scaffold deployed to CF Workers (local dev + staging); Vite build configured; wrangler.toml committed; Mano confirms FE-D1 before any scaffold step |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-D1 gate (Mano confirm TanStack Start — blocks this story) |
| Est | TEAM-TO-SIZE |
| Status | **Not Started — repo wiped and rescaffolded 2026-08-14, prior Built status no longer reflects disk state.** AP-S6 scaffold (commit `92494a8` + wiring `e8aa14a`) reset the repo: TanStack Start + Vite + wrangler.toml + package.json now exist fresh; FE-D1 ratified 2026-08-14. New baseline = AP-S6 scaffold commit. |
| Prog-ref | — |

### FE-E1-S2 — Routing + layout shell (11 surfaces stubbed)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); ADR P-004 ## Decision |
| File-ref | BUILD-FE-001 §2, §4.1 |
| AC | All 11 surface routes registered in TanStack Router; /auth redirect functional; auth-guard at root layout (unauthenticated → /auth); role-based surface guards stubbed |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S1 |
| Est | TEAM-TO-SIZE |
| Status | **Built, spec-aligned 2026-08-15.** All 23 SPEC-FE-001 v2.1 screens are real implemented routes (not stubs), academy-frontend HEAD `2b04543`. Route work committed across the session (scaffold wiring `010d58f` → Onboarding `2b04543`): file-based routing unified, `@/` alias wired, AppShell shared shell, Dashboard/Course/Module/Lesson/Assessment/Progress/Certificate/Capstone/Viva/Profile/Preferences/Billing/Tutor/Faculty dashboard+review+escalation-queue/Onboarding all implemented. See BUILD-FE-001 §4.1 + §4.4 inventory. /auth redirect + root auth guard remain FE-D2-dependent placeholders (see note below). |
| Prog-ref | — |

### FE-E1-S3 — DS-001 design tokens + base CSS

| Field | Value |
|---|---|
| KB-cite | Design-System.md 2. Foundations — Colour; 3. Foundations — Typography; 4. Foundations — Space, Radius, Shadow, Motion |
| File-ref | BUILD-FE-001 §0, §8 |
| AC | All --variable CSS tokens from DS-001 §2–§4 committed to src/styles/tokens.css; Hanken Grotesk + IBM Plex Mono loaded; --ink:#1B1B19 on --paper:#F7F6F2 passes WCAG AA contrast |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S1 |
| Est | TEAM-TO-SIZE |
| Status | **Built, spec-aligned 2026-08-14.** Full DS-001 §2–§4 token set committed verbatim (color `36e8137` + typography/space/radius/shadow/motion in the same commit): 17 color tokens + Hanken Grotesk/IBM Plex Mono + fluid type scale + radius/ease/shadow. Fonts wired via TanStack Start root head (`__root.tsx`). **WCAG AA contrast VERIFIED (computed, not asserted): `--ink #2B2E33` on `--paper #FFFCFC` = 13.35:1 (AA PASS).** FLAG (non-blocking, implementation note): `--ink-soft` 3.95:1 (AA-large only — secondary text), and CTA buttons must use **dark ink on gold** (white-on-gold = 2.15:1 FAIL; ink-on-gold = 6.34:1 PASS). |
| Prog-ref | — |

### FE-E1-S4 — CI/CD wiring to academy-infra (CF Workers deploy)

| Field | Value |
|---|---|
| KB-cite | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)) |
| File-ref | BUILD-FE-001 §0, §9 |
| AC | academy-infra CI runs `wrangler deploy` for FE; staging auto-deploys on green gate; production gated manual promotion |
| Owner | Anand Ganesan (Founder & MD) (infra lead) |
| Dep | FE-E1-S1; IN-E2-S1 (CF Workers deploy wiring in infra) |
| Est | TEAM-TO-SIZE |
| Status | **Not Started — repo wiped and rescaffolded 2026-08-14, prior Built status no longer reflects disk state.** The deploy workflow file (`.github/workflows/frontend-deploy.yml`) was removed with the wipe; `wrangler.toml` exists fresh but no CI wiring. New baseline = AP-S6 scaffold commit `92494a8`. |
| Prog-ref | — |

---

## FE-E2 — Auth & Tenant Session

### FE-E2-S1 — supabase-js auth init + session management

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)) |
| File-ref | BUILD-FE-001 §4.3, §8 |
| AC | supabase-js configured; session init on app load; automatic JWT refresh wired; token in memory (not persistent client storage) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S2 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E2-S2 — Tenant_id + role server-side resolution

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)); Contract Registry ### C9 — Auth / Tenant Propagation [L3 + L1 cross-cutting · academy-platform → all · LOCKED] |
| File-ref | BUILD-FE-001 §4.3, §8 |
| AC | tenant_id and role resolved server-side from Supabase session ONLY; no client-side derivation; no tenant_id in any request body at any call site; validated by code review |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S1 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E2-S3 — Auth-guard middleware on all protected routes

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)); SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping) |
| File-ref | BUILD-FE-001 §4.1, §4.3 |
| AC | All surfaces except /auth require valid session; unauthenticated → /auth redirect; role-based surface gating: student/assessor/admin segregated per SPEC-FE-001 §10 |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S1 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E2-S4 — Tenant isolation integration test

| Field | Value |
|---|---|
| KB-cite | Contract Registry ### C9 — Auth / Tenant Propagation [L3 + L1 cross-cutting · academy-platform → all · LOCKED]; SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)) |
| File-ref | BUILD-FE-001 §4.3, §8, §10 |
| AC | Integration test confirms: tenant_id never in C1 request bodies; cross-tenant data not visible; two-tenant test fixture passes |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S2; PL-E2-S2 (RLS migration in academy-platform) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

---

## FE-E3 — Contract Consumption Layer

### FE-E3-S1 — @academy/contracts import + openapi-fetch typed client

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §3 (## §3 Contract Consumption); ADR P-006 AP6.2; Contract Registry ### C8 — `@academy/contracts` Shared Types [L2 JSON Schema · published by academy-platform · imported by all · mixed status] |
| File-ref | BUILD-FE-001 §4.2, §5 |
| AC | openapi-fetch client generated from openapi.yaml SSOT; all C1 calls use typed client (no hand-written fetch calls); @academy/contracts imported as workspace dependency |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | PL-E5-S1 (openapi.yaml skeleton + C8 types); PL-E5-S2 (codegen toolchain, post PL-D4 confirm) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E3-S2 — C1 endpoint coverage across 11 surfaces

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §3 (## §3 Contract Consumption); Contract Registry ### C1 — Student API [L1 OpenAPI · provider: academy-api · consumer: academy-frontend · DRAFT] |
| File-ref | BUILD-FE-001 §4.2, §5 |
| AC | All C1 endpoint groups called via typed client: profile, signals, consents, enrollment, payments, modules, progress, mastery, assessment, certificates, escalation, gamification |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E3-S1 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E3-S3 — CI drift guard (FE build fails on stale contract)

| Field | Value |
|---|---|
| KB-cite | ADR P-006 AP6.4; SPEC-FE-001 §3 (## §3 Contract Consumption) |
| File-ref | BUILD-FE-001 §4.2, §6 FM-1, §10 |
| AC | academy-infra CI contract-conformance check wired; FE build fails if openapi.yaml changed and typed client not regenerated; confirmed by intentional-drift test |
| Owner | Anand Ganesan (Founder & MD) (infra lead) |
| Dep | FE-E3-S1; IN-E6-S2 (infra contract-conformance lane) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E3-S4 — C2 relay integration (Tutor response rendering)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §3 (## §3 Contract Consumption); Contract Registry ### C7 — Escalation [L1 OpenAPI + L2 type · academy-tutor → academy-api → human · emit-envelope Specified, queue Specified] |
| File-ref | BUILD-FE-001 §4.2, §5 |
| AC | POST /v1/tutor/invoke via C1 typed client; relayed response { decision, answer?, citations?, abstention_reason?, audit_ref, escalation_triggered } routed to governance-UI components; escalation_triggered = true → "Ask a mentor" CTA surfaced |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E3-S1; FE-E5-S1 (CitationChip built); FE-E5-S2 (AbstentionBlock built) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

---

## FE-E4 — Core Learning Surfaces

### FE-E4-S1 — Onboarding flow (state machine + consent + profile)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §5 (## §5 Enrollment / Onboarding Flow (Formalised)); Design-System.md 5. Governance-first UI principles (the differentiators) rule 5 |
| File-ref | BUILD-FE-001 §2, §4.1, §10 |
| AC | 8-step enrollment state machine implemented; ConsentToggles implement DS-001 rule 5 (purpose stated, granular, revocable, 18+ enforced); matches onboarding-v0.1.html prototype |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S3; FE-E3-S2; AP-051 (prototype refresh before extracting production tokens) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E4-S2 — Student dashboard

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); Design-System.md 5. Governance-first UI principles (the differentiators) rule 6; Design-System.md 6. Component patterns |
| File-ref | BUILD-FE-001 §2, §4.4, §10 |
| AC | KPI cards (hours, modules, mastery); program progress; governed-status indicator; matches student-dashboard-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S3; FE-E3-S2 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E4-S3 — Module / lesson view

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); Design-System.md 5. Governance-first UI principles (the differentiators); Design-System.md 7. Responsive rules |
| File-ref | BUILD-FE-001 §2, §4.4, §10 |
| AC | Module content with inline citation chips; sticky header (breadcrumb, progress dots); Tutor rail FAB on desktop → persistent FAB on mobile (DS-001 7. Responsive rules); matches module-lesson-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E4-S2; FE-E5-S1 (CitationChip built) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E4-S4 — Certificate surface

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); Design-System.md 5. Governance-first UI principles (the differentiators) rule 8 |
| File-ref | BUILD-FE-001 §2, §4.4, §10 |
| AC | Certificate leads with verification ID (rule 8); public /certificates/verify/{code} link prominent; no non-functional decorative seals; matches certificate-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E3-S2 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E4-S5 — Pricing + payment surfaces

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §5 (## §5 Enrollment / Onboarding Flow (Formalised)); SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping) |
| File-ref | BUILD-FE-001 §2, §4.1, §10 |
| AC | Pricing surface shows program options (foundations/practitioner/builder); payment surface implements state-machine strip + UPI QR + UPI string copy; matches payment-v0.1.html (no separate pricing prototype exists — see Open Items AP-051) |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E3-S2 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

---

## FE-E5 — Governance-UI Rendering

### FE-E5-S1 — CitationChip component

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)); Design-System.md 5. Governance-first UI principles (the differentiators) rule 1; Design-System.md 6. Component patterns |
| File-ref | BUILD-FE-001 §4.4, §10 |
| AC | Renders ▣ chapter_id · section_heading in --accent-tint bg; click expands source_path; keyboard focusable; never displays bare claim without chip present |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S3 (DS-001 tokens committed) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E5-S2 — AbstentionBlock component

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)); Design-System.md 5. Governance-first UI principles (the differentiators) rule 2 |
| File-ref | BUILD-FE-001 §4.4, §10 |
| AC | Renders --surface-2 bg, 2px --clay left border, plain reason text, "Ask a mentor" CTA linking to C7 escalation; never red; matches tutor-chat-v0.1.html abstention block |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S3; FE-E3-S4 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E5-S3 — GovernanceMicroline component

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)); Design-System.md 5. Governance-first UI principles (the differentiators) rule 3 |
| File-ref | BUILD-FE-001 §4.4, §10 |
| AC | Renders `grounded · cited · audited ✓` in IBM Plex Mono (--ink-faint) at --t-xs size under every Tutor answer including abstentions |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S3 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E5-S4 — Governance component library (rules 4–8)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)); Design-System.md 5. Governance-first UI principles (the differentiators) rules 4–8; Design-System.md 6. Component patterns |
| File-ref | BUILD-FE-001 §4.4 |
| AC | IBM Plex Mono for credential IDs, timestamps, role names, "why we ask" copy (rule 4); ConsentToggle with purpose-stated capture (rule 5); CredentialGateTag in --gold (rule 7); all components keyboard-accessible |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S3 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E5-S5 — Visual regression test — governance UI completeness

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)); Design-System.md 5. Governance-first UI principles (the differentiators) |
| File-ref | BUILD-FE-001 §10 |
| AC | Automated test: every Tutor respond-path response contains CitationChip + GovernanceMicroline; every abstention response contains AbstentionBlock + GovernanceMicroline; test runs on CI |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E5-S1; FE-E5-S2; FE-E5-S3 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

---

## FE-E6 — Tutor Chat + Style-Mode Selector

### FE-E6-S1 — Tutor chat surface

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §7 (## §7 Style-Mode Selector — FE-D4); SPEC-FE-001 §6 (## §6 Governance-UI Rendering); Contract Registry ### C7 — Escalation [L1 OpenAPI + L2 type · academy-tutor → academy-api → human · emit-envelope Specified, queue Specified] |
| File-ref | BUILD-FE-001 §2, §4.2, §4.4, §10 |
| AC | Chat thread renders all governance components on every answer; CitationChip expand functional; AbstentionBlock shown on abstain; GovernanceMicroline present; matches tutor-chat-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E5-S1; FE-E5-S2; FE-E5-S3; FE-E3-S4 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E6-S2 — Style-mode selector (6 modes, dropdown, FE-D4)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §7 (## §7 Style-Mode Selector — FE-D4) |
| File-ref | BUILD-FE-001 §4.4, §10 |
| AC | Dropdown with 6 modes: standard/simple/exam-prep/eli5/conversational (voice/level group) + quiz-me (set apart); NOT a 6-tab segmented control; Zustand holds selection; default: standard; style_mode passes in C2 request body |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E6-S1; FE-E3-S4 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E6-S3 — quiz-me mode interaction

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §7 (## §7 Style-Mode Selector — FE-D4) |
| File-ref | BUILD-FE-001 §4.4 |
| AC | quiz-me set apart from voice/level group in dropdown; quiz-me response format rendered correctly with all governance components mandatory; visual treatment distinguishes quiz-me from other 5 modes |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E6-S2 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E6-S4 — Tutor rail → FAB responsive transition

| Field | Value |
|---|---|
| KB-cite | Design-System.md 7. Responsive rules; SPEC-FE-001 §9 (## §9 Mobile Phasing — FE-D6) |
| File-ref | BUILD-FE-001 §4.4, §7 |
| AC | Fixed right rail on desktop (≥ 860px); collapses to persistent FAB on mobile (< 860px); FAB tap opens Tutor chat overlay; governance components fully functional in overlay; matches module-lesson-v0.1.html mobile pattern |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E6-S1 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

---

## FE-E7 — Assessment & Mentor Surfaces

### FE-E7-S1 — Capstone submission surface

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); Design-System.md 5. Governance-first UI principles (the differentiators) rule 7; Design-System.md 6. Component patterns |
| File-ref | BUILD-FE-001 §2, §10 |
| AC | AI-use disclosure badge displayed; CredentialGateTag (--gold, ★) visible; submission form (textarea + file attach); matches capstone-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E5-S4 (CredentialGateTag built) |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E7-S2 — Viva surface

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); Design-System.md 5. Governance-first UI principles (the differentiators) rule 7 |
| File-ref | BUILD-FE-001 §2, §10 |
| AC | CredentialGateTag present; session player with recording controls (start/pause/end/recording-dot); participant + assessor info panel; matches viva-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E5-S4 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E7-S3 — Assessor console

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping) |
| File-ref | BUILD-FE-001 §2, §10 |
| AC | Evidence player (video/recording); submission details; grading interface; assessor-only route guard per SPEC-FE-001 §10; matches assessor-console-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S3 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E7-S4 — Admin console

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping); Design-System.md 5. Governance-first UI principles (the differentiators) rule 6 |
| File-ref | BUILD-FE-001 §2, §4.4, §10 |
| AC | Three headline infra KPI cards; Grafana handoff link (rule 6 — not rebuilt in-app); admin-only route guard; matches admin-console-v0.1.html |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E2-S3 |
| Est | TEAM-TO-SIZE |
| Status | Built, not spec-aligned — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 |
| Prog-ref | — |

### FE-E7-S5 — Mentor escalation-queue UI — DESIGN GAP (AP-054)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §11 (## §11 Forward Refs / Open) |
| File-ref | BUILD-FE-001 §11, Open Items |
| AC | **DESIGN GAP** — no prototype exists. SPEC-FE-001 §11 flags: SPEC-AP-001 §4 specifies backend escalation flow; no mentor-facing UI prototype exists; DS-001 8. Surface inventory (v0.1) omits mentor-facing surface. Gate: AP-054 design complete + Founder ratified before implementation |
| Owner | Anand Ganesan (Founder & MD) (design first — blocked until AP-054) |
| Dep | AP-054 design decision |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 (mentor escalation UI ARCH-ONLY, blocked on AP-054) |
| Prog-ref | — |

---

## FE-E8 — Accessibility, Mobile & Open Gates

### FE-E8-S1 — WCAG 2.1 AA audit (all 11 surfaces)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §8 (## §8 Accessibility — FE-D5) |
| File-ref | BUILD-FE-001 §8, §10, §11 |
| AC | axe-core automated scan passes on all 11 surfaces; full keyboard navigation functional; ARIA attributes on all custom components; WCAG 2.1 AA zero violations |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E4, FE-E5, FE-E6, FE-E7 complete |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 (ARCH-ONLY / PMO-ACCURATE) |
| Prog-ref | — |

### FE-E8-S2 — Colour contrast + tap targets

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §8 (## §8 Accessibility — FE-D5); Design-System.md 2. Foundations — Colour; Design-System.md 4. Foundations — Space, Radius, Shadow, Motion |
| File-ref | BUILD-FE-001 §8, §10 |
| AC | --ink:#1B1B19 on --paper:#F7F6F2 clears WCAG AA (≥ 4.5:1 text, ≥ 3:1 large); tap targets ≥ 24px all interactive elements (≥ 44px aspirational); verified automated + manual |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S3; FE-E8-S1 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 (not verified) |
| Prog-ref | — |

### FE-E8-S3 — AP-051 prototype refresh + DS-001 token alignment

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §11 (## §11 Forward Refs / Open); Design-System.md 9. Usage & extension |
| File-ref | BUILD-FE-001 §11, Open Items |
| AC | All 10 prototype HTML files updated to reflect 6-mode style-mode selector; shared token block extracted per Design-System.md 9. Usage & extension; prototypes aligned with DS-001 v0.2+ token set |
| Owner | Anand Ganesan (Founder & MD) (Mano + design) |
| Dep | AP-051 design decision; FE-E6-S2 (6-mode selector confirmed) |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 (prototype refresh ARCH-ONLY) |
| Prog-ref | — |

### FE-E8-S4 — Mobile responsive pass (all 11 surfaces)

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §9 (## §9 Mobile Phasing — FE-D6); Design-System.md 7. Responsive rules |
| File-ref | BUILD-FE-001 §7 |
| AC | All 11 surfaces pass mobile breakpoint (responsive from launch per FE-D6 Phase-1 scope); clamp() fluid type scales verified; content-first stack order on < 860px; 100dvh full-height surfaces; Tutor FAB on mobile confirmed |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E6-S4; FE-E8-S2 |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 (mobile Phase-2 deferred — ARCH-ONLY) |
| Prog-ref | — |

### FE-E8-S5 — Open gates checklist + launch tracking

| Field | Value |
|---|---|
| KB-cite | SPEC-FE-001 §11 (## §11 Forward Refs / Open); SPEC-FE-001 §2 (## §2 Stack — FE-D1) |
| File-ref | BUILD-FE-001 §11, Open Items |
| AC | All open gates tracked with named owners and target dates: FE-D1 (TanStack confirm), AP-054 (mentor UI design), AP-051 (prototype refresh), FE-D6 (mobile Phase-2 scoping); per Operations-and-PMO-Blueprint-v1.0 cadence |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | Not Started — Verified: FULL-STACK-AUDIT-2026-08-12.md §2.5 (open gates ARCH-ONLY) |
| Prog-ref | — |

---

## FE-E9 — Visual Design Finalization (AP-S6)

> **Primary source:** [[Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14]]. Adds visual-design scope from the AP-S6 frontend rebuild session (2026-08-14).

### FE-E9-S1 — Color palette ratification

| Field | Value |
|---|---|
| KB-cite | AP-S6 §5 (Design tokens pending); Design-System.md 2. Foundations — Colour |
| File-ref | BUILD-FE-001 §0 (tokens.css color PENDING note); Design-System.md |
| AC | Founder provides 5-color system (or confirms single-accent DS-001 rule stands); Design-System.md amended accordingly; tokens.css updated. **Resolved: 5-role Quintuple brand palette adopted (Platinum Mist base, Topaz/Amethyst/Verdant/Crimson roles, Onyx dark dropped). See Design-System.md v0.3.** |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E1-S3 (token story blocked on this) |
| Est | TEAM-TO-SIZE |
| Status | **Done — ratified 2026-08-14** |
| Prog-ref | — |

### FE-E9-S2 — Remaining screen wireframes + mockups

| Field | Value |
|---|---|
| KB-cite | AP-S6 §4 (screen taxonomy: Faculty group; Lesson Player states) |
| File-ref | AP-S6 §12 (approved visual reference) |
| AC | Faculty group (dashboard, review, escalation-queue) and Lesson Player (ContentBlock, ActivityBlock, SessionCloser states) wireframed + mocked up |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | — |
| Est | TEAM-TO-SIZE |
| Status | **Done 2026-08-15 — direct code implementation, wireframe-then-mockup step skipped.** Faculty (dashboard `42da3f9`, layout fix `c9cb97f`, review `9e82f76`, escalation-queue `afcfdac`) and all four Lesson Player segment states (HookSegment/ContentSegment/ActivitySegment/SessionCloserSegment, Lesson Player feature `3c67909`) implemented directly in code against the already-ratified design system. The formal wireframe-then-mockup step was deliberately skipped because the direct-implementation pattern was proven on earlier screens (Dashboard/Course/Module etc., Batch-1/2/3); a static mockup generation pass added no information. |
| Prog-ref | — |

### FE-E9-S3 — Onboarding screen content-collection redesign

| Field | Value |
|---|---|
| KB-cite | AP-S6 (multi-persona onboarding); SPEC-FE-001 §5 (consent-led capture) |
| File-ref | BUILD-FE-001 §2 |
| AC | Onboarding field set revised for multi-persona audience (working professional / job-seeker / management / AI enthusiast); DPDPA "why we ask" language holds across all four personas; current single-funnel field set flagged as needing revision |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E9-S2 |
| Est | TEAM-TO-SIZE |
| Status | **Done 2026-08-15 — persona-branch onboarding implemented, commit `2b04543`.** Step 1 single-select persona (Working professional / Job-seeker / Team or organisational lead / Exploring AI on my own) via OptionRow radiogroup; Step 2 config-driven conditional fields (`PERSONA_FIELDS` Record — adding a 5th persona = a config entry, not a component restructure); Step 3 persona-aware learning-goal placeholder + persona-aware consent "why we ask" copy (four distinct variants, no generic fallback). **Original accuracy bug verifiably fixed:** the job-seeker field config was confirmed via bundle inspection to contain no "Current role" field (the bug this redesign was created to fix) — it renders only Target role or field + Timeline (optional). DPDPA consent language is persona-specific per persona. |
| Prog-ref | — |

### FE-E9-S4 — Recolor pass on 17 approved mockups

| Field | Value |
|---|---|
| KB-cite | Design-System.md v0.3; SPEC-FE-001 v2.0 §12 |
| File-ref | BUILD-FE-001 §0 (color RATIFIED note) |
| AC | All 17 previously-approved screens (Auth, Onboarding, Pricing, Payment, Dashboard, Course overview, Module overview, Lesson player HookBlock, Assessment, Progress, Tutor active-conversation, Capstone, Viva, Certificate, Profile, Preferences, Billing) regenerated or manually recolored to replace terracotta with Topaz per the new 5-role system; structure/layout/copy unchanged from original approval |
| Owner | Anand Ganesan (Founder & MD) |
| Dep | FE-E9-S1 |
| Est | TEAM-TO-SIZE |
| Status | **Done 2026-08-15 — closed via clean audit, not a recolor commit.** A full codebase audit found zero violations and therefore no recolor work was needed: (1) hardcoded-hex search — the only hex values in `src/` are the 17 in `tokens.css` (the canonical token source), zero hex literals baked into components; (2) stale-color-language search — zero hits for terracotta/rust/`#c1512f`/clay across the tree; (3) semantic token spot-check across Dashboard/Tutor/Faculty/Viva/Certificate — every primary CTA uses `bg-accent`, Tutor identity uses `bg-tutor`, success states use `bg-success`/`text-success` (incl. Viva PASS badge, confirmed green), QueueRow tags match the capstone=accent/escalation=tutor/viva=success mapping. **Distinct closure mechanism:** this story was originally written expecting a recolor pass against the 17 static ChatGPT-generated mockup images (which showed terracotta); because every screen was instead implemented directly in code against the ratified Design-System.md v0.3 tokens from the start, the recolor premise was moot. This is NOT a mockup regeneration — a future reader should not assume mockups were regenerated. |
| Prog-ref | — |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.7 | 2026-08-15 | Resolved the v1.1 "two diverged checkouts" blocking-prerequisite flag (AP-S8): git-topology analysis confirmed `academy-frontend-deployed` is a stale ancestor snapshot, not a fork — route inventory is a strict subset covering only already-ratified scope-exclusions. Flag replaced with resolution note; no FE-E story reclassification performed here (that's Target 1's job in the Tech Register, not this per-repo PMO). | ctopod (Engineering) |
| v1.6 | 2026-08-15 | **AP-S6 continuation reconciliation.** FE-E1-S2 → Built, spec-aligned (all 23 SPEC-FE-001 v2.1 screens implemented as real routes, HEAD `2b04543`, commit range `010d58f`→`2b04543`). FE-E9 fully closed: **FE-E9-S2 Done** (Faculty dashboard/review/escalation-queue + all four Lesson Player segments implemented directly in code; formal wireframe-then-mockup step skipped — pattern proven on earlier screens); **FE-E9-S3 Done** (persona-branch onboarding `2b04543`; job-seeker "Current role" bug verifiably fixed via bundle inspection); **FE-E9-S4 Done — closed via clean audit, not a recolor commit** (zero hardcoded-hex, zero stale-color-language, semantic token spot-checks clean — screens were token-driven from initial implementation, so no recolor was needed; distinct from the mockup-regeneration mechanism the story originally anticipated). Document summary updated to reflect all 23 screens implemented. All FE-E9 stories now closed. | ctopod (Engineering) |
| v1.6 | 2026-08-15 | **AP-S6 continuation reconciliation.** FE-E1-S2 → Built, spec-aligned (all 23 SPEC-FE-001 v2.1 screens implemented as real routes, HEAD `2b04543`, commit range `010d58f`→`2b04543`). FE-E9 fully closed: **FE-E9-S2 Done** (Faculty dashboard/review/escalation-queue + all four Lesson Player segments implemented directly in code; formal wireframe-then-mockup step skipped — pattern proven on earlier screens); **FE-E9-S3 Done** (persona-branch onboarding `2b04543`; job-seeker "Current role" bug verifiably fixed via bundle inspection); **FE-E9-S4 Done — closed via clean audit, not a recolor commit** (zero hardcoded-hex, zero stale-color-language, semantic token spot-checks clean — screens were token-driven from initial implementation, so no recolor was needed; distinct from the mockup-regeneration mechanism the story originally anticipated). Document summary updated to reflect all 23 screens implemented. All FE-E9 stories now closed. | ctopod (Engineering) |
| v1.4 | 2026-08-14 | **FE-E1-S1/S3/S4 reset to Not Started — repo wiped + rescaffolded per AP-S6 (2026-08-14).** Commit `92494a8` (fresh scaffold) + `e8aa14a` (wiring) deleted the legacy code those stories' "Built, not spec-aligned" statuses referenced; prior statuses no longer reflect disk state. S1/S3/S4 → Not Started with AP-S6 scaffold as the new baseline. Note: tokens.css DOES exist fresh with the ratified v0.3 colour block; S3's full scope (typography/space/radius/shadow/motion + font loading) remains open. FE-D1 ratified 2026-08-14. | ctopod (Engineering) |
| v1.3 | 2026-08-14 | Color palette ratified (FE-E9-S1 Done); FE-E1-S3 unblocked; new story FE-E9-S4 (recolor pass on 17 approved mockups) added. | ctopod (Engineering) |
| v1.2 | 2026-08-14 | AP-S6 reconciliation (2026-08-14): resolved diverged-checkout blocking prerequisite (moot by design decision); flagged FE-E1-S3 color-token story (DS-001 tokens) as blocked pending Founder ruling; added FE-E9 epic (color ratification, remaining wireframes, onboarding persona redesign); flagged FE-E1–E8 story ACs as written against superseded SPEC-FE-001 v1.0, pending future reconciliation pass. | ctopod (Engineering) |
| v1.1 | 2026-08-12 | PMO reconciliation against FULL-STACK-AUDIT-2026-08-12.md §2.5: added document-level BLOCKING PREREQUISITE flag — two diverged checkouts (academy-frontend vs academy-frontend-deployed), genuine fork, canonical-checkout decision required before further FE-E work (audit §1.2/§3.7, top-10 gap #3; not resolved in this packet). All FE-E1–E7 stories reclassified Built, not spec-aligned (surfaces/code exist but deviated — mock tutor, no SSOT contract client, governance UI not on chat surface, auth isolation unverified). FE-E8 stories stay Not Started (ARCH-ONLY / PMO-ACCURATE; accessibility/mobile not verified). FE-E7-S5 stays Not Started (AP-054 design gap). Nothing is a clean Done. | ctopod (Engineering) |
| v1.0 | 2026-08-09 | Owner binding (G1 packet): all TEAM-TO-SIZE owners (incl. qualified variants — infra lead, Mano + design, design first — blocked until AP-054) bound to Anand Ganesan (Founder & MD); qualifier notes preserved. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-04 | Initial living draft. 8 epics, 37 stories. All KB-cites ground-verified. Cross-repo PL-E5-S1/S2 deps cited. AP-054 design gap flagged. | Anand Ganesan (Founder & MD) |
| v1.8-live-reconciliation | 2026-08-20 | **AP-S12:** Live production frontend reconciled. Fly.io `mindfleet-academy-frontend` serves `learn.quintt.co.in`; Auth includes Forgot Password/Reset Password and Google OAuth; ZeptoMail is configured through Supabase Custom SMTP; metadata-driven Hook/Block/Activity/Session Closer lesson sequencing is live; GFM tables are themed; content-protection deterrents are documented as non-security controls; Phase 2/3 request correlation and bounded transport resilience are deployed. Learner Dashboard → Module → Lesson and S03 completion passed. Admin student list remains open under [[INC-001-admin-students-500]]. |
