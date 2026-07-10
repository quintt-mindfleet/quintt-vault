---
title: "Edu OS — Commercial Risk Register (R49)"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-07-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [masterpod, ethicspod]
related:
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-Unit-Economics-and-COGS-Model-v0.1]]"
  - "[[Edu-OS-Pricing-Model-and-Packaging-v0.1]]"
  - "[[Edu-OS-Business-Model-and-Path-to-100Cr-v0.1]]"
  - "[[Edu-OS-Competitive-and-Category-Position-v0.1]]"
  - "[[Edu-OS-GTM-and-Procurement-Pathway-v0.1]]"
  - "[[Edu-OS-Sales-Motion-and-Proof-Ladder-v0.1]]"
  - "[[Edu-OS-Support-Implementation-and-SLA-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/09_Commercial/Edu-OS-Commercial-Risk-Register-v0.1.md
tags: [edu-os, commercial, risk-register, falsifiers, dependencies, opsec, stage-4, r49, living]
---

# Edu OS — Commercial Risk Register (R49)

## §0 — Placement, Authority, and Why This Document Is Never "Done"

R49 is the last Track-09 artifact and the only one authored directly to `living`. Per R41 §5, the
risk register is *"open at `living` by definition — a closed risk register is a lie."* It originates
no new commercial position; it consumes R42–R48 and consolidates every declared falsifier, open
input, and dependency into one scored, owned register.

**A risk register that omits the risks surfaced while authoring the vault would be exactly the lie
R41 warns against.** So this register carries not only the per-document falsifiers but the structural
risks that live outside any single document: the operational-security exposure (A2), the executor-
discipline lessons (A8–A11), the carried Stage-3 dependencies, and the pending Arm B experiment.
**Register A; not externally citable** — the buyer-facing risk posture derives, sanitized, in R53/R54.

## §1 — Scoring Method

Each risk: **Likelihood** (L/M/H) × **Impact** (L/M/H) → a coarse priority. Impact is assessed
against the ₹100Cr goal and the DD-survivability of the proposal, not against comfort. **Every risk
names an owner and a mitigation or a trigger.** A risk with no owner is not tracked; it is ignored.

Priority = the pairing, read plainly: **H×H = P1** (act now), **H×M / M×H = P2**, **M×M and below =
P3** (watch). This is deliberately coarse — false precision in a risk score is itself a risk.

## §2 — Commercial & Market Risks (from R42–R47)

| ID | Risk | L | I | P | Owner | Mitigation / trigger |
|---|---|---|---|---|---|---|
| CR-1 | **Arm B falsifies D1's causal claim** — the ungoverned small model holds, so "governance makes small models safe" is false. Moat survives on custody + spec-authorship, but the naming thesis moves. | M | H | **P2** | Brain | Run Arm B (₹4, OI-2). Pillars 2/4 pre-positioned as load-bearing (R45 §3) so the moat does not rest on CR-1's outcome. |
| CR-2 | **Procurement officer reads the 90% margin** (R42 §14) and negotiates the price down / cost-plus. | M | H | **P2** | Founder | Register-A firewall (R41 §2.3): margins never leave the building. Value spine (R43 §4) is the only externally-cited rationale. R53 derives without the margin. |
| CR-3 | **A-7 (persona-activation cost) exceeds model** → upper-SKU (₹100) margin claim weakens. | M | M | P3 | Brain | Measure A-7 (OI-4). Core margin is measured and independent; the ₹100 tier holds on value if not on cost. |
| CR-4 | **ICP denominator below 20 lakh** → the ₹100Cr-at-₹40-blended claim needs a higher rate or all three legs. | L | H | **P2** | R46/Founder | Firm ICP against SCERT/UDISE. Three-leg model (R44 §2) is the hedge; ₹100Cr does not depend on B2G-alone if the denominator shrinks. |
| CR-5 | **No champion secured inside the TN system** → B2G motion stalls at stage 1. | M | H | **P2** | Founder | Annadurai window (R46 §3) + investor/intermediary routes (carried). B2B becomes near-term revenue if B2G stalls. |
| CR-6 | **DIKSHA PAL ships fast + governed** → the "we are the layer they're procuring" frame weakens. | L | M | P3 | Brain | Watch the EOI (R45 CF-1). Spec-authorship (Annadurai) and the instrument advantage (D10) survive even if DIKSHA builds. |
| CR-7 | **B2B schools won't pay ₹150–200** → fixed-cost floor + anchor proof weaken. | L | M | P3 | Founder | Break-even is ~26 students (R44 §6) — the floor survives a lower B2B price; only the anchor citability weakens. |
| CR-8 | **Teacher resistance kills pilots** (the most underweighted risk, R46 GF-4). | M | H | **P2** | Founder/R48 | The teacher-training model (R48 §5): tutor escalates never replaces; faculty-ops relief as incentive; train-the-trainer. |

