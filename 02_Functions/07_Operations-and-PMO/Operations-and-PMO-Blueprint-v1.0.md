---
title: Operations and PMO Blueprint v1.0
type: function-blueprint
status: locked
version: v1.0.1
canon_version: v1.0
last_updated: 2026-08-28
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - pmopod
  - masterpod
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Canonical-Facts-v2026-05]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[Strategy-Blueprint-v1.0]]"
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[Business-Sales-and-GTM-Blueprint-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[I-equals-MC2]]"
vault_path: Quintuple-KB/02_Functions/07_Operations-and-PMO/Operations-and-PMO-Blueprint-v1.0.md
tags: [function-blueprint, operations, pmo, pmopod, programme-management, vertical-operations, v1.0]
---

# Operations and PMO Blueprint v1.0

> **The Operations & PMO Function — pmopod as the Execution Tracking Substrate; Where Planned Actions Get Executed, Monitored, and Updated Across Every Function and Every Vertical**
>
> v1.0 DRAFT · 2026-05-21 · The canonical reference for all project management methodology, vertical operations management, cross-function coordination, and operational intelligence at Quintuple Technology Private Limited. Locks the full PMO methodology (three-tier project classification, RAID logs, gate reviews, change management, escalation protocol), the Cowork Action Register as the primary vault completion mechanism, the AI Persona Operations monitoring framework, the Pre-PMO Emergency Track (P0 actions with live deadlines that cannot wait for the normal sequence), and the six sub-domains that govern how Quintuple converts institutional doctrine into executed reality.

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

### 1.1 Why Operations & PMO is a Distinct Function

Every other function at Quintuple produces doctrine, intelligence, or product. Operations & PMO produces execution — the conversion of doctrine into delivered reality. Without it, every function blueprint is a planning document that circulates without consequence.

The structural argument: Quintuple is building nine function blueprints, thirteen persona charters, and an AI Operating System for its own internal use. The intellectual output of these blueprints is only as valuable as the proportion of P0, P1, and P2 actions that are actually executed. A vault with perfect blueprints and no execution is not an Autonomous Enterprise — it is a library. Operations & PMO is the function that closes the gap between the library and the operating company.

The cross-cutting nature is more extensive here than in Finance. Finance touches every function financially. Operations & PMO touches every function operationally — it tracks what every function is doing, surfaces when any function is blocked, escalates decisions that are preventing execution, and maintains the meeting cadences and decision logs that keep the company coordinated. No function is exempt from Operations oversight. Not Engineering, not Finance, not even masterpod.

### 1.2 Three Operational Layers Running Simultaneously

Quintuple operates across three distinct layers of execution at all times. PMO discipline at each layer is different; conflating them produces confusion.

**Layer 1 — Internal Build Operations:** Quintuple building itself. Vault completion, function blueprints, persona charters, agent specifications, persona pod construction, hardware deployment, intranet launch. No customer dependency. The most strategically important layer. Currently the least formally tracked.

**Layer 2 — Vertical Delivery Operations:** Customer-facing execution. Distributor OS production operations (MYLK Factory support, future tenant onboarding). Academy cohort delivery (B2C Cohort 1 imminent, B2B MoUs incoming). Service quality at this layer is externally visible — failures here are commercial events, not just internal inefficiencies.

**Layer 3 — Function Execution Operations:** P0/P1/P2 actions from each blueprint being executed in parallel. CA appointment, GST registration, CRM setup, enrollment agreement, hardware procurement, technical standards documentation — all from different functions, all with different owners, all with different deadlines. Without a tracking instrument, these exist in the Founder's working memory and get actioned reactively when they become overdue.

A PMO function that does not distinguish these three layers applies the wrong methodology to each. Layer 1 requires programme management. Layer 2 requires service operations. Layer 3 requires action register management. All three are in scope for pmopod.

### 1.3 Full PMO Methodology — Why Now, Not Later

The temptation at a 10-person company is to defer PMO formality to when complexity demands it. This is the wrong sequencing for two specific reasons at Quintuple.

**Reason 1 — PMO methodology is harder to install retrospectively than prospectively.** An organisation that has been running informally for two years develops informal-coordination habits that formal PMO disrupts. Lightweight PMO installed early, before habits form, grows into full methodology naturally. Full PMO installed at Year 2 into an organisation running informally is experienced as bureaucracy imposition — it generates resistance.

**Reason 2 — Quintuple's complexity is higher than headcount suggests.** Three concurrent build streams (Distributor OS, Academy, MindFleet for Quintuple), nine function blueprints generating P0/P1/P2 actions, thirteen persona pod construction programmes, hardware acquisition, statutory compliance deadlines, and commercial pipeline management — all running in parallel with a core team of 8–10 people. The cognitive load per person is high. PMO's job is to reduce that load, not add to it. It does so by making project state visible without each person having to hold it in working memory.

The full PMO methodology in this blueprint is designed for Series A operational scale. At lock date, only the elements that address current complexity are activated; the methodology scales into the rest as the company grows. The design precedes the full activation — so when activation comes, the framework already exists.

### 1.4 pmopod as the Execution Tracking Layer for Both Human and AI Persona Operations

This is the dimension of Operations & PMO that has no precedent in traditional PMO practice.

In a conventional company, operations management tracks human project execution. In Quintuple, pmopod tracks two types of execution simultaneously: human project execution (the conventional PMO scope) and AI persona execution chains (the novel scope).

