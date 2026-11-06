---
title: MindFleet for Quintuple — Build Sequencing v1.0
type: build-sequencing-plan
status: locked
version: v1.0
canon_version: v1.0
last_updated: 2026-06-08
owner: Anand Ganesan (Founder & MD)
co_owner: Manoprathaban S (Engineering Architect, L3)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - pmopod
related:
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Multi-Model-Hybrid-LCM-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[Engineering-Capability-Framework-v1.0]]"
  - "[[Observability-and-Audit-Infrastructure-v1.0]]"
  - "[[Master-P0-P1-P2-Action-Register-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/MindFleet-for-Quintuple-Build-Sequencing-v1.0.md
tags: [build-sequencing, mindfleet-for-quintuple, engineering,
  ctopod, pmopod, phase-5, phase-6, persona-pods, p1-020]
---

# MindFleet for Quintuple — Build Sequencing v1.0

> **The canonical ordered build plan for MindFleet for Quintuple
> (MFQ) — Quintuple's internal AI Operating System.** Translates
> all locked vault doctrine into a phased, sequenced execution
> plan. This document gates Phase 6 from being incoherent. Every
> build decision made after this document is locked must reference
> it. No persona pod is constructed without a locked charter. No
> Phase 6 work begins without vault completion confirmed.
>
> Owner: Anand Ganesan (Founder & MD) + Manoprathaban S (L3).
> Consumed by: ctopod (build execution), masterpod (portfolio
> view), pmopod (programme tracking).

---

## §1 — FOUNDATIONAL PREMISE

### 1.1 What This Document Is

MindFleet for Quintuple is Quintuple Technology's internal
installation of MindFleet — the Layer B build in the canonical
three-layer framing (Layer A: external platform; Layer B:
internal operations; Layer C: Autonomous Enterprise vision).

This document answers one question: **in what order does
Quintuple build MFQ, and why that order?**

The sequence is not arbitrary. It flows from four first-principles
constraints:

1. **Vault before models.** The C in I=MC² must be authored
   before the M is orchestrated. A persona pod running against
   an incomplete vault reasons from incomplete institutional
   memory. Fine-tuning on an incomplete vault produces
   underfit models. The vault is the foundation; everything
   else is built on top of it.

2. **Charter before build.** Per [[MindFleet-Architecture-Rules-v1.0]]
   Rule 9: no persona pod is constructed without a locked
   charter. A charter-less build produces a persona with no
   defined decision authority, no KB routing, and no governance
   boundary. It cannot be audited, amended, or safely deployed.

3. **Governance before autonomy.** Per AGF §7.1: Founder HITL
   gate is mandatory at v1.0 for all persona pods. Autonomy is
   earned incrementally as each persona's performance is
   validated in production. The sequence respects this —
   simpler, lower-risk personas activate first.

4. **Platform before verticals.** Per [[Platform-Architecture-ADR-v1.0]]
   §3.2: one shared core, all verticals are configurations.
   MFQ is the internal pilot of the shared-core platform.
   Platform infrastructure is built once; persona pods and
   vertical configurations are layered on top.

### 1.2 Scope Boundary

**In scope:**
- Phase 5 completion gate (vault)
- Phase 6 infrastructure build sequence
- Persona pod activation order and rationale
- Hardware dependency mapping
- Build gates and Founder approval checkpoints

**Out of scope (deferred to Phase 6 sub-ADRs):**
- Specific data model and tenancy mechanism
  (→ Data-Layer sub-ADR)
- Monorepo vs multi-repo topology
  (→ Repo-Topology sub-ADR)
- Legacy MindFleet 1.0 disposition
  (→ Legacy-Disposition sub-ADR)
- Build methodology lockdown
  (→ Build-Methodology sub-ADR)

### 1.3 Upstream Canon Map

| Document | What It Provides to This Sequencing |
|---|---|
| [[Platform-Architecture-ADR-v1.0]] | Shared-core principle; layer governance |
| [[AI-ML-Infrastructure-Architecture-v1.0]] | Runtime matrix; hardware deployment runbook |
| [[Vector-Memory-Architecture-ADR-v1.0]] | Qdrant schema; STM/LTM retention rules |
| [[Multi-Model-Hybrid-LCM-v1.0]] | Per-persona model assignments |
| [[MindFleet-Architecture-Rules-v1.0]] | Hard rules all persona pods must enforce |
| [[Engineering-Capability-Framework-v1.0]] | Team capacity per phase |
| [[Master-P0-P1-P2-Action-Register-v1.0]] | Vault completion state (gating Phase 6) |

