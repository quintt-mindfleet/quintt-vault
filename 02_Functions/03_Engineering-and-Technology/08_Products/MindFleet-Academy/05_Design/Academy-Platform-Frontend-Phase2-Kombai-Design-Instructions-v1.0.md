---
title: "Academy Platform — Frontend Phase 2 Kombai Design Instructions"
doc_type: Specification
id: DSGN-FE-002
status: living
version: v1.1
date: 2026-06-14
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole design approver"
agent_scope: internal-exclude
governs: "Kombai AI Design Engineer canvas generation for academy-frontend Phase 2 UI/UX redesign — phased delivery across 5 phases"
related:
  - "[[Design-System]]"
  - "[[Academy-Platform-Frontend-Phase2-Scope-of-Work-v1.0]]"
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[Academy-Platform-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — Frontend Phase 2 Kombai Design Instructions

## §1 What This Document Is

This document is the design brief for **Kombai**, the AI Design Engineer. It provides the architecture context, page flow, component inventory, design system rules, and visual references needed to generate production-ready canvases for the academy-frontend Phase 2 redesign.

**Kombai's job:** Generate page-level canvases (HTML/CSS/prototypes) that can be directly converted to React/TypeScript components by opencode. Every canvas must include all states: default, loading (skeleton), empty, error, and edge cases.

**This v1.1 update adds:** Phased delivery approach (5 phases), phased-based page grouping for token-optimised sessions, new/restructured pages (Progress, Leaderboard, Certificate split, Escalations rewritten, Module split into index/detail/lesson/assessment), and expanded component inventory.

---

## §2 Architecture Context

### 2.1 Platform Topology

```mermaid
graph TB
    subgraph "Frontend (academy.quintt.co.in)"
        FE[academy-frontend<br/>React 19 + TanStack Start<br/>Cloudflare Workers]
        L[Landing Page]
        A[Auth Page]
        O[Onboarding Page]
        D[Dashboard]
        MI[Module Index]
        MD[Module Detail]
        LE[Lesson]
        AS[Assessment]
        T[Tutor Chat]
        CAP[Capstone]
        V[Viva]
        PR[Progress]
        LB[Leaderboard]
        CERTL[Certificate List]
        CERTD[Certificate Detail]
        CERTV[Certificate Verify]
        PAY[Payment]
        PRIC[Pricing]
        ESC[Escalations]
        ADM[Admin Console]
        ASSR[Assessor Console]
    end

    subgraph "Backend API"
        API[academy-api<br/>Hono + Bun<br/>API Gateway]
        C1[Contract C1<br/>Student Data]
        C2[Contract C2<br/>Tutor Relay]
        C3[Contract C3<br/>Memory]
        C4[Contract C4<br/>Assessment]
        C5[Contract C5<br/>Admin]
    end

    subgraph "Services"
        TUTOR[academy-tutor<br/>GenAI Tutor]
        PLAT[academy-platform<br/>Data/Ingest/RLS]
        SUPABASE[Supabase<br/>Auth + Postgres]
        R2[Cloudflare R2<br/>Assets]
    end

    FE -->|Auth| SUPABASE
    FE -->|API calls| API
    API --> C1 & C2 & C3 & C4 & C5
    C2 --> TUTOR
    C1 --> PLAT
    PLAT --> SUPABASE
    FE --> R2
```

### 2.2 Page Flow — Enrollment to All Surfaces

```mermaid
graph LR
    subgraph "Entry (locked)"
        L[Landing<br/>academy.quintt.co.in]
        A[Auth]
        O[Onboarding<br/>Profile + Consent]
    end

    subgraph "Hub"
        D[Dashboard]
    end

    subgraph "Learning"
        MI[Module Index]
        MD[Module Detail]
        LE[Lesson]
        AS[Assessment]
        CAP[Capstone]
        V[Viva]
    end

    subgraph "Tutor"
        T[Tutor Chat<br/>Page / FAB overlay]
    end

    subgraph "Tracking"
        PR[Progress]
        LB[Leaderboard]
    end

    subgraph "Achievement"
        CERTL[Certificate List]
        CERTD[Certificate Detail]
    end

    subgraph "Commerce"
        PRIC[Pricing]
        PAY[Payment<br/>Course Gate]
    end

    subgraph "Support"
        ESC[Escalations]
    end

    subgraph "Admin"
        ASSR[Assessor]
        ADM[Admin]
    end

    subgraph "Public"
        CERTV[Certificate Verify]
    end

    L --> A --> O --> D

    D --> MI
    D --> PR
    D --> LB
    D --> CERTL
    D --> PRIC
    D --> ESC
    D --> T

    MI --> MD
    MD --> LE
    MD --> AS
    MD --> CAP
    MD --> V

    LE --> T
    AS --> T

    PRIC --> PAY

    D -.->|role: assessor| ASSR
    D -.->|role: admin| ADM

    CERTL --> CERTD
    CERTD -.->|public link| CERTV
```

### 2.3 Layout Pattern — All Pages (except Landing, Auth, Onboarding)

```
┌──────────────────────────────────────────────────┐
│ HEADER                                           │
│ [Logo] [Modules] [Progress] [Leaderboard] [Certs] [Profile v] │
│──────────────────────────────────────────────────│
│                                                   │
│  CONTENT AREA (page-specific)                     │
│                                                   │
│──────────────────────────────────────────────────│
│ FOOTER                                            │
│ [links] [governance microline] [copyright]        │
└──────────────────────────────────────────────────┘
```

The **Tutor FAB** sits as a fixed-position button in the bottom-right corner on all authenticated pages. The **governance pill** sits in the header next to the profile or as a fixed-position element.

**Dev-only (not for Kombai):** A `DevStubToggle` pill (visible only in `import.meta.env.DEV`) sits in the header, toggling between student view (blurred stub data) and admin dev view (visible with stub badges). Kombai should **not** design these.


---

## §3 Design System Reference (DS-001)

All designs must use these exact tokens. No deviations.

### 3.1 Colour Palette

| Token | Value | Usage |
|---|---|---|
| `--paper` | `#F5F0E8` | Page background, card surfaces |
| `--ink` | `#2C2420` | Body text, primary content |
| `--ink-soft` | `#6B5E55` | Secondary text, metadata |
| `--accent` | `#1A7A6B` | Verified-teal — interactive elements, links, CTAs, active states |
| `--accent-hover` | `#146056` | Hover state for accent elements |
| `--accent-soft` | `#E0F0ED` | Light accent backgrounds, active card borders |
| `--gold` | `#C9A84C` | Achievement, mastery completion, premium indicators |
| `--gold-soft` | `#F5EDD6` | Gold badges, achievement backgrounds |
| `--clay` | `#E8E0D6` | Borders, dividers, disabled states, skeleton base |
| `--clay-dark` | `#D4CABE` | Stronger borders |
| `--err` | `#B33A3A` | Error text, destructive actions |
| `--err-soft` | `#F5E0E0` | Error background |
| `--success` | `#2C8A5C` | Success indicators |
| `--white` | `#FFFFFF` | Modal overlays, elevated cards |

Background texture: Subtle paper grain (`data:image/...` or `filter: url(#grain)` — see DS-001 §2.2 for the SVG filter). Apply to `body` or root element only.

### 3.2 Typography

| Property | Value |
|---|---|
| Body font | `"Hanken Grotesk", system-ui, sans-serif` |
| Mono font | `"IBM Plex Mono", monospace` |
| Body weight | 400 |
| Heading weight | 600 |
| Fluid scale (all headings) | `clamp()` per DS-001 §3.3 |
| Mono usage | All governed/technical data: citations, audit metadata, scores, timestamps, verification data |

### 3.3 Spacing & Layout

| Token | Value |
|---|---|
| Page max-width | `1200px` |
| Card border-radius | `8px` |
| Small radius | `4px` |
| Slot (grid unit) | `clamp(0.75rem, 1.5vw, 1rem)` — use multiples |
| Grid gap | `var(--slot)` |
| Section gap | `calc(var(--slot) * 2)` |
| Card padding | `calc(var(--slot) * 1.5)` |

### 3.4 Motion

| Token | Value |
|---|---|
| Default easing | `cubic-bezier(0.4, 0, 0.2, 1)` |
| Duration (micro) | `150ms` |
| Duration (standard) | `250ms` |
| Duration (page transition) | `350ms` |
| Skeleton shimmer | `300ms` animation cycle |
| Page transition | Fade + slide-up, 350ms |

### 3.5 Shadows

| Token | Value |
|---|---|
| Card shadow | `0 1px 3px rgba(44, 36, 32, 0.08)` |
| Elevated shadow | `0 4px 12px rgba(44, 36, 32, 0.12)` |
| Modal overlay | `0 8px 32px rgba(44, 36, 32, 0.18)` |

### 3.6 Governance-UI Components

These must appear on every Tutor answer surface:

| Component | Description |
|---|---|
| **Confidence badge** | `● high certainty` / `◌ moderate certainty` / `○ low certainty` — colored dot + label |
| **Citation chips** | Source references as compact chips, not numbered footnotes |
| **Abstention notice** | Collapsible banner when Tutor declines to answer |
| **Audit microline** | `[model name] · [response time] · [context window used]` in mono font |
| **Governance pill** | `grounded · cited · audited ✓` — persistent UI indicator |

---

## §4 Component Inventory

These are the components Kombai needs to design. Each should be a reusable canvas element.

### 4.1 Shared / Layout Components (Design once, reuse everywhere)

| Component | Description | States | Phases |
|---|---|---|---|
| **AppHeader** | Top navigation bar: logo, nav links (Modules, Progress, Leaderboard, Certs), profile dropdown, optional governance pill. | default, mobile(collapsed menu) | 0 |
| **AppFooter** | Page footer: links, governance microline, copyright. | default | 0 |
| **ChatDrawer** | Slide-over drawer for Tutor chat (alternate to full page). | closed, open(hideous default), loading | 0 |
| **Tutor FAB** | Floating action button. | default(teal), unread(badge), loading(spinner) | 0 |
| **ThemeToggle** | Light/dark mode toggle. | light, dark | 0 |

### 4.2 UI Primitives (Design once)

| Component | Description | States | Phases |
|---|---|---|---|
| **Button** | Primary, secondary, outline, ghost variants with loading state. | default, hover, active, disabled, loading(spinner) | 0 |
| **Select** | Dropdown select with custom styling. | default, open, selected, disabled | 0 |
| **Toast notification** | Slide-in notification. | info, success, error, loading(persistent) — with dismiss, auto-dismiss | 0 |
| **Inline banner** | Page-level info/warning banner. | info, warning, success, error | 0 |
| **Confirmation modal** | Modal dialog. | default(with message + confirm/cancel), loading(submitting) | 0 |

### 4.3 Governance-UI Components (Tutor surfaces)

| Component | Description | States | Phases |
|---|---|---|---|
| **Confidence badge** | `● high certainty` / `◌ moderate certainty` / `○ low certainty` — colored dot + label. | high, moderate, low | 0 |
| **Citation chip** | Clickable source reference chip. | default, hover | 0 |
| **Abstention notice** | Collapsible banner when Tutor declines to answer. | collapsed, expanded | 0 |
| **Governance microline** | `[model name] · [response time] · [context window used]` in mono font. | visible | 0 |
| **Governance pill** | `grounded · cited · audited ✓` — persistent UI indicator. | visible, warning(uncited), error(ungrounded) | 0 |

### 4.4 Dashboard & Learning Components

| Component | Description | States | Phases |
|---|---|---|---|
| **Stat card (KPI card)** | Dashboard metric card: label, value, optional trend arrow. | value(up), value(down), loading(skeleton), empty | 1 |
| **Course card (Course tile)** | Dashboard course/card. Thumbnail, title, progress bar, CTA. | default, loading, empty, hover, disabled(locked) | 1 |
| **Progress bar** | Linear progress indicator. Single fill, label. | 0%, partial(animate fill), 100%, loading(pulse skeleton) | 1 |
| **Progress chart** | Bar chart per module with overall funnel. | data, loading(skeleton bars), empty | 1 |
| **Risk Gimbal** | Governance risk indicator dial/gauge. | safe, caution, alert, loading | 1 |
| **Activity ledger** | Recent activity timeline. | items, empty(no activity) | 1 |
| **Module tree (Module nav)** | Sidebar lesson/module tree navigation. | default, active, completed, locked | 1 |
| **Lesson viewer (Lesson content)** | Rich lesson content with progression controls. | loading(skeleton), content, empty, error | 1 |
| **Assessment item** | MCQ or short-answer question card. | unanswered, selected, submitted(correct), submitted(incorrect), loading, error | 1 |
| **Assessment result** | Score display with corrections and mastery progress. | passing, failing, loading, empty | 1 |

### 4.5 Gamification & Achievement Components

| Component | Description | States | Phases |
|---|---|---|---|
| **XP badge** | Experience points display with level. | default, animate(gain) | 2 |
| **Streak tracker (Streak flame)** | Consecutive-days streak indicator. | active(streak), broken, loading, empty | 2 |
| **Achievement badge** | Badge icon + label. | locked(mono), unlocked(gold), new(animation) | 2 |
| **Leaderboard table** | Ranked user table with XP/streak/rank. | data, empty, loading | 2 |
| **Certificate card** | Certificate display with title, issue date, verification link. | default, loading, empty(no certificates) | 2 |
| **Certificate document** | Framed certificate visual with details. | default, loading, error(image fail → text fallback) | 2 |

### 4.6 Support & Admin Components

| Component | Description | States | Phases |
|---|---|---|---|
| **Escalation ticket row** | Ticket row with status + priority badges, summary, assignee. | open, assigned, resolved | 4 |
| **Assessment scoring row** | Per-criterion score selector (1-5) within a rubric. | unscored, scored, locked(submitted) | 4 |
| **Audit log entry** | Governed audit log row with timestamp + action. | default | 4 |

### 4.7 Shared State Patterns

| Pattern | Description |
|---|---|
| **Empty state** | Illustration + heading + body + CTA. Always present per surface. |
| **Error boundary** | Error state with message + retry CTA. |
| **Skeleton loader** | Per-component skeleton, never full-page. |
| **Loading** | Component-level shimmer/pulse. |

---

## §5 Page-Level Design Requirements

Each page must be designed with ALL of the following: default, loading (skeleton), empty, error, edge case states.

### 5.1 Dashboard (`/dashboard`)

**Purpose:** Home screen post-onboarding. Course/programme selection hub.

**Components:** AppHeader, AppFooter, KPI stat cards row (modules completed, mastery avg, streak, time), progress chart, course cards grid, activity ledger, risk gimbal (if applicable), achievement badges row, Tutor FAB, governance pill, skeleton loaders, empty state (no enrollments yet → "Browse programmes" CTA).

**Edge cases:**
- User is enrolled in 0 courses → Empty state with "Browse programmes" CTA
- User is enrolled in 1 course → Single tile (not grid)
- User is enrolled in 10+ courses → Scrollable / paginated grid
- All KPIs at zero → Show "no data yet" treatment
- Network failure → Error state with retry

### 5.2 Module Index (`/module`)

**Purpose:** Enrolled programme/course listing. Entry point to all learning content.

**Components:** AppHeader, AppFooter, module cards grid (thumbnail, title, progress bar, description), empty state (no enrollments → "Browse programmes" CTA), Tutor FAB.

**Edge cases:**
- 0 modules enrolled → Empty state with CTA
- 1 module → Single emphasised card
- 10+ modules → Grid with optional filtering/search
- Network failure → Error state with retry

### 5.3 Module Detail (`/module/:id`)

**Purpose:** Module/curriculum overview page for a specific course.

**Components:** AppHeader, AppFooter, module title + description, lesson list with completion status (module tree), module progress bar, "Ask Tutor" CTA, Tutor FAB.

**Edge cases:**
- Module has 0 lessons → Empty state
- All lessons completed → Completion celebration treatment
- Module not accessible (not enrolled/purchased) → Locked state

### 5.4 Lesson View (`/module/:id/lesson/:id`)

**Purpose:** Content delivery page. Rich lesson content with progression.

**Components:** AppHeader, AppFooter, lesson title, lesson viewer (rich text / embedded media), navigation (prev/next lesson), completion toggle, module dropdown, "Ask Tutor" CTA, Tutor FAB.

**Edge cases:**
- Last lesson in module → "Complete Module" CTA instead of "Next"
- Content fetch fails → Error state
- Lesson not accessible → Locked state

### 5.5 Assessment (`/module/:id/assessment`)

**Purpose:** Formative assessment delivery per module.

**Components:** AppHeader, AppFooter, assessment progress (X of Y), assessment items (MCQ + short-answer), submit button, results display (score, corrections, mastery progress), Tutor FAB.

**Edge cases:**
- All answered → Submit enabled, confirmation modal
- None answered → Submit disabled
- Submission in progress → Loading state on submit
- Submission error → Error banner + retry
- Already submitted → Results view (readonly)
- 0 questions → Empty state

### 5.6 Progress (`/progress`)

**Purpose:** Per-module and overall progress tracking across all enrolled courses.

**Components:** AppHeader, AppFooter, overall completion percentage (large ring/bar/summary stat cards), per-module progress bars with names, mastery percentages, time spent, sessions count, activity ledger, Tutor FAB.

**Edge cases:**
- No progress data → Empty state with "Start a module" CTA
- All modules 100% → "All modules complete" celebration treatment
- Network failure → Error state with retry

### 5.7 Leaderboard (`/leaderboard`)

**Purpose:** Gamification leaderboard showing ranked users by XP, streak, badges.

**Components:** AppHeader, AppFooter, current-user XP summary card (rank, points, progress to next level), streak tracker, badge collection, leaderboard table (rank, name, XP, streak, badges), recent activity feed, Tutor FAB.

**Edge cases:**
- Single user in programme → "You're first!" treatment
- No leaderboard data → Empty state
- User not ranked yet → Show "Complete your first lesson to appear" CTA
- Network failure → Error state with retry

### 5.8 Tutor Chat (`/tutor` or overlay)

**Purpose:** AI Tutor interface. Grounded, cited, audited chat.

**Components:** AppHeader, AppFooter, chat thread (tutor message bubbles + user bubbles), confidence badges, citation chips, abstention notices, governance microlines, input area (textarea + send), style-mode selector, empty state (no messages → tutor greeting), Tutor FAB (if used as page, serves as itself), governance pill.

**Edge cases:**
- No conversation → Greeting / onboarding message
- Conversation too long → Scroll-to-bottom, auto-scroll on new message
- API error → Error bubble / retry
- Tutor abstains → Abstention notice
- Low confidence → Low confidence badge with suggested next action
- Long processing → Skeleton / typing indicator

### 5.9 Capstone (`/capstone`)

**Purpose:** Summative capstone project submission.

**Components:** AppHeader, AppFooter, project prompt/scenario card, submission text area (governance design), AI-use disclosure section (tools used, purposes, verification), versioned submission history, rubric preview, submit button, Tutor FAB.

**Edge cases:**
- Never submitted → Submission form
- Previously submitted → History + resubmit option
- File too large → Error
- Submission accepted → Success toast + confirmation

### 5.10 Viva (`/viva`)

**Purpose:** Oral defense record view before submission.

**Components:** AppHeader, AppFooter, viva recording card (camera preview, REC indicator, duration), assessor info, session info sidebar (capstone, format, assessor, record metadata), rubric breakdown (criteria + weights), start viva button, Tutor FAB.

**Edge cases:**
- Viva not yet scheduled → "Schedule your viva" empty state
- Scores not published → Pending state
- Recording error → Error state with retry

### 5.11 Certificate List (`/certificate`)

**Purpose:** All issued certificates for the current user.

**Components:** AppHeader, AppFooter, certificate cards grid (title, issue date, competency list, verify link), empty state (no certificates earned yet → "Progress to earn your first certificate" CTA), Tutor FAB.

**Edge cases:**
- 0 certificates → Empty state with CTA
- 1 certificate → Single card
- Certificate data fetch fails → Error state with retry

### 5.12 Certificate Detail (`/certificate/:id`)

**Purpose:** Issued certificate display with full details.

**Components:** AppHeader, AppFooter, certificate visual (framed document), issue details (date, assessor, candidate name), competencies list with scores, verification link, share/download CTAs, Tutor FAB.

**Edge cases:**
- Certificate not found → Error state
- Image load fails → Text-only fallback
- Verification link copied → Toast confirmation

### 5.13 Certificate Verify (`/certificates/verify/:code`)

**Purpose:** Public certificate verification. No auth required.

**Components:** Minimal header (logo only, no nav), verification result card (valid/invalid), certificate details if valid, no complex layout. No Tutor FAB (public page). No footer (or minimal).

**Edge cases:**
- Invalid code → "Certificate not found" with contact CTA
- Tampered certificate → "Verification failed"
- API down → Error state

### 5.14 Pricing (`/pricing`)

**Purpose:** Programme pricing and plan comparison. No auth required.

**Components:** Minimal header (logo only, no nav), pricing cards (monthly/quarterly/yearly), features comparison, FAQ accordion, CTA → auth page, no Tutor FAB (public page).

**Edge cases:**
- 0 plans → Empty state
- Single plan → Single card emphasized

### 5.15 Payment (`/payment`)

**Purpose:** Course payment / plan selection. Accessible from dashboard.

**Components:** AppHeader, AppFooter, selected plan summary, UPI payment claim form (UPI ID input, screenshot upload, submit), payment confirmation, Tutor FAB.

**Edge cases:**
- Already paid for this course → "Already enrolled" state
- Payment pending → Pending status with instructions
- Payment rejected → Rejected state with resubmit option

### 5.16 Escalations (`/escalations`)

**Purpose:** Escalation queue with ticket management. Students raise, mentors claim/resolve.

**Components:** AppHeader, AppFooter, filter tabs (all / open / assigned / resolved) with counts, ticket list (ticket ID, type, summary, status badge, priority badge, timestamp, assignee), empty state per filter, Tutor FAB.

**Edge cases:**
- 0 escalations → "No escalations" empty state per active filter tab
- Ticket claimed by another mentor → "Claimed by [name]" on hover/detail
- Role-based view: student sees own tickets, mentor sees queue, admin sees all
- Network failure → Error state with retry

### 5.17 Assessor Console (`/assessor`)

**Purpose:** Assessor dashboard (role-gated). Score capstone vivas against published rubric.

**Components:** AppHeader, AppFooter (assessor-specific), candidate info header, evidence panel (viva recording player, submitted capstone, declared AI-use disclosure), rubric scoring panel (per-criterion 1-5 buttons with weight, auto-calculated weighted score, assessor notes textarea), integrity flag button, save/submit buttons, Tutor FAB.

**Edge cases:**
- No pending assignments → Empty state with "All assessments completed"
- User not assessor → "Access denied" state
- Scoring in progress → Autosave indicator
- Submission in progress → Loading state on submit button
- Assessment already submitted → Readonly view

### 5.18 Admin Console (`/admin`)

**Purpose:** Platform admin dashboard (role-gated). Aggregate KPIs, system health, governed audit log.

**Components:** AppHeader, AppFooter (admin-specific), KPI stat cards row (active students, enrolled, certified, revenue), enrollment & activity chart (SVG line graph), assessment operations sidebar (vivas pending, capstones in review, avg turnaround, assessor capacity gauge), certification funnel (funnel bars from enrolled → certified), access & roles table (role, count, scope), governed audit log (timestamped action feed), system health section (uptime, latency, error rate cards), Tutor FAB.

**Edge cases:**
- User not admin → "Access denied" state
- No data → "No enrollment data yet" empty state per card
- KPI at zero → "No data yet" treatment (not error)
- Audit log empty → "No events recorded" empty state

---

## §6 Visual References & Constraints

| Reference | Description |
|---|---|
| **DS-001 Design System** | Full token reference in `Design-System.md` |
| **Kombai Canvas: Dashboard** | First canvas to design. Establishes layout pattern for all pages. |
| **Kombai Canvas: Tutor Chat** | Most complex surface with governance-UI components. High priority. |

### 6.1 What NOT to Do

- Do not introduce a second accent colour
- Do not use rounded cards (use 8px radius maximum)
- Do not use full-page spinners — always use component-level skeleton loaders
- Do not put the Tutor in the navigation bar — always FAB/overlay
- Do not use box shadows on cards heavier than `0 1px 3px rgba(44, 36, 32, 0.08)`
- Do not add decorative flourishes or gradients — restraint over decoration
- Do not design Auth or Onboarding pages — they are locked and complete
- Do not design dev-only components: StubMask, DevStubToggle, StubProvider (these are infra-only)
- Do not deviate from these exact page routes — the route tree is final
- Do not design pages outside the scope of the current phase

### 6.2 What to Prioritise

1. **Empty states** — Every surface must have a graceful empty state
2. **Skeleton loaders** — Per-component skeletons, not full-page
3. **Error states** — Graceful error recovery with retry
4. **Edge cases** — Think about what happens with 0, 1, and N items
5. **Governance-UI** — Every Tutor surface has confidence, citations, audit trail

---

## §7 Phased Delivery Structure

### 7.1 Delivery Phases

Design work proceeds in 5 ordered phases. Each phase must be completed and approved before the next begins. This groups visually-related pages and maximises component reuse across sessions.

| Phase | Scope | Pages / Canvases | Shared Components to Design | Est. Canvas Count |
|---|---|---|---|---|
| **0 — Foundation** | Shared layout + UI primitives + Governance-UI | *(none — component-only)* | AppHeader, AppFooter, ChatDrawer, Tutor FAB, ThemeToggle, Button, Select, Toast, Inline banner, Confirmation modal, Confidence badge, Citation chip, Abstention notice, Governance microline, Governance pill | 15-18 |
| **1 — Learning Core** | Student learning journey | Dashboard, Module Index, Module Detail, Lesson, Assessment | Stat card (KPI), Course card, Progress bar, Progress chart, Risk Gimbal, Activity ledger, Module tree, Lesson viewer, Assessment item, Assessment result | 5 pages + 10 components |
| **2 — Achievement** | Progress tracking & gamification | Progress, Leaderboard, Certificate List, Certificate Detail, Certificate Verify | XP badge, Streak tracker, Achievement badge, Leaderboard table, Certificate card, Certificate document | 5 pages + 6 components |
| **3 — Submission** | Capstone + Viva + Tutor | Capstone, Viva, Tutor Chat | *(all Governance-UI, layout, and UI primitives already from Phase 0)* | 3 pages |
| **4 — Admin** | Platform operations | Admin, Assessor, Escalations | Escalation ticket row, Assessment scoring row, Audit log entry | 3 pages + 3 components |

### 7.2 Canvas Format

Each Kombai canvas must be a complete, self-contained page prototype with:

1. All visual states (default, loading, empty, error, edge cases) in a single HTML file using CSS class toggling
2. DS-001 tokens applied as CSS custom properties on `:root`
3. Responsive layout (mobile-first, breakpoints at 768px and 1024px)
4. IBM Plex Mono for all governed metadata
5. No JavaScript — Kombai outputs pure HTML/CSS (opencode converts to React/TSX)

### 7.3 Reuse Rules

- **Phase 0 components must not be re-designed in later phases.** They are the shared foundation.
- Pages within a phase should reference shared components from that phase or from Phase 0.
- Do not design a component variant that contradicts the Phase 0 token system (DS-001).
- If a new component is needed mid-phase, note it for addition to Phase 0 in a future session.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-14 | Initial design instructions document. Full architecture diagrams (Mermaid), component inventory, page-level requirements for all 15 surfaces, DS-001 reference, empty/error/edge case specifications, deliverable format requirements. | Founder (AG) |
| v1.1 | 2026-06-14 | Phased delivery (5 phases), token-optimised grouping. Updated architecture for new pages: Module Index/Detail/Lesson/Assessment, Progress, Leaderboard, Certificate split (List/Detail/Verify), Escalations rewritten, expanded component inventory (35+ components across 6 categories), updated page flow, removed deprecated routes, added reuse rules and phase governance. | Founder (AG) |



## Platform wire frame

