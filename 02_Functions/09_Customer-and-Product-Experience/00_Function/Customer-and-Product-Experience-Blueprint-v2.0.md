---
title: "Customer and Product Experience Blueprint v2.0"
type: function-blueprint
status: draft
version: v2.0
canon_version: v2.0
last_updated: 2026-12-26
review_cycle: 180d
review_owner: Founder
last_reviewed: 2026-12-26
review_triggers: [vertical-activation, first-customer, agent-change, incident]
owner: Anand Ganesan (Founder & MD)
function: 09_Customer-and-Product-Experience
classification: Hybrid IP
access: full-read-all-team
persona_routing: [supportpod, designpod, masterpod, cmopod]
related:
  - "[[service-operations-model-v1.0]]"
  - "[[orbi-support-envelope-v1.0]]"
  - "[[human-review-and-qa-loop-v1.0]]"
  - "[[Function-and-Persona-Map-v1.0]]"
cadence: "reviewed half-yearly, and on any incident or vertical activation"
measure: "human-review overturn rate, and issues closed with the customer told"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/00_Function/Customer-and-Product-Experience-Blueprint-v2.0.md"
tags: [function-blueprint, cx, support, voc, academy]
---

# Customer and Product Experience Blueprint v2.0

**This function is the parent. Orbi is its first child.**

Support at Quintuple is not a team that answers tickets — it is a **system that answers, with humans checking it.** Orbi handles Academy end to end; the team reviews what Orbi decided. The function's job is to define the envelope any such agent operates inside, so that the second vertical inherits a standard instead of inventing one.

The version this replaces was built around Thaarai running CX for a Distributor OS tenant with 234 shops. That tenant never existed, and the persona was a speculation. What survives is the two-persona architecture and the observation that a company with no feedback infrastructure cannot claim to know its customer.

> **Supersedes** `Customer-and-Product-Experience-Blueprint-v1.0` (locked, May 2026).

---

## Operating Card

| | |
|---|---|
| **Owner** | Founder |
| **Trigger** | Half-yearly review, any vertical activation, any Sev1, or a change to the agent envelope |
| **Inputs** | Metrics table, incidents, VoC themes, review findings |
| **Output** | This blueprint and any change to the document set |
| **Cadence** | 180 days, or on trigger |
| **Measure** | Overturn rate falling; closed loop at 100% |

## §1 — Mandate

**09 exists so that a customer's experience is designed, measured and answered — never inferred.**