---

## §2 — PHASE MAP

MFQ build is organised into six phases. Phases 1–5 are vault
and doctrine phases. Phase 6 is the engineering build phase.
This document governs the Phase 5 → Phase 6 transition and
the Phase 6 internal sequence.

```
Phase 1 — Canonical Foundation (COMPLETE)
  Vault Master Architecture locked.
  9 function blueprints locked.
  Core canonical documents authored.

Phase 2 — Persona Stratum (COMPLETE)
  13 persona scope documents authored (draft).
  KB routing documents authored (draft).

Phase 3 — Vertical Intelligence (COMPLETE)
  5 vertical intelligence briefs authored.
  Domain Intelligence Council governance authored.

Phase 4 — Governance and Architecture Canon (COMPLETE)
  MindFleet Architecture Rules locked.
  AI Governance Framework locked.
  Vector Memory Architecture ADR locked.
  Multi-Model Hybrid LCM locked.
  Platform Architecture ADR locked.

Phase 5 — P0/P1 Child Documents (ACTIVE — current)
  All P0 items: target complete.
  All P1 items: target complete.
  Engineering P1: 4/5 locked, 1 draft (this session).
  Vault completion confirmed via register + index scan.

Phase 6 — Engineering Build (NOT STARTED — gated on Phase 5)
  Infrastructure → Persona Pods → Vertical Configurations
  Sequence detailed in §3–§6 below.
```

---

## §3 — PHASE 5 COMPLETION GATE

Phase 6 does not begin until Phase 5 passes this gate.
The gate is a Founder decision, not an automatic trigger.

### 3.1 Gate Criteria

| Criterion | Check |
|---|---|
| G1 — P0 register | All P0 items ✅ Complete in Master Register |
| G2 — P1 register | All P1 items ✅ Complete in Master Register |
| G3 — Vault index scan | Vault-Index-v1.0.md regenerated; frontmatter compliance flags < 10 (hygiene threshold) |
| G4 — Canonical tier | All 01_Canonical/ documents at status: locked or status: living |
| G5 — Persona charters | All 13 persona scope documents at status: locked |
| G6 — Hardware | Target hardware (M5/M4 MBP + Mac Mini Pro) confirmed in-hand or committed with delivery date |
| G7 — Founder gate | Founder reviews G1–G6 and formally confirms Phase 6 open |

### 3.2 Current State at Lock Date (2026-06-08)

| Criterion | Status |
|---|---|
| G1 — P0 register | 🟠 In progress — Engineering P0 complete; other functions partially complete |
| G2 — P1 register | 🟠 In progress — Engineering P1 nearing complete; Finance, Legal, CX P1 not started |
| G3 — Vault index | 🟡 Not run since 2026-05-27 — regeneration required |
| G4 — Canonical tier | 🟠 Partial — most locked; some at draft |
| G5 — Persona charters | 🟠 All 13 authored at draft — none locked |
| G6 — Hardware | 🟡 Not confirmed — M5/M4 acquisition pending |
| G7 — Founder gate | 🟡 Not yet — awaiting G1–G6 |

Phase 6 is not open. Engineering build work does not begin.

---

## §4 — PHASE 6 SEQUENCE: INFRASTRUCTURE FIRST

Phase 6 opens with infrastructure. No persona pod is deployed
until the infrastructure layer is confirmed operational.

### 4.1 Infrastructure Build Order

