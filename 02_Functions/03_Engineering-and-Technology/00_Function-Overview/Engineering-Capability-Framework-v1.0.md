---
title: Engineering Capability Framework v1.0
type: capability-framework
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-06-08
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - chropod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[Technical-Standards-and-Practices-v1.0.1]]"
  - "[[Build-Discipline-Framework-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/00_Function-Overview/Engineering-Capability-Framework-v1.0.md
tags: [engineering, capability-framework, ctopod, chropod, mentorship,
  onboarding, v1.0]
---

# Engineering Capability Framework v1.0

> Child document of [[Engineering-and-Technology-Blueprint-v1.0]] §3A Sub-Domain 7.
> Co-owned: ctopod (Engineering function) + [[chropod]] (People & Education function).
> Converts Sub-Domain 7 capability scope into operational structure: capability ladder,
> promotion gates, mentorship protocols, Academy catch-up programme, hire criteria,
> and onboarding model. Draft — complete content; awaiting Mano review before lock.

---

## §1 — SCOPE AND CONTEXT

### 1.1 Purpose

This document is the Engineering-track capability framework for Quintuple Technology Private Limited. It converts [[Engineering-and-Technology-Blueprint-v1.0]] §3A Sub-Domain 7 from a scope definition into operational structure.

It covers five areas:

1. **Engineering capability ladder** — L5.1 → L5.2 → L4 → L3 → L2 capability expectations specific to the ctopod track, including current-team mapping and layer-by-layer performance expectations
2. **Promotion gate criteria** — gate-determined transitions (no calendar-based promotions); every gate requires evidence, not elapsed time alone
3. **Mentorship protocols** — structured mentorship architecture for Mano → Hema (L3 → L5.2) and Mano → Hari (L3 → L5.1), with anti-pattern prohibitions
4. **Academy catch-up programme** — hours allocation, module priority order, and progress tracking per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §13
5. **Technical hire criteria and engineering onboarding** — what Quintuple is looking for at each layer and the first 30/60/90 days model for new engineering hires

### 1.2 Scope Boundary

This document is Engineering-track specific. It does **not**:

- Define the general Quintuple Five capability framework (per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §4)
- Own the HR policies governing employment terms, compensation, or disciplinary process (owned by chropod)
- Define the mentorship framework for non-Engineering functions (owned by chropod per the People & Education Blueprint)
- Override [[Quintuple-HR-Foundation-Blueprint-v1.2]] §12 (four-phase onboarding) or §13 (L&D framework) — this document authors Engineering-track specifics that sit **on top of** the chropod framework, not in replacement of it

On any conflict between this document and [[Quintuple-HR-Foundation-Blueprint-v1.2]], the HR Blueprint governs. On any conflict between this document and [[Engineering-and-Technology-Blueprint-v1.0]], the Engineering Blueprint governs.

**§1.2 is a live scope boundary.** When chropod's charter is locked (per [[Engineering-and-Technology-Blueprint-v1.0]] §7 amendment trigger 5), cross-reference this section against chropod's locked scope and resolve any overlap via amendment.

### 1.3 Co-Ownership and Amendment Authority

This document is co-owned by ctopod and chropod. Amendment authority is:

| Section | Authority |
|---|---|
| §1 (Scope and Context) | Founder only |
| §2 (Capability Ladder — expectations and gates) | Mano co-authors; Founder approves |
| §3 (Mentorship Framework) | Mano co-authors; Founder approves |
| §4 (Academy Programme) | chropod co-authors; Mano reviews engineering-specific content; Founder approves |
| §5 (Hire Criteria) | Mano co-authors; Founder approves |
| §6 (Onboarding Model) | Mano co-authors; Founder approves |
| §2.1 (Current Team) | Mano amends directly on layer change; Founder notified |

---

## §2 — ENGINEERING CAPABILITY LADDER

The Engineering capability ladder maps to the Quintuple Five per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §4. Three layers are active at lock date (L5.1, L5.2, L3); two are vacant (L4, L2).

### 2.1 Current Engineering Team

| Name | Designation | Layer | Reports To | Status |
|---|---|---|---|---|
| Manoprathaban S | Engineering Architect | L3 Builder | Founder | Active — owns the full engineering function |
| Hemalatha T | Junior Engineer | L5.2 Scholar (Confirmed) | Mano | Active — Distributor OS + Academy Platform |
| Hariharan Rajesh | Engineering Intern → Junior Engineer | L5.1 Scholar (Probation) | Mano | Probation — in transition; L5.1 → L5.2 gate in progress |

