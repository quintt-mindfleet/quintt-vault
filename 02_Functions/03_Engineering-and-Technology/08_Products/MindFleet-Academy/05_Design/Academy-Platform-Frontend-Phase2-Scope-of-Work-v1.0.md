---
title: "Academy Platform — Frontend Phase 2 Scope of Work"
doc_type: Specification
id: SCOPE-FE-002
status: living
version: v1.0
date: 2026-06-14
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-frontend Phase 2 UI/UX redesign scope, execution model, architectural changes, and design constraints"
related:
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Design-System]]"
  - "[[Academy-Platform-Frontend-Phase2-Kombai-Design-Instructions-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[Academy-Platform-Tutor-Spec-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[BUILD-FE-001-academy-frontend-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — Frontend Phase 2 Scope of Work

## §1 Intent

This document is the single source of truth for the MindFleet Academy Platform frontend Phase 2 UI/UX redesign. It defines what is in scope, what has already been completed, the architectural changes from Phase 1, and the execution model for all remaining redesign work.

**Who this is for:** opencode (development agent). When a new frontend task is planned or a question arises about scope, behaviour, or architecture, refer to this document first. If this document does not answer the question, escalate to the Founder.

---

## §2 State of Play — Phase 1 Complete

All 5 repos are developed and deployed. All production services are operational:

| Repo | Status |
|---|---|
| academy-frontend | Deployed and serving at academy.quintt.co.in |
| academy-api | Live — all C1 endpoints operational |
| academy-tutor | Live — C2, C3, C4, C7 operational |
| academy-platform | Live — data model, migrations, RLS, ingest, contracts |
| academy-infra | Live — CI/CD, observability, RAGAS gate, E2E |

The platform is functioning correctly. Phase 2 is a UI/UX redesign and enhancement layer on top of the existing infrastructure.

---

## §3 Architectural Change — Enrollment Flow

This is the most significant architectural change in Phase 2.

### Phase 1 Flow (old — payment as platform gate)

```
account → onboarding → plan → payment → active → dashboard
```

Payment was an entry-point gate. A user could not reach the dashboard without enrolling and paying first.

### Phase 2 Flow (new — payment as course gate)

```
account → onboarding → dashboard (always accessible)
                              ↓
                     course/module activation → payment → content unlocked
```

Payment is no longer a platform entry gate. It becomes a **course-level unlock gate**:

- **Auth and onboarding** remain the only pre-dashboard gates
- After onboarding, the user lands on the **dashboard** — this is the permanent home screen
- The dashboard shows course tiles, programme options, and learning paths
- Course/module content and active learning functionality (modules, lessons, assessments, tutor, certificates) are gated behind payment
- The payment page is accessible from the dashboard via course/module selection

**Implications for frontend:**

| Area | Phase 1 (old) | Phase 2 (new) |
|---|---|---|
| Dashboard access | After payment | After onboarding |
| Payment trigger | Enrollment gate | Course/module unlock gate |
| State machine | `onboarding → plan → payment → active` | `onboarding → dashboard` |
| Routing guard | Dashboard guarded by enrollment status | Dashboard guarded by onboarding completion only |
| Content access | All content after enrollment active | Content gated by course-level payment |

---

## §4 Already Completed (Locked — Do Not Redesign)

The following have been redesigned via Kombai and locked. They are standalone pages with no repeatable components.

| Page | Status | Notes |
|---|---|---|
| **Landing page** | ✅ Deployed and hosted at academy.quintt.co.in | Login button placed. Not in scope for redesign. |
| **Auth page** (`/auth`) | ✅ Redesigned and locked | Standalone page. Supabase Auth redirect surface. |
| **Onboarding page** (`/onboarding`) | ✅ Redesigned and locked | Standalone page. Student profile + consent flow. |

No further changes to these pages.

---

## §5 Dashboard — The Standard Pattern

The dashboard is already redesigned. It establishes the **standard layout pattern** that all subsequent pages will follow:

```
┌─────────────────────────────────────────────┐
│               HEADER                         │
│  [Logo]  [Nav: Modules | Progress | ...]  [Profile] │
├─────────────────────────────────────────────┤
│                                              │
│              CONTENT AREA                     │
│    (page-specific rendered content)           │
│                                              │
├─────────────────────────────────────────────┤
│               FOOTER                         │
│    [Links] [Governance microline] [Copyright] │
└─────────────────────────────────────────────┘
```

**Header:** Logo left, navigation links center, user profile/avatar right. Navigation links are the primary way to move between surfaces.

**Content area:** Page-specific content. Every page uses this same layout shell.

**Footer:** Consistent across all pages.

**Governance pill:** A persistent `grounded · cited · audited ✓` indicator (in the header or as a floating element) is always visible when the user is authenticated.

---

## §6 Surfaces to Redesign

All remaining surfaces follow the dashboard's header/footer/content pattern. Each will be redesigned via Kombai canvas → Founder verification → code implementation.

### 6.1 Primary Learning Surfaces