```
Step 1 — Development Environment
  Action: Establish per P1-018 §5.1 Hardware Readiness Checklist
          on target hardware arrival.
  Gate: M5/M4 hardware in-hand.
  Owner: Mano.
  Output: Development environment operational confirmation
          committed to vault.

Step 2 — Qdrant Deployment
  Action: Deploy Qdrant per Vector-Memory-Architecture-ADR-v1.0.
          Create initial collections:
            quintuple_kb_vault (LTM)
            stm_{persona_id} per active persona
            audit_log (per P1-021)
  Gate: Step 1 complete.
  Owner: Mano + ctopod.
  Output: Qdrant health check passing. Schema confirmed.

Step 3 — Vault Ingestion Pipeline
  Action: Deploy two-corpus pipeline per P1-018 §3.4:
          (a) Fine-tuning corpus extraction
              (locked+living, doctrine types, no Closed IP)
          (b) Qdrant LTM indexing pipeline
              (locked+living+permitted draft, no Closed IP)
          Embedding: nomic-embed-text v1.5 (768-dim, Cosine)
  Gate: Step 2 complete. Vault Phase 5 gate passed.
  Owner: Mano + ctopod.
  Output: quintuple_kb_vault collection populated.
          Chunk count and coverage reported to Founder.

Step 4 — Observability Infrastructure
  Action: Deploy per P1-021 Observability-and-Audit-
          Infrastructure-v1.0.
          Audit log collection live.
          Cost anomaly monitoring active.
  Gate: Step 3 complete.
  Owner: Mano + ctopod.
  Output: audit_log collection confirmed.
          MAR Rule 1 enforcement active.

Step 5 — Inference Runtime Deployment
  Action: Deploy runtime matrix per P1-018 §2.2:
            vLLM (Tier 1: 70B),
            MLX (Tier 2: 13B),
            Ollama (Tier 3: 7B),
            llama.cpp (fallback).
          Initial deployment: Tier 3 only (7B models)
          on available hardware.
          Tier 1/2 on target hardware arrival.
  Gate: Step 4 complete.
  Owner: Mano.
  Output: At least one runtime tier operational.
          Inference latency baseline recorded.
```

### 4.2 Infrastructure Gate

Before any persona pod is activated:

| Check | Requirement |
|---|---|
| Qdrant healthy | Collections present, vectors indexed |
| Audit log live | Every test inference logged to audit_log |
| LTM populated | quintuple_kb_vault minimum 80% of locked vault docs indexed |
| Runtime operational | At least Tier 3 inference responding |
| Founder approval | Founder confirms infrastructure gate passed |

---

## §5 — PHASE 6 SEQUENCE: PERSONA POD ACTIVATION

### 5.1 Activation Principles

Three principles govern persona activation order:

**Principle 1 — Lowest risk first.** The first persona activated
is the one with the narrowest decision scope and highest
observability. Mistakes in early activations must be cheap.

**Principle 2 — Highest internal leverage first.** The first
active persona should produce immediate value to Quintuple's
operations — reducing Founder time on repeatable cognitive
tasks.

**Principle 3 — Charter locked before build.** Per MAR Rule 9.
No persona is built until its scope document is at
status: locked. Draft charters are not build inputs.

### 5.2 Persona Activation Order

