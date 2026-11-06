---
title: "Academy Platform — Build Guide: academy-frontend (BUILD-FE-001)"
doc_type: Build Guide
id: BUILD-FE-001
status: living
version: v1.5
date: 2026-06-04
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-frontend repo developer build guide: routing, contract consumption, auth flow, governance-UI components, accessibility"
related:
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-Platform-Spec-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Design-System]]"
  - "[[BUILD-PL-001-academy-platform-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Naming adjacency.** This is a build guide, `BUILD-FE-001`. The executable packet [[BUILD-FE-011-shell-and-palette-v1.0]] is a different artefact in a different family one digit away. Guides describe how the repository is built; packets describe work to be executed now, and only live in [[Build-Packets-Index-v1.0]].

# Academy Platform — Build Guide: academy-frontend (BUILD-FE-001)

## §0 Quick-Start

> **Color tokens RATIFIED (AP-S6, 2026-08-14)** — see Design-System.md v0.3 for the full 5-role token block. `tokens.css` may now be populated. **Note:** the 17 previously-approved mockups (SPEC-FE-001 v2.0 §12) were generated against the old terracotta accent and require a **recolor pass** before being treated as final visual reference — structure/layout/copy from those approvals still holds, color does not.

> **FE-D1 ratified 2026-08-14. Stack: React 19 + TanStack Start + Tailwind + Radix/shadcn + Framer Motion, deployed to Cloudflare Workers.** Directory layout below reflects spec-grounded paths for `routes/`, `lib/api/`, and `lib/auth/`. Component structure is defined by the §0 tree + Design-System.md v0.3. No version pins are stated except where spec-locked. Source: SPEC-FE-001 §2 (## §2 Stack — FE-D1).

### Directory Tree

```
academy-frontend/
├── src/
│   ├── routes/
│   │   ├── __root.tsx           # TanStack Router root layout + auth guard
│   │   ├── auth/                # thin /auth redirect (SPEC-FE-001 v2.0 §10)
│   │   ├── onboarding/
│   │   ├── pricing/
│   │   ├── payment/
│   │   ├── dashboard/
│   │   ├── course/              # 3-level nested: Course overview → Module overview → Lesson
│   │   │   └── [courseId]/
│   │   │       ├── index.tsx            # Course overview
│   │   │       └── module/
│   │   │           └── [moduleId]/
│   │   │               ├── index.tsx            # Module overview
│   │   │               └── lesson/
│   │   │                   └── [lessonId].tsx   # Lesson player
│   │   ├── tutor/
│   │   ├── assessment/
│   │   ├── progress/
│   │   ├── capstone/
│   │   ├── viva/
│   │   ├── certificate/
│   │   ├── profile/
│   │   ├── preferences/
│   │   ├── billing/
│   │   └── faculty/
│   │       ├── index.tsx            # Faculty dashboard
│   │       ├── review/              # Capstone review
│   │       └── escalation-queue/    # Escalation queue (net-new)
│   ├── components/
│   │   ├── governance/          # citation chip, abstention block, audit microline — DS-001 §5
│   │   ├── tutor/               # chat thread, mode-switch chip (AP-S6 §7) — StyleModeSelector DEPRECATED
│   │   └── ui/                  # DS-001 base tokens + components
│   ├── lib/
│   │   ├── api/                 # openapi-fetch typed client (generated from @academy/contracts)
│   │   └── auth/                # supabase-js session + tenant resolution — FE-D2 / C9
│   └── styles/
│       └── tokens.css           # DS-001 CSS variables (colour PENDING per FE-E9-S1; type, space)
├── wrangler.toml                # Cloudflare Workers config [PROPOSED — Mano confirm]
├── vite.config.ts               # [PROPOSED — Mano confirm]
└── package.json
```

> **NOTE (AP-S6, 2026-08-14):** `/admin` route is **removed** — Admin is out-of-repo (`academy-command`), not a route in academy-frontend. The former flat `/module` is now the 3-level nested `course/` → `module/` → `lesson/` structure. Route set now matches SPEC-FE-001 v2.0 §10 (23 screens, Student + Faculty only).

All route paths are grounded in SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping). The `lib/auth/` module is grounded in SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)). The `lib/api/` module is grounded in SPEC-FE-001 §3 (## §3 Contract Consumption) and ADR P-006 AP6.2. All governance components are grounded in SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)).

### Tech Stack (pinned)

| Component | Version / Value | Locked? | Source |
|---|---|---|---|
| React | 19 | Yes — explicitly named in spec | SPEC-FE-001 §2 (## §2 Stack — FE-D1) |
| TanStack Start (Router/SSR) | Yes — ratified by Founder, AP-S6 2026-08-14 | Yes | Founder ruling, already proven in production on quintt.co.in |
| Vite | [PROPOSED — Mano confirm] | No | SPEC-FE-001 §2 (## §2 Stack — FE-D1) |
| Cloudflare Workers (deploy target) | (infra-locked deploy target) | Yes — SPEC-IN-001 §3 locks CF Workers as FE target | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)); SPEC-FE-001 §2 FE-D1 |
| openapi-fetch typed client | [PROPOSED — Mano confirm; PL-D4 reversible] | No | ADR P-006 AP6.2; SPEC-FE-001 §3 (## §3 Contract Consumption) |
| @academy/contracts (codegen output) | (peer dep, from academy-platform PL-E5) | Yes — contract layer is locked source of truth | ADR P-006 AP6.2; SPEC-FE-001 §3 |
| supabase-js | [PROPOSED — Mano confirm version] | No | SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)) |
| TanStack Query | [PROPOSED — Mano confirm] | No | SPEC-FE-001 §2 (## §2 Stack — FE-D1) |
| Zustand (global state — UI only) | [PROPOSED — Mano confirm] | No | SPEC-FE-001 §2 (## §2 Stack — FE-D1) |
| Tailwind CSS (styling) | Yes — ratified by Founder, AP-S6 2026-08-14 | Yes | Maps directly to Design-System.md v0.3 tokens |
| Radix UI (component primitives) | Yes — ratified by Founder, AP-S6 2026-08-14 | Yes | Satisfies SPEC-FE-001 §8 WCAG requirement |
| shadcn/ui (component patterns) | Yes — ratified by Founder, AP-S6 2026-08-14 | Yes | Component patterns on Radix primitives + Tailwind |
| Framer Motion (motion) | Yes — ratified by Founder, AP-S6 2026-08-14 | Yes | Required by Lesson-Module-Architecture Part 6 Stage 2 animation spec (previously undocumented gap) |
| lucide-react (icons) | Yes — ratified by Founder, AP-S6 2026-08-14 | Yes | Icon set for all surfaces |

> **Note:** React 19 + TanStack Start + Tailwind + Radix/shadcn + Framer Motion + lucide-react are ratified (AP-S6, 2026-08-14). Remaining `[PROPOSED — Mano confirm]` rows (Vite, openapi-fetch, supabase-js, TanStack Query, Zustand) are genuinely low-stakes and reversible, not blocking.

### Bootstrap (local dev only)

```bash
# GATE: FE-D1 ratified 2026-08-14 (TanStack Start confirmed, not blocking).

# Clone [PROPOSED — confirm package manager]
git clone <repo-url> academy-frontend && cd academy-frontend

# Install [PROPOSED — confirm pnpm/npm]
pnpm install

# Dev server [PROPOSED — confirm TanStack Start dev command]
pnpm dev

# Type-check + lint [PROPOSED — confirm toolchain]
pnpm typecheck && pnpm lint

# Build for CF Workers — production deploy is academy-infra CI's responsibility (SPEC-IN-001 §3)
pnpm build
```

---

## §1 Intent

academy-frontend is the student/assessor/admin UI layer for the MindFleet Academy Platform. It owns all 11 surfaces listed in SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping), served as a React 19 + TanStack Start application deployed to Cloudflare Workers. It consumes the C1 Student API exclusively via the generated openapi-fetch typed client from `@academy/contracts`, and relays Tutor interactions through academy-api — **it never calls academy-tutor directly** (SPEC-FE-001 §3).

Every Tutor answer surface must implement all eight DS-001 governance-UI rules (Design-System.md 5. Governance-first UI principles (the differentiators)). These are not styling choices — they are the brand expressed as interface and are mandatory.

## §2 Scope — 11 Surfaces + Auth Redirect

From SPEC-FE-001 §10 (## §10 Surface Inventory + Role Mapping) and Design-System.md 8. Surface inventory (v0.1):

| Surface | Path | Role(s) |
|---|---|---|
| Tutor chat | /tutor | Student |
| Student dashboard | /dashboard | Student |
| Module / lesson | /module/:id/lesson/:id | Student |
| Capstone | /capstone | Student (submitter), Assessor (reviewer) |
| Viva | /viva | Student (participant), Assessor (assessor) |
| Certificate | /certificate/:id | Student |
| Assessor console | /assessor | Assessor |
| Admin console | /admin | Admin |
| Onboarding | /onboarding | Student |
| Pricing | /pricing | Student |
| Payment | /payment | Student |
| Auth / login | /auth | All roles — thin redirect |

## §3 Non-Goals

- **No direct Tutor invocation** — FE never calls academy-tutor; all tutor interactions route through academy-api C1 → C2 relay (SPEC-FE-001 §3)
- **No tenant_id or role in client request bodies** — server-side resolution only (FE-D2, C9 LOCKED)
- **No pgvector reads** — FE never reads C3 directly
- **No audit writes** — audit_log is written by academy-api/academy-tutor (C4); FE only renders the `audit_ref` from the C2 relay response
- **No production deployment** — infra CI owns `wrangler deploy` (SPEC-IN-001 §3 target 1)
- **No native mobile Phase-1** — responsive web only (FE-D6; Phase-2 deferred; SPEC-FE-001 §9 (## §9 Mobile Phasing — FE-D6))

## §4 Architecture

### §4.1 Routing + Surface Shell

TanStack Start (server-side routing + SSR) with TanStack Router. Each of the 11 surfaces is a route module. Auth guard at root layout level — unauthenticated requests redirect to /auth. `tenant_id` and `role` resolved server-side from Supabase session before any route renders (SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9))).

Enrollment state machine surface sequence (SPEC-FE-001 §5 (## §5 Enrollment / Onboarding Flow (Formalised))):
1. `/auth` → account (Supabase signup/login)
2. `/onboarding` → student_profile upsert + governed_record consent grant
3. `/pricing` → program selection
4. POST /v1/enrollments → status: pending_payment (gates: student_profile exists AND consent active)
5. `/payment` → UPI claim submission
6. Admin verifies (POST /v1/admin/payments/{id}/verify) → status: active
7. `/dashboard` + `/module` → module access unlocked
8. `/certificate` → completions + certificate

Client enforces gate UX; service layer enforces authoritatively.

### §4.2 Contract Consumption Layer

Source: SPEC-FE-001 §3 (## §3 Contract Consumption); ADR P-006 AP6.2; Contract Registry ### C8 — `@academy/contracts` Shared Types [...].

Frontend imports `openapi-fetch` typed client generated from `openapi.yaml` SSOT (ADR P-006 AP6.1, owned by academy-platform). All C1 calls route through this client — no hand-written fetch calls. CI drift guard: FE build fails if the typed client is built against a stale contract (ADR P-006 AP6.4).

C2 relay — FE never calls academy-tutor directly:
```
frontend
  → POST /v1/tutor/invoke (C1 typed client → academy-api)
  → academy-api calls academy-tutor C2
  → academy-api relays { decision, answer?, citations?, abstention_reason?, audit_ref, escalation_triggered }
  ← FE renders via governance-UI components (§4.4)
```

**Cross-repo dependency:** PL-E5-S1 (openapi.yaml skeleton + C8 types) and PL-E5-S2 (codegen toolchain, post PL-D4 confirm) must be complete before FE-E3 proceeds.

### §4.3 Auth + Session Flow

Source: SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)); Contract Registry ### C9 — Auth / Tenant Propagation [L3 + L1 cross-cutting · academy-platform → all · LOCKED].

`supabase-js` handles session init and automatic JWT refresh. Client holds JWT. `tenant_id` and `role` resolved server-side from Supabase session — **never passed in client request bodies**. Postgres RLS enforces tenant isolation at DB layer (C9 LOCKED).

### §4.4 Governance-UI Component Model

Source: SPEC-FE-001 §6 (## §6 Governance-UI Rendering (Formalised — DS-001 §5, Mandatory)); Design-System.md 5. Governance-first UI principles (the differentiators).

Eight mandatory rules — every Tutor answer surface implements all eight:

1. **Citation chips** (`<CitationChip>`): `▣ chapter_id · section_heading` (--accent-tint bg, --accent border); click expands source_path. Never a bare claim.
2. **Abstention block** (`<AbstentionBlock>`): `--surface-2` bg, 2px `--ink-soft` left border (Design-System.md v0.3 supersedes the older `--clay`), plain reason, "Ask a mentor" CTA (→ C7 escalation). Never red.
3. **Audit microline** (`<GovernanceMicroline>`): `grounded · cited · audited ✓` in IBM Plex Mono (--ink-faint) under every Tutor answer.
4. **Mono marks governed facts** (`<IBM Plex Mono>`): citation chips, audit microline, credential IDs, timestamps, role names, "why we ask" microcopy.
5. **Consent-led data capture** (`<ConsentToggle>`): each field states purpose; granular + revocable; 18+ enforcement.
6. **Grafana handoff** (admin console): three headline infra numbers → Grafana link. Not rebuilt in-app.
7. **Credential gates gold** (`<CredentialGateTag>`): `--gold` pill (`★ Credential gate`) from day one.
8. **Certificate leads with verification ID** + public `/certificates/verify/{code}` link. Not decorative seals.

Component inventory — reconciled to actual implementation state (academy-frontend HEAD `2b04543`, post Tutor / Faculty / Lesson-Player / pacing-store / Onboarding work; all 23 screens now implemented):

**BUILT (implemented, live in the repo):** `<AppShell>` (persistent sidebar + top governance bar; role-conditional Student/Faculty nav — Faculty items shown via `isFaculty` prop, default off), `<Card>` / `<CardHeader>` / `<CardTitle>` / `<CardContent>` (shadcn-style on plain divs), `<GovernancePill>` (DS-001 §5 `grounded · cited · audited` microline), `<KPICard>`, `<CourseCard>`, `<ActivityRow>`, `<ProgressBar>` (extracted, shared across Dashboard / Progress / Course overview / Module overview), `<TutorFAB>` (route-aware — null on `/tutor`), `<FormField>` (uncontrolled by default; optional controlled `value`/`onChange` for multi-step forms), `<SegmentedControl>` (generic 3+ option control), `<ToggleRow>` (label + description + switch; `readOnly` for Faculty viewing), `<OptionRow>` (selectable MCQ row), `<CitationChip>` (outlined accent, click-to-expand `source_path`), `<GovernanceMicroline>` (faint mono, accent dots, distinct from `<GovernancePill>`), `<AbstentionBlock>` (`--surface-2`, 2px `--ink-soft` border, Ask-a-mentor CTA), `<ModeSwitchChip>` (tutor-tint, explicit user-triggered per AP-S6 §7), `<QueueRow>` (Faculty queue rows; type-tag color-coded capstone=accent / escalation=tutor / viva=success), `<RubricScore>` (interactive 5-criteria scoring, Faculty review), `<SegmentChrome>` (Lesson Player persistent header — progress dots, override link, `aria-live` SC 4.1.3). Build-guide component paths follow the §0 tree; all live under `src/components/`.

**Hooks / state:** `useMinimumEngagement` (generic pacing-timer hook, `src/hooks/`; soft-minimum + full-exemption accessibility override per AP-S6 §5, WCAG 2.2 SC 2.2.1), `PacingPreferenceProvider` (`src/lib/store.tsx` — shared React Context; Preferences and the Lesson Player's `ContentSegment` now read/write one source of truth instead of duplicated local state).

**STILL PENDING:** only `<ConsentToggle>`, `<CredentialGateTag>` (--gold), `<RetakeDisclaimer>` remain — no screen currently requires them. Pacing preference is shared via `PacingPreferenceProvider` (React Context). Not yet persisted — resets on reload; persistence is follow-on work once the auth/profile API exists.

> **Known placeholders requiring follow-on work:** AppShell's `isFaculty` role gate is a hardcoded prop (real auth/role-check is FE-D2/C9 dependent); the pathname-based no-shell route list in `__root.tsx` is a pilot stand-in for a real public/authenticated boundary; My Learning and module-detail links use hardcoded placeholder IDs pending real course-data wiring.

> **`<StyleModeSelector>` (6-mode dropdown, FE-D4) is DEPRECATED (AP-S6 §7).** Replace with the explicit user-triggered mode-switch pattern per AP-S6 §7 — do not scaffold the dropdown.

## §5 Interfaces

| Contract | FE role | Spec reference |
|---|---|---|
| C1 (Student API) | FE consumes via openapi-fetch typed client — all API calls | Contract Registry ### C1 — Student API [L1 OpenAPI · provider: academy-api · consumer: academy-frontend · DRAFT] |
| C2 relay | POST /v1/tutor/invoke to academy-api; relayed Tutor response rendered via governance-UI components | SPEC-FE-001 §3 (## §3 Contract Consumption) |
| C7 (Escalation) | FE renders "Ask a mentor" CTA when escalation_triggered = true in C2 response | Contract Registry ### C7 — Escalation [L1 OpenAPI + L2 type · academy-tutor → academy-api → human · emit-envelope Specified, queue Specified] |
| C8 (@academy/contracts types) | FE imports generated TypeScript types + typed client | Contract Registry ### C8 — `@academy/contracts` Shared Types [L2 JSON Schema · published by academy-platform · imported by all · mixed status] |
| C9 (Auth / Tenant) | FE does NOT pass tenant_id; server-side session → Supabase Auth → Postgres RLS | Contract Registry ### C9 — Auth / Tenant Propagation [L3 + L1 cross-cutting · academy-platform → all · LOCKED] |

## §6 Failure Modes

- **FM-1 Stale contract** — FE build fails (CI drift guard, ADR P-006 AP6.4; guard: academy-infra CI yaml-lint + contract-conformance lane)
- **FM-2 tenant_id in client request body** — C9 contract violation; guard: code review discipline + C9 contract review; DB RLS rejects misrouted requests regardless
- **FM-3 Governance-UI component missing from Tutor answer** — governance breach; guard: visual regression test; DS-001 §5 mandatory (SPEC-FE-001 §6); FE-E5-S5
- **FM-4 Style-mode mismatch (FE modes ≠ SPEC-TU-001 mode list)** — FE-D4 is rendering-only; Tutor behaviour identical across modes; mismatch is UX drift, not data corruption; guard: SPEC-TU-001 §5 cross-reference on any FE-D4 change
- **FM-5 Enrollment state machine bypass** — student accesses module content without verified enrollment; guard: service layer enforces authoritatively (SPEC-FE-001 §5); FE state machine is UX only

## §7 Performance Budget

| Metric | Target | Source |
|---|---|---|
| CF Workers cold-start + bundle size | [PROPOSED — Mano confirm budget before build] | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)) |
| Tutor chat initial render (post C2 response) | [PROPOSED — confirm < 200ms] | [PROPOSED] |
| Citation chip expand latency | [PROPOSED — confirm < 50ms, client-side] | [PROPOSED] |
| WCAG tap target minimum | ≥ 24px all interactive elements (≥ 44px aspirational) | SPEC-FE-001 §8 (## §8 Accessibility — FE-D5) |
| Fluid type scale range | clamp() 375px → 1280px viewport | Design-System.md 4. Foundations — Space, Radius, Shadow, Motion |

## §8 Security / RLS

- `tenant_id` and `role` resolved server-side ONLY (FE-D2; C9 LOCKED) — client holds JWT, never tenant_id in request bodies
- All API calls via C1 over HTTPS (CF Workers, TLS mandatory)
- `supabase-js` manages JWT lifecycle (automatic refresh)
- No direct DB access from FE — all reads via academy-api C1; Postgres RLS enforced at DB layer regardless
- Consent data: each field states purpose; granular + revocable; 18+ enforcement; no sensitive data stored client-side (DS-001 5. Governance-first UI principles rule 5; SPEC-FE-001 §5)

## §9 Observability

- CF Workers analytics: error-rate, cold-start, request latency (SPEC-IN-001 §3)
- Governance component render audit: log missing citation / abstention / microline at `warn` level (client-side error boundary)
- Style-mode selection: `style_mode` passed in C2 request; Zustand holds selection; default: `standard` (SPEC-FE-001 §7 FE-D4)
- Admin console: renders three headline infra numbers → Grafana handoff link; numbers not rebuilt in-app (DS-001 5. Governance-first UI principles rule 6)

## §10 Test Strategy

| Area | Test type | KB source | PMO |
|---|---|---|---|
| Contract drift | Build-time: openapi-fetch client rebuild; CI fails if stale | ADR P-006 AP6.4; SPEC-FE-001 §3 | FE-E3-S3 |
| Auth isolation | Integration: tenant_id never in request bodies; C9 propagation | SPEC-FE-001 §4 (## §4 Auth / Session — FE-D2 (C9)); Contract Registry ### C9 | FE-E2-S4 |
| Governance-UI completeness | Unit + visual regression: CitationChip + AbstentionBlock + GovernanceMicroline on every Tutor answer | SPEC-FE-001 §6 (## §6 Governance-UI Rendering); Design-System.md 5. Governance-first UI principles | FE-E5-S5 |
| WCAG 2.1 AA | Automated (axe-core) + manual keyboard nav across all 11 surfaces | SPEC-FE-001 §8 (## §8 Accessibility — FE-D5) | FE-E8-S1, FE-E8-S2 |
| Enrollment funnel E2E | Playwright path 1 (academy-infra IN-E6-S4): account → onboarding → plan → payment → active | SPEC-FE-001 §5 (## §5 Enrollment / Onboarding Flow); SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) | FE-E4-S1 |
| Tutor turn E2E | Playwright paths 2+3 (academy-infra IN-E6-S5): respond + citation render + abstain; assessment → credential | SPEC-FE-001 §6; SPEC-IN-001 §8 | FE-E6-S1, FE-E7-S1 |

## §11 Definition of Done (repo-level)

- [ ] All 11 surfaces scaffold and route correctly; /auth redirect functional
- [ ] Auth/session wired via supabase-js; tenant_id never in client request bodies (FE-D2; C9 LOCKED)
- [ ] openapi-fetch typed client live; CI drift guard green (ADR P-006 AP6.4; cross-repo dep: PL-E5-S2)
- [ ] All 8 DS-001 governance-UI rules rendered on every Tutor answer surface (Design-System.md 5. Governance-first UI principles)
- [ ] 6-mode style-mode selector wired; Zustand holds selection; default: standard (SPEC-FE-001 §7 FE-D4)
- [ ] WCAG 2.1 AA baseline across all 11 surfaces (FE-D5)
- [ ] AP-051 prototype refresh complete; token extraction aligned with Design-System.md 9. Usage & extension
- [ ] AP-054 mentor escalation-queue UI designed + implemented (design gap; SPEC-FE-001 §11)
- [x] TanStack Start ratified by Founder (FE-D1), AP-S6 2026-08-14 — not blocking scaffold

## Open Items

| ID | Item | Owner | Blocker? |
|---|---|---|---|
| FE-D1-gate | TanStack Start confirmation — **RATIFIED 2026-08-14 (Founder, AP-S6)** — no longer blocking | Founder | No — resolved |
| AP-051 | Prototype refresh + DS-001 token alignment: sync 10 × v0.1 prototypes to 6-mode selector; extract shared token block per Design-System.md 9. Usage & extension | Mano / Design | No — update before production handoff |
| AP-054 | Mentor escalation-queue UI design gap: SPEC-FE-001 §11 flags no prototype; DS-001 surface inventory omits mentor-facing surface; design required before Phase-1 implementation | Design / AG | Phase-1 blocker if mentor UX required |
| FE-D6-gate | Mobile Phase-2 scoping: native/dedicated mobile deferred per SPEC-FE-001 §9 (## §9 Mobile Phasing — FE-D6) | AG | Phase-2 only |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.5 | 2026-08-15 | Full §4.4 reconciliation post Tutor / Faculty / Lesson-Player / pacing-store / Onboarding work, academy-frontend HEAD `2b04543`: all 23 screens now implemented; governance components moved to BUILT (CitationChip, GovernanceMicroline, AbstentionBlock — border corrected to `--ink-soft` per DS v0.3, ModeSwitchChip, QueueRow, RubricScore, SegmentChrome) plus hooks/state (useMinimumEngagement, PacingPreferenceProvider — one shared source replacing duplicated pacing state; not yet persisted, follow-on once auth/profile API exists). STILL PENDING reduced to ConsentToggle, CredentialGateTag, RetakeDisclaimer. Stale "PacingPresetControl visual-only" language removed. Clean recolor audit (no code changes needed — token-driven from initial implementation, per Design-System.md v0.3). | ctopod (Engineering) |
| v1.4 | 2026-08-15 | Component inventory reconciled to actual implementation state post Batch-1/2/3 (10 route commits, academy-frontend HEAD `1c312c5`): §4.4 now groups BUILT (AppShell, Card family, GovernancePill, KPICard, CourseCard, ActivityRow, ProgressBar, TutorFAB, FormField, SegmentedControl, ToggleRow, OptionRow) vs STILL PENDING governance-critical components (CitationChip, AbstentionBlock, GovernanceMicroline, ModeSwitchChip, CredentialGateTag, ConsentToggle, RetakeDisclaimer; PacingPresetControl visual-only). Known-placeholder note added (isFaculty gate, pathname no-shell list, hardcoded nav IDs). | ctopod (Engineering) |
| v1.3 | 2026-08-14 | **FE-D1 ratified (TanStack Start confirmed, no longer blocking).** Polish-layer stack specified: Tailwind CSS, Radix UI, shadcn/ui, Framer Motion, lucide-react — closes previously undocumented gap between DS-001 tokens and actual component/animation implementation. §0 top note + stack table + gate rows updated. | Anand Ganesan (Founder & MD) |
| v1.2 | 2026-08-14 | Color tokens ratified per Design-System.md v0.3; PENDING note resolved; flagged 17 approved mockups need recolor pass. | ctopod (Engineering) |
| v1.1 | 2026-08-14 | Route structure and component inventory updated per AP-S6 (2026-08-14) approved design. StyleModeSelector deprecated in favor of explicit mode-switch pattern. Admin route removed (out-of-repo). Color tokens explicitly flagged pending, not silently assumed. | ctopod (Engineering) |
| v1.0 | 2026-06-04 | Initial living draft. §0–§11 + Open Items. All citations ground-verified against SPEC-FE-001 v1.0, Design-System.md v0.2, Contract Registry v1.0.9, ADR P-006 v1.0, ADR P-004 v1.0. | Anand Ganesan (Founder & MD) |

## §12 — AP-S12 Live Production Reconciliation (2026-08-20)

The active production frontend is deployed on Fly.io as `mindfleet-academy-frontend` and serves `https://learn.quintt.co.in`; the earlier Cloudflare Workers assumption is retained as historical design context, not as the active runtime target. The live application includes the institutional IBM Plex/glow design system, responsive AppShell, Supabase Auth, Forgot Password/Reset Password, Google OAuth, and ZeptoMail-backed transactional email through Supabase Custom SMTP.

The lesson player is metadata-driven. It reads each lesson’s configured sequence and renders the ordered Hook, Block, Activity, and Session Closer segments rather than assuming one fixed four-phase flow. GFM Markdown tables are themed into learner-facing components. Right-click/copy interception, tab-blur, print blocking, and traceable watermarking are deterrents only.

The shared request client has bounded timeouts, safe idempotent-read retries, one-time 401 refresh, cancellation, typed failure categories, stable request IDs, and no automatic mutation retries. Release acceptance and rollback are governed by [[Production-Release-and-Observability-Baseline-v1.0]]. The learner path is live and S03 was completed; the admin student list remains open under [[INC-001-admin-students-500]].

| Version | Date | Change | Author |
|---|---|---|---|
| v1.6-live-reconciliation | 2026-08-20 | Added live Fly.io runtime, auth/email profile, metadata-driven lesson renderer, content-protection scope, request resilience, observability, and admin incident cross-reference. | Manus AI / Founder-approved work record |
