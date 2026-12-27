---
title: Customer and Product Experience Blueprint v1.0
type: function-blueprint
status: superseded
version: v1.0
canon_version: v1.0
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - supportpod
  - designpod
  - masterpod
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Canonical-Facts-v2026-05]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[Business-Sales-and-GTM-Blueprint-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
vault_path: Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/Customer-and-Product-Experience-Blueprint-v1.0.md
tags: [function-blueprint, customer-experience, product-design, supportpod, designpod, thaarai, ai-interaction-design, v1.0]
---

> **SUPERSEDED — 26 December 2026.** Replaced by `00_Function/Customer-and-Product-Experience-Blueprint-v2.0`. Built around Thaarai running CX for a Distributor OS tenant with 234 shops — a persona the Founder confirms was **only ever speculative and never existed**, and a tenant that is not live. The two-persona architecture survives; the premises, the products and the mechanism do not.
# Customer and Product Experience Blueprint v1.0

> **The Customer & Product Experience Function — supportpod and designpod as the Quality Intelligence and Design Intelligence Layers; the Function That Determines Whether Customers and Users Experience Quintuple's Products as Good**
>
> v1.0 DRAFT · 2026-05-21 · The canonical reference for every customer experience quality, product design, and user interaction decision at Quintuple Technology Private Limited. The eighth and final function blueprint. Locks the dual-persona architecture (supportpod + designpod — separated, both Founder-held at lock date), the Thaarai Interaction Quality Framework as the primary CX innovation (designing customer experience quality for an AI persona, not a human agent), the complete greenfield state (zero feedback infrastructure across both products at lock date), the phased ownership model (supportpod activates at 15 clients; designpod activates at 25+ clients), the AI Interaction Design sub-domain as a novel design discipline with no established conventions, and the seven sub-domains that govern how Quintuple's customers and users experience its products across the 18–24 month horizon.

---

## TABLE OF CONTENTS

1. [Foundational Premise](#1--foundational-premise)
2. [Operating Reality at Lock Date](#2--operating-reality-at-lock-date)
3. [Function Architecture](#3--function-architecture)
4. [Quintuple Five Mapping](#4--quintuple-five-mapping)
5. [Operational Framework](#5--operational-framework)
6. [Child Document Gates](#6--child-document-gates)
7. [Version Control & Amendment Protocol](#7--version-control--amendment-protocol)
8. [Appendices](#8--appendices)

---

## §1 — FOUNDATIONAL PREMISE

### 1.1 Why Customer & Product Experience is a Distinct Function

Revenue acquisition (salespod) gets the first customer. Customer experience determines whether Quintuple keeps them, whether they upgrade, and whether they refer others. At the scale Quintuple is targeting — 25 paying clients as the Series A signal, multi-vertical deployment as the five-year vision — retention is not a nice-to-have metric. A Distributor OS tenant who does not renew after Month 3 is not a customer — it is a proof point that failed. A student who completes an Academy cohort and gets no outcome is not an alumnus — it is a case study that undermines the next college MoU.

The function owns two distinct but related mandates:

**Customer experience:** How customers and users feel about and interact with Quintuple's products after the sale. Onboarding quality, interaction quality with Thaarai, session quality in Academy, outcome quality (did the product deliver what was promised?), and the feedback mechanisms that make all of this measurable.

**Product experience:** How the product looks, feels, and behaves. The visual design system. The UI/UX standards. The interaction design for AI personas. These are not aesthetic preferences — they are functional standards that determine whether users trust and engage with the product at the depth required for the product to deliver its value.

### 1.2 The Greenfield Reality — and Why It Is Acceptable at This Stage

At lock date, there is no customer feedback infrastructure for any Quintuple product. No CSAT, no NPS, no feedback surveys, no formal check-ins with MYLK Factory, no post-session surveys for Academy students. There is also no design system — the website, Academy site, and Distributor OS platform have been built with design decisions made informally.

This is normal for a pre-first-commercial-customer company. The architectural error is not being in this state — it is remaining in this state past the first commercial customer without having designed the feedback infrastructure. The first customer who has no feedback channel is a missed learning opportunity. The fifth customer who has no feedback channel is a churn risk that could have been prevented.

This blueprint does not criticise the current state. It designs the target state and sequences the transition.

### 1.3 Thaarai as the Primary CX Mechanism for Distributor OS — The Novel Architecture

In a conventional SaaS company, customer experience is managed by human support agents. In Quintuple's Distributor OS, the primary customer-facing experience is Thaarai — the AI persona governing the Distributor OS execution layer. This changes what "customer experience" means for this product.

When a MYLK Factory route salesman interacts with Distributor OS, they are primarily interacting with Thaarai — not with a human. When a Distributor OS tenant's operations director makes a dispatch decision, they are acting on Thaarai's recommendation — not a human analyst's. The quality of the Distributor OS customer experience is therefore primarily the quality of Thaarai's interactions.

This creates a new CX architecture:

**Primary CX layer (Thaarai — AI):** Handles the routine, high-volume interactions. Route planning, inventory recommendations, dispatch approvals, performance reports. The quality of this layer is measured by interaction accuracy, response relevance, and outcome alignment (did following Thaarai's recommendation produce a better result than not following it?).

**Secondary CX layer (Human):** Handles escalations, complaints, onboarding, and relationship management. This is the layer that supportpod and the future Customer Experience Lead operate.

**Quality ownership boundary:** supportpod does not manage Thaarai's technical operation — ctopod owns that. supportpod does not manage the support ticket queue — pmopod owns the SLA mechanics (per [[Operations-and-PMO-Blueprint-v1.0]] §3A.S2). supportpod owns the quality standards for what "good" looks like in a Thaarai interaction, measures whether interactions meet those standards, and routes improvement intelligence back into the vault.

This is designing customer experience quality for an AI product. No established playbook exists for this. Quintuple builds its own.

### 1.4 Two Products, Two Experience Profiles

The CX function serves two products with fundamentally different experience architectures:

| Dimension | Distributor OS | Academy |
|---|---|---|
| Primary customer | Business owner (tenant) | College (B2B) / Student (B2C) |
| Primary user | Route salesmen, field staff, operations director | Students, trainers, faculty coordinators |
| Primary AI interface | Thaarai | MindFleet Academy Platform (in development) |
| Experience rhythm | Daily — operational tool, used continuously | Cohort-based — discrete sessions, then post-programme outcomes |
| Success metric | Operational efficiency improvement; tenant renewal; tier upgrade | Student outcome achievement (employment, skill application); college MoU renewal |
| Feedback cadence | Continuous (interaction quality); periodic (CSAT) | Post-session; post-programme; 3-month post-completion outcome |
| Design priority | Functional clarity; mobile-first (field staff) | Pedagogical engagement; accessibility; certificate prestige |

### 1.5 supportpod and designpod — One Blueprint, Separated Architecture

Following the same structural decision as the GTM Blueprint for salespod and cmopod: one blueprint, two clearly separated persona architectures, one human operator at lock date (Founder), designed for eventual independent operation.

**supportpod** is the customer experience quality and measurement persona. It holds the institutional memory of every customer interaction, feedback signal, health score, and churn event. It operates continuously — every customer interaction generates data that supportpod processes.

**designpod** is the product and brand design persona. It holds the design system, UI/UX standards, AI interaction design principles, and the component library. It operates project-by-project — each new product surface, each new vertical activation, each new marketing asset requires designpod input.

The split matters architecturally: when the Customer Experience Lead (L3) is hired at 15 clients, they operate under supportpod without touching designpod's architecture. When the Design Architect (L2) is hired post-25 clients, designpod separates cleanly. The design was done at the blueprint stage; the separation is clean.

### 1.6 The I = MC² Connection

Customer interactions are Context that compounds if captured. Every Thaarai interaction that produces a measurable outcome — route plan followed → delivery efficiency improved by X% — adds to the C layer that makes Thaarai's next recommendation more accurate. Every Academy student feedback that identifies a specific session as high-quality or low-quality adds to the C layer that makes curriculum design decisions more data-informed.

Without supportpod capturing this context, the intelligence is ephemeral. Thaarai gets no better. The curriculum does not improve between cohorts. The product does not learn. The I = MC² mechanism, which is the entire intellectual basis of the Autonomous Enterprise architecture, does not activate without the feedback loop that supportpod builds.

designpod's contribution to C is different: it accumulates the user research, usability patterns, and interaction design decisions that make each product iteration less costly than the one before. A design system built once saves hundreds of hours of design decisions made repeatedly from scratch.

---

## §2 — OPERATING REALITY AT LOCK DATE

### 2.1 Function State

| Dimension | Current State | Risk Level |
|---|---|---|
| supportpod human operator | Founder — held informally | Acceptable at current scale |
| designpod human operator | Founder — held informally | Acceptable; design needs partially covered by cmopod |
| Customer Experience Lead (L3) | Not yet hired — trigger: 15 paying clients | Planned and sequenced |
| Experience Architect (L2) | Not yet hired — trigger: 25 paying clients | Planned and sequenced |
| Design Architect (L2) | Not yet hired — trigger: post-25 client product UX maturation | Planned and sequenced |
| Customer feedback infrastructure | **Zero** — no CSAT, NPS, or feedback mechanisms for any product | 🔴 HIGH — Academy B2C cohort imminent |
| Thaarai interaction quality monitoring | **Zero** — no logs, no ratings, no quality framework | 🔴 HIGH — production AI persona with no quality visibility |
| MYLK Factory formal account management | **None** — entirely informal (WhatsApp/commercial lead relationship) | 🟡 MEDIUM — live production tenant |
| Academy student feedback | **None** — observation-only (Sharmila) | 🔴 HIGH — cohort 1 imminent |
| Design system | **None** — ad hoc design per need | 🟡 MEDIUM — workable until 10+ marketing assets in production |

### 2.2 Thaarai Interaction State

Thaarai governs Distributor OS at MYLK Factory. At lock date:

- Interaction logs: None visible to Quintuple beyond what Engineering can access at the system level
- Interaction quality rating: No mechanism for MYLK Factory users to rate Thaarai interactions
- Outcome tracking: No formal tracking of whether Thaarai's recommendations (dispatch plans, route optimisations, inventory alerts) produce measurable operational improvements
- Escalation visibility: Issues that Thaarai cannot resolve surface as WhatsApp messages to Mano — not through a structured escalation framework
- Improvement feedback loop: None. Thaarai's performance cannot be systematically improved without visibility into where it falls short.

This is the most operationally urgent CX gap at lock date. Running a production AI persona serving 234 shops with zero interaction quality visibility is a governance risk (per [[MindFleet-Architecture-Rules-v1.0]] Rule 1 — every agent action should be audit-logged) and a product risk (quality degradation is invisible until a tenant churns).

### 2.3 Design State

| Tool | Current use | Designpod role |
|---|---|---|
| Figma | Product/UI design (limited — no formal design system) | Primary design tool — component library, prototyping, Engineering handoff |
| Canva | Marketing materials, social media visuals | Brand marketing design (operational with cmopod) |
| Gamma | Strategic presentations, investor decks | Canonical presentation tool (already locked in project knowledge) |
| FigJam (Figma) | Available — not actively used | User journey mapping, workshop facilitation, research synthesis |
| Analytics tools | **None deployed** on website or Academy site | Hotjar or Microsoft Clarity (free) — recommended for immediate deployment |

**Additional recommended tools (to be confirmed in [[Design-Tooling-Stack-v1.0]]):**

| Tool | Purpose | Timing |
|---|---|---|
| **Microsoft Clarity** (free) | Website and Academy site user behaviour analytics — heatmaps, session recordings, click tracking | **Immediately** — no cost, immediate insight into how users navigate |
| **Typeform** or **Google Forms** | Student and customer feedback surveys | **Immediately** — free, sufficient for early-stage feedback collection |
| **Maze** | Usability testing for product prototypes | At 15+ clients when formal UX research begins |
| **Loom** | Screen recording for user research and product walkthroughs | As needed |

### 2.4 CX Externalisation Gap

The following do not exist at lock date:

- No Thaarai interaction quality framework
- No MYLK Factory customer success protocol
- No Academy student feedback mechanism
- No CSAT or NPS measurement for any product
- No design system or component library
- No AI interaction design standards
- No customer onboarding experience playbook (beyond the operational checklist in pmopod)
- No customer health scoring framework
- No churn risk identification process
- No user research framework

---

## §3 — FUNCTION ARCHITECTURE

### §3A — supportpod: Four Sub-Domains

---

**S1 — CUSTOMER SUCCESS & RETENTION**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/Customer-Success/`

**Scope.** Post-sale relationship quality management for Distributor OS tenants and Academy B2B college customers. The distinction from pmopod: Operations owns the mechanics of onboarding (ticket routing, SLA, delivery schedule). supportpod owns the experience quality layer — whether the customer feels their onboarding was smooth, whether they know how to get value from the product, whether they are likely to renew and expand.

**Customer health scoring.** Every active tenant and college partner has a health score, updated monthly. Health score components for Distributor OS:

| Component | Weight | Signal |
|---|---|---|
| Product usage depth | 35% | Are all contracted modules being used? Is usage frequency high? |
| Thaarai interaction quality | 25% | Is the tenant's interaction quality score above threshold? (per S2) |
| Issue volume and resolution time | 20% | How many support tickets in the last 30 days? What is resolution time? |
| Commercial engagement | 20% | Is renewal conversation happening on schedule? Any upgrade signals? |

Health score thresholds:
- 🟢 GREEN (70–100): Healthy. Standard retention motion.
- 🟡 AMBER (40–69): At risk. Proactive outreach — what is the friction point?
- 🔴 RED (0–39): Churn risk. Immediate Founder and commercial lead escalation. Root cause analysis required.

**MYLK Factory formal account management (immediate P0):**

MYLK Factory is Tenant 1 — the live production proof point for Distributor OS. The current relationship is entirely informal (commercial lead/Mano via WhatsApp). This is commercially and architecturally insufficient. The [[MYLK-Factory-Customer-Success-Protocol-v1.0]] (P0 child) establishes:

- Monthly check-in cadence (30-minute structured call — commercial lead + MYLK Factory decision-maker)
- Quarterly Business Review (QBR) — deeper review of operational outcomes, Thaarai interaction quality, and commercial relationship
- Formal escalation path (separate from WhatsApp support)
- NPS or CSAT measurement at each QBR
- Health score tracking initiated

MYLK Factory is also the first candidate for the Distributor OS case study (per [[Business-Sales-and-GTM-Blueprint-v1.0]] §6.3). A formal account management relationship is the prerequisite for asking MYLK Factory to participate in a case study.

**Academy B2B college relationship experience:** Once the first MoU is signed, Sharmila leads delivery and the commercial lead manages the commercial relationship. supportpod ensures there is a structured mid-programme check-in (after 50% of sessions are complete) and an end-of-cohort review (outcomes delivered vs MoU commitments). The review produces the data for the case study and the MoU renewal conversation.

**Churn and expansion signals.** The health scoring system surfaces two types of signals monthly:
- Churn risk signals → immediate commercial lead and Founder notification → retention intervention
- Expansion signals (heavy usage of a module approaching tier limit; enquiries about additional warehouses or add-ons) → commercial lead notified for upgrade conversation

**P0 child document:** [[MYLK-Factory-Customer-Success-Protocol-v1.0]]
**P1 child documents:** [[Customer-Success-Playbook-Distributor-OS-v1.0]], [[Customer-Health-Scoring-Framework-v1.0]]

---

**S2 — THAARAI INTERACTION QUALITY FRAMEWORK**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/Thaarai-CX-Quality/`

**Scope.** The quality standards, measurement mechanisms, and improvement feedback loop for Thaarai's customer-facing interactions in Distributor OS. This sub-domain has no precedent in traditional CX practice — it is the design of customer experience quality for an AI persona.

**Why this requires a dedicated sub-domain and not just an Engineering issue:**

Thaarai's interaction quality is not a technical correctness question (that is ctopod's domain). It is a customer value question: does a Thaarai interaction produce an outcome the customer values? A technically correct route plan that routes a salesman to a shop that is closed on Tuesdays is technically correct and experientially wrong. The gap between "technically correct" and "experientially valuable" is what supportpod's Thaarai Quality Framework measures.

**Interaction quality dimensions:**

| Dimension | Definition | Measurement method |
|---|---|---|
| **Relevance** | Does Thaarai's output address what the user actually needed? | Post-interaction rating (1–5) by user |
| **Actionability** | Can the user act on Thaarai's output without additional clarification? | % of interactions that require a follow-up query for the same issue |
| **Outcome alignment** | Did following Thaarai's recommendation produce the expected operational outcome? | Follow-up tracking (48hr and 7-day) — did the recommended route produce the forecasted delivery efficiency? |
| **Escalation appropriateness** | When Thaarai escalates to human support, was escalation necessary? | % of escalations that resolve without human action (over-escalation) + % of issues that should have escalated but didn't (under-escalation) |
| **Response latency** | How fast does Thaarai respond? | 95th percentile response time per interaction type |

**Interaction audit log requirement:**

Per [[MindFleet-Architecture-Rules-v1.0]] Rule 1, every Thaarai interaction that modifies operational state (a dispatch approval, a route plan committed, an inventory alert acted upon) must have a pre-execution audit log entry. This log is the source data for quality measurement. Without it, quality measurement has no substrate.

The [[Thaarai-Interaction-Quality-Framework-v1.0]] (P0 child) is co-authored with ctopod: supportpod defines the quality dimensions and measurement requirements; ctopod implements the logging infrastructure per the Observability sub-domain (per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.5).

**Escalation design:**

Thaarai must know when to escalate. The escalation criteria are not just technical — they are experiential. Thaarai escalates when:
- The request involves a novel situation not covered by existing vault doctrine
- The user has rated two consecutive Thaarai outputs below threshold (frustration signal)
- The recommended action exceeds a financial or operational threshold requiring human approval
- An interaction involves a complaint about a previous Thaarai output

Escalation destinations: Mano (technical issues), commercial lead (commercial issues), Founder (anything above the commercial lead's authority). All escalations committed to the audit log.

**Improvement feedback loop:**

The virtuous cycle that makes Thaarai better over time:
1. Interaction quality data collected (via audit log + post-interaction rating)
2. Low-quality patterns identified (which interaction types consistently score below threshold?)
3. Pattern analysed: is it a vault doctrine gap? A model capability gap? A prompt design gap?
4. Remediation routed: vault gap → Founder + relevant function owner authors new doctrine; model gap → ctopod; prompt gap → ctopod + persona charter amendment
5. Improvement deployed
6. Quality measurement confirms improvement

This loop is pmopod's AI Persona Operations Monitoring mode (per [[Operations-and-PMO-Blueprint-v1.0]] §3B Mode 3) applied specifically to Thaarai. supportpod produces the quality data; pmopod tracks the improvement cycle; ctopod implements the fix.

**P0 child document:** [[Thaarai-Interaction-Quality-Framework-v1.0]] (co-authored with ctopod)
**P1 child document:** [[Thaarai-Interaction-Quality-Standards-v1.0]] (the locked numerical thresholds for each quality dimension, set after first 30 days of measurement data)

---

**S3 — ACADEMY EXPERIENCE MANAGEMENT**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/Academy-Experience/`

**Scope.** The student experience from enrollment through post-programme outcome. The college institutional experience from MoU signing through renewal. Sharmila leads delivery (per [[Business-Sales-and-GTM-Blueprint-v1.0]] §3A.S3 and [[Quintuple-HR-Foundation-Blueprint-v1.2]] §6.2). supportpod owns the experience quality framework that Sharmila operates within.

**B2C student journey design:**

The student experience has five phases, each requiring a distinct quality touchpoint:

| Phase | Student activity | supportpod quality touchpoint |
|---|---|---|
| **Pre-enrolment** | Sees Academy content, decides to enroll | Website experience quality (cmopod + designpod). Enrollment form usability. Response time to inquiry. |
| **Enrollment** | Pays ₹11,800 (₹10,000 + GST), signs agreement, receives onboarding | Invoice received within 24 hours. Agreement simple and clear. Onboarding communication warm, specific, and timely. Platform access confirmed before first session. |
| **Programme delivery** | Attends sessions, completes exercises | Session quality: was the session engaging? Was the trainer credible? Was the material practical? — Post-session feedback form (2 minutes, 3 questions). William tracks attendance. |
| **Completion** | Meets attendance + capstone criteria, receives certificate | Certificate received within 5 working days. Certificate quality (design, personalisation). Outcome follow-up 30 days post-certificate: what changed for the student? |
| **Post-programme** | Applies learning, builds portfolio | 3-month outcome check-in: employment, promotion, skill application, referral intent. This data builds the case study library. |

**Post-session feedback form (minimum viable, for cohort 1):**

Three questions, 2-minute completion, via Google Forms (immediate deployment, zero cost):

1. How would you rate today's session? (1–5 stars)
2. What was most useful from today's session? (open text, optional)
3. What could have been better? (open text, optional)

This minimal feedback captures enough signal to identify low-quality sessions immediately and improve before the next session. It also produces the data that researchpod Domain 7 (Organisational Learning) synthesises into curriculum improvement intelligence.

**B2B college institutional experience:**

Different quality touchpoints from the B2C student journey:

| Touchpoint | Owner | Quality standard |
|---|---|---|
| MoU signing experience | Commercial lead + legalpod | Process is smooth; college decision-maker receives a clear programme plan within 72 hours of MoU signing |
| Pre-programme preparation | Sharmila | College receives trainer profiles, session schedule, and student preparation guidance 2 weeks before commencement |
| Mid-programme check-in | Sharmila + commercial lead | Formal 30-minute check-in with college's T&P Officer or VP-Academic at programme midpoint — are outcomes tracking to MoU commitments? |
| End-of-programme review | Sharmila + commercial lead | Aggregate student outcomes presented to college. MoU renewal conversation initiated if outcomes are positive. |
| NPS from college decision-maker | supportpod | Single-question: "How likely are you to continue MindFleet Academy at your institution next year?" (0–10) |

**Academy experience improvement loop:**

Post-session feedback → weekly pattern review (William A) → any session rated below 3.5/5 triggers immediate review with trainer → curriculum adjustment for next session. End-of-cohort review → aggregate pattern → Sharmila and Founder decision on curriculum changes for Cohort 2.

**P0 child document:** [[Academy-Student-Feedback-Framework-v1.0]] (deployed before Cohort 1 first session)
**P1 child documents:** [[Academy-Student-Journey-Map-v1.0]], [[Academy-B2B-College-Experience-Playbook-v1.0]]

---

**S4 — VOICE OF CUSTOMER & PRODUCT INTELLIGENCE**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/Voice-of-Customer/`

**Scope.** The overarching framework that captures, structures, and routes customer and user feedback across both products into product improvement decisions. The formal feedback layer that converts customer interactions into institutional intelligence.

**Three feedback channels:**

| Channel | Product | Mechanism | Cadence |
|---|---|---|---|
| **Interaction rating** | Distributor OS (Thaarai) | Post-interaction rating in the platform (1–5) | Continuous |
| **Post-session survey** | Academy | 3-question Google Form (per S3) | After every session |
| **Periodic CSAT/NPS** | Both | CSAT for Distributor OS tenants (monthly); NPS for Academy colleges (post-programme) | Monthly / Post-programme |

**Product intelligence routing:**

Customer feedback produces two types of actionable intelligence:

1. **Product issues** (bugs, interaction quality failures, UX friction points): routed to ctopod via pmopod's Type B project tracker. Categorised by severity. Triaged against the Engineering sprint backlog.

2. **Feature requests and improvement opportunities** (requests for new capabilities, content improvements, interaction improvements): routed to masterpod via weekly Synthesis Mode briefing. Founder decides whether to prioritise. Product decisions committed to the Decision-Log.

The routing protocol: supportpod does not make product decisions. It makes customer intelligence visible. masterpod and the Founder make product decisions on the basis of that intelligence.

**Customer intelligence feed to researchpod:**

supportpod's aggregated feedback data — CSAT trends, NPS scores, top customer pain points, recurring feature requests — feeds researchpod Domain 4 (Customer Intelligence) as operational data. researchpod synthesises the pattern; masterpod and Founder act on the synthesis. This is the connection between the feedback loop and the strategic intelligence layer.

**P1 child document:** [[Voice-of-Customer-Programme-v1.0]] (CSAT programme design, NPS cadence, feedback routing protocol, and product intelligence reporting format)

---

### §3B — designpod: Three Sub-Domains

---

**D1 — BRAND VISUAL DESIGN SYSTEM**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/Brand-Design/`

**Scope.** The locked visual standards that govern how Quintuple Technology looks across all touchpoints — website, marketing materials, social media, product interfaces, presentations, and certificates. The design system that makes visual consistency achievable without a full-time designer at current scale.

**At current scale:** cmopod operates the brand visually day-to-day using Canva and Gamma. designpod owns the standards those tools must meet — not the execution, but the doctrine that execution must follow. When the Design Architect is hired at 25+ clients, they take over execution against the doctrine designpod has established.

**Design system components (documented in [[Brand-Visual-Design-System-v1.0]]):**

*Colour palette:*
- Primary colour: extracted from www.quintt.co.in current design
- Secondary colours: supporting palette
- Functional colours: success (green), warning (amber), error (red), neutral — consistent with accessibility standards (WCAG AA minimum contrast)

*Typography:*
- Primary typeface (for headings and display text)
- Secondary typeface (for body text)
- Monospace typeface (for code and technical output — relevant for Distributor OS interface and MindFleet for Quintuple persona outputs)
- Scale: H1 through H6 sizes; body, caption, label

*Spacing and layout:*
- Grid system (8px base unit)
- Spacing scale
- Breakpoints (mobile-first — Distributor OS field staff are mobile users)

*Iconography:*
- Icon library selection (Lucide, Heroicons, or Phosphor Icons — compatible with React/Figma)
- Usage rules (when to use icons vs text labels)

*Logo usage rules:*
- Minimum size, clear space, approved backgrounds
- Do/don't guide for co-branding (Academy co-branded certificate with college logo)

*Design tool standards:*
- Figma: primary design tool for product UI/UX and component library
- Canva: marketing materials and social media (operating from locked brand kit with approved colours and fonts)
- Gamma: presentations (using branded template)
- Microsoft Clarity: deployed on www.quintt.co.in and academy.quintt.co.in immediately for behavior analytics

**Certificate design:**
The Academy certificate is both a functional document (proof of completion) and a brand asset (every student who displays it is brand marketing). Certificate design is a designpod P0 deliverable because Cohort 1 is imminent. Requirements: professional typography, Quintuple Technology branding, co-branding space for Tier 3 Builder Cohort (Quintuple + potential college partner logo), programme tier name, student name, completion date, authorising signature.

**P0 child documents:** [[Brand-Visual-Design-System-v1.0]], [[Academy-Certificate-Design-v1.0]] (before Cohort 1 completion)

---

**D2 — PRODUCT UI/UX DESIGN**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/Product-Design/`

**Scope.** User interface and experience design for Quintuple's products: Distributor OS platform, MindFleet Academy Platform (the LMS Engineering is building), and MindFleet for Quintuple intranet interface (when deployed). Design standards, prototyping, user research, and Engineering handoff.

**Distributor OS UI/UX:**

The primary users are not office workers — they are route salesmen and depot operations staff. Design principles for this audience:

*Mobile-first:* Every primary workflow must be operable on a mobile phone with one hand, in variable lighting conditions, in 30 seconds or less. Route confirmation, dispatch approval, delivery status update — these are mobile interactions.

*Clarity over aesthetics:* Field staff cannot afford ambiguity. Every action label must say exactly what it does. Error states must tell the user what to do next, not just what went wrong. Thaarai's recommendations must be presented with a clear action button — not buried in text.

*Low cognitive load:* Users are managing multiple active routes simultaneously. The interface must surface the most important action at any moment, not present a full dashboard of equal-priority items.

*Offline resilience:* Distributors operate in areas with variable connectivity. The interface must handle offline states gracefully — caching the last known route, queuing updates for sync.

**MindFleet Academy Platform:**

This is the LMS being built by Engineering (per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.S2). designpod co-designs with ctopod: ctopod builds the technical substrate; designpod designs the student and trainer experience.

Design principles for the Academy Platform:

*Student experience:* Clean, distraction-free session interface. Course progress clearly visible. Assignment submission without friction. Certificate pathway prominent — students should always know where they stand relative to completion.

*Trainer experience:* Session management interface (share content, view attendance, manage Q&A). Assessment authoring. Student progress overview.

*Mobile accessibility:* Students may access from personal devices on variable connectivity — same mobile-first principle as Distributor OS, applied to educational context.

**MindFleet for Quintuple intranet:**

When the first three personas (masterpod, chropod, researchpod) are deployed on intranet, they need an interface. That interface is not a generic chat window — it is a designed experience for interacting with an AI OS. The AI Interaction Design sub-domain (D3) governs the principles; this sub-domain implements them in the intranet product.

**Engineering-Design handoff protocol:**

All product designs are handed off from Figma to ctopod with:
- Component specifications (exact dimensions, spacing, colour tokens)
- Interactive states (default, hover, active, disabled, error)
- Responsive behaviour (how the component behaves at mobile, tablet, desktop breakpoints)
- Acceptance criteria (what must be true for the Engineering implementation to be considered design-complete)

No feature is built by Engineering without a completed design handoff. This is the Build-to-Blueprint discipline (per [[Engineering-and-Technology-Blueprint-v1.0]] §5.2) applied to design.

**P1 child documents:** [[Distributor-OS-UX-Design-Standards-v1.0]], [[Academy-Platform-UX-Design-Standards-v1.0]], [[Design-Engineering-Handoff-Protocol-v1.0]]

---

**D3 — AI INTERACTION DESIGN**

*Vault folder:* `02_Functions/09_Customer-and-Product-Experience/AI-Interaction-Design/`

**Scope.** The design discipline for how humans interact with AI personas. Output formatting standards per persona type. Conversational interface design. Trust through visual transparency. Escalation UI design. This sub-domain has no established external playbook — Quintuple defines its own conventions.

**Why this is a distinct sub-domain:**

Designing the interaction experience of AI persona outputs is fundamentally different from conventional UI/UX:

- The primary "interface" is not a visual screen — it is a structured text output (a briefing, an analysis, a recommendation, an alert)
- Trust is the primary design challenge — users must be confident that a persona's output is grounded in vault doctrine, not hallucinated. Visual citation design (how Rule 5 of [[MindFleet-Architecture-Rules-v1.0]] is made visible) is a design problem.
- Escalation is a designed moment — when the AI recommends and the human must decide whether to act, the interface design of that decision point affects the quality of human judgment.
- Different personas produce different output types — a masterpod synthesis is different from a researchpod briefing, which is different from a cfopod financial summary. Each output type has its own formatting standard.

**AI Output Formatting Standards:**

Each persona output type follows a defined format template. The format is both functional (structured for clarity) and governance-aligned (citations visible, confidence levels declared, assumptions stated). Formats are documented in [[AI-Output-Formatting-Standards-v1.0]] (P1 child):

*Synthesis output (masterpod):*
```
## Synthesis — [Date]
**Strategic context:** [One sentence]
**Key signals this week:** [3–5 bullet points, each with vault citation]
**Decisions required:** [Numbered list with options, not just questions]
**RAID updates:** [Red items only in weekly synthesis; full RAID in strategic reviews]
Source documents: [[Doc-1]], [[Doc-2]]
```

*Research briefing (researchpod):*
```
## Research Briefing — [Domain] — [Date]
**Commission:** [What was asked]
**Key findings:** [Structured by significance, each with source attribution]
**Confidence level:** [High / Medium / Low — with reason]
**Assumptions:** [What we assumed to reach these findings]
**Recommended action:** [If any — explicit that this is intelligence, not a decision]
Sources: [Citations]
```

*Financial intelligence (cfopod):*
```
## Financial Intelligence — [Date]
**Current burn:** [Exact figure] | **Runway:** [X months]
**MRR:** [Exact figure] | **Pipeline MRR:** [Exact figure]
**Statutory calendar:** [Next obligation within 30 days]
**Decisions required:** [Capital deployments needing Founder approval]
Assumptions: [[Financial-Model-Series-A-v1.0]] §[section]
```

**Thaarai interaction design:**

Thaarai's user-facing outputs (route plans, dispatch recommendations, inventory alerts) follow design principles different from internal persona outputs — these are operational users, not strategic decision-makers:

- **One action, one screen:** Every Thaarai output presents one recommended action prominently. Supporting detail is available but not primary.
- **Confidence signalling:** Thaarai's recommendation carries a confidence indicator (High/Medium/Low) that tells the user whether to act immediately or verify.
- **Escalation CTA:** When Thaarai is uncertain, the "Get human review" action is as prominent as the primary recommendation — not hidden or de-emphasised.
- **Outcome tracking:** After a recommendation is acted on, Thaarai follows up with an outcome check — "the route plan you followed yesterday achieved X% delivery completion. Here's what the data shows."

**Trust through visual transparency:**

The principle: governance-first design makes the governance layer visible, not hidden. Every AI persona output that reaches a Founder or team member for a decision includes:
- Source vault documents (wikilinks, visible)
- Confidence level and basis
- What assumptions were made
- What would change the recommendation

An AI output that presents a recommendation without these elements is not governance-first — it is a black box recommendation. The visual design of persona outputs must make the governance elements prominent, not secondary.

**P1 child document:** [[AI-Output-Formatting-Standards-v1.0]] (covers all 13 personas; co-authored with persona charter authoring in Phase 4)
**P2 child document:** [[AI-Interaction-Design-Principles-v1.0]] (deeper framework for designing all future AI persona interfaces)

---

### §3C — Phased Ownership Model

At lock date, both supportpod and designpod are Founder-held. Neither L2 hire has triggered. The phased transition:

| Phase | Clients | supportpod | designpod |
|---|---|---|---|
| **Phase 0 (now)** | 0 | Founder + Sharmila (Academy delivery quality) | Founder + cmopod (design execution via Canva/Gamma) |
| **Phase 1** | 15 clients | Customer Experience Lead (L3) hired — takes supportpod day-to-day operation | Founder + cmopod (unchanged) |
| **Phase 2** | 25 clients | Experience Architect (L2) hired — full supportpod ownership | Design Architect (L2) hire triggered — designpod becomes independent |
| **Phase 3** | 25+ clients, UX maturation | Experience Architect owns full customer success programme | Design Architect builds full design system and product UX |

**Design execution during Phase 0:** cmopod executes marketing and brand design within the standards established by the Brand Visual Design System. External design freelancers may be engaged for specific deliverables (product UI design, Academy certificate) when internal capacity is insufficient. All freelancer work must follow the design system and must transfer IP to Quintuple per the standard vendor agreement (per [[Legal-and-Governance-Blueprint-v1.0]] §3A.L2).

---

## §4 — QUINTUPLE FIVE MAPPING

### 4.1 Layer-by-Layer CX & Design Authority

| Layer | Role | Scope | Authority |
|---|---|---|---|
| **L1 Founders** (Anand Ganesan) | CX and design doctrine holder | All product experience standards. Customer success strategy. Thaarai quality policy. Design system approval. | Final authority on product experience decisions. Approves all design standards before they are applied. |
| **L2 Architects — Experience Architect** (future, trigger: 25 clients) | supportpod full ownership | Customer success programme. Thaarai quality framework. Academy experience. VoC programme. | Approves CX decisions within established framework. Escalates churn and design standards to Founder. |
| **L2 Architects — Design Architect** (future, trigger: post-25 clients) | designpod full ownership | Design system stewardship. Product UI/UX. AI interaction design. Design-Engineering coordination. | Approves all design work. Escalates product design decisions to Founder. |
| **L3 Builders — Customer Experience Lead** (trigger: 15 clients) | supportpod day-to-day operation | MYLK Factory account management. Health scoring. Feedback programme execution. Thaarai quality monitoring. | Day-to-day CX execution within Experience Architect strategy. |
| **L4/L5** | Future | CX specialists, junior designers | Supervised execution |

### 4.2 The Current Ownership Gap and How the Blueprints Close It

Unlike Finance (which has a CA gap) or Legal (which has a CS and law firm gap), the CX function has no professional services layer to fill in during the gap between now and the first hire. The Founder and Sharmila hold the function entirely.

The mechanism that makes this workable: the P0 child documents in this blueprint (Thaarai Quality Framework, MYLK Factory Protocol, Academy Student Feedback, Brand Design System, Academy Certificate) do the externalisation work that converts Founder-held informal standards into documented institutional doctrine. Once documented, the team can operate the function against the doctrine without the Founder managing every interaction personally.

---

## §5 — OPERATIONAL FRAMEWORK

### 5.1 Customer Success Weekly Cadence

| Activity | Frequency | Owner | Output |
|---|---|---|---|
| Thaarai interaction quality review | Weekly | Founder (Phase 0) / CX Lead (Phase 1+) | Quality score update; any low-quality patterns flagged to ctopod |
| MYLK Factory health score update | Monthly | Founder + commercial lead | Health score; any amber/red triggers immediate escalation |
| Academy post-session feedback review | After each session | William A → Sharmila | Session quality score; any sub-threshold sessions actioned within 24 hours |
| VoC product intelligence summary | Monthly | Founder (Phase 0) | Top 5 customer signals; routing to masterpod and ctopod |
| Portfolio input (to masterpod) | Weekly | Founder (Phase 0) | CX health signals included in Monday portfolio view |

### 5.2 Design Review Protocol

Every design deliverable — product UI, marketing asset, or certificate — goes through a two-step review before use:

1. **Self-review against design system:** Does the design comply with the colour palette, typography, spacing, and component standards in [[Brand-Visual-Design-System-v1.0]]? If not, revise before submitting for Founder review.

2. **Founder review:** Founder reviews all design outputs that will be externally visible (website, marketing materials, product interfaces, certificates) before publication or handoff to Engineering. Internal design artefacts (Figma wireframes, journey maps) do not require Founder review.

Design review does not mean design approval by committee. It means: one designer (or cmopod for marketing design) proposes; Founder reviews against the design system standards; approved or revised. The goal is consistency, not perfection on first attempt.

### 5.3 Thaarai Quality Escalation Protocol

When Thaarai interaction quality falls below threshold:

1. Low-quality interaction flagged (via interaction rating < 3/5, or via customer complaint)
2. supportpod classifies: is it a vault doctrine gap, model capability gap, or prompt design gap?
3. Classification routed: doctrine gap → Founder + relevant function owner; model/prompt gap → ctopod
4. Fix planned and committed to pmopod's Type B project tracker
5. Fix implemented by ctopod
6. supportpod monitors for quality improvement over next 30 interactions of the same type
7. If quality does not improve after the fix, escalation to Founder with full analysis

### 5.4 masterpod → supportpod/designpod Interface

**Weekly Synthesis input (from supportpod):** MYLK Factory health score (green/amber/red). Academy session quality aggregate score. Any customer escalations requiring Founder decision. Any product intelligence signals from VoC programme.

**Weekly Synthesis input (from designpod):** Design deliverables completed this week. Any Engineering design handoffs in progress. Any design blockers.

**Orchestration direction:** Founder directs both personas through masterpod's Orchestration Mode — prioritising which product experience to invest in when resources are constrained.

### 5.5 Design-Engineering Coordination Protocol

Every product design handoff follows the sequence:
1. designpod produces Figma specification (components, states, responsive behaviour)
2. Specification reviewed by Founder (visual/UX correctness) and ctopod (technical feasibility)
3. Any feasibility conflicts resolved before Engineering build begins (no scope changes mid-build)
4. Engineering implements
5. designpod reviews implementation against specification — issues documented in Engineering handoff tracker
6. Approval: design-complete confirmation from designpod + Founder before feature ships

This is the Build-to-Blueprint discipline (per [[Engineering-and-Technology-Blueprint-v1.0]] §5.2) applied to design: the design specification is the blueprint; the Engineering implementation is the build; designpod reviews the build against the blueprint.

---

## §6 — CHILD DOCUMENT GATES

> **Note for Cowork Action Register extraction:** This is the final function blueprint in the sequence. The [[Master-P0-P1-P2-Action-Register-v1.0]] (per [[Operations-and-PMO-Blueprint-v1.0]] §5.5) generates from §6 sections across all nine function blueprints once this Blueprint is locked. Every entry in this §6 follows the standard P0/P1/P2 table format exactly to enable clean extraction.

### 6.1 P0 — Immediate (before Cohort 1 delivery and before Cowork Action Register is generated)

| Document | Vault Path | Owner | Urgency |
|---|---|---|---|
| [[supportpod-Scope-v1.0]] | `04_Personas/10_supportpod/` | Founder | Persona charter — required before supportpod is built |
| [[designpod-Scope-v1.0]] | `04_Personas/11_designpod/` | Founder | Persona charter — required before designpod is built |
| [[Thaarai-Interaction-Quality-Framework-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Thaarai-CX-Quality/` | Founder + ctopod | **Immediately** — production AI persona with zero quality visibility; audit log required per Architecture Rule 1 |
| [[MYLK-Factory-Customer-Success-Protocol-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Customer-Success/` | Founder + commercial lead | **This week** — live production tenant with no formal account management |
| [[Academy-Student-Feedback-Framework-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Academy-Experience/` | Sharmila + Founder | **Before Cohort 1 first session** — Google Forms feedback deployed before first session |
| [[Brand-Visual-Design-System-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Brand-Design/` | Founder + cmopod | **Within 2 weeks** — baseline design standards before more marketing assets are produced |
| [[Academy-Certificate-Design-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Brand-Design/` | Founder + cmopod | **Before Cohort 1 completion** — certificate must be ready when first students complete |

### 6.2 P1 — Within 60–90 Days

| Document | Vault Path | Owner | Purpose |
|---|---|---|---|
| [[Customer-Success-Playbook-Distributor-OS-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Customer-Success/` | Founder + commercial lead | End-to-end customer success playbook for Distributor OS tenants — onboarding QA, health scoring, renewal motion |
| [[Customer-Health-Scoring-Framework-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Customer-Success/` | Founder | Scoring methodology, thresholds, and escalation triggers per product |
| [[Thaarai-Interaction-Quality-Standards-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Thaarai-CX-Quality/` | Founder + ctopod | Locked numerical quality thresholds per dimension — authored after 30 days of measurement data |
| [[Academy-Student-Journey-Map-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Academy-Experience/` | Sharmila + Founder | Full student journey design from enrollment through 3-month outcome check-in |
| [[Academy-B2B-College-Experience-Playbook-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Academy-Experience/` | Sharmila + commercial lead | College institutional relationship experience — MoU signing through renewal |
| [[Voice-of-Customer-Programme-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Voice-of-Customer/` | Founder | CSAT programme design, NPS cadence, product intelligence routing protocol |
| [[AI-Output-Formatting-Standards-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/AI-Interaction-Design/` | Founder + designpod | Output format templates for all 13 persona types — co-authored with persona charter authoring |
| [[Design-Tooling-Stack-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Product-Design/` | Founder + cmopod | Confirms Figma, Canva, Gamma, Microsoft Clarity stack; adds Typeform for feedback; defines usage rules per tool |
| [[Distributor-OS-UX-Design-Standards-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Product-Design/` | Founder + ctopod | Mobile-first, low cognitive load, offline-resilient design principles for Distributor OS field-staff interfaces |
| [[Design-Engineering-Handoff-Protocol-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Product-Design/` | Founder + ctopod | Specification format, acceptance criteria, review gate before Engineering build begins |

### 6.3 P2 — Within 6 Months

| Document | Vault Path | Owner | Purpose |
|---|---|---|---|
| [[Academy-Platform-UX-Design-Standards-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Product-Design/` | Designpod + ctopod | LMS design standards — student, trainer, and admin experience |
| [[AI-Interaction-Design-Principles-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/AI-Interaction-Design/` | Founder + designpod | Deeper framework for designing all future AI persona interfaces — trust, transparency, escalation design |
| [[Customer-Journey-Map-Distributor-OS-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Customer-Success/` | Founder + ctopod | Full tenant journey from commercial close through operational steady-state |
| [[NPS-CSAT-Programme-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Voice-of-Customer/` | Experience Architect (when hired) | Formal NPS/CSAT programme with tool selection, benchmark targets, reporting cadence |
| [[Design-System-Component-Library-v1.0]] | `02_Functions/09_Customer-and-Product-Experience/Brand-Design/` | Design Architect (when hired) | Full Figma component library for Distributor OS and Academy Platform |

---

## §7 — VERSION CONTROL & AMENDMENT PROTOCOL

### 7.1 Amendment Authority

**Founder only** for §1 (Foundational Premise), §3C (Phased Ownership Model), §4 (Quintuple Five Mapping), Thaarai quality policy, and AI Interaction Design principles.

**Experience Architect (L2, when hired at 25 clients) co-authors** amendments to §3A sub-domain operational details and §5 protocols.

**Design Architect (L2, when hired post-25 clients) co-authors** amendments to §3B sub-domain design standards.

### 7.2 Amendment Triggers

| Trigger | Sections affected |
|---|---|
| Thaarai quality framework deployed + 30 days of data | §3A.S2 — quality thresholds locked from data |
| MYLK Factory formal account management initiated | §2.1; §3A.S1 |
| Academy Cohort 1 first session (feedback framework live) | §2.1; §3A.S3 |
| Academy Cohort 1 completion (certificate issued) | §3A.S3; design system validated |
| First new Distributor OS commercial tenant signed | §3A.S1 — health scoring begins for all tenants |
| 15 paying clients — Customer Experience Lead hired | §4.1; §3C Phase 1 transition |
| 25 paying clients — Experience Architect hired | §4.1; §3C Phase 2 transition |
| 25+ clients, UX maturation — Design Architect hired | §4.1; §3C Phase 3 transition; designpod separates |
| New vertical activates | §3A — new vertical-specific experience management sub-section |
| MindFleet for Quintuple intranet deployed | §3B.D2 and §3B.D3 — intranet interface design activates |

### 7.3 Version Increment Protocol

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | New child document referenced. Thaarai quality thresholds locked from data. New tenant added to health scoring. Design system baseline documented. |
| **Major (v2.0+)** | Customer Experience Lead hired (Phase 1 transition). First full NPS/CSAT programme activated. New vertical adds CX sub-domain. |
| **Foundational (v3.0+)** | Both Experience Architect and Design Architect hired; full function operating independently. AI interaction design principles evolve significantly with AI regulatory development. |

---

## §8 — APPENDICES

### Appendix A — supportpod KB Routing Specification

**Primary folders (standing read access):**
- `01_Canonical/*` — universal context
- `02_Functions/09_Customer-and-Product-Experience/Customer-Success/*` — own function
- `02_Functions/09_Customer-and-Product-Experience/Academy-Experience/*` — own function
- `02_Functions/09_Customer-and-Product-Experience/Voice-of-Customer/*` — own function
- `03_Verticals/01_Distributor-OS/Operational-Playbooks/*` — Distributor OS operational context
- `03_Verticals/02_MindFleet-Academy/*` — Academy operational context
- `04_Personas/10_supportpod/*` — own persona charter

**Secondary folders (as-needed):**
- `06_Research/04_Customer-Intelligence/*` — researchpod customer intelligence outputs
- `02_Functions/06_Business-Sales-GTM/*` — commercial context for account management
- `07_Operations/Vertical-Operations/*` — support mechanics context (pmopod-owned)
- `02_Functions/03_Engineering-and-Technology/*` — Thaarai quality escalations to ctopod

### Appendix B — designpod KB Routing Specification

**Primary folders (standing read access):**
- `01_Canonical/*` — universal context; specifically brand vocabulary from Canonical-Facts
- `02_Functions/09_Customer-and-Product-Experience/Brand-Design/*` — own function
- `02_Functions/09_Customer-and-Product-Experience/Product-Design/*` — own function
- `02_Functions/09_Customer-and-Product-Experience/AI-Interaction-Design/*` — own function
- `03_Verticals/*/Product-Architecture/*` — vertical product architecture for UI/UX alignment
- `04_Personas/11_designpod/*` — own persona charter

**Secondary folders (as-needed):**
- `01_Canonical/Frameworks/*` — brand positioning reference for design consistency
- `02_Functions/06_Business-Sales-GTM/Brand-and-Positioning/*` — brand architecture (cmopod-owned; designpod implements the visual standards)
- `04_Personas/*` — all persona charters when authoring AI output format standards
- `02_Functions/03_Engineering-and-Technology/*` — Engineering handoff coordination

### Appendix C — Cross-Persona Interface Map

| Persona | Interface | Direction |
|---|---|---|
| [[masterpod]] | Weekly CX health briefing provider + product decisions receiver | supportpod → masterpod (health scores, VoC signals). masterpod → supportpod (product priority direction). |
| [[ctopod]] | Thaarai quality co-owner + product design implementer | supportpod → ctopod (quality escalations, audit log requirements). designpod → ctopod (design handoffs, acceptance criteria). ctopod → designpod (technical feasibility constraints). |
| [[salespod]] | Pre-sale → post-sale handoff receiver | supportpod receives customer context from salespod at deal close. supportpod provides renewal intelligence to salespod for account expansion conversations. |
| [[chropod]] | Academy delivery quality counterpart | Sharmila (chropod) operates Academy delivery. supportpod provides the quality framework Sharmila delivers within. William A operates the feedback mechanism. |
| [[pmopod]] | CX operational tracking | supportpod's health scoring data feeds pmopod's Vertical Operations monitoring. Thaarai quality escalations enter pmopod's Type B project tracker. |
| [[researchpod]] | Customer intelligence consumer + VoC data provider | supportpod's VoC aggregate data feeds researchpod Domain 4 (Customer Intelligence). researchpod's Domain 4 outputs inform supportpod's customer profiling. |
| [[cmopod]] | Brand design execution counterpart | cmopod executes brand design (Canva/Gamma) within designpod's standards. designpod reviews cmopod's marketing assets for design system compliance. |
| [[ethicspod]] | AI interaction governance reviewer | designpod's AI Interaction Design Standards (transparency, citation visibility, escalation design) reflect ethicspod's governance requirements. |
| [[legalpod]] | Certificate legal review | Academy certificate design requires legalpod review: does the certificate make any claims that require legal accuracy (e.g., Quintuple's registration as a training provider)? |

### Appendix D — CX & Design Vocabulary Glossary

| Term | Definition |
|---|---|
| **supportpod** | The AI persona holding customer success, Thaarai interaction quality, Academy experience, and VoC institutional memory. §3A. |
| **designpod** | The AI persona holding brand visual design, product UI/UX, and AI interaction design institutional memory. §3B. |
| **Thaarai** | The external-facing AI persona governing Distributor OS. NOT a human role. NOT under supportpod management. supportpod owns quality standards FOR Thaarai's interactions; ctopod owns Thaarai's technical operation. §1.3, §3A.S2. |
| **Customer health score** | The monthly quantitative measure of a tenant's or college partner's experience and retention likelihood. Components: usage depth, Thaarai quality, issue volume, commercial engagement. §3A.S1. |
| **Interaction quality** | The customer value dimension of a Thaarai interaction — not whether it was technically correct (ctopod), but whether it produced an outcome the customer valued. §3A.S2. |
| **Voice of Customer (VoC)** | The structured programme for capturing, structuring, and routing customer and user feedback into product improvement decisions. §3A.S4. |
| **AI Interaction Design** | The design discipline for how humans interact with AI persona outputs — output formatting, trust through transparency, escalation design. Novel discipline; no external playbook. §3B.D3. |
| **Design system** | The locked visual standards (colours, typography, spacing, components) that govern how Quintuple looks across all touchpoints. Foundation from which all design execution flows. §3B.D1. |
| **Figma** | Primary design tool for product UI/UX design, prototyping, component library, and Engineering handoff. §2.3. |
| **Canva** | Marketing and social media design tool. Operated by cmopod within designpod's standards. §2.3. |
| **Gamma** | Canonical presentation tool. Used for strategic presentations, investor materials, and Academy institutional pitches. §2.3. |
| **Microsoft Clarity** | Free website behavior analytics tool. Recommended for immediate deployment on www.quintt.co.in and academy.quintt.co.in. §2.3. |
| **Phased ownership model** | The three-phase transition from Founder-held (Phase 0) to CX Lead (Phase 1 at 15 clients) to full L2 architecture (Phase 2 at 25 clients, Phase 3 post-25 clients). §3C. |
| **Trust through visual transparency** | The AI interaction design principle: governance-first design makes the governance layer (citations, confidence levels, assumptions) visually prominent, not hidden. §3B.D3. |
| **Certificate design** | The Academy completion certificate — both a functional document and a brand asset. P0 child document required before Cohort 1 completion. §3B.D1. |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-16 | BATCH 1 — mechanical Akram-reference removal (fictional pre-governance name per D-2026-08-21/D-2026-08-28). Changelog-only; no version bump (supersession/link-sweep deferred). Owner and escalation references genericized to the commercial lead, cmopod, or Founder as context required: §2.3 MYLK Factory account-management row and §2.3/Academy escalation routes; §4.1 Academy B2B relationship owner; §4.2 churn/expansion signal routing; MoU signing, mid-programme, and end-of-programme owners; Phased ownership model design-execution column; §5.3 brand design operation; MYLK Factory health-score cadence; P0/P1 plan ownership rows (MYLK-Factory-Customer-Success-Protocol, Brand-Visual-Design-System, Academy-Certificate-Design, Customer-Success-Playbook, Academy-B2B-College, Design-Tooling-Stack); Glossary Canva row. | Founder (Anand Ganesan) |
| v1.0 | 2026-05-21 | Initial Customer & Product Experience Blueprint authored. The eighth and final function blueprint, completing the full blueprint sequence. Establishes dual-persona architecture (supportpod + designpod — separated, both Founder-held at lock date) with seven sub-domains: supportpod (Customer Success & Retention, Thaarai Interaction Quality Framework, Academy Experience Management, Voice of Customer & Product Intelligence) + designpod (Brand Visual Design System, Product UI/UX Design, AI Interaction Design). Locks Thaarai Interaction Quality Framework as the primary CX innovation — designing customer experience quality for an AI persona, not a human agent; zero quality visibility at lock date; audit log requirement per Architecture Rule 1. Documents complete greenfield state: zero feedback infrastructure across Distributor OS and Academy at lock date. Establishes phased ownership model: Phase 0 (Founder-held now), Phase 1 (CX Lead at 15 clients), Phase 2/3 (Experience Architect + Design Architect at 25+ clients). Locks design tooling stack: Figma (product/UI), Canva (marketing), Gamma (presentations), with Microsoft Clarity (immediate deployment) and Typeform (feedback) recommended. Establishes Academy certificate as P0 design deliverable before Cohort 1 completion. Introduces AI Interaction Design as a novel design sub-domain with no external conventions — Quintuple's own framework. Documents brand visual design system requirements and mobile-first design principles for Distributor OS field-staff interfaces. Designates §6 structure for clean Cowork Action Register extraction — this is the final blueprint whose §6 contributes to the Master P0/P1/P2 Action Register. Capital figures from [[Canonical-Facts-v2026-05]]; no fabrication. Template fidelity to [[Quintuple-HR-Foundation-Blueprint-v1.2]]. | Founder (Anand Ganesan) — authored with the AI Chief Architect function |

---

*The eighth and final function blueprint. The vault blueprint sequence is complete.*
*The Cowork Action Register workflow is now unlocked — all eight blueprints are in the vault.*
*Thaarai is running in production with zero quality monitoring. That changes this week.*
*Academy Cohort 1 arrives without a feedback mechanism. That changes before the first session.*
*The design is done. The execution begins.*