```
TIER 1 — Foundation Personas (activate first)
─────────────────────────────────────────────

1. researchpod
   Rationale: Broadest scope but lowest-risk output type
   (intelligence briefings — no operational execution).
   Highest immediate Founder leverage — replaces hours of
   manual research per week. Validates retrieval pipeline
   quality before any operational persona is activated.
   Model: Tier 2 (13B — reasoning depth required)
   Charter dependency: researchpod-Scope-v1.0 locked
   Hardware dependency: Tier 2 runtime operational

2. masterpod
   Rationale: Orchestration layer. Activates after researchpod
   validates retrieval quality. Routes commissions to other
   personas. v1.0 HITL — every masterpod output requires
   Founder approval before execution. Narrow risk profile
   at v1.0.
   Model: Tier 1 (70B — orchestration + reasoning)
   Charter dependency: masterpod-Scope-v1.0 locked
   Hardware dependency: Tier 1 runtime (M5/M4 target)


TIER 2 — Operational Personas
(activate after Tier 1 validated in production — minimum 30 days)
──────────────────────────────────────────────────────────────────

3. pmopod
   Rationale: Programme tracking and portfolio view.
   Structured, bounded output (register updates, status
   reports). Low risk. High frequency value.
   Model: Tier 3 (7B — structured output, low reasoning load)
   Charter dependency: pmopod-Scope-v1.0 locked

4. cfopod
   Rationale: Financial intelligence and burn modelling.
   Founder-reviewed outputs only. No autonomous execution.
   Model: Tier 2 (13B — numerical reasoning)
   Charter dependency: cfopod-Scope-v1.0 locked

5. chropod
   Rationale: People operations. Structured policy application.
   Founder-reviewed before any people decision.
   Model: Tier 2 (13B)
   Charter dependency: chropod-Scope-v1.0 locked

6. legalpod
   Rationale: Legal intelligence and compliance monitoring.
   Read + flag only at v1.0 — no drafting without Founder review.
   Model: Tier 2 (13B)
   Charter dependency: legalpod-Scope-v1.0 locked


TIER 3 — Commercial Personas
(activate after Tier 2 validated — minimum 60 days post-Tier-1)
────────────────────────────────────────────────────────────────

7. salespod
   Rationale: Pipeline intelligence and outreach support.
   Founder-reviewed before any external communication.
   Model: Tier 2 (13B)
   Charter dependency: salespod-Scope-v1.0 locked

8. cmopod
   Rationale: Brand and marketing intelligence. Content output
   reviewed before publication.
   Model: Tier 2 (13B)
   Charter dependency: cmopod-Scope-v1.0 locked


TIER 4 — Experience Personas (activate after Tier 3)
─────────────────────────────────────────────────────

9. supportpod
   Rationale: Customer success intelligence. Requires live
   customer data — activates when client base reaches 10+
   (per CX Blueprint §3C phase trigger).
   Model: Tier 3 (7B — structured response)
   Charter dependency: supportpod-Scope-v1.0 locked

10. designpod
    Rationale: Design intelligence. Activates when client base
    reaches 25+ (per CX Blueprint §3C).
    Model: Tier 2 (13B)
    Charter dependency: designpod-Scope-v1.0 locked


TIER 5 — Governance Personas (activate last)
─────────────────────────────────────────────

11. ethicspod
    Rationale: Governance monitoring. Must observe other personas
    in production before it can meaningfully audit them.
    Activates minimum 90 days after Tier 1 is live.
    Model: Tier 1 (70B — ethical reasoning at depth)
    Charter dependency: ethicspod-Scope-v1.0 locked

12. ctopod
    Rationale: Engineering intelligence. Activates after the
    infrastructure it monitors is live and stable. Requires
    P1-021 observability data to be meaningful.
    Model: Tier 2 (13B)
    Charter dependency: ctopod-Scope-v1.0 locked
    (already locked at v1.0)

13. coopod (Thaarai)
    Rationale: External-facing AI persona. Highest risk —
    customer-visible. Activates only after all governance
    infrastructure is confirmed stable.
    Model: Tier 2 (13B — conversational reasoning)
    Charter dependency: coopod-Scope-v1.0 locked
    Additional gate: Thaarai-Interaction-Quality-
    Framework-v1.0 locked and operational
```

### 5.3 Per-Persona Activation Gate

Each persona must pass this gate before deployment:

| Gate | Requirement |
|---|---|
| Charter locked | scope document at status: locked |
| KB routing confirmed | KB-Routing document at status: locked |
| STM collection created | stm_{persona_id} Qdrant collection live |
| LTM filter validated | persona_routing filter returning correct chunks |
| Model deployed | Correct runtime tier operational |
| Audit logging confirmed | 100% of test inference calls logged to audit_log |
| HITL gate configured | Founder approval required before any output execution |
| Founder approval | Founder signs off on first live run |

---

## §6 — FINE-TUNING SEQUENCE

Fine-tuning is not a Phase 6 activity — it is a Phase 7
activity gated on minimum 6 months of production inference
data per persona. This section establishes the sequence
for reference; execution is Phase 7.

### 6.1 Fine-Tuning Eligibility Criteria

Per [[Multi-Model-Hybrid-LCM-v1.0]] §7: six personas are
candidates for LoRA/QLoRA fine-tuning:
masterpod, researchpod, ctopod, cfopod, chropod, legalpod.

Eligibility requires:
- Minimum 6 months production inference history
- Minimum 1,000 rated interactions in fine-tuning corpus
- Vault corpus at Phase 5 completion standard
- Founder approval of fine-tuning corpus before training run

### 6.2 Fine-Tuning Order

