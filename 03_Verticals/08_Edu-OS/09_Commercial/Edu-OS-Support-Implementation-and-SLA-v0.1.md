---
title: "Edu OS — Support, Implementation & SLA (R48)"
type: vertical-kb
status: living
version: v0.2
last_updated: 2026-07-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [masterpod, chropod]
related:
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-Sales-Motion-and-Proof-Ladder-v0.1]]"
  - "[[Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1]]"
  - "[[Edu-OS-GTM-and-Procurement-Pathway-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/09_Commercial/Edu-OS-Support-Implementation-and-SLA-v0.1.md
tags: [edu-os, commercial, support, implementation, sla, incident-response, continuity, bus-factor, onboarding, stage-4, r48]
---

# Edu OS — Support, Implementation & SLA (R48)

## §0 — Placement & Authority

R48 is a Track-09 authoritative artifact. It consumes R47 (the sales motion whose "implement today"
promise it must make keepable) and D13 (bus-factor: continuity as a system property, and its named
residual gap — contractual continuity). It originates the support, implementation, and SLA model
that R53 (proposal) cites and that answers the continuity objection R47 §6 raises. **Register A;
not externally citable.**

## §1 — Executive Summary

1. **This document answers the one objection the architecture cannot answer by itself.** D13
   established that knowledge continuity is a property of the system — the governed vault plus the
   gated operating model — not of any person. But it named a residual gap: *contractual*
   continuity — the SLA organisation and incident-response that a government contract requires. R48
   closes that gap.
2. **Bus-factor is answered by making continuity contractual, not by adding headcount.** The
   knowledge is already system-resident (D13). What R48 adds is the *contractual wrapper*: named
   incident-response, defined SLA, escalation paths that function independent of any single person's
   availability. The answer to "you're one founder" is not "we hired ten people" — it is "the
   system remembers, and the contract binds a response."
3. **Government-grade SLA, aligned to DPDP.** Uptime, response times, and — load-bearing — data-
   incident notification aligned to the DPDP 72-hour obligation (ADR-P006 D4.2). In a system serving
   minors' data, the incident-response SLA is not a service nicety; it is a compliance instrument.