## §3 — Compliance & Regulatory Risks (from ADR-P006, R48)

| ID | Risk | L | I | P | Owner | Mitigation / trigger |
|---|---|---|---|---|---|---|
| CR-9 | **Sarvam DPA (OI-7) absent** → no real-student traffic may transit their API (ADR-P006 C7). Blocks every T1+ deployment with real students. | H | H | **P1** | Founder | Longest lead time on the board. Start the DPA negotiation now; synthetic/demo corpora only until it exists. This gates the pilot, not the authoring. |
| CR-10 | **DPDP 72hr notification not operationalized** → SLA compliance dimension non-compliant (R48 RF-4). | M | H | **P2** | Brain/Founder | Author the incident-response runbook (R48 §7 open input). Hard regulatory obligation, enforcement deadline May 2027. |
| CR-11 | **DPDP enforcement toothless** → governance-as-driver (B2G) weakens toward qualifier. | L | M | P3 | — | Watch enforcement (R45 CF-5). Custody value survives as procurement hygiene even if enforcement is weak. |

## §4 — Operational-Security Risks (structural — surfaced in authoring, S-59 A2)

| ID | Risk | L | I | P | Owner | Mitigation / trigger |
|---|---|---|---|---|---|---|
| CR-12 | **openclaw daemon on the development machine** (S-59 A2). A loopback-only (`127.0.0.1:18789`) multi-channel AI gateway routes inbound external-chat messages to agents with browser + filesystem tools, on the machine holding the vault, five repos, hosted Supabase credentials, Fly tokens, and the Bedrock bearer. Legitimate software; the exposure is real. | M | H | **P1** | Founder/Brain | Run `openclaw doctor`; review DM policy + workspace root; disable the daemon pending review. Minutes, reversible. **Unresolved as of S-60.** The machine is now the sole custodian of ten-plus unpushed commits of Stage-4 output. |
| CR-13 | **Single-disk custody of unpushed vault work.** The development machine (2019 Intel Mac, S-59 §3) holds all Stage-4 authoring; commits are unpushed. A disk failure or the CR-12 exposure loses the work. | M | H | **P1** | Founder | Push to GitHub (backup + DD-visibility). The single most reversible risk on the board; unaddressed across the S-60 authoring window by standing protocol (no auto-push). |
| CR-14 | **Development machine is the slowest component** (S-59 §3, WindowServer analysis). An execution-capacity constraint on the carried Stage-3 track, not a crisis — but it caps the rate at which the DD-true rebuild and Arm B can be run. | H | L | P3 | Founder | Named as a capacity line; hardware is a funded-milestone decision (capital-buys-speed, R44). |

## §5 — Execution & Process Risks (from the authoring process itself, A8–A11)

The Stage-4 authoring process surfaced its own risks. Recording them here rather than only in
session recaps makes them tracked commercial risks, not just retrospective notes.

| ID | Risk | L | I | P | Owner | Mitigation / trigger |
|---|---|---|---|---|---|---|
| CR-15 | **Executor authors substance when a packet describes rather than dictates** (A8/A9). Produced a self-contradicting artifact once (R42 v0.2). | L | M | P3 | Brain | Standing rule (R36 Tier-1): every packet dictates verbatim, never describes. Held clean across R43–R49. |
| CR-16 | **Assertions on CHANGELOG echoes / stale frontmatter** (A10/A11). Post-conditions or preconditions asserted against the wrong copy of a value. | L | L | P3 | Brain | Standing rules: post-conditions scope to the body (not CHANGELOG); frontmatter version read-first, never from memory. Held clean R46–R49. |
| CR-17 | **Brain reconstructs a value from memory instead of reading the vault** (the OI-1 back-solve near-miss, S-60). | L | M | P3 | Brain | Vault-first operating rule; STEP-0 read-only discovery before any assertion. The single most repeated near-miss class. |

## §6 — The Carried Stage-3 END-Bar (dependency risks, gating G4 emission)

These are not commercial risks per se; they are the build dependencies the commercial claims rest on.
Consolidated here because R41 §5 requires the risk register to see them, and because several
commercial claims (R47 §3, R48 §2/§6) are load-bearing on them.

