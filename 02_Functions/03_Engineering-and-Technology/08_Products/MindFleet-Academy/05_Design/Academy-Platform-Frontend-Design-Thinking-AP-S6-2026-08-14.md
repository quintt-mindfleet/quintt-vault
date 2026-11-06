---
title: "Academy Platform Frontend — Design Thinking & Pre-Mockup Decisions (AP-S6, in progress)"
type: architectural-decision-record
status: living
version: v1.0
last_updated: 2026-08-14
owner: ctopod (Engineering)
classification: Hybrid IP
related:
  - "[[Academy-Platform-Engineering-Session-AP-S5-2026-08-14]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[Academy-Platform-Frontend-Phase2-Scope-of-Work-v1.0]]" # historical input only — superseded, see §0
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/03_MindFleet-Academy-Platform/05_Design/Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14.md"
tags: [academy-platform, frontend, design-thinking, decision-record, ap-s6, lesson-player, pacing, tutor, mastery, edtech]
persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform Frontend — Design Thinking & Pre-Mockup Decisions

**Session:** AP-S6 (2026-08-14, in progress — frontend rebuild, discussion phase)
**Purpose:** Capture role model, screen taxonomy, and pacing/protection/mastery design decisions reached before any mockup is generated, so nothing is lost mid-session.

## §0 Scope and Supersession

- Full frontend rebuild triggered by Founder dissatisfaction with existing UI (custom-drifted, ad-hoc component additions, "does not feel like an educational site").
- Old `academy-frontend` and `academy-frontend-deployed` (diverged checkouts, 31 vs 32 routes) are NOT referenced as design input — rebuild is vision-first, grounded in Blueprint/Narrative Doctrine + built backend capability only.
- `Academy-Platform-Frontend-Phase2-Scope-of-Work-v1.0` and `DS-001` are demoted to historical reference — superseded by this document going forward for anything they conflict with.
- This document does NOT yet contain final wireframes or mockup prompts — those follow once each screen group is pressure-tested to the same depth as Lesson Player + Tutor below.

## §1 Founder Ruling — MindFleet Academy / Edu-OS Relationship (session AP-S6)

MindFleet Academy is the B2C student-learning-experience persona and early-traction proof for Edu-OS. Frontend rebuild carries the **mental model and shared foundation** (design system, governance-UI components, auth/tenant shell, route-guard pattern) forward to Edu-OS — NOT literal route/screen reuse. Edu-OS's own stakeholder set (student, parent, teacher, school, state) will be independently pressure-tested when that vertical's frontend work begins.

**Action required:** this ruling resolves a previously-open canonical tension (Edu-OS/MAP relationship, flagged unresolved across multiple prior sessions). Recorded here as the Founder's word; formal reconciliation of the two conflicting canon statements (Edu-OS master-index "historical reference only" vs Decision-Log "independent B2C vertical") remains a Strategy-owned cleanup, flagged, not executed by Engineering.

## §2 Role Model — Locked

| Persona | Definition | App |
|---|---|---|
| Student | Self-service learner | `academy-frontend` (rebuild target) |
| Faculty | Assessor + Trainer/mentor merged into one persona | `academy-frontend` (rebuild target) |
| Admin | = `academy-command`. Quintuple-internal ops, cross-tenant, audited service-role lane. NOT a role inside the product. | Separate surface, same design language, later effort |
| College Admin | Tenant-scoped, customer-facing | Deferred — builds only when active college discussions begin |

MAP is confirmed B2C-only at present; no college-facing admin portal exists or is being designed now.

## §3 Information Architecture — Confirmed