**The measure is two numbers:** the **human-review overturn rate** (how often a human reverses what the agent decided — this is the agent's defect rate), and **issues closed with the customer told** (the closed loop, not the ticket count).

**The state today:** no customer has paid. Orbi is architected and not yet serving. Which means this function's first job is not to run support — it is to make the system ready to be judged the day the first learner arrives.

## §2 — The shape: AI executes, humans assure

| Layer | Who | What it does |
|---|---|---|
| **Conversation** | **Orbi** (Academy) | Handles the request end to end: payments, invitations, access, continuity, escalation |
| **Review** | **The team** | Samples decisions, judges them against a rubric, records the outcome |
| **Envelope** | **This function** | Defines SLAs, escalation triggers, severity, taxonomy, metrics — for *any* vertical's agent |
| **Product** | **03 / Academy** | Owns each agent's charter, personality and capabilities |

**2.1 Why the parent/child structure matters.** Orbi solves Academy. It does not solve Campus, MindFleet tenancy, or a second vertical's support. If the standards live inside Orbi, every future agent starts from nothing. **The standards live here; each agent implements them.**

**2.2 What 09 does not own.** It does not write Orbi's personality or authority — that is Academy's charter. It does not fix product defects — that is Engineering. It does not set prices or policy — 06 and 08 do.

## §3 — The seven systems

Every one of these exists in a mature CX organisation. A small company usually has none and calls it "support".

| # | System | Document |
|---|---|---|
| 1 | **Service operations** — channels, severity P1–P4, SLAs, escalation matrix | [[service-operations-model-v1.0]] |
| 2 | **The agent envelope** — what an agent may decide, when it must escalate | [[orbi-support-envelope-v1.0]] |
| 3 | **Human review and QA** — sampling, rubric, overturn, feedback | [[human-review-and-qa-loop-v1.0]] |
| 4 | **Incident management** — Sev definitions, comms, blameless RCA | [[incident-and-rca-runbook-v1.0]] |
| 5 | **Issue taxonomy** — the ontology that makes trends measurable | [[issue-taxonomy-v1.0]] |
| 6 | **Voice of Customer** — conversation mining to themes to decisions | [[voice-of-customer-loop-v1.0]] |
| 7 | **Metrics** — defined, instrumented, reviewed monthly | [[metrics-instrument-v1.0]] |

**Two supporting standards that the seven systems cannot run without:**

| # | Standard | Document |
|---|---|---|
| 8 | **Product experience** — journey, WCAG 2.2 AA, usability cadence, content | [[product-experience-standard-v1.0]] |
| 9 | **Knowledge and self-service** — the KB that makes Orbi correct | [[knowledge-and-self-service-standard-v1.0]] |

**Plus brand and experience standards**, which sit in `Brand-Design/`: what the company looks and sounds like when a customer meets it.

## §4 — Scope boundary

| Owns | Advises | Does not own |
|---|---|---|
| Service standards, SLAs, severity, escalation | Product design decisions | **Product design** — moved to 03 Engineering (designpod): design system, components, UI |
| The agent envelope and review loop | Accessibility bar per release | The agent's charter (Academy) |
| Incident management and RCA | Content design | Refund and privacy policy (08) |
| VoC and metrics | Journey definition | Marketing and demand generation (06) |
| Brand expression — colour, voice, visual identity | | Trademark and licensing (08) |
| Customer-facing content standards | | The platform's architecture (03) |

**4.1 The design split, decided 26 December 2026.** Product design belongs with Engineering, because it ships with the build. **Experience standards** — journeys, service design, content, the accessibility bar — belong here, because they are judgments about the customer rather than about the code. Brand expression stays here; canon defines what the names mean; 08 owns the rights.

## §5 — Measures

| Measure | What good looks like |
|---|---|
| **Human-review overturn rate** | Falling month on month. This is the agent's defect rate and the single most useful number in the function |
| **Containment** | Orbi resolves without escalation — rising, but never chased at the cost of correctness |
| **Closed loop** | Every detractor contacted within 48 hours; every theme reaches a decision |
| **SLA attainment** | P1 acknowledged within 1 hour, always |
| **Reopened rate** | Low — a reopened ticket is a resolution that was not one |

**Anti-measures:** tickets handled, conversations had, messages sent. Volume is what an agent is for; it says nothing about whether anyone was helped.

## §6 — Refusals

1. **Does not let an agent make a policy decision.** Refunds, liability, data access beyond the defined envelope: escalate.
2. **Does not claim a resolution the customer did not confirm.**
3. **Does not measure only what is easy.** Containment without overturn rate is a vanity metric.
4. **Does not run support on a channel nobody monitors.**
5. **Does not let an incident go unlogged** because it was fixed before anyone noticed.
6. **Does not design what Engineering ships.** The design system lives with the build.
7. **Does not publish a satisfaction number** from a sample too small to mean anything.

## §7 — Triggers that change this function

| Trigger | What opens |
|---|---|
| **First paying learner** | Metrics instrument goes live; review sampling begins |
| **First institutional contract** | Institutional client care: health score, QBR, renewal-risk signals |
| **Second vertical** | A second agent inherits this envelope; the function proves it is reusable |
| **First tenant** | Tenant-facing operations persona — the reserved Thaarai role, in `10_Client-Engagements` |
| **First Sev1** | RCA discipline tested; the runbook earns or loses credibility |

## §8 — Document set

| Document | Purpose | State |
|---|---|---|
| This blueprint | Mandate, shape, boundary, measures, refusals | v2.0 — awaiting approval |
| [[start-here|START-HERE]] | Orientation | v1.0 — awaiting approval |
| [[service-operations-model-v1.0]] | Channels, severity, SLAs, escalation | v1.0 |
| [[orbi-support-envelope-v1.0]] | Agent authority and escalation triggers | v1.0 |
| [[human-review-and-qa-loop-v1.0]] | Sampling, rubric, overturn, feedback | v1.0 |
| [[incident-and-rca-runbook-v1.0]] | Sev definitions, comms, RCA | v1.0 |
| [[issue-taxonomy-v1.0]] | The categories that make trends real | v1.0 |
| [[voice-of-customer-loop-v1.0]] | Conversation to decision | v1.0 |
| [[metrics-instrument-v1.0]] | Definitions and the monthly table | v1.0 |
| [[product-experience-standard-v1.0]] | Journey, accessibility, usability, content | v1.0 |
| [[knowledge-and-self-service-standard-v1.0]] | KB governance, macros, freshness | v1.0 |
| [[tooling-decision-record-v1.0]] | Buy nothing until a trigger fires | v1.0 |
| `Brand-Design/` | Colour, voice, visual identity | Existing |

## Change log

| Version | Date | Change |
|---|---|---|
| v2.0 | 2026-12-26 | Reauthored: AI-executes-human-assures shape, parent/child relationship to Orbi, product design moved to 03, Thaarai retired. Thaarai-era Distributor OS premises removed. Seven systems defined as separate documents. |
| v1.0 | 2026-05-21 | Original: supportpod and designpod, two products, Distributor OS CX via Thaarai. |