**AI Persona Operations monitoring:** When masterpod commissions researchpod for a college intelligence briefing, someone must confirm that the output was delivered, that it met quality standards, that it was consumed in a decision, and that the feedback loop (what was useful, what wasn't) compounds back into the research function's improvement. Without this tracking layer, the AI OS produces outputs that are not used, and the compounding mechanism of I = MC² does not activate — the system generates but does not learn.

In v1.0 (Human-in-the-Loop per [[MindFleet-Architecture-Rules-v1.0]] Rule 2), this monitoring is done manually by pmopod's human operator. In future versions, pmopod has automated signals from persona execution logs (via the Observability sub-domain per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.5). The architecture is designed for automation even though v1.0 is manual.

Every persona charter (authored in Phase 4 of the build sequence) will include a `§Operations Interface` section that tells pmopod: what constitutes a complete output from this persona, what is the expected commission-to-output cycle time, what triggers an escalation, and how feedback is logged.

### 1.5 The Cowork Action Register — The Primary Vault Completion Mechanism

This Blueprint codifies a workflow unique to Quintuple's AI-native build methodology:

Once all eight function blueprints are complete in the vault, Cowork reads every blueprint's §6 (Child Document Gates), extracts all P0, P1, and P2 child document requirements across all nine functions, and produces the [[Master-P0-P1-P2-Action-Register-v1.0]]. This register becomes the primary PMO tracking instrument for vault completion — the source of truth for what must be built, in what order, by whom, and by when.

This is pmopod's first major programme output. The vault itself becomes the source of truth for what needs to be built next. The design elegance: no manual extraction of requirements, no risk of missed P0 items across blueprints, no Founder having to hold the entire action backlog in working memory.

The workflow is documented precisely in §5.5 (Cowork Action Register Protocol).

### 1.6 The I = MC² Connection for Operations

Per [[I-equals-MC2]], `Intelligence = Models × Context²`. Operations generates two types of context that compound:

**Execution context:** Every project completed, every milestone hit, every blocker escalated and resolved adds to the institutional knowledge of how Quintuple executes. After ten project retrospectives, pmopod holds a pattern library of execution failures and resolutions that makes the eleventh project execute faster.

**Operational context:** Every service desk interaction (replacing the current WhatsApp model), every cohort delivery, every tenant onboarding adds to the C layer that makes Vertical Operations smarter. The fifth tenant onboarding is faster than the first because the playbook is informed by the first four. researchpod Domain 7 (Organisational Learning) synthesises the patterns pmopod produces.

Without Operations capturing and committing this context to the vault, the execution intelligence is ephemeral — it exists in people's memories and leaves when they do. Operations is the function that converts execution experience into institutional C.

---

## §2 — OPERATING REALITY AT LOCK DATE

### 2.1 Operations Function State

| Dimension | Current State | Risk Level |
|---|---|---|
| pmopod human operator | **Founder** — held informally | Acceptable at current scale; not scalable past 15 projects |
| Academy ops (pmopod partial scope) | pmopod partial scope — Academy delivery operations | 🟡 Active — Owner TBC |
| Internal Operations Lead (L3) | Not yet hired — trigger: MindFleet for Quintuple internal launch (Month 6–7) | Planned and sequenced correctly |
| PMO tooling | Asana (active), Notion (deprecating within 60 days), Google Sheets (transitioning) | 🟡 MEDIUM — Notion deprecation must be managed |
| Project tracking | No formal tracking — all in Founder's working memory | 🔴 HIGH — cognitive overload risk |
| Vertical support model | WhatsApp + direct calls only | 🔴 HIGH — no SLA, no issue history, no escalation protocol |
| Academy delivery infrastructure | Not yet confirmed — cohort imminent | 🔴 HIGH — 40–50 students, delivery format/platform/scheduling TBD |
| Cross-function coordination | Partially structured (cadence defined in HR Blueprint §18.3) — not yet consistently executed | 🟡 MEDIUM |

### 2.2 Active Project Portfolio at Lock Date (informal, no formal tracking)

| Programme/Project | Type | Layer | Current owner | Status | Tracking mechanism |
|---|---|---|---|---|---|
| MindFleet for Quintuple Build | Type A (Strategic Programme) | Layer 1 | Founder | Active — blueprints in progress | Session recaps in Claude project only |
| Academy B2C Cohort 1 | Type B (Operational Project) | Layer 2 | Sharmila | Imminent — students in pipeline, delivery TBD | WhatsApp / informal |
| Distributor OS First Commercial Tenant | Type B | Layer 2 | Commercial lead | Active — pipeline forming | No formal tracking |
| Academy B2B First MoU | Type B | Layer 2 | Commercial lead + Sharmila | Active — outreach in progress | No formal tracking |
| Hardware Acquisition (M5/M4 stack) | Type B | Layer 1 | Founder | 30–45 days from lock date | No tracking |
| Statutory Compliance Sprint | Type B | Layer 3 | Founder | **Overdue — see Pre-PMO Emergency Track** | No tracking |
| Series A Preparation Track | Type A | Layer 1 | Founder | Early stage | No formal tracking |

### 2.3 Pre-PMO Emergency Track

**Definition:** P0 actions with live deadlines that cannot wait for the Cowork Action Register to be generated. These must be initiated manually, in parallel with blueprint completion, before pmopod's formal activation.

**Five items on the Pre-PMO Emergency Track:**

| Action | Deadline | Owner | Source Blueprint | Status |
|---|---|---|---|---|
| GST Registration | Before first commercial invoice (June 2026 first week) | Founder + CA | [[Finance-and-Capital-Operations-Blueprint-v1.0]] §3A.S3 | **In progress** |
| CA Appointment | Before next payroll cycle | Founder | [[Finance-and-Capital-Operations-Blueprint-v1.0]] §3A.S3 | **Not started** |
| Academy Enrollment Agreement | Before any further B2C collections | Founder + [[legalpod]] | [[Business-Sales-and-GTM-Blueprint-v1.0]] §3A.S4 | **Not started** |
| CRM Selection and Setup | Immediately — leads already in pipeline | Commercial lead | [[Business-Sales-and-GTM-Blueprint-v1.0]] §3A.S1 | **Not started** |
| Academy Cohort Delivery Infrastructure | Before first session | Sharmila | This blueprint §3A.S2 | **Not confirmed** |

These five actions are initiated manually by the respective owners immediately, independent of whether the Operations Blueprint is locked. The blueprint capturing them in the Pre-PMO Emergency Track creates the audit trail — but the actions precede the formal PMO system.

### 2.4 Vertical Operations State

**Distributor OS:** Live in production with MYLK Factory (Tenant 1, 234 shops per April 2026 data). Current support model: WhatsApp + direct calls. No ticket system. No SLA. No issue history. This is the highest operational risk at lock date for a live production vertical — any critical issue has no structured response path.

**Academy:** Delivery infrastructure not confirmed. B2C Cohort 1 (40–50 students, ₹10,000/student intro offer, exclusive of GST) is imminent. Delivery format (online/in-person/hybrid), platform, session scheduling, attendance tracking, and certificate generation are all 🟡 TBC.

### 2.5 Internal Coordination State

The HR Blueprint §18.3 defines seven coordination forums. Their current execution consistency is informal.

| Forum | Defined cadence | Currently executing |
|---|---|---|
| Founder Weekly Sync | Weekly | 🟡 Informal |
| L2 Architects Meeting | Weekly | 🟡 Partial (Sharmila only at lock date) |
| All-Hands | Bi-weekly | 🟡 Informal |
| Engineering Standup | Daily | 🟡 Informal |
| Academy Operations Sync | Weekly | ✅ Active (Sharmila + William) |
| Founder 1:1s | Monthly | 🟡 Informal |
| Decision-Log | Continuous | ❌ Not maintained |

Decision-Log is the most critical gap. Quintuple is making significant architectural decisions daily (vault structure, blueprint design, commercial model, tooling choices) with no formal record. The Decision-Log in `07_Operations/Decision-Log/` must be activated immediately.

### 2.6 Tool Stack at Lock Date

| Tool | Purpose | Status |
|---|---|---|
| Claude (Claude.ai projects + Cowork) | Primary intelligence and vault authoring environment | ✅ Active |
| Obsidian (Quintuple-KB) | Canonical vault | ✅ Active |
| GitHub Desktop | Version control — not yet active | ✅ Installed, not activated |
| Asana | Project management | ✅ Active but inconsistently used |
| Notion | Project management / knowledge base | 🔴 Deprecating within 60 days |
| Google Workspace | Collaborative operations (email, docs, calendar) | ✅ Active |
| Warp | Terminal for Engineering | ✅ Active |
| Google Sheets | PMO tracking (transitioning to primary) | 🟡 Not yet configured for PMO |
| CRM | Pipeline management | ❌ Not yet selected |
| Payroll vendor | Payroll processing | 🟡 Existing — details TBC |

**Tooling transition principle:** Notion deprecated within 60 days. Asana remains available but is not the primary PMO tool during the vault-first phase. Google Sheets is the transitional PMO tracking tool — lower overhead, easier visibility for a 10-person team, no configuration required. Asana transitions to primary when the team exceeds 15 people and project complexity justifies its features.

### 2.7 Operations Externalisation Gap

The following operational artefacts do not exist at lock date:

- No formal project tracking for any active programme
- No Decision-Log entries despite significant decisions being made
- No Distributor OS support model or SLA
- No Academy cohort delivery operations playbook
- No PMO methodology document
- No RAID log for any active programme
- No meeting agenda templates or meeting note discipline
- No retrospective has been conducted
- No SOP library exists for any repeating process

---

## §3 — FUNCTION ARCHITECTURE

### §3A — Six Operations & PMO Sub-Domains

---

**S1 — PROGRAMME PORTFOLIO MANAGEMENT**

*Vault folder:* `07_Operations/Project-Tracking/`

**Scope.** The governance of all active programmes and projects across all three operational layers. Applies the full PMO methodology (three-tier project classification, RAID logs, gate reviews, change management, escalation protocol, retrospectives). Produces the Founder's weekly one-page portfolio view.

#### The Three-Tier Project Classification System

Every initiative at Quintuple is classified at initiation. The classification determines the PMO treatment applied.

---

**TYPE A — Strategic Programmes**

*Definition:* Multi-month, cross-function, high capital impact, high strategic consequence. Failure or delay materially affects company trajectory.

*Examples at lock date:* MindFleet for Quintuple Build (entire vault-to-deployment programme), Series A Preparation Track, New Vertical Activation (each vertical), Academy Institutional Scale (beyond SIASC to 10+ colleges).

**Full PMO treatment — required for all Type A programmes:**

*1. Programme Charter.* Authored before work begins. Contains: programme name, strategic objective, scope (what is in and explicitly out), programme owner, programme sponsor (Founder), timeline with major milestones, resource requirements (people, capital, tooling), dependencies on other programmes/functions, and success criteria.

*2. RAID Log.* Maintained continuously throughout the programme. Four sections:

| Section | Definition | Owner | Review cadence |
|---|---|---|---|
| **Risks** | Events that have not occurred but could negatively impact the programme. Each risk has: description, probability (H/M/L), impact (H/M/L), mitigation action, and a named owner. | Programme owner | Weekly |
| **Assumptions** | Conditions assumed to be true that, if false, would materially change the programme. Each assumption has: statement, confidence level, validation plan. | Programme owner | Monthly |
| **Issues** | Active problems currently affecting the programme. Each issue has: description, raised date, impact, action being taken, owner, and target resolution date. | Programme owner | Weekly |
| **Dependencies** | What this programme requires from other programmes, functions, or external parties. Each dependency has: what is needed, from whom, by when, and current status. | Programme owner | Weekly |

*3. Milestone Plan.* Linear sequence of named milestones with: milestone description, target date, gate criteria (what must be true for the milestone to be confirmed complete), and owner. Milestones are not calendar dates — they are gates. A milestone is not "3 months from start"; it is "all blueprints locked AND vault skeleton complete." The date is a target; the gate is the truth.

*4. Weekly Status Report.* Every programme owner submits a structured status update every Monday to pmopod, incorporated into the Founder's portfolio view:

```
Programme: [Name]
Status: 🟢 GREEN / 🟡 AMBER / 🔴 RED
Last week: [what was completed]
This week: [what is planned]
Milestones: [next milestone, target date, % complete]
RAID update: [any new risks, issues, dependencies]
Decisions needed: [any Founder decisions required this week]
```

RAG Status definitions:
- 🟢 GREEN: On track. No blockers. Next milestone achievable without intervention.
- 🟡 AMBER: At risk. A blocker exists but a mitigation plan is in place. Owner is managing. Founder awareness required; action not yet required.
- 🔴 RED: Blocked. Cannot progress without a Founder decision or external unblocking. Escalation required within 48 hours.

*5. Phase Gate Reviews.* For programmes with distinct phases, a formal gate review is conducted at each phase boundary. Attendees: Founder + Programme Owner + relevant function L2s. Format: milestone criteria assessed, RAID log reviewed, go/no-go decision for next phase. Gate review decisions committed to `07_Operations/Decision-Log/`.

*6. Change Management.* Any change to a Type A programme's scope, timeline, or resource allocation requires:
- Change Request document: what is changing, why, impact on milestone plan, impact on RAID log, alternative options considered
- Founder approval (all scope changes) or Programme Owner approval (timeline adjustments within ±2 weeks)
- Version increment on the Programme Charter
- RAID log updated to reflect the change

*7. Programme Retrospective.* Conducted at programme completion or end of each major phase. Format: what went well (preserve), what went wrong (remediate), what was learned (commit to SOP library and researchpod Domain 7). Retrospective document committed to `07_Operations/Retrospectives/`.

*8. Handoff to Operations.* A programme that produces an ongoing operational capability (e.g., MindFleet for Quintuple Build → deployed AI OS with 3 active personas) is formally handed off to steady-state operations. The handoff package includes: operational runbook, SOP references, support model (if customer-facing), escalation paths, and monitoring dashboard (if applicable).

---

**TYPE B — Operational Projects**

*Definition:* Function-specific or cross-function time-bounded initiatives. Important but not programme-scale. Clear owner, clear deadline, clear deliverable.

*Examples at lock date:* GST Registration, CA Appointment, CRM Selection and Setup, Academy Enrollment Agreement, Hardware Acquisition, Academy B2C Cohort 1 Delivery.

**Lightweight PMO treatment:**

Tracked in the [[Master-P0-P1-P2-Action-Register-v1.0]] using the five-field format:

```
Action ID | Document/Deliverable | Owner | Due Date | Status (🟢/🟡/🔴) | Blocker (if any)
```

No full RAID log. No gate review. Weekly status update from owner in the Monday portfolio review.

Type B projects that slip to 🔴 RED status are escalated immediately to the Founder — not held until the next weekly review.

Type B project completion triggers a brief retrospective note (one paragraph, not a full retrospective document) committed to `07_Operations/Retrospectives/`.

---

**TYPE C — Recurring Operations**

*Definition:* Ongoing, repeating processes that have no start or end date. They are managed by SOPs, not project plans. Examples: weekly team meetings, monthly statutory filings, Academy session delivery (once regular cadence is established), Distributor OS weekly operational support.

**SOP treatment:**

Every Type C operation has a Standard Operating Procedure in `07_Operations/SOPs/` that defines:
- Process name and purpose
- Trigger (what initiates this process)
- Frequency and cadence
- Step-by-step procedure
- Responsible owner(s)
- Inputs required
- Outputs produced
- Escalation path if the process cannot be completed normally
- Version history

SOPs are reviewed quarterly by the process owner and updated when the process changes. A SOP that is not current is worse than no SOP — it creates compliance with an obsolete procedure.

---

#### The Cowork Action Register Workflow

This is pmopod's first major programme output. Designed specifically for Quintuple's vault-first build methodology.

**Trigger:** All eight function blueprints locked in vault.

**Execution:** Cowork is tasked with reading every function blueprint's §6 (Child Document Gates) across all eight functions, extracting every P0/P1/P2 child document requirement, and producing the [[Master-P0-P1-P2-Action-Register-v1.0]].

**Output format:** Google Sheets with one row per required document:

```
Action ID | Source Blueprint | Document Name | Priority | Vault Path | Owner | 
Dependency | Status | Due Date | Notes
```

**Activation:** Register reviewed by Founder → owners assigned where 🟡 TBC → register committed to vault and becomes the primary tracking instrument for all subsequent vault work.

**Weekly tracking update:** Every Monday, owners update their assigned action statuses. pmopod surfaces any P0 item that is 🔴 RED or overdue. The register is the single source of truth — no chasing people for status verbally.

**Quality standard:** The register is only as good as the §6 sections of each blueprint. If any blueprint's §6 is incomplete or inconsistently formatted, the Cowork extraction will miss items. All blueprints must follow the HR Foundation Blueprint v1.2 §6 format exactly before the extraction run.

---

#### Weekly Portfolio View for Founder

Every Monday morning, pmopod produces a one-page portfolio view for masterpod's Synthesis Mode briefing. Format:

```
WEEK OF [DATE] — PORTFOLIO STATUS

TYPE A PROGRAMMES
[Programme name] [🟢/🟡/🔴] [One-line status] [Next milestone + date]

TYPE B PROJECTS (P0 active)
[Action ID] [Document name] [Owner] [🟢/🟡/🔴] [Due date] [Blocker if any]

DECISIONS REQUIRED THIS WEEK
[Decision 1 — context — options — what the Founder needs to decide]

ESCALATIONS (🔴 RED items)
[If any]
```

The portfolio view does not replace the Decision-Log. It surfaces what needs Founder attention now. Decisions made as a result are committed to the Decision-Log.

**P0 child documents:** [[pmopod-Scope-v1.0]] (persona charter), [[Master-P0-P1-P2-Action-Register-v1.0]] (Cowork-generated after all blueprints complete)
**P1 child documents:** [[PMO-Playbook-v1.0]], [[RAID-Log-Template-v1.0]], [[Gate-Review-Framework-v1.0]], [[Project-Charter-Template-v1.0]]

---

**S2 — VERTICAL OPERATIONS MANAGEMENT**

*Vault folder:* `07_Operations/Vertical-Operations/`

**Scope.** The service operations model for each live Quintuple vertical. This sub-domain manages customer-facing operational processes — not the commercial relationships (salespod owns those) and not the technical infrastructure (ctopod owns that). pmopod owns the operational layer between technology and customer: how service is delivered, how issues are tracked and resolved, how onboarding is managed, how delivery quality is maintained.

---

**Distributor OS Vertical Operations**

**Current state:** WhatsApp + direct calls. No SLA. No ticket history. No escalation protocol.

**Target state (designed in [[Distributor-OS-Support-Model-v1.0]] — P0 child):**

*Issue Classification:*

| Severity | Definition | Response SLA | Resolution SLA | Escalation |
|---|---|---|---|---|
| **P1 — Critical** | Production down; multiple shops cannot operate; data integrity at risk | 30 minutes | 4 hours | Immediate — Mano + Founder |
| **P2 — High** | Core feature not functioning; significant workflow disruption | 2 hours | 24 hours | Mano (Engineering) |
| **P3 — Medium** | Feature degraded; workaround available; non-critical impact | 4 hours | 72 hours | Mano |
| **P4 — Low** | Minor issue or enhancement request; no operational impact | 1 business day | Next sprint | Engineering backlog |

*Support Channel:* Transitioning from WhatsApp to a structured support channel. A dedicated support inbox (support@quintt.co.in) with ticket number assignment replaces WhatsApp for issue tracking. WhatsApp remains a notification channel (ticket number sent to tenant via WhatsApp), not the primary support channel. The structured channel creates issue history — the foundation of the knowledge base that makes future support faster.

*Tenant Onboarding:* The [[Tenant-Onboarding-Playbook-Distributor-OS-v1.0]] (P2 child) defines the end-to-end onboarding process for each new Distributor OS tenant: contract signed (salespod) → technical configuration (ctopod) → data migration support → operational training → go-live → hypercare period (30 days) → steady-state operations. Currently no documented onboarding process exists; every new tenant is onboarded from memory.

*Operational Health Monitoring:* When Observability infrastructure is deployed (per [[Engineering-and-Technology-Blueprint-v1.0]] §3A.5), pmopod receives automated operational health signals — uptime, error rates, slow queries. Until then, manual weekly health check: Mano confirms system operational status every Monday morning.

---

**Academy Vertical Operations**

**Cohort delivery operations** is the most urgent operational design item at lock date. The B2C Cohort 1 (40–50 students) is imminent. The [[Academy-Cohort-Delivery-Operations-v1.0]] (P0 child) defines:

*Delivery Infrastructure (🟡 TBC — Founder + Sharmila to decide before first session):*
- Delivery format: online (live video), recorded, in-person, or hybrid
- Platform: if online — Google Meet, Zoom, or dedicated LMS; if LMS, Academy Platform (ctopod build ETA)
- Session scheduling: when sessions occur, frequency, duration per session
- Participant access: how students join, link/credential management
- Recording policy: are sessions recorded? Stored where? Access period?

*Session Operations (repeating Type C):*

| Step | Action | Owner | Timing |
|---|---|---|---|
| Session confirmation | Send calendar invite + joining details to all enrolled students | Sharmila / William | 48 hours before session |
| Pre-session materials | Distribute any pre-reading or preparation materials | Trainer | 24 hours before session |
| Attendance capture | Mark attendance for each session (mandatory for certificate eligibility) | William | During session |
| Session notes | Brief notes on content covered + student engagement observations | Trainer | Within 2 hours post-session |
| Post-session follow-up | Send session recording (if applicable) + any assignments | William | Within 4 hours post-session |
| Issues resolution | Any student concerns or technical issues | Sharmila | Within 24 hours |

*Attendance and Completion Tracking:* Every enrolled student has an attendance record. Minimum attendance threshold (per [[Academy-Enrollment-Agreement-v1.0]] — 🟡 TBC, Sharmila to define) must be met for certificate eligibility. William A manages the attendance tracker.

*Certificate Issuance:*

| Step | Trigger | Action | Owner | Timeline |
|---|---|---|---|---|
| Completion eligibility confirmed | Student meets attendance + capstone criteria | Generate certificate | Sharmila / Founder | Within 5 working days of programme completion |
| Certificate design | — | Certificate template designed; Quintuple Technology branding, student name, programme tier, completion date, signature | cmopod + Sharmila | P0 before cohort 1 |
| Issuance | Eligibility confirmed | PDF certificate generated and emailed; physical certificate on request | William | Within 5 working days |
| Registry | — | Certificate number, student name, programme, date logged in a tamper-evident registry | Sharmila / cfopod | Simultaneously with issuance |

*Revenue Recognition Trigger:* Academy B2C revenue is recognised when the programme is delivered, not when payment is received. A student who pays in May but whose programme delivers in June has deferred revenue until June. cfopod is notified on programme commencement to recognise revenue.

**Future Vertical Operations:** Each new vertical that deploys (Pharma OS, Logistics OS, Collections OS, Clinic OS) receives its own Vertical Operations sub-folder and a dedicated playbook. The [[Tenant-Onboarding-Playbook-Distributor-OS-v1.0]] template is generalised into a reusable framework for each new vertical. When a vertical-specific Program Manager is hired (per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §7.4), they own the sub-domain for that vertical.

**P0 child documents:** [[Academy-Cohort-Delivery-Operations-v1.0]], [[Distributor-OS-Support-Model-v1.0]]
**P2 child document:** [[Tenant-Onboarding-Playbook-Distributor-OS-v1.0]]

---

**S3 — CROSS-FUNCTION COORDINATION**

*Vault folder:* `07_Operations/Meeting-Notes/` and `07_Operations/Decision-Log/`

**Scope.** The operational cadence that keeps all functions aligned. Meeting cadence governance and execution discipline. Decision-Log maintenance. Cross-function dependency tracking. Blocker escalation protocol to masterpod.

**The Seven Coordination Forums (per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §18.3):**

pmopod owns the operational discipline of these forums — not the content decisions made within them, but the consistency of their execution, the quality of their notes, and the conversion of decisions made in meetings into Decision-Log entries.

| Forum | Cadence | pmopod role |
|---|---|---|
| Founder Weekly Sync | Weekly (Monday) | Prepares portfolio view input; logs decisions to Decision-Log |
| L2 Architects Meeting | Weekly | Circulates agenda 24 hours prior; captures action items; logs decisions |
| All-Hands | Bi-weekly | Coordinates content with Founder; produces summary note |
| Engineering Standup | Daily | Summary note only — not verbatim; logs any cross-function blockers raised |
| Academy Operations Sync | Weekly | 🟡 Owner TBC; pmopod receives summary for portfolio tracking |
| Founder 1:1s | Monthly with each L2 | Notes private; pmopod tracks only action items agreed (not content) |
| Town Hall (quarterly) | Quarterly | Coordinates logistics; produces public summary |

**Decision-Log Discipline.**

`07_Operations/Decision-Log/` is the institutional memory of every material decision made at Quintuple. A decision that is not in the Decision-Log does not exist in the vault. This is not bureaucratic — it is the audit trail that makes Series A due diligence credible, makes future AI persona decisions traceable to their foundations, and prevents the same decision from being relitigated when the person who made it leaves or forgets.

Every Decision-Log entry contains:

```yaml
decision_id: DL-2026-[NNNN]
date: YYYY-MM-DD
decision: [one sentence — what was decided]
context: [why this decision was needed]
options_considered: [what alternatives were evaluated]
rationale: [why this option was chosen]
owner: [who made the decision]
impact: [which functions/personas/programmes are affected]
related_documents: [wikilinks to relevant vault docs]
review_trigger: [what event would cause this decision to be revisited]
```

Decision-Log entries are created for: all architectural decisions (vault structure, model choices, tooling selections), all capital deployment decisions, all commercial terms decisions, all statutory/compliance decisions, and all hiring decisions. They are not created for routine operational decisions (assigning tasks, scheduling meetings, day-to-day coordination).

**Cross-Function Dependency Tracking.**

Dependencies identified in RAID logs or weekly status reports are tracked in the weekly portfolio view. When Function A cannot proceed because it is waiting for an output from Function B, pmopod surfaces this as a dependency alert in the Monday view. The Founder sees it; if it requires a decision, it becomes a Decision Required entry in the portfolio view.

Dependencies are not resolved by pmopod directly. pmopod makes them visible. Functions resolve them. Founder unblocks when a resolution requires authority beyond the functions involved.

---

**S4 — MINDFLEET FOR QUINTUPLE BUILD PROGRAMME**

*Vault folder:* `07_Operations/Project-Tracking/MindFleet-for-Quintuple-Build/`

**Scope.** The Type A Strategic Programme tracking the MindFleet for Quintuple internal build — from current state (blueprints in progress) through vault completion, persona charter authoring, agent specification authoring, hardware deployment, persona pod construction, intranet launch, and first deployment slice operation.

This is the most important Type A programme at lock date. It is also the only programme that, when complete, activates all other persona pods — including pmopod itself. The programme is self-building.

**Programme phases and gate criteria:**

| Phase | Description | Gate criteria | Current status |
|---|---|---|---|
| Phase 1 — Vault Foundation | Canonical docs + identity layer complete | All canonical documents in `01_Canonical/` locked and vault skeleton complete | ✅ Complete |
| Phase 2 — Function Blueprints | All 9 function blueprints locked | All §6 Child Document Gates defined. All 9 blueprints committed to Git. | 🟡 In progress (6 of 9 complete at lock date) |
| Phase 3 — Canonical Architecture Documents | MindFleet Architecture Rules, AI Governance Framework, Vector Memory ADR | All three documents locked; no open amendment items | 🟡 In progress (Architecture Rules v1.0 authored this session) |
| Phase 4 — Persona Charters | All 13 persona charters authored | All charters include scope, decision authority, KB routing, model recommendation, ethicspod interface | ⏳ Not started |
| Phase 5 — Agent Architecture Specifications | One Agent Spec per persona | Each spec derived from its persona charter; no spec authored before corresponding charter is locked | ⏳ Not started |
| Phase 6 — Hardware Deployment | M5/M4 MBP + Mac Mini Pro + servers acquired and deployed | Qdrant deployed, inference runtime configured, vault accessible from hardware, observability baseline active | ⏳ 30–45 days out |
| Phase 7 — First Deployment Slice | masterpod + chropod + researchpod deployed on intranet | All three persona charters locked, agent specs complete, hardware deployed, HITL protocols active | ⏳ Not started |
| Phase 8 — Full Persona Deployment | All 13 personas deployed | Phased deployment per first deployment slice learnings | ⏳ Not started |

**The Cowork Action Register activates between Phase 2 and Phase 4.** Once all blueprints are locked (Phase 2 complete), Cowork generates the Master Action Register, covering all Phase 3, 4, 5 child documents. This becomes the Phase 4+ execution tracking instrument.

**RAID log:** Maintained continuously per Type A treatment. High-priority risks at lock date:
- *Risk 1:* Hardware acquisition delayed beyond 45 days → Phase 6 delays Phase 7 by equal amount. Mitigation: begin hardware research and procurement process immediately.
- *Risk 2:* Academy B2C cohort delivery failure (platform/operations not ready) → commercial trust damage and salespod pipeline impact. Mitigation: Academy Cohort Delivery Operations document is P0; delivery infrastructure confirmed before enrollment agreement signed.
- *Risk 3:* Founder cognitive overload from holding all PMO tracking informally → programme slippage across all phases. Mitigation: this blueprint and the Cowork Action Register reduce the Founder's operational tracking burden.

---

**S5 — TOOL, VENDOR AND ACCESS MANAGEMENT**

*Vault folder:* `07_Operations/Tool-and-Vendor-Management/`

**Scope.** Tool stack governance. Subscription tracking, renewal dates, access management, employee onboarding/offboarding from all tools, vendor relationship management, and the Notion deprecation programme.

**Tool governance principles:**

*Principle 1 — Minimum viable tool stack.* Every tool added to the stack has a specific function that no existing tool can perform. Tools that overlap are rationalised. Tool proliferation is an operational cost (subscription cost, training time, context switching, access management) that compounds silently.

*Principle 2 — Obsidian as canonical.* All institutional knowledge lives in Obsidian (Quintuple-KB). No tool duplicates Obsidian's role as the knowledge vault. Tools that house operational data (Asana project tracking, CRM pipeline, financial model) are the authoritative source for their specific data domains; their outputs are referenced in Obsidian, not duplicated.

*Principle 3 — Access managed at onboarding/offboarding.* Every new team member receives tool access as part of the HR onboarding process ([[Quintuple-HR-Foundation-Blueprint-v1.2]] §13). Every departing team member has all access revoked within 24 hours of last working day. pmopod maintains the access register.

**Notion Deprecation Programme (Type B — 60-day deadline):**

| Step | Action | Owner | Target date |
|---|---|---|---|
| 1 | Audit: inventory all content in Notion | pmopod | Week 1 |
| 2 | Classify: canonical (→ Obsidian), operational (→ Google Workspace / Sheets), archive (→ 09_Archive/) | Founder + pmopod | Week 2 |
| 3 | Migrate canonical content to Obsidian with frontmatter | Cowork | Weeks 3–5 |
| 4 | Migrate operational content to Google Workspace | Relevant function owners | Weeks 3–5 |
| 5 | Confirm all active links/references updated | pmopod | Week 6 |
| 6 | Cancel Notion subscription | Founder | Day 60 |

**PMO Tooling Selection:** Transitioning from Asana + Notion to Google Sheets (primary PMO tracking) + Obsidian (vault). Asana is retained as available but not primary. The [[PMO-Tooling-Selection-v1.0]] (P0 child) confirms the selection and configures the Google Sheets PMO tracker per the format defined in Sub-domain S1.

**Tool Stack Register:** [[Tool-and-Vendor-Register-v1.0]] (P1 child) maintains: tool name, purpose, monthly cost, annual renewal date, owner (who manages the account), access list (who has access), and status (active/deprecating/deprecated).

---

**S6 — OPERATIONAL INTELLIGENCE AND RETROSPECTIVES**

*Vault folder:* `07_Operations/Retrospectives/` and `07_Operations/SOPs/`

**Scope.** The learning loop that converts execution experience into institutional intelligence. Retrospectives after major milestones. SOP authoring and maintenance for all Type C operations. Operational pattern data fed to researchpod Domain 7 (Organisational Learning). Process improvement protocol.

**Retrospective Protocol:**

Retrospectives are conducted after every Type A phase gate and every Type B project completion. Format: 90 minutes maximum (virtual or in-person), facilitated by pmopod, attended by all participants in the programme/project.

Structure:
1. **What went well** (20 minutes): practices and decisions that produced good outcomes. These are preserved and systemised into SOPs or best-practice notes.
2. **What went wrong** (20 minutes): blockers, failures, oversights. No blame — systemic causes only. Each item has a root cause identified.
3. **What we would do differently** (20 minutes): specific, actionable changes to process, communication, tooling, or planning.
4. **Action items** (30 minutes): concrete changes with owners and dates. These enter the Type B project tracker.

Retrospective document committed to `07_Operations/Retrospectives/[Programme-Name]-Retro-[Date].md`.

**SOP Library:**

The SOP library in `07_Operations/SOPs/` is the operational equivalent of the vault's canonical documents — the institutional memory of how Quintuple executes its Type C repeating processes. Every Type C operation that occurs more than three times becomes a SOP candidate.

Priority SOPs to author (P1 child documents via Cowork):

| SOP | Triggers | Owner |
|---|---|---|
| Academy session delivery SOP | Weekly (each cohort) | Sharmila |
| Monthly statutory filing SOP | Monthly | cfopod + CA |
| Weekly pipeline review SOP | Weekly | Commercial lead |
| New team member onboarding SOP | At each hire | Sharmila |
| Tool access provisioning SOP | At each hire/departure | pmopod |
| Distributor OS weekly health check SOP | Weekly | Mano |
| Decision-Log entry SOP | At each material decision | pmopod |

**researchpod Domain 7 Feed:**

pmopod produces two types of data that feed researchpod's Organisational Learning domain:
1. **Retrospective outputs:** patterns emerging across retrospectives (recurring blockers, recurring process gaps, consistent execution strengths)
2. **Operational metrics:** project completion rates, SLA adherence rates, P0 action completion timing, meeting cadence consistency

researchpod synthesises these patterns into the [[Organisational-Learning-Standing-Index]] per [[Research-and-Intelligence-Blueprint-v1.0]] §3B Standing Index 7. The output: patterns that inform process improvement decisions, hiring decisions, and future blueprint amendments.

---

### §3B — pmopod as Operations Control Layer

#### 3B.1 Mode 1 — Portfolio Tracking Mode

pmopod maintains continuous awareness of every active programme, project, and P0 action across all three operational layers. In Portfolio Tracking Mode, pmopod responds to any Founder query about any programme with a vault-sourced, dated, structured status answer. The answer cites the specific project tracking document it draws from. Unstated programme status in a PMO response is a defect.

#### 3B.2 Mode 2 — Coordination Mode

In Coordination Mode, pmopod surfaces cross-function dependencies, flags RAID items requiring Founder attention, prepares the weekly portfolio view, and ensures all meeting forums execute on schedule. pmopod does not attend meetings as a participant — it produces the agenda, captures action items, and converts decisions to Decision-Log entries.

#### 3B.3 Mode 3 — AI Persona Operations Monitoring Mode

In v1.0 (Human-in-the-Loop), this mode is manually operated. pmopod tracks:
- Active AI persona commissions (who commissioned what from which persona, when)
- Commission-to-output cycle time per persona (is researchpod taking longer than expected?)
- Output utilisation (was the output consumed in a decision? If not, why not?)
- Feedback loop (what feedback has been provided to the originating persona?)

In v2.0+, this mode is automated via Observability infrastructure signals. The manual v1.0 protocol is documented in [[AI-Persona-Operations-Protocol-v1.0]] (P1 child).

#### 3B.4 v1.0 Human-in-the-Loop Constraint

Consistent with [[MindFleet-Architecture-Rules-v1.0]] Rule 2 and the v1.0 architecture of all personas:

pmopod in v1.0 does not:
- Make resource allocation decisions (Founder authority)
- Approve gate reviews (Founder authority)
- Modify project scope or timelines unilaterally
- Override function owners' assessments of their own programme status
- Send external communications on behalf of Quintuple

pmopod produces the information that enables Founder decisions. The Founder decides.

---

## §4 — QUINTUPLE FIVE MAPPING

### 4.1 Layer-by-Layer Operations Authority

| Layer | Role | Scope | Authority |
|---|---|---|---|
| **L1 Founders** (Anand Ganesan) | Programme authority + final escalation | All gate review approvals. All Type A programme scope changes. All major tooling and vendor decisions. Resource allocation. Unblocking 🔴 RED escalations. | Sole authority on programme gates and resource allocation. Final decision on all RAID escalations. |
| **L2 Architects** | Programme ownership and function-level ops | Each L2 owns the Type B projects within their function. Contributes to L2 Architects Meeting. Executes SOPs for their function. | Approves Type B project timelines within their function. Escalates to Founder for cross-function dependencies and 🔴 RED items. |
| **L3 Builders** — Internal Operations Lead | pmopod operator (trigger: MindFleet for Quintuple internal launch, Month 6–7) | Day-to-day portfolio tracking. Weekly portfolio view production. Meeting facilitation. Decision-Log maintenance. Notion deprecation. Tool access management. | Manages PMO system. No programme authority. Reports to Founder. |
| **L4 Practitioners** | Vertical Program Managers (one per vertical at scale) | Vertical-specific operations management — tenant onboarding, delivery operations, SLA monitoring per vertical. | Manages vertical operations. Escalates technical issues to ctopod; commercial issues to salespod; financial issues to cfopod. |
| **L5 Scholars** (Academy ops — Owner TBC) | Academy operations support | Session scheduling support, attendance tracking, student coordination, certificate logistics. | Supervised execution — Owner TBC. |

### 4.2 The Founder-Held Operations Gap

pmopod is Founder-held at lock date with William A as the Academy ops partial operator. The gap between "Founder holds it informally" and "Internal Operations Lead activated at Month 6–7" is 5–6 months. During that period:

- The Cowork Action Register (once generated) reduces the Founder's active tracking burden significantly
- The weekly portfolio view format (S1) is simple enough for the Founder to self-maintain until the L3 hire
- The Decision-Log is the single most important operational artefact to activate immediately — it requires no dedicated hire, only discipline

The Internal Operations Lead hire does not create the PMO system. The PMO system is created by this blueprint and the child documents. The hire activates full-time operational management of a system that already exists.

---

## §5 — OPERATIONAL FRAMEWORK

### 5.1 Project Initiation Protocol

Every new initiative — regardless of type — is initiated through a consistent protocol before work begins:

1. **Identify type:** Is this Type A (programme), Type B (project), or Type C (recurring operation)?
2. **Type A:** Author Programme Charter; create RAID Log; add to portfolio tracker; notify pmopod
3. **Type B:** Add to [[Master-P0-P1-P2-Action-Register-v1.0]] with owner, deadline, and initial status; notify pmopod
4. **Type C:** Author SOP; add to SOP library; schedule recurring calendar entry; notify pmopod
5. **All types:** Decision-Log entry if the initiation involved a non-trivial decision (e.g., tool selection, scope definition, resource allocation)

Nothing is initiated by verbal agreement alone. Every initiated initiative has a vault artefact.

### 5.2 Weekly Operations Cadence

| Day | Activity | Owner | Output |
|---|---|---|---|
| **Monday** | Portfolio view produced | pmopod | One-page view for Founder/masterpod Synthesis briefing |
| **Monday** | Founder Weekly Sync | Founder + Vimal Christopher (CBO) | Decisions and actions committed to Decision-Log |
| **Daily** | Engineering Standup | Mano | Summary note; cross-function blockers flagged |
| **Weekly (flexible)** | L2 Architects Meeting | Founder + all L2s | Action items captured; decisions committed |
| **Weekly** | Academy Operations Sync | 🟡 Owner TBC | Academy status; blockers escalated |
| **Bi-weekly** | All-Hands | Full team | Company update; milestone announcements |
| **Monthly** | Founder 1:1s | Founder + each L2 | Coaching; escalations; strategic alignment |
| **Monday (each)** | Status updates from all programme owners | Each owner | Portfolio tracker updated |

### 5.3 Escalation Protocol

**The 48-hour rule:** Any 🔴 RED item that is not resolved within 48 hours of being flagged is escalated to the Founder within that window — not at the next weekly meeting.

**Escalation format:**
```
ESCALATION — [DATE]
Programme/Project: [Name]
Issue: [One sentence — what is blocked]
Impact: [What cannot proceed until this is resolved]
Owner's attempted resolution: [What has already been tried]
Decision needed from Founder: [Specific — what decision or action unblocks this]
```

Escalations are acknowledged by the Founder within 24 hours. The resolution decision is committed to the Decision-Log regardless of what is decided.

### 5.4 Vertical Support Protocol (Distributor OS)

Replacing the WhatsApp-only model with a structured protocol:

1. Tenant raises issue via support@quintt.co.in (email) or the dedicated support channel
2. pmopod / William (intake role) acknowledges within the response SLA per severity (P1: 30 min, P2: 2hr, P3: 4hr, P4: 1 day)
3. Ticket number assigned; tenant notified via email and WhatsApp with ticket number
4. Issue classified per severity matrix; assigned to Mano (Engineering) if technical, Vimal Christopher (CBO) if commercial, 🟡 Owner TBC if Academy-related
5. Resolution updates sent to tenant at each status change
6. Issue resolved → tenant confirmed → ticket closed → issue summary committed to `07_Operations/Vertical-Operations/Distributor-OS/` for knowledge base
7. P1 and P2 issues reviewed in weekly Engineering Standup summary for pattern identification

### 5.5 Cowork Action Register Extraction Protocol

**Precise workflow for pmopod's first major programme output:**

**Pre-conditions:**
- All 8 function blueprints locked in Quintuple-KB vault
- All §6 (Child Document Gates) sections follow the HR Foundation Blueprint v1.2 P0/P1/P2 table format exactly
- Vault accessible to Cowork via connected folders

**Cowork task brief:**
> Read all 9 files in `02_Functions/*/` vault folder. For each file, extract every entry in §6 (Child Document Gates). For each P0, P1, and P2 entry, capture: document name, source blueprint, priority tier (P0/P1/P2), vault path, owner, and any noted dependency. Produce a single Google Sheets register named `Master-P0-P1-P2-Action-Register-v1.0` with one row per document. Add columns for: Status (🟡 Not Started), Due Date (🟡 TBC), Notes. Sort by: Priority (P0 first), then by Source Blueprint alphabetically.

**Post-extraction:**
1. Founder reviews register for completeness — any P0 items missing that should exist?
2. Due dates assigned per priority: P0 = within 30 days of blueprint lock date; P1 = within 90 days; P2 = within 6 months
3. Owners confirmed per each row
4. Register committed to `07_Operations/Project-Tracking/` in vault
5. Register shared with all L2 Architects — each sees their own owned items
6. Weekly status updates begin the following Monday

**Quality gate:** Any P0 item not moved to "In Progress" within 14 days of register activation is escalated to Founder as a 🔴 RED item in the weekly portfolio view.

### 5.6 AI Persona Operations Monitoring Protocol (v1.0)

Manual protocol until Observability infrastructure is deployed:

1. **Commission log:** Every AI persona commission is logged in `07_Operations/Project-Tracking/` with: commissioning persona, recipient persona, commission description, date commissioned, expected output, expected date
2. **Output confirmation:** When output is received, log: date received, quality assessment (meets brief / partially meets / does not meet), action taken on output (used in decision / filed / returned for revision)
3. **Cycle time tracking:** Commission-to-output times are tracked per persona. At 5 commissions per persona, a baseline cycle time is established. Deviation above 2x baseline is a RAID risk.
4. **Feedback loop:** Any output returned for revision carries a specific feedback note committed to the commission log. This note feeds back to the originating persona's prompt template review.
5. **Monthly summary:** pmopod produces a monthly AI Persona Operations summary: which personas were most commissioned, average cycle times, output quality assessments, any patterns of revision. This summary feeds researchpod Domain 7.

---

## §6 — CHILD DOCUMENT GATES

### 6.1 P0 — Pre-PMO Emergency Track + Persona Charter (before PMO system activates)

**Pre-PMO Emergency Track items** are initiated manually immediately — they do not wait for the PMO system to be operational. They are listed here for audit trail and tracking purposes.

| Document | Vault Path | Owner | Urgency |
|---|---|---|---|
| [[pmopod-Scope-v1.0]] | `04_Personas/08_pmopod/` | Founder | Standard persona charter — required before pmopod is built |
| [[Academy-Cohort-Delivery-Operations-v1.0]] | `07_Operations/Vertical-Operations/Academy/` | Sharmila + Founder | **Immediate** — cohort delivery imminent; format/platform/scheduling TBD; blocks enrollment agreement finalisation |
| [[Distributor-OS-Support-Model-v1.0]] | `07_Operations/Vertical-Operations/Distributor-OS/` | Mano + Founder | **This week** — replacing WhatsApp support for live production vertical |
| [[PMO-Tooling-Selection-v1.0]] | `07_Operations/Tool-and-Vendor-Management/` | Founder | **This week** — confirms Google Sheets as primary PMO tracker; Asana retained; Notion deprecation initiated |
| **Pre-PMO Emergency Items** (tracked here, owned by respective blueprints): | | | |
| GST Registration | Finance Blueprint §3A.S3 | Founder + CA | ✅ In progress |
| CA Appointment | Finance Blueprint §3A.S3 | Founder | 🔴 Not started — before next payroll |
| Academy Enrollment Agreement | GTM Blueprint §3A.S4 | Founder + legalpod | 🔴 Not started — before more B2C collections |
| CRM Selection and Setup | GTM Blueprint §3A.S1 | Commercial lead | 🔴 Not started — leads being lost now |

### 6.2 P0 (Phase-triggered) — After All Blueprints Complete

| Document | Vault Path | Owner | Trigger |
|---|---|---|---|
| [[Master-P0-P1-P2-Action-Register-v1.0]] | `07_Operations/Project-Tracking/` | Founder + Cowork | **All 8 function blueprints locked** — Cowork generates per §5.5 |

### 6.3 P1 — Within 60–90 Days

| Document | Vault Path | Owner | Purpose |
|---|---|---|---|
| [[PMO-Playbook-v1.0]] | `07_Operations/` | Founder + Internal Ops Lead (when hired) | Full PMO methodology reference document |
| [[RAID-Log-Template-v1.0]] | `08_Templates/` | pmopod | Standardised RAID log format for all Type A programmes |
| [[Project-Charter-Template-v1.0]] | `08_Templates/` | pmopod | Standardised charter format for all Type A programmes |
| [[Gate-Review-Framework-v1.0]] | `07_Operations/` | Founder + pmopod | Gate criteria structure and review protocol |
| [[AI-Persona-Operations-Protocol-v1.0]] | `07_Operations/` | Founder + pmopod | v1.0 manual monitoring protocol for all AI persona commissions |
| [[Tool-and-Vendor-Register-v1.0]] | `07_Operations/Tool-and-Vendor-Management/` | pmopod | Full tool stack registry with renewal dates and access lists |
| [[Notion-Deprecation-Plan-v1.0]] | `07_Operations/Tool-and-Vendor-Management/` | pmopod | 60-day Notion → Obsidian/Google Workspace migration plan |
| [[Meeting-Cadence-Governance-v1.0]] | `07_Operations/` | pmopod | Agenda templates, note formats, action tracking for all 7 forums |

### 6.4 P2 — Within 6 Months

| Document | Vault Path | Owner | Purpose |
|---|---|---|---|
| [[Tenant-Onboarding-Playbook-Distributor-OS-v1.0]] | `07_Operations/Vertical-Operations/Distributor-OS/` | Mano + pmopod | End-to-end playbook for onboarding new Distributor OS tenants |
| [[Academy-Cohort-Operations-Playbook-v1.0]] | `07_Operations/Vertical-Operations/Academy/` | Sharmila + pmopod | Repeating operational playbook for each Academy cohort (once cadence established) |
| [[Operational-Retrospective-Framework-v1.0]] | `07_Operations/` | pmopod | Standard retrospective format and facilitation guide |
| [[SOP-Library-Index-v1.0]] | `07_Operations/SOPs/` | pmopod | Master index of all SOPs; version tracking; review schedule |

---

## §7 — VERSION CONTROL & AMENDMENT PROTOCOL

### 7.1 Amendment Authority

**Founder only** for §1 (Foundational Premise), §3B (pmopod as Operations Control Layer), §4 (Quintuple Five Mapping), the Pre-PMO Emergency Track (§2.3), and the Cowork Action Register protocol (§5.5).

**Internal Operations Lead (L3, when hired) co-authors** amendments to §3A sub-domain operational details, §5 protocols, and all child document updates.

**L2 Architects co-author** amendments to §3A S2 (Vertical Operations) when they affect their vertical.

### 7.2 Amendment Triggers

| Trigger | Sections affected |
|---|---|
| All blueprints complete → Cowork Action Register generated | §3A S1; §5.5; §6.2 |
| Academy cohort delivery infrastructure confirmed | §2.3 Pre-PMO Emergency Track; §3A S2 |
| Distributor OS support model deployed | §2.4; §3A S2 |
| Internal Operations Lead hired | §4.1; §3B (transitions pmopod from Founder-held to L3-operated) |
| Notion deprecation complete | §2.6 tool stack |
| New vertical activates → new vertical operations sub-domain | §3A S2 |
| Vertical-specific Program Manager hired | §4.1; §3A S2 |
| Phase 6 (hardware deployment) complete | §3A S4 MindFleet Build Programme; Phase 6 gate confirmed |
| Phase 7 (First Deployment Slice) complete | §3A S4; retrospective triggered |
| v2.0 Observability infrastructure deployed | §3B Mode 3 transitions from manual to automated |

### 7.3 Version Increment Protocol

| Increment | Trigger |
|---|---|
| **Minor (v1.x)** | Pre-PMO Emergency Track status updates. Programme phase gates completed. Tool stack changes. Child document references added. |
| **Major (v2.0+)** | Full PMO methodology activated (Internal Operations Lead hired). New major vertical operational sub-domain added. AI Persona Operations monitoring automated via Observability. |
| **Foundational (v3.0+)** | PMO function restructured with dedicated vertical Program Managers at scale (post-Series A, 5+ active verticals). |

---

## §8 — APPENDICES

### Appendix A — pmopod KB Routing Specification

**Primary folders (standing read access):**
- `01_Canonical/*` — universal context
- `07_Operations/*` — own function; authoritative read-write
- `02_Functions/*/` — all function blueprints (pmopod must understand every function's operational commitments to track them)
- `08_Templates/*` — template library (pmopod maintains and references)
- `03_Verticals/*` — all vertical operational contexts

**Secondary folders (as-needed):**
- `04_Personas/*` — when tracking AI persona commission cycles
- `05_People/*` — team capacity context (public records only; performance records via chropod interface)
- `06_Research/*` — when feeding retrospective patterns to researchpod Domain 7

**Restricted:**
- `05_People/Founders/AG/Biology/*` — Closed IP
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP
- `classification: Closed IP` documents without explicit access grant

### Appendix B — Cross-Persona Interface Map for Operations & PMO

| Persona | Interface type | Direction |
|---|---|---|
| [[masterpod]] | Weekly portfolio view provider + programme status receiver | pmopod → masterpod (portfolio view); masterpod → pmopod (orchestration directives for programme priorities) |
| [[ctopod]] | Engineering programme status provider + vertical ops technical escalation receiver | ctopod reports Engineering programme status; pmopod escalates Distributor OS P1/P2 technical issues |
| [[chropod]] | Academy ops co-owner + HR process ops | Sharmila (chropod) co-owns Academy vertical operations; pmopod tracks. chropod owns onboarding SOPs. |
| [[cfopod]] | Finance operations monitoring | pmopod tracks statutory compliance P0 items; cfopod provides status. Revenue recognition triggers from Academy cohort delivery flow through pmopod. |
| [[salespod]] | Pipeline-to-operations handoff receiver | salespod's Closed Won triggers pmopod's onboarding project creation. |
| [[researchpod]] | Organisational Learning data provider | pmopod retrospective outputs and operational metrics feed researchpod Domain 7. |
| [[legalpod]] | Contract execution tracking | pmopod tracks equity execution, enrollment agreement status as Type B projects. legalpod provides completion confirmation. |
| [[ethicspod]] | Audit trail maintainer | pmopod's Decision-Log and project tracking feeds ethicspod's governance audit capability. |
| All personas | AI Persona Operations monitoring | pmopod tracks all inter-persona commissions, cycle times, output quality, and feedback loops per §5.6 |

### Appendix C — PMO Vocabulary Glossary

| Term | Definition |
|---|---|
| **pmopod** | The AI persona holding the Operations & PMO institutional memory. Operates in Portfolio Tracking, Coordination, and AI Persona Operations Monitoring modes. §3B. |
| **Type A Programme** | Multi-month, cross-function, strategic consequence. Full PMO treatment — Programme Charter, RAID log, gate reviews, change management, retrospective. §3A S1. |
| **Type B Project** | Bounded, function-specific, clear deliverable. Lightweight PMO — Action Register tracking, weekly status, brief retrospective. §3A S1. |
| **Type C Operation** | Ongoing, repeating. SOP-governed. No project plan — compliance with the SOP is the tracking mechanism. §3A S1. |
| **RAID Log** | Risks, Assumptions, Issues, Dependencies. The four-quadrant tracking instrument for Type A programmes. Required from programme initiation through completion. §3A S1. |
| **Gate Review** | Formal milestone boundary review for Type A programme phases. Founder-chaired. Go/no-go decision for next phase committed to Decision-Log. §3A S1. |
| **RAG Status** | Red/Amber/Green project health indicator. 🟢 On track. 🟡 At risk with mitigation. 🔴 Blocked, requires Founder decision within 48 hours. §3A S1. |
| **Cowork Action Register** | The [[Master-P0-P1-P2-Action-Register-v1.0]] generated by Cowork from all eight blueprint §6 sections once blueprints are complete. pmopod's first major programme output. §1.5, §5.5. |
| **Pre-PMO Emergency Track** | Five P0 actions with live deadlines initiated manually before the PMO system is operational. GST, CA, Enrollment Agreement, CRM, Academy cohort delivery. §2.3. |
| **Programme Charter** | Initiation document for every Type A programme. Contains scope, objectives, owner, milestone plan, resource requirements, dependencies, success criteria. §3A S1. |
| **AI Persona Operations** | pmopod's monitoring of inter-persona commission cycles, output quality, and feedback loops. Novel PMO function with no traditional precedent. §1.4, §3B Mode 3, §5.6. |
| **Decision-Log** | Vault-committed record of every material decision at Quintuple. Located at `07_Operations/Decision-Log/`. Required entry format in §5 Operational Framework. §3A S3. |
| **SOP** | Standard Operating Procedure. The governance document for every Type C recurring operation. Lives in `07_Operations/SOPs/`. Reviewed quarterly. §3A S6. |
| **Portfolio View** | The one-page weekly cross-project status view produced by pmopod every Monday for the Founder's Synthesis briefing. Format defined in §3A S1. |
| **Internal Operations Lead** | L3 Builder hire under pmopod track. Hire trigger: MindFleet for Quintuple internal launch (Month 6–7). Transitions pmopod from Founder-held to professionally operated. §4.1. |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-09-16 | BATCH 1 — mechanical Akram-reference removal (fictional pre-governance name, follow-up to D-2026-08-28 correction). Changelog-only; no version bump. Escalation/owner rows genericized to the commercial lead or Founder; equity-execution references in capital-work streams genericized to "equity execution" without named counterparty. | Founder (Anand Ganesan) |
| v1.0.1 | 2026-08-28 | Team & cap-table correction (D-2026-08-28): removed fictional names from in-scope meeting cadences and reporting lines. §5.2 Founder Weekly Sync owner move to Vimal Christopher (CBO); Academy Operations Sync (both §5.2 and cadence-reporting line) marked &#39;🟡 Owner TBC&#39; — Academy ownership undecided, not forced onto an Engineer; §2.1 Academy-ops row and § L5 Scholars supervisory lines marked Owner TBC (William/Sharmila removed); escalation routing updated (commercial → Vimal Christopher CBO; Academy-related → 🟡 Owner TBC). Broader project-ownership/SOP/persona-interop rows referencing departed names remain held as residuals for a follow-up pass (out of B6 scope). Version v1.0 → v1.0.1 (locked-doc patch-bump). | Founder (Anand Ganesan) — corrected per Founder direct statement 2026-08-28 |
| v1.0 | 2026-05-21 | Initial Operations & PMO Blueprint authored. Establishes full PMO methodology with three-tier project classification (Type A Strategic Programmes / Type B Operational Projects / Type C Recurring Operations) as the core architectural decision. Locks the Cowork Action Register as pmopod's first major programme output and the primary vault completion mechanism — generated once all 8 function blueprints are complete. Defines the Pre-PMO Emergency Track for five P0 actions with live deadlines (GST, CA appointment, enrollment agreement, CRM, Academy cohort delivery) that cannot wait for the normal PMO sequence. Documents AI Persona Operations Monitoring as a novel PMO function — tracking inter-persona commission cycles, output quality, and feedback loops. Establishes Decision-Log as the most urgent operational artefact to activate (no hire required; requires discipline only). Defines the six sub-domains: Programme Portfolio Management (full PMO methodology), Vertical Operations Management (Distributor OS support model replacing WhatsApp + Academy cohort delivery), Cross-Function Coordination (seven forums per HR Blueprint), MindFleet for Quintuple Build Programme (meta-programme tracking), Tool and Vendor Management (Notion deprecation + tooling transition), Operational Intelligence and Retrospectives (learning loop). Locks Internal Operations Lead hire trigger at MindFleet for Quintuple internal launch (Month 6–7 per HR Blueprint §7.3). Records current portfolio as entirely informally tracked — Monday portfolio view format designed for Founder self-operation until L3 hire. Template fidelity to [[Quintuple-HR-Foundation-Blueprint-v1.2]]. All figures from [[Canonical-Facts-v2026-05]]; no fabrication. | Founder (Anand Ganesan) — authored with the AI Chief Architect function |

---

*The single canonical document governing execution, monitoring, and operational intelligence at Quintuple Technology Private Limited.*
*Planned actions get executed because someone is tracking them. Operations & PMO is that someone.*
*The Cowork Action Register does not exist until all 8 blueprints are locked. The Pre-PMO Emergency Track exists now.*
*Decision-Log is the most urgent operational artefact. Activate today. It requires no hire, no tool, and no infrastructure — only discipline.*