4. **The implementation model makes "implement today" (R47 §3) keepable at 100 schools, not one.**
   Institution onboarding, teacher training (the five-stakeholder map's teacher link, R46 §4), and
   the from-zero DD-true rebuild as the deployment guarantee. "Today" for one school is an
   engineering fact; "today" for a district is an implementation model.
5. **Honest current-state, because the buyer's advisor will check.** The SLA organisation does not
   fully exist yet — it is one founder plus a gated agent operating model. R48 authors the *model*
   and names the org build-out as a funded milestone (capital-buys-speed, R44 §7), not a present
   fact. Claiming a 24/7 NOC we do not have is exactly the overselling R47 §5 forbids.

## §2 — The Continuity Model (answering the bus-factor, D13)

D13's structure, made contractual:

| Layer | What provides continuity | Contractual expression |
|---|---|---|
| **Knowledge** | The governed vault (SSoT) + Code-as-SSoT (the c11 contracts) — every design decision, its reasoning, and its provenance are system-resident, not in a founder's head | A fresh engineer can clone the repos + vault and reconstruct the full system (the DD-true rebuild proves this) |
| **Operating** | The gated agent model (Vault Agent, Codify Agent under assert-gated discipline) — the *method* of change is systematized, not personal | Documented operating protocols; any qualified operator can run them |
| **Incident** | Named incident-response roles + escalation, with defined response times | The SLA (§4) — the contractual binding of a response, independent of who is awake |
| **Organisational** | Team build-out on the milestone-anchored hiring plan (funded, R44 §7) | Named roles filled as revenue funds them; the org is a plan with a trigger, stated honestly as such |

**The core claim, defensible under DD:** *"One founder built this" is a statement about the past.
"The system continues without any one person" is a statement about the architecture — and it is
provable: the vault is complete, the rebuild is replayable, the operating model is gated and
documented. Continuity is designed in, not staffed in.* This is the honest, strong answer — and it
is stronger than a headcount claim, because a headcount can also leave.

## §3 — Implementation Model (making "today" real at scale)

R47 §3 sells "implement today." R48 authors what that requires at scale:

**Onboarding an institution:**
1. **Provisioning** — the institution is created as a tenant via the ADR-P005 rostering chokepoint;
   students are institution-rostered, never self-onboarding (the product model). Days, not weeks.
2. **Corpus certification** — the institution's syllabus/lessons are authored to the SPEC-P003
   template and certified into the governed corpus (COSINE_FLOOR = 0.74 governance constant).
3. **Teacher training** — the load-bearing human step. The five-stakeholder map (R46 §4) makes
   teacher adoption the pilot's survival condition; §5 below authors the training model.
4. **Go-live** — the governed tutor teaches; the escalation surface routes hard cases to teachers;
   the compliance rendering is live for the institution.

**Scale multiplier:** onboarding is architecturally ≈₹0 marginal (D6), but *implementation labour*
(teacher training, corpus certification) is real and per-institution. This is a genuine cost of
scale and is named as one — it does not hide inside the ≈₹0 platform property (R44 §5 discipline).

## §4 — The SLA (government-grade, DPDP-aligned)

The service commitment, tiered by deployment topology (ADR-P006):

| SLA dimension | Commitment (target model) | Confidence |
|---|---|---|
| **Uptime** | 99.5% target for managed (T0/T1); higher achievable on HA (carried Stage-3: HA machine restore proof) | `Medium` — target, HA proof pending |
| **Support response** | Tiered: critical (service down) < 4h; high < 1 business day; normal < 3 business days | `Low` — model, org build-out pending |
| **Data-incident notification** | Aligned to DPDP 72-hour breach-notification obligation (ADR-P006 D4.2 — the same clause required of any inference provider applies to us) | `High` on the obligation; `Medium` on our current readiness |
| **Escalation** | Named incident-response roles + a defined escalation chain; not dependent on a single person's availability | `Low` — model; the org is a funded milestone (§2, §6) |
| **Data residency** | In-India, ap-south-1, guaranteed (already true — Stage-3 live in Mumbai) | `High` |

**The incident-response SLA is a compliance instrument, not just a service one.** Because the system
serves minors' data under DPDP, a data incident has a statutory notification clock. The SLA binds our
response to that clock. This is why the SLA cannot be softer than the regulation — it inherits the
regulation's hard obligations.

## §5 — Teacher Training & Change Management

The five-stakeholder map (R46 §4) identifies teacher adoption as the pilot's survival condition
(GF-4). R48 authors the model that de-risks it:

- **The tutor never replaces the teacher; it escalates to them.** The training leads with this,
  because teacher resistance is rational fear of replacement, and the architecture (escalation
  surface, knowledge-signal-only, never behavioural inference) is designed to be non-threatening.
  The training makes the design legible to the teacher.
- **Faculty-ops relief (P2) is the teacher's incentive.** The platform reduces load; the training
  shows how, concretely, on the teacher's own workflow.
- **Train-the-trainer at scale.** Per-institution teacher training is the implementation labour
  cost (§3); at district scale it becomes a train-the-trainer model — a named scaling mechanism,
  not an assumption that it is free.
- **This connects to the internal Academy induction discipline** (the company's own people complete
  a MindFleet Academy module) — the same pedagogy that trains Quintuple staff trains partner
  teachers. Built once, deployed for both.

## §6 — Honest Current-State & Build-Out (the DD-survivable posture)

A government technical advisor will ask what exists today versus what is modelled. Stating it plainly
is the DD-survivable posture (and the opposite of overselling, R47 §5):

**Exists today:** the live in-India platform (Stage-3), the governed vault + gated operating model
(continuity's knowledge + operating layers, D13), in-India residency, the DB-enforced custody the
SLA's compliance dimension rests on.

**Modelled, funded as a milestone, not yet built:** the SLA *organisation* — named incident-response
staff, tiered support desk, a 24/7 posture. This is one founder plus gated agents today. It is a
build-out on the milestone-anchored hiring plan, funded by revenue (R44 §7: capital buys speed). R48
authors the model so that the day a contract requires it, the org is a hiring trigger, not a design
problem.

**The load-bearing build dependency:** the **from-zero DD-true hosted rebuild** (carried Stage-3
END-bar). Until "production = migrations replayed" is true, the continuity claim (§2) and the T3
state-data-centre deployment (ADR-P006) are not fully provable. This is elevated to a `must` before
any proposal delivery (G4 gate) and is named here as the deployment guarantee's foundation.

## §7 — What This Fixes and Leaves Open

**Fixed:** the contractual continuity model (closing D13's gap), the implementation-at-scale model,
the government-grade DPDP-aligned SLA structure, the teacher-training/change-management model, the
honest current-state posture.

| Open input | Blocks | Owner |
|---|---|---|
| From-zero DD-true rebuild (carried Stage-3) | The continuity + T3 deployment proof (§2, §6) | Brain (carried track) |
| SLA org build-out | The support-response + escalation commitments becoming present-tense | Founder (hiring, revenue-triggered) |
| HA machine restore proof (carried Stage-3) | The 99.5%+ uptime commitment (§4) | Brain (carried track) |
| Incident-response runbook | The DPDP 72hr notification becoming an operable procedure, not a stated intent | Brain/Founder |

## §8 — Falsifiers

| ID | If false → |
|---|---|
| RF-1 | If the DD-true rebuild cannot be made to work → the continuity claim (§2) weakens from "provable" to "asserted"; the strongest bus-factor answer is lost. Load-bearing. |
| RF-2 | If teacher training cannot scale via train-the-trainer → implementation labour grows linearly with schools; a scale-cost problem, not a viability one, but it erodes the ≈₹0-expansion story. |
| RF-3 | If the SLA org cannot be stood up as revenue funds it → the support commitments stay modelled; at multi-state scale this becomes a real gap a competitor with a services arm could exploit. |
| RF-4 | If DPDP 72hr notification cannot be operationalized → the SLA's compliance dimension is non-compliant; this is a hard regulatory failure, not a service one. |

## §9 — Commercial-Ready Status (PMO §2.1)

| Criterion | Status |
|---|---|
| (1) Stated model | ✅ §2–§5 |
| (2) Answers the D13 residual gap | ✅ §2 (contractual continuity) |
| (3) Makes R47 "implement today" keepable | ✅ §3 (implementation at scale) |
| (4) SLA maps to a real obligation | ✅ §4 (DPDP 72hr, ADR-P006 D4.2) |
| (5) No open input masked as fact | ✅ §6 (honest current-state), §7, §8 |

**R48 is `living` as of the G2 gate (S-61), the last G2 commercial artifact; R49 was authored directly to `living` per R41 §5.** Not externally citable (Register A) — the buyer-facing SLA and continuity story
derive in R53. The current-state honesty (§6) is deliberate: it is the posture that survives DD, and
the overselling it refuses is the posture that fails it.

## §10 — The Bus-Factor Answer, Stated for the Record

Because this is the objection the founder will be asked most, the answer is stated once, cleanly, for
R53 to derive:

> *Edu OS was designed by one architect and built as a governed system precisely so that it does not
> depend on one person. The complete design lives in a versioned vault that records every decision
> and its reasoning. The system can be rebuilt from migrations by any qualified engineer. The
> operating model is gated and documented. Incident response is contractually bound to a clock the
> regulation sets, not to a founder's availability. This is not a company that survived being
> understaffed — it is a company built to prove that intelligence is architecture-dependent, not
> person-dependent. The vault you can audit is the proof.*

That is the honest, strong form. It does not hide the founder-solo fact; it reframes it as the thesis
the company exists to demonstrate.

## §11 — Handoff to R49

R48 authors the support/SLA/continuity model and names its open dependencies (the rebuild, the org
build-out, HA proof). R49 (Commercial Risk Register) consumes all of R42–R48 and consolidates every
declared open input, falsifier, and dependency into a single living risk register — the one that, per
R41 §5, is "open at `living` by definition, because a closed risk register is a lie." R48's four
falsifiers and four open inputs feed it.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-07-11 | Promoted `draft`→`living` at the G2 gate (S-61). §9 promotion sentence corrected forward. Honest current-state (§6) intact: SLA org is a funded milestone, DD-true rebuild the load-bearing deployment guarantee. No model changed. Register A. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-07-11 | Initial draft (S-60). Answers D13's named residual gap — contractual continuity (SLA org + incident response) — the one objection the architecture cannot answer alone. Makes bus-factor contractual rather than headcount-dependent: continuity as a system property (vault knowledge layer + gated operating layer, D13) wrapped in named incident-response and revenue-triggered org build-out. Authors the implementation-at-scale model (provisioning via ADR-P005 chokepoint, corpus certification, teacher training, go-live) that makes R47's "implement today" keepable at 100 schools — naming implementation labour as a real per-institution scale cost, not hidden in the ≈₹0 platform property. Government-grade SLA tiered by topology, with data-incident notification aligned to the DPDP 72-hour obligation (ADR-P006 D4.2) — the SLA as compliance instrument. Teacher-training/change-management model (tutor escalates, never replaces; faculty-ops relief as incentive; train-the-trainer at scale; internal-Academy pedagogy reuse). Honest current-state (§6): the SLA org is a funded milestone, not a present fact; the from-zero DD-true rebuild is the load-bearing deployment guarantee. The bus-factor answer stated cleanly (§10) for R53 to derive. Four open inputs (three on the carried Stage-3 track), four falsifiers, handoff to R49. Register A. Depends on R47/D13/ADR-P006 D4.2. | Founder (AG) — with Chief Product Architect |