| ID | Dependency | Gates | Owner |
|---|---|---|---|
| CR-18 | **≥100 real test users, DD-survivable** | R47 "implement today ≥100" credibility; D9 rung 1; G4 emission | Brain |
| CR-19 | **From-zero DD-true hosted rebuild** (`db push` clean 0001→head + re-runnable seeds) | R48 §2 continuity proof; T3 deployment; G4 emission | Brain |
| CR-20 | **Governance Conformance Suite runnable** (ADR-P006 D7) | R47 §2 "try to break it" weapon | Brain |
| CR-21 | **Credential rotation Phase-2** (legacy keys → sb_secret_; the EduOsGovt!2026 / litellm-master / Bedrock-bearer set) | DD survivability; CR-12-adjacent | Brain |
| CR-22 | **HA machine restore proof** | R48 §4 uptime SLA | Brain |

**G4 gate note:** the proposal (R53–R55) is authored freely, but its *emission* is gated by CR-18–CR-22
(R41 §5 G4). A proposal delivered before these close is a proposal that fails government technical DD.

## §7 — Top Risks, Ranked (the P1 list)

The register is long; the actionable head is short. The P1 risks, in the order they should be closed:

1. **CR-13 — push the vault.** Minutes, fully reversible, removes single-disk custody of all Stage-4 output. Nothing else on this list is cheaper to close.
2. **CR-12 — `openclaw doctor` + disable pending review.** Minutes, reversible, closes a live remote-execution-adjacent exposure on the credential-bearing machine.
3. **CR-9 — start the Sarvam DPA.** Longest lead time on the board; gates every real-student pilot. Cannot be compressed, so must start earliest.

Everything else is P2/P3 and is either watched or triggered. The P1 list is three items, two of which cost minutes.

## §8 — What This Register Deliberately Does Not Do

- **It does not score runway/capital/fundraise risk.** Those are founder-owned (Part A boundary);
  R49 models commercial and execution risk and stops at the capital line.
- **It does not close.** New risks append; closed risks are marked resolved with a date, never
  deleted (the same forward-only discipline as the learning ledger and the vault CHANGELOGs).
- **It does not sanitize for external eyes.** This is the Register-A truth. R54 (Objection Handbook)
  derives the buyer-facing subset; the honest internal register stays here, complete.

## §9 — Commercial-Ready Status & G2 Gate

| Criterion | Status |
|---|---|
| (1) Consolidates R42–R48 falsifiers + open inputs | ✅ §2–§6 |
| (2) Every risk scored + owned + mitigated | ✅ |
| (3) Carries structural risks beyond single docs | ✅ §4 (opsec), §5 (process), §6 (dependencies) |
| (4) Open by definition (`living`) | ✅ §0, §8 |
| (5) No risk masked or omitted | ✅ — including the founder-solo, openclaw, and unpushed-work risks |

**R49 is `living` and stays `living`.** It is the eighth and final Track-09 artifact. **With R49
authored, Track 09 (R42–R49) is complete and the G2 authoring bar is met** — R45–R49 authored, the
procurement pathway maps to real mechanisms (R46), and the risk register is open by definition. The
formal G1/G2 `living` gate pass (promoting R43–R48 from `draft`, applying the R41 §2 amendments)
remains a deliberate gate action, distinct from authoring-complete — tracked, not skipped.

## §10 — Handoff to Track 10

Track 09 is authoritative and complete. Track 10 (R50–R55) is derived — it cites Track 09, never
originates. R50 (Message Architecture & Two-Register Doctrine) governs the track: it authors the
A/B register discipline before any audience-facing artifact, because that discipline is the rule
those artifacts are written under. R49 hands Track 10 the complete, honest, internal risk picture
from which R54 (Objection Handbook) will derive the sanitized, buyer-facing subset — and against
which R55 (Evidence Pack Index) will check that every external claim resolves to a vault document
and a proof.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-07-11 | Initial authoring (S-60), directly to `living` per R41 §5. The eighth and final Track-09 artifact. Consolidates every declared falsifier and open input across R42–R48 into one scored (likelihood×impact), owned, mitigated register. §2 commercial/market risks (Arm B causal falsification, 90%-margin exposure, ICP denominator, champion access, teacher resistance). §3 compliance (Sarvam DPA absent = P1, DPDP 72hr, enforcement). §4 operational-security (openclaw daemon = P1, single-disk unpushed custody = P1, dev-machine capacity) — structural risks surfaced in authoring (S-59 A2). §5 execution/process risks from the authoring itself (A8–A11: describe-not-dictate, CHANGELOG-echo/stale-frontmatter assertions, memory-reconstruction). §6 the carried Stage-3 END-bar dependencies (CR-18–22) that gate G4 emission. §7 the P1 head: push the vault, openclaw doctor, start the Sarvam DPA. Open by definition; forward-only; not externally sanitized (R54 derives the buyer-facing subset). With R49, Track 09 (R42–R49) is authoring-complete and the G2 authoring bar is met. Register A. Depends on R42–R48/D9/D13. | Founder (AG) — with Chief Product Architect |