For full employment terms, notice periods, and mandate detail see [[Engineering-and-Technology-Blueprint-v1.0]] §2.1. This table tracks capability layer status only; HR data lives in `05_People/`.

**Amendment trigger:** Any layer transition (promotion, new hire) updates this table immediately. Mano amends; Founder is notified.

### 2.2 Capability Expectations Per Layer

#### L5.1 — Scholar (Probation)
**Tenure:** 3–6 months. Transition to L5.2 gated on gate criteria
in §2.3.
| Dimension | Expectation |
|---|---|
| Platform understanding | Can describe the 8-Layer Architecture at a high level. Understands where their work sits in the platform. |
| Code contribution | Ships small, well-scoped tasks under close supervision. Code reviewed by Mano before merge. |
| Standards adherence | Follows [[Technical-Standards-and-Practices-v1.0.1]] without prompting. |
| Communication | Weekly written update to Mano. Asks questions before attempting unclear tasks. |
| Academy | Enrolled and actively progressing on Academy catch-up curriculum. |

#### L5.2 — Scholar (Confirmed)
**Tenure:** 6–24 months typical. Transition to L4 gated on gate
criteria in §2.3.
| Dimension | Expectation |
|---|---|
| Platform understanding | Demonstrates working knowledge of at least two platform layers. Can navigate the codebase independently. |
| Code contribution | Ships medium-complexity features with light supervision. Owns a defined sub-domain or component. |
| Standards adherence | Demonstrates [[Technical-Standards-and-Practices-v1.0.1]] consistently across all contributions. |
| Build discipline | Internalised [[Build-Discipline-Framework-v1.0]]. No supervision required for process adherence. |
| Mentorship | Begins informal knowledge-sharing with L5.1 peers. |
| Academy | Academy catch-up curriculum substantially complete. |

#### L4 — Practitioner (Vacant at lock date)
**Activation trigger:** 10 paying clients OR first senior engineer
hire, whichever comes first (per Engineering Blueprint §4.1).
| Dimension | Expectation |
|---|---|
| Platform mastery | Owns a feature end-to-end. Deep competence in at least one technical discipline: AI/ML infrastructure, distributed systems, platform engineering, or observability. |
| Architecture contribution | Can propose and document architectural decisions at sub-domain scope. ADR authoring capability. |
| Mentorship | Active structured mentor to L5 engineers. Owns L5 progress tracking in their sub-domain. |
| Cross-domain | Demonstrated competence across at least two technical disciplines. |
| Standards | Contributes to standards evolution — not just adherence. |

#### L3 — Builder (Manoprathaban S)
| Dimension | Expectation |
|---|---|
| Function ownership | Runs the engineering function end-to-end. Build coordination, architectural guidance, team mentorship. |
| Platform architecture | Architects at function scope. Translates blueprint doctrine into build specifications. |
| Team leadership | Manages a small team (currently Hema + Hari). Sets direction; does not micromanage. |
| Founder interface | Regular structured reporting to Founder. Flags risks early. |
| Cross-discipline | Competence across AI/ML, infrastructure, governance layer, and observability at minimum. |

#### L2 — Architect (Vacant — post-Series A trajectory)
| Dimension | Expectation |
|---|---|
| Function strategy | Designs at vertical/function scope. Sets architectural standards for the platform. |
| Hiring authority | Engineering hiring authority up to L4 (with Founder budget approval). |
| P&L accountability | Build velocity and platform reliability accountability. |
| Founder partnership | Engages directly with Founder on engineering strategy and capital allocation. |

### 2.3 Promotion Gate Criteria

Promotion at Quintuple is gate-determined. A layer transition
requires all gates to be cleared — no exceptions, no
calendar-based promotions.

#### Gate: L5.1 → L5.2
| Gate | Evidence Required |
|---|---|
| G1 — Probation period | Minimum 3 months at L5.1 |
| G2 — Platform comprehension | Written explanation of the 8-Layer Architecture and where their contributions sit within it. Assessed by Mano. |
| G3 — Code quality | Three merged contributions with no post-merge defects attributed to their code over a 30-day window. |
| G4 — Standards adherence | Zero standards violations in final 30 days of L5.1 period (per [[Technical-Standards-and-Practices-v1.0.1]] audit). |
| G5 — Academy progress | Minimum 40% of Academy catch-up curriculum complete. |
| G6 — Founder ratification | Mano recommends; Founder ratifies. No self-promotion. |