| Surface | Description | Existing Endpoints |
|---|---|---|
| **Dashboard** (`/dashboard`) | Home screen post-onboarding. Course tiles, progress summary, quick stats, programme selection. Already redesigned — acts as the pattern template. | C1: profile, progress, mastery, enrollment |
| **Modules / Lesson view** (`/module/:id/lesson/:id`) | Curriculum delivery. Module navigation, lesson content rendering, progression controls. | C1: modules, lessons, progress |
| **Tutor Chat** (`/tutor`) | AI Tutor interface. Chat thread, style-mode selector, citation chips, abstention blocks, audit microline. **Not in nav — AI assistant style, overlay/FAB triggered.** | C2 relay via api, C1: escalation |
| **Assessment** (`/assessments/:moduleId`) | MCQ/SA formative assessment delivery. Item rendering, answer submission, result display, mastery progress. | C1: assessment endpoints |
| **Capstone** (`/capstone`) | Summative capstone submission. AI-use disclosure, versioned submission. | C1: assessments (capstone path) |
| **Viva** (`/viva`) | Oral defense record view. Rubric scores, result. | C1: assessments (viva path) |

### 6.2 Credential & Progress Surfaces

| Surface | Description | Existing Endpoints |
|---|---|---|
| **Progress** (`/progress`) | Per-module and overall progress tracking, mastery percentages, completion status. | C1: progress, mastery |
| **Certificate** (`/certificate/:id`) | Issued certificate display, verification ID, public verify link. | C1: certificates |
| **Payment** (`/payment`) | Plan/program selection, UPI claim submission. **Course gate — accessible from dashboard, not a pre-requisite.** | C1: enrollments, payments |

### 6.3 Admin & Assessor Surfaces (Phase 2)

| Surface | Description | Notes |
|---|---|---|
| **Assessor Console** (`/assessor`) | Assessor dashboard for capstone/viva review, assignment management. | Requires role-based access |
| **Admin Console** (`/admin`) | Platform admin: enrollment overview, system health, escalation queue, user management. | Requires admin role |

### 6.4 Public & Auxiliary Surfaces

| Surface | Description | Notes |
|---|---|---|
| **Pricing** (`/pricing`) | Programme pricing and plan comparison. Lead generation / info surface. | No auth required |
| **Escalation / Mentor** (`/escalations`) | Escalation queue status for students; mentor claim/resolve interface. | Dual role surface |
| **Certificate Verify** (`/certificates/verify/:code`) | Public certificate verification page. | No auth required, no PII exposed |

---

## §7 New Phase 2 Components & Enhancements

The redesign introduces new UI components and patterns that did not exist in Phase 1. These will be designed in Kombai canvases and implemented with stub data where backend endpoints do not yet exist.

### 7.1 Analytics & Insights

| Component | Description | Data Source |
|---|---|---|
| **Dashboard KPI cards** | Key metrics: modules completed, mastery average, streak, time spent | Real data from C1 (progress, mastery) |
| **Progress charts** | Visual progress bars per module, overall completion funnel | Real data from C1 |
| **Learning streak tracker** | Daily engagement streak, activity calendar heatmap | Stub data (if not yet in backend) |
| **Achievement / milestone badges** | Gamification achievements, milestone unlock notifications | Stub data (Trophy.so integration Phase 1 limited) |

### 7.2 Feedback & Notification System

| Component | Description |
|---|---|
| **Toast notifications** | Event-driven toasts: assessment submit success, certificate issued, payment confirmed, error states |
| **Inline banners** | Course-level information banners (new content, system maintenance, etc.) |
| **Confirmation modals** | Destructive actions, payment confirmations, escalation close confirmations |
| **Empty states** | Graceful empty-state illustrations and CTAs for surfaces with no data yet |

### 7.3 UI Quality Enhancements

| Component | Description |
|---|---|
| **Skeleton loaders** | Per-component skeleton screens during data fetch (not full-page spinners) |
| **Transition animations** | Page transitions, element mount/unmount animations using DS-001 easing curve |
| **Error boundaries** | Per-surface error boundaries with graceful recovery options |
| **Responsive refinements** | Tablet/mobile layout polish beyond Phase 1 responsive baseline |

---

## §8 Execution Model

### 8.1 Workflow

```
┌──────────┐     ┌──────────┐     ┌──────────┐
│  Kombai  │ ──→ │ Founder  │ ──→ │ opencode │
│ (Design) │     │ (Verify) │     │ (Code)   │
└──────────┘     └──────────┘     └──────────┘
```

1. **Kombai** generates a canvas/prototype for a page, following the Design Instructions document and DS-001
2. **Founder** reviews the canvas, provides feedback, and approves the design
3. **opencode** (this agent) implements the approved design as production code in the repo

### 8.2 Designer (Kombai) Responsibilities