```
Priority 1: researchpod
  Rationale: Highest inference volume; most vault-grounded
  outputs. Fine-tuning ROI is highest here.

Priority 2: masterpod
  Rationale: Orchestration quality compounds across all other
  personas. Fine-tuning masterpod improves the entire system.

Priority 3: ctopod
  Rationale: Engineering decisions have long-horizon impact.
  Fine-tuned ctopod catches technical debt earlier.

Priority 4–6: cfopod, chropod, legalpod
  In order of production data availability.
```

---

## §7 — HARDWARE DEPENDENCY MAP

| Phase 6 Step | Minimum Hardware | Target Hardware |
|---|---|---|
| Infrastructure (Steps 1–4) | 2019 MBP (vault authoring only — not inference) | M5/M4 MBP |
| Tier 3 runtime (7B models) | M5/M4 MBP (8GB+ unified memory) | M5/M4 MBP |
| Tier 2 runtime (13B models) | M5 MBP (16GB+ unified memory) | M5 MBP + Mac Mini Pro |
| Tier 1 runtime (70B models) | Mac Mini Pro (64GB+ unified memory) | Mac Mini Pro + enterprise servers |
| Fine-tuning (LoRA/QLoRA) | Enterprise servers (A100/H100 class) | Cloud burst or dedicated servers |

**Current hardware (2019 Intel MBP):** Vault authoring only.
No inference workloads. No Phase 6 work until target
hardware confirmed.

---

## §8 — BUILD GOVERNANCE

### 8.1 Founder Approval Checkpoints

| Checkpoint | Trigger | What Founder Reviews |
|---|---|---|
| CP1 — Phase 5 gate | All P0+P1 register items ✅ | G1–G6 gate criteria (§3.1) |
| CP2 — Infrastructure gate | Steps 1–5 complete | Infrastructure gate checklist (§4.2) |
| CP3 — Per-persona activation | Before each persona's first live run | Persona activation gate (§5.3) |
| CP4 — Fine-tuning corpus | Before each fine-tuning run | Corpus composition, rating quality |
| CP5 — v2.0 autonomy upgrade | Per AGF §8.2 transition signals | Evidence that HITL gate can be relaxed for specific persona |

### 8.2 Build Discipline

All Phase 6 engineering work follows:
- [[Build-Discipline-Framework-v1.0]] — build process discipline
- [[Technical-Standards-and-Practices-v1.0.1]] — code standards
- [[MindFleet-Architecture-Rules-v1.0]] — hard operational rules
- ADR protocol per [[Platform-Architecture-ADR-v1.0]] §3.4 —
  every Phase 6 architectural decision is an ADR

### 8.3 Register Integration

The Master P0/P1/P2 Action Register governs Phase 5.
Phase 6 requires its own programme tracking instrument —
a Phase 6 Build Register authored by pmopod at Phase 6 open.
The Phase 6 Build Register tracks persona pod build status,
not vault document status.

---

## §9 — AMENDMENT TRIGGERS

This document is amended when:

1. **Phase 5 gate passes** — §3.2 current state table updated
   to reflect confirmed gate passage.
2. **Hardware confirmed** — §7 updated with confirmed
   acquisition dates. G6 gate criterion updated.
3. **Persona activation order changes** — Any change to §5.2
   order requires explicit Founder ratification with reasoning
   logged in the Amendment log below.
4. **New persona added** — If the canonical 13-persona inventory
   changes, §5.2 is updated.
5. **Phase 6 sub-ADRs locked** — §1.2 out-of-scope items
   updated to reference the locked sub-ADRs.

---

## §10 — VERSION CONTROL

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-08 | Locked — Founder governance review complete. Option A: Mano co-owner review carried as amendment trigger per §9 criterion 3 (persona order change requires Founder ratification). Phase 5 gate current state (§3.2) reflects 2026-06-08 position. No structural changes from draft. Engineering P1 function complete. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-08 | Initial MindFleet for Quintuple Build Sequencing authored. Establishes Phase 5 completion gate (7 criteria), Phase 6 infrastructure sequence (5 steps), 13-persona activation order across 5 tiers (researchpod first, coopod/Thaarai last), fine-tuning sequence (Phase 7), hardware dependency map, and build governance checkpoints. Gating document for Phase 6 coherence. | Anand Ganesan (Founder & MD) via Cowork |

---

*End of MindFleet-for-Quintuple-Build-Sequencing-v1.0*