#### Gate: L5.2 → L4
| Gate | Evidence Required |
|---|---|
| G1 — Tenure | Minimum 12 months at L5.2 |
| G2 — Platform depth | Demonstrated working ownership of at least two platform layers over 60 consecutive days. Assessed by Mano + Founder review. |
| G3 — Capstone contribution | One capstone-grade contribution: a feature or system component that Mano judges as production-ready without further supervision. Documented in the Engineering Decision Log. |
| G4 — Build discipline | Zero build discipline violations over the final 60 days. |
| G5 — Academy completion | Academy catch-up curriculum 100% complete. |
| G6 — Mentor readiness | Has actively supported at least one L5.1 peer's development. Mano assessment. |
| G7 — Activation trigger | Organisational trigger met: 10 paying clients OR first senior hire. Founder confirms. |
| G8 — Founder ratification | Mano recommends; Founder ratifies. Board informed. |

#### Gate: L3 → L2
| Gate | Evidence Required |
|---|---|
| G1 — Function ownership | 18+ months owning the engineering function end-to-end. |
| G2 — Platform architecture | Has authored and locked at least 3 ADRs at function scope. |
| G3 — Team scale | Engineering team has reached 4+ ICs under their leadership. |
| G4 — Series A readiness | Engineering function is audit-ready at Series A standard. |
| G5 — Founder ratification | Founder and board ratify. New employment terms negotiated. |

---

## §3 — MENTORSHIP FRAMEWORK (CURRENT TEAM)

### 3.1 Mano → Hema (L3 → L5.2)
**Structure:** Weekly 1:1, 45 minutes. Agenda owned by Hema;
reviewed by Mano before each session.

**Session structure:**
1. Hema presents work completed since last session (15 min)
2. Mano feedback — technical quality, standards, platform
   understanding (15 min)
3. Next week's focus agreed and documented (10 min)
4. Open questions / blockers (5 min)

**Mano's responsibilities:**
- Code review within 48 hours of PR submission
- Monthly capability assessment against §2.2 L5.2 expectations
- L5.2 → L4 gate readiness tracking (gate dashboard in
  07_Operations/ — to be created by pmopod)
- Written quarterly assessment submitted to Founder

