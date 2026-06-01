---
title: AG — Second Brain Index
type: map-of-content
status: living
version: v2.1.2
canon_version: v2.1.2
last_updated: 2026-05-27
supersedes: AG-Second-Brain (monolithic folder concept, April 2026)
owner: Anand Ganesan (AG, Founder & MD)
classification: Hybrid IP
access: All persona pods (entry point) · Founder
persona_routing:
  - masterpod
related:
  - "[[AG-Persona-Prompt-v2]]"
  - "[[AG-Cognitive-Profile]]"
  - "[[Core-Axioms]]"
  - "[[Decision-Framework]]"
  - "[[Why-Statements]]"
  - "[[The-Founding-Moment]]"
  - "[[AG-Founder-Profile-Index]]"
vault_path: Quintuple-KB/01_Canonical/Identity/AG-Second-Brain-Index.md
tags: [canonical, identity, map-of-content, moc, index, founder, navigation]
---

# AG — Second Brain Index

> [!abstract] What this is
> The "AG Second Brain" no longer exists as a single folder. It dissolved into the vault. The **cognitive frame** became Canonical Identity (Hybrid IP — calibrates the persona pods). The **personal telemetry** became Closed IP under People (Founder + chropod only). This document is the map that holds those pieces together.

---

## THE DISSOLUTION — WHY THIS INDEX EXISTS

The original AG Second Brain was a standalone monolith built before the [[Vault-Master-Architecture-v1.2|Quintuple-KB vault]] existed. Keeping it as a monolith inside the vault would have violated two principles:

1. **IP separation.** AG's cognitive frame (how he reasons) is institutional calibration data the persona pods need. AG's body scans and daily journals are private. These cannot share an access tier.
2. **Single-purpose documents.** The vault standard is one document, one purpose, one canonical home. A monolith is the opposite.

So the Second Brain dissolved along the IP boundary:

```
AG SECOND BRAIN (monolith, April 2026)
            │
            ├──────────────► COGNITIVE FRAME  →  01_Canonical/Identity/  (Hybrid IP)
            │                 How AG reasons, decides, and why.
            │                 Calibrates every persona pod.
            │
            └──────────────► PERSONAL TELEMETRY →  05_People/Founders/AG/  (Closed IP)
                              Biology, recovery, cognition logs.
                              Founder + chropod access only.
```

This index lives in the Canonical layer because it is the entry point persona pods use to understand the Founder. It links *across* the IP boundary, but the boundary still governs access — a pod following a link into Closed IP only resolves it if access permits.

---

## LAYER 1 — COGNITIVE FRAME (Canonical · Hybrid IP)

The substrate every persona pod calibrates against. Especially the [[masterpod]].

| Document | What it answers |
|---|---|
| [[AG-Persona-Prompt-v2]] | The master operating prompt — how any AG-authored persona behaves |
| [[AG-Cognitive-Profile]] | *How AG thinks* — INTP stack, 8 behavioural patterns, shadow patterns |
| [[Core-Axioms]] | *What AG believes* — 15 operating principles + the I = MC² master equation |
| [[Decision-Framework]] | *How AG decides* — the sequence, filters, and evaluation matrices |
| [[Why-Statements]] | *Why AG builds* — purpose anchors, anti-drift, the Year-10 vision |
| [[The-Founding-Moment]] | *Where it began* — the origin story (append-only) |

---

## LAYER 2 — COGNITIVE FRAMEWORKS (Canonical)

AG's invented frameworks. Shared canon — referenced across the whole company, not just the Founder profile.

| Framework | Role |
|---|---|
| [[I-equals-MC2]] | The master equation: Intelligence = Models × Context² |
| [[8-Layer-Architecture]] | The MindFleet architecture, Infrastructure → Governance |
| [[LCM-Architecture]] | Large Cognitive Model: Brain + Eyes + Hands |
| [[Autonomous-Enterprise]] | The named market category |
| [[The-Balloon-Principle]] | Container capacity — physical/cognitive linkage |
| [[Founder-Risk-Model]] | The four founder collapse vectors |
| [[Emotional-Pattern-Index]] | Emotional trigger taxonomy → recovery routing |

> [!note] Placement resolved by Vault Master §6.2
> [[Founder-Risk-Model]] and [[Emotional-Pattern-Index]] are Identity-tier canon — they live in `01_Canonical/Identity/` per the locked Vault Master Architecture v1.0 §6.2. Universal team read access; chropod and masterpod route to them for founder-wellbeing and strategic context respectively.

---

## LAYER 3 — PERSONAL TELEMETRY (People · Closed IP)

Founder + chropod access only. The entry point is [[AG-Founder-Profile-Index]].

| Document | What it tracks |
|---|---|
| [[AG-Founder-Profile-Index]] | Map of the Founder's biology + cognition cluster |
| [[AG-Athletic-Foundation]] | Permanent capability baseline (the hardware) |
| [[Body-Scan-Log]] | Body composition over time (the load state) |
| [[Recovery-Protocols]] | 6 calibrated intervention protocols |
| [[Water-Fasting-Protocol]] | The master reset (Protocol 6) |
| [[Daily-Cognitive-Journal]] | Daily telemetry + Weekly Founder Audit |
| [[Decision-Log]] | The reasoning archive — standing + logged decisions |

---

## HOW A PERSONA POD SHOULD USE THIS

> [!example] Routing logic
> - **masterpod** — load Layer 1 + Layer 2 as standing calibration context. This is the Founder's strategic cognition.
> - **chropod** — load Layer 1 (frame) + Layer 3 (telemetry). This is the only pod with mediated Closed-IP access for founder-wellbeing.
> - **all other pods** — Layer 1 + Layer 2 only. Never Layer 3. A salespod has no business reading a body scan.

---

## RETIRED / ARCHIVED FROM THE ORIGINAL SECOND BRAIN

| Original file | Disposition |
|---|---|
| `_system/AG-Persona-Prompt.md` (v1.0) | **Dropped** → superseded by [[AG-Persona-Prompt-v2]]. Archived to `09_Archive/Superseded-Versions/2026/`. |
| `_system/Vault-Architecture.md` | **Dropped** → superseded by [[Vault-Master-Architecture-v1.2]]. Weekly Founder Audit template preserved inside [[Daily-Cognitive-Journal]]. Archived to `09_Archive/`. |
| `_system/ChatGPT-Memory-Extraction.md` | **Archived** → `09_Archive/Historical-Conversations/`. Method is historical; the principle is captured in [[The-Founding-Moment]]. |
| `business/*` (4 stale files) | **Not regenerated** → folded into forthcoming `Canonical-Facts` (single source of truth for company facts). Reason: no verified current data; regenerating would fabricate. |
| `conversations/*` | **Archived** → `09_Archive/Historical-Conversations/`. |

---

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v2.1.2 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). |
| v2.0 | 2026-05-21 | Created. Replaces the monolithic AG Second Brain folder with a navigable map across the Canonical / Closed-People IP boundary. |
| v2.1.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; no content change). |
| v2.1 | 2026-05-21 | Placement callout for Founder-Risk-Model / Emotional-Pattern-Index updated from "open" to "resolved" — Vault Master §6.2 locks both to `01_Canonical/Identity/`. |

---

*This is the front door to AG's externalised cognition. For the personal-layer front door, see [[AG-Founder-Profile-Index]].*