- Generate page-level canvases with all components, layouts, and states (loading, empty, error, edge cases)
- Follow the Design System (DS-001) exactly — colour tokens, typography, spacing, governance-UI principles
- Include Phase 2 new components (analytics cards, toasts, skeleton loaders, etc.) in every relevant page
- Output production-ready HTML/CSS that can be converted to the React/TanStack component model

### 8.3 Developer (opencode) Responsibilities

- Implement approved canvases as code in the `academy-frontend` repo
- Wire real C1 endpoint data where available
- Use stub/mock data where endpoints do not yet exist (see §9)
- Preserve all existing functionality, endpoints, events, and triggers — **design changes only**
- Follow the existing code architecture: TanStack Router routes, TanStack Query for server state, Zustand for UI state, openapi-fetch typed client for API calls
- Follow DS-001 tokens exactly — extract to shared CSS custom properties, not per-file duplication

### 8.4 Constraints

| Constraint | Rule |
|---|---|
| **No endpoint changes** | All existing C1, C2, C3, C4, C7 contracts remain untouched. No new backend work in this phase. |
| **No breaking changes to existing functionality** | Auth, enrollment, session, payment flows must remain functionally identical. Redesign is visual and UX, not behavioural. |
| **No new repo changes** | All code lives in the existing `academy-frontend` repo. No new repos. |
| **Design System compliance** | All designs must comply with DS-001 (Design System v0.2). No deviating from colour, typography, spacing, or governance-UI rules. |

---

## §9 Data Discipline

| Scenario | Rule |
|---|---|
| **Endpoint exists and is connected** | Use real data from the backend via the existing C1 typed client |
| **Endpoint exists but not yet wired in frontend** | Wire the real endpoint; use stub data as fallback during development |
| **New component with no backend endpoint** | Use stub/mock data defined inline or in a mock data file |
| **Loading state** | Show skeleton loader per the Kombai design |
| **Empty state** | Show the designed empty-state component with CTA |

Stub data should be realistic — use actual curriculum module names, realistic progress percentages, and sensible mock data that mirrors production shape.

---

## §10 Surface & Page Architecture

### 10.1 Route Map (Phase 2)

```
/auth                       → Auth (locked, complete)
/onboarding                 → Onboarding (locked, complete)

/dashboard                  → Dashboard (redesigned, pattern template)
/module/:id                 → Module overview
/module/:id/lesson/:id     → Lesson view
/tutor                      → Tutor chat (overlay/FAB, not in nav)
/assessments/:moduleId      → Assessment delivery
/capstone                   → Capstone submission
/viva                       → Viva record view
/progress                   → Progress tracking
/certificate/:id            → Certificate display
/certificates/verify/:code  → Public certificate verify
/pricing                    → Programme pricing
/payment                    → Payment / plan selection
/escalations                → Escalation status / mentor queue
/assessor                   → Assessor console (role-gated)
/admin                      → Admin console (role-gated)
```

### 10.2 Navigation Structure

Primary navigation (dashboard header):

```
[Modules]  [Progress]  [Certificates]  [Profile]
```

Secondary navigation (user menu / settings):

```
[Settings]  [Escalations]  [Help]  [Logout]
```

The Tutor is **not** a nav link. It is accessible via:
- A persistent FAB (floating action button) on all authenticated surfaces
- A "Ask Tutor" CTA on module/lesson pages

Admin and Assessor have separate navigation items visible only when the user holds the corresponding role.

---

## §11 Design System Compliance Checklist

Every redesigned page must satisfy:

- [ ] Colour tokens match DS-001 §2 (--paper, --ink, --accent, --gold, --clay, --err)
- [ ] Typography uses DS-001 §3 families (Hanken Grotesk + IBM Plex Mono)
- [ ] Fluid type scale via `clamp()` — no fixed px for headings
- [ ] Spacing, radius, and motion follow DS-001 §4
- [ ] Governance-UI principles from DS-001 §5 are implemented on every Tutor answer surface
- [ ] Component patterns from DS-001 §6 are used where applicable
- [ ] Responsive rules from DS-001 §7 are followed (mobile and desktop equal priority)
- [ ] No second accent colour introduced
- [ ] IBM Plex Mono used for all governed/technical metadata

---

## §12 Forward Refs / Open

| Item | Status | Notes |
|---|---|---|
| Tutor as nav-less overlay | Decided | Always FAB/overlay, never a nav link |
| Mentor escalation-queue UI | Pending design | AP-054; design needed for Phase 2 |
| Mobile native app | Phase 2 deferred | Responsive web Phase 1, native Phase 2 deferred |
| Role-based routing (admin/assessor) | Phase 2 | Routing guards and role-based nav to be implemented |
| Analytics backend endpoints | Stub | New Phase 2 analytics components use stub data until backend endpoints are built |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-14 | Initial scope document. Enrollment flow architectural change documented (payment as course gate, not platform gate). Auth/onboarding confirmed locked. Dashboard established as standard pattern. All 14+ surfaces catalogued. New Phase 2 components defined. Execution model for Kombai + Founder + opencode documented. Data discipline rules established. | Founder (AG) |