**Documentation:** Every session outcome logged in
`05_People/Mentorship-Logs/Hema-Mentorship-Log.md`
(to be created by chropod on this framework's lock).

### 3.2 Mano → Hari (L3 → L5.1)
**Structure:** Weekly 1:1, 30 minutes (shorter — L5.1 tasks are
more tightly scoped). Agenda set by Mano.

**Session structure:**
1. Mano reviews Hari's task completion and quality (10 min)
2. Standards and platform comprehension check — one question
   per session from the L5.1 → L5.2 gate criteria (10 min)
3. Next week's tasks assigned and scoped (10 min)

**Mano's responsibilities:**
- Daily check-in on task progress (async, not meeting)
- Code review within 24 hours (tighter SLA than Hema — L5.1
  needs faster feedback loops)
- L5.1 → L5.2 gate readiness tracking
- Written monthly assessment to Founder during L5.1 period

**Documentation:** `05_People/Mentorship-Logs/Hari-Mentorship-Log.md`
(to be created by chropod on this framework's lock).

### 3.3 Mentorship Anti-Patterns (Explicit Prohibitions)
These patterns are explicitly prohibited:

| Anti-Pattern | Why It Fails |
|---|---|
| Informal ad-hoc mentorship | No documentation, no gate tracking, no accountability |
| Mentorship by task assignment only | Task completion ≠ capability development |
| Skipping sessions when build velocity is high | Build velocity pressure is when mentorship discipline matters most |
| Mano doing the work instead of coaching | Creates dependency, not capability |
| No written assessment | Gate promotion becomes subjective and contested |

---

## §4 — ACADEMY CATCH-UP PROGRAMME

Per [[Engineering-and-Technology-Blueprint-v1.0]] §3A Sub-Domain 7
and [[Quintuple-HR-Foundation-Blueprint-v1.2]] §13, the engineering
team has mandatory Academy catch-up hours. This section converts
those hours into a structured programme.

### 4.1 Hours Allocation
| Engineer | Layer | Hours | Pacing |
|---|---|---|---|
| Manoprathaban S | L3 | 60–80 hours | Mid-career pacing — depth over breadth. Focus on governance-first AI architecture modules. |
| Hemalatha T | L5.2 | 75–100 hours | Standard pacing — complete all Foundation modules before specialising. |
| Hariharan Rajesh | L5.1 | 75–100 hours | Intensive front-loaded — complete Foundation modules in first 60 days. Academy completion is a gate criterion for L5.1 → L5.2. |

### 4.2 Module Priority Order (Engineering Track)

1. MindFleet Architecture and I=MC² framework (mandatory first —
   platform context before any technical module)
2. Governance-First AI Operating System principles
3. 8-Layer Architecture deep dive
4. AI Infrastructure and Local LLM Deployment
5. Observability and Audit Infrastructure
6. Vertical Intelligence and Domain Adaptation

Mano: modules 1, 2, 3 at depth; 4 and 5 as architecture review
(he is the practitioner — the Academy modules are institutional
alignment, not new learning).

Hema and Hari: all six modules in order.

### 4.3 Tracking
Academy progress tracked in
`05_People/Academy-Catch-Up/Engineering-Track-Progress.md`
(to be created by chropod + Sharmila on this framework's lock).
Weekly progress check: Mano confirms hours logged at the
Monday engineering standup. Founder reviews monthly.

---

## §5 — TECHNICAL HIRE CRITERIA

### 5.1 Hiring Philosophy
Quintuple does not hire for vertical experience. It hires for
platform craft and governance-first mindset. A hire who has
built three B2B SaaS products but cannot reason about audit
trails and AI governance is the wrong hire at any layer.

The three non-negotiables at every layer:

| Non-Negotiable | What It Means in Practice |
|---|---|
| Platform thinking | Can reason about a shared-core architecture — what changes at the core vs what is configured per vertical |
| Governance-first instinct | Thinks about audit, traceability, and failure modes before thinking about features |
| Compounding discipline | Code, documentation, and architectural decisions that compound in value — not one-shot solutions that create future debt |

### 5.2 Hire Criteria Per Layer

#### L5 Scholar Hire Criteria
| Criterion | Standard |
|---|---|
| Code literacy | Can read and navigate an unfamiliar codebase. Writes readable code. |
| Learning velocity | Demonstrates rapid uptake in structured learning environments. Academy performance is a signal here. |
| Communication | Clear written communication. Can describe what they built and why. |
| Governance instinct | Basic — understands why audit trails exist; does not actively resist documentation. |
| Stack familiarity | Python and/or TypeScript preferred. Not a hard requirement — learning velocity matters more. |

#### L4 Practitioner Hire Criteria
| Criterion | Standard |
|---|---|
| Domain depth | Deep expertise in at least one: AI/ML infrastructure, distributed systems, platform engineering, observability. |
| ADR capability | Has authored or contributed to architectural decision records. Evidence required. |
| Governance fluency | Has built systems with audit, traceability, or compliance requirements. Understands the engineering cost of retrofitting governance. |
| Mentorship track record | Has formally mentored junior engineers. References confirming this. |
| Platform experience | Has worked on a shared-core or multi-tenant platform. Not mandatory but strongly preferred. |

#### L3 Builder Hire Criteria
*(Only relevant if Mano departs — succession scenario)*

| Criterion | Standard |
|---|---|
| Function ownership | Has owned an engineering function end-to-end — team, architecture, delivery. |
| AI infrastructure | Has built and deployed local or hybrid LLM infrastructure in production. |
| Platform architecture | Has designed a multi-tenant or shared-core platform architecture. |
| Founder-partnership calibre | Can work directly with a founder — ambiguity tolerance, strategic thinking, independent judgment. |
| Governance-first track record | Has shipped systems with governance, audit, or regulatory compliance as first-class requirements. |

### 5.3 Hire Process Integration

The hire criteria above integrate with chropod's hiring process
per [[Quintuple-HR-Foundation-Blueprint-v1.2]] §7. ctopod conducts
the technical assessment panel; chropod owns the process wrapper.

Technical assessment at each layer:
- **L5:** 90-minute pair programming session on a scoped problem
  in the Quintuple stack. Mano assesses.
- **L4:** 3-hour take-home architecture exercise + 60-minute
  debrief with Mano + Founder.
- **L3:** Portfolio review + 2-hour architecture deep-dive with
  Founder.

---

## §6 — ENGINEERING ONBOARDING MODEL

### 6.1 Integration With HR Blueprint §12
[[Quintuple-HR-Foundation-Blueprint-v1.2]] §12 defines the
four-phase onboarding model:
- Phase 1: Orientation (Week 1)
- Phase 2: Supervised execution (Weeks 2–4)
- Phase 3: Independent contribution (Month 2–3)
- Phase 4: Full integration (Month 3+)

This section adds the engineering-track specifics to each phase.
The HR phase model is the container; this is the engineering
content inside it.

### 6.2 Engineering Onboarding — Phase Detail

#### Phase 1 — Orientation (Week 1)
| Day | Engineering Activity |
|---|---|
| Day 1 | Vault access provisioned. Read [[Engineering-and-Technology-Blueprint-v1.0]] and [[Platform-Architecture-ADR-v1.0]] in full. No coding. |
| Day 2 | Read [[Technical-Standards-and-Practices-v1.0.1]] and [[Build-Discipline-Framework-v1.0]] in full. Confirm understanding in writing to Mano. |
| Day 3 | Codebase walkthrough with Mano (3 hours). No writing code — only reading and asking questions. |
| Day 4 | Begin Academy catch-up Module 1 (MindFleet Architecture). No coding. |
| Day 5 | First weekly 1:1 with Mano. Confirm: platform understanding baseline, first task scoping, questions from the week. |

#### Phase 2 — Supervised Execution (Weeks 2–4)
- All work reviewed before merge — no independent merges
- Task scope: maximum 4-hour tasks; no open-ended assignments
- Daily async check-in with Mano
- Academy catch-up continues: minimum 5 hours per week
- Standards adherence monitored daily

#### Phase 3 — Independent Contribution (Month 2–3)
- Light supervision: PR review within 48 hours (not before merge)
- Task scope expands to multi-day features
- Academy catch-up: minimum 3 hours per week
- L5.1 → L5.2 gate assessment begins at end of Month 3
  (for L5.1 hires)

#### Phase 4 — Full Integration (Month 3+)
- Standard engineering workflow applies
- Mentorship cadence per §3
- Academy catch-up programme continues per §4

### 6.3 Onboarding Checklist

Cowork-executable checklist for each new engineering hire:
- [ ] Vault access provisioned (read access to all canonical
  folders)
- [ ] [[Engineering-and-Technology-Blueprint-v1.0]] read confirmed
  (written acknowledgement)
- [ ] [[Technical-Standards-and-Practices-v1.0.1]] read confirmed
- [ ] [[Build-Discipline-Framework-v1.0]] read confirmed
- [ ] [[Platform-Architecture-ADR-v1.0]] read confirmed
- [ ] Development environment setup per Technical Standards §3
- [ ] First task assigned and scoped by Mano
- [ ] Academy catch-up enrolment confirmed
- [ ] Mentorship log created in 05_People/
- [ ] First weekly 1:1 scheduled

---

## §7 — AMENDMENT TRIGGERS

This document is amended when:

1. **Team layer changes** — any engineer promoted (gate cleared)
   or new hire joins. §2.1 current-team section updated.
2. **Gate criteria revision** — Founder and Mano agree a gate
   criterion is too weak or too strict based on evidence.
   Amendment logged with reasoning.
3. **Academy curriculum update** — Module list in §4.2 updated
   when Academy curriculum changes.
4. **L4 activation** — When the L4 activation trigger fires,
   §2.2 L4 section updated from "Vacant" to the hire's name
   and layer confirmation date.
5. **chropod charter lock** — When chropod's charter is locked,
   cross-reference §1.2 scope boundary against chropod's locked
   scope. If there is overlap, resolve via amendment with both
   persona owners.

---

## §8 — VERSION CONTROL

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-08 | Locked — Founder governance review complete. Option A: Mano co-owner review carried as amendment trigger per §7 criterion 5 (chropod charter lock cross-reference review also pending). No structural changes from draft. Engineering P1 function complete. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-08 | Initial Engineering Capability Framework authored. Establishes capability ladder (L5.1→L5.2→L4→L3→L2), promotion gate criteria, Mano→Hema and Mano→Hari mentorship protocols, Academy catch-up programme, technical hire criteria per layer, engineering onboarding model (30/60/90 days). Co-owned ctopod + chropod. | Anand Ganesan (Founder & MD) via Cowork |

---

*End of Engineering-Capability-Framework-v1.0*