`Program → Course → Module → Lesson → Segment`. Today: 1 program, 1 course. Designed to hold many courses per program and many programs — confirms the platform is a curriculum-agnostic delivery engine, not fixed content (supports §1's shared-foundation reasoning for Edu-OS, engine-level not frontend-level).

**Enrollment/payment flow (existing product decision, retained):** `onboarding → dashboard` (dashboard always reachable post-onboarding). Payment is a **course-level unlock gate** triggered contextually from Dashboard/course selection, NOT a pre-dashboard platform entry gate.

## §4 Screen Taxonomy — ~23 screens, Student + Faculty only (Admin excluded, see §2)

| Group | Screens | Notes |
|---|---|---|
| Onboarding (4) | Auth, Onboarding, Pricing, Payment | Payment triggered from Dashboard per §3, not sequential funnel step |
| Learning (6) | Dashboard, Course overview, Module overview, Lesson player, Assessment, Progress | Lesson player is the highest-complexity screen in the product — see §5 |
| AI Tutor (1 screen / 6 states) | Empty, active thread, citation-expanded, abstention, escalation, **mode-switch-offered/confirmed (new, §7)** | Governance-UI mandatory on every state |
| Credentials (3) | Capstone submit, Viva (student), Certificate | Certificate is a permanent point-in-time snapshot — see §6 |
| Faculty (4) | Faculty dashboard, Capstone review, Viva session (assessor), Escalation queue | Escalation queue is net-new — no prior frontend existed |
| Utility (4, shared) | Profile, Preferences/Settings, Billing, Notifications | Preferences houses the pacing-preset control, §5 |

Device priority: full responsive support (laptop/tablet/smartphone), designed **desktop-first, scaled down** — product explicitly favors larger screens for learning quality.

## §5 Lesson Player — Pacing Assurance Architecture (supersedes 200 WPM in Lesson-Module-Architecture-v1.0 §4.2, see companion amendment packet)

Research-grounded (two research passes, AP-S6): 200 WPM baseline was too fast for the actual ESL/L2-heavy technical-reader audience; also the "100% of estimate" implicit threshold has no accessibility override, failing WCAG 2.2 SC 2.2.1 (Level A, non-optional).

**Replacement model — "Pacing Assurance," not "Time Gating":**
1. Reading estimate: `word_count × difficulty_multiplier × language_factor`, server-computed, never shown to learner
2. Soft minimum: **65–75% of estimate** (not 100%)
3. Completion evidence: time threshold + scroll/exposure + one lightweight comprehension/reflection interaction per major section (extends existing ActivityBlock-only requirement to ContentBlock)
4. **Mandatory accessibility override** ("need more time?" — unbounded) — closes WCAG SC 2.2.1 gap
5. Pause/resume across tab-close and session interruption
6. Screen-reader status announcement (WCAG SC 4.1.3) when "Continue" becomes available — no forced focus steal

**Three-preset pacing control (Founder-confirmed, replaces raw WPM slider concept):**

| Label | WPM | Role |
|---|---|---|
| Take your time | ~110 | Accommodation band — never framed as "behind" |
| Comfortable | ~150 | Default |
| Quick | ~200 | High-fluency band |

Lives in Preferences (Utility group), not inline on the lesson screen — avoids drawing attention to the gating mechanism. Preset affects Layer-2 threshold only; Layer-3 comprehension-check requirement is identical regardless of preset — this is why "always pick Quick" doesn't defeat the evidence bar. Actual measured `time_spent_seconds` is still logged regardless of preset (feeds backend mastery-integrity work, §8 item 3).

**Content protection (frontend layers 4–7 only; layers 1–3 are backend-architectural and already sound):** visible traceable watermark (deterrence + attribution strategy, not prevention — screen recording defeats prevention regardless), text-select/right-click disabled, print-CSS block, DevTools blur (deterrent only). Seeded per-student+attempt MCQ option shuffling ships at launch (frontend-only, safe since `correct_option` already stripped server-side before reaching client).

## §6 Mastery / Retake Policy — Locked (Option B)

- Revisiting a mastered chapter: content reopens freely, no re-gate. Retaking the assessment is optional and does NOT alter the original mastery record unless explicitly triggered by the student.
- UI must state explicitly and unmissably, every retake: "This won't change your original result unless you choose to update it."
- **Certificate immutability (Founder-confirmed):** once issued, a certificate is a permanent point-in-time snapshot, immune to any later retake outcome. Full stop.

## §7 Tutor — Teaching Modes, Not Style Modes (key reframe, AP-S6)

Prior spec described a manual style-mode picker (6 modes, selected before asking). Founder intent is different: modes are a **teacher's response to a confusion signal**, not a pre-selected preference.

- Launch scope: **explicit, user-triggered** mode switch only (student says "I don't understand" → tutor's next response includes the re-explanation AND a visible, labeled offer to switch mode, e.g. "Try this in simple terms instead?"). No silent tone-swap — governance/transparency principle: if teaching approach changes, the student sees that it changed and why.
- Implicit/automatic confusion-signal detection (repeated re-asks, pause patterns) triggering auto-offers is parked for post-launch (§8 item 8) — model-behavior work, not frontend.
- This adds a 6th Tutor state: mode-switch-offered/confirmed (§4).

## §8 Parked Register — Other Repos, Post-Launch (does not block frontend rebuild)

| # | Item | Target repo |
|---|---|---|
| 1 | Server-side validation of `time_spent_seconds` (currently client-trusted) | academy-api |
| 2 | Item-pooling / randomized item banks per concept | academy-platform |
| 3 | Attempt-pattern weighting in mastery calculation | academy-api |
| 4 | Session-concurrency / multi-device limits, graduated warning before cutoff | academy-api (auth) |
| 5 | Escalation queue stuck-state timeout/reopen rule (unspecified anywhere currently) | academy-tutor / academy-api |
| 6 | Payment webhook integration — confirm AP-E7-S2 actually closed vs. built | academy-api (verification only) |
| 7 | Session-tied watermark identifier binding | academy-api (small dependency) |
| 8 | Implicit confusion-signal detection → auto mode-switch offers | academy-tutor |
| 9 | Real-time support-agent integration into escalation interim state | academy-command / new surface |
| 10 | WPM baseline + threshold-model amendment to `Lesson-Module-Architecture-v1.0` §4.2 | Vault canon — see companion packet below (Engineering-owned, not Strategy-gated) |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-14 | Initial capture: role model, IA, screen taxonomy (23 screens), Pacing Assurance architecture, retake/certificate policy, Tutor teaching-mode reframe, 10-item parked register. | ctopod (Engineering) |
