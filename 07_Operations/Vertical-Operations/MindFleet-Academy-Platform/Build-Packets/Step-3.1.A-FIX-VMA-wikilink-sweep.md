---
title: "Cowork Packet — Step 3.1.A-FIX: VMA Inbound-Wikilink Sweep (v1.1 → v1.2)"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-01
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Step-3.1.A-WRITE-VMA-v1.2]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.A-FIX-VMA-wikilink-sweep.md
tags: [cowork-packet, vma, wikilink-sweep, vault-amendment]
---

# Cowork Packet — Step 3.1.A-FIX: VMA Inbound-Wikilink Sweep (v1.1 → v1.2)

> Surgical vault-wide replace of `[[Vault-Master-Architecture-v1.1]]` →
> `[[Vault-Master-Architecture-v1.2]]` following the Founder's `git mv` rename.
> Compensates for the Obsidian-GUI rename not having been used (which would have
> updated wikilinks automatically). COP A6 rename was executed via git mv instead;
> this packet closes the wikilink gap.

---

## §1 — Gate Precondition

`00_Vault-System/Vault-Master-Architecture-v1.2.md` confirmed present on disk.
`00_Vault-System/Vault-Master-Architecture-v1.1.md` confirmed absent.
Gate: PASS.

---

## §2 — Pre-Sweep Inventory

| Metric | Count |
|---|---|
| Files containing `[[Vault-Master-Architecture-v1.1]]` or `v1.1\|` outside 09_Archive/ | 57 (initial grep) |
| Total occurrences to replace (plain) | 119 |
| Total occurrences to replace (aliased `v1.1\|alias`) | 5 |
| `-superseded-` links outside Archive (FROZEN — must not change) | 3 |

---

## §3 — Replacement Executed

**Patterns replaced:**
- `[[Vault-Master-Architecture-v1.1]]` → `[[Vault-Master-Architecture-v1.2]]`
- `[[Vault-Master-Architecture-v1.1|<alias>]]` → `[[Vault-Master-Architecture-v1.2|<alias>]]` (alias preserved)

**Patterns NOT touched (by construction — regex cannot match them):**
- `[[Vault-Master-Architecture-v1.1-superseded-2026-06-01]]` — the `-` after `v1.1` means neither `]]` nor `|` follows `v1.1`, so both replacement patterns safely skip it.
- All content inside `09_Archive/` — directory excluded from walk.

**Result:** 60 files changed · 124 total replacements.

---

## §4 — Changed-File List

| File | Plain replacements | Aliased replacements | Total |
|---|---|---|---|
| 01_Canonical/Architecture/AI-Governance-Framework-v1.0.md | 2 | 0 | 2 |
| 01_Canonical/Architecture/Cowork-Operating-Protocol-v1.0.md | 1 | 0 | 1 |
| 01_Canonical/Architecture/MindFleet-Architecture-Rules-v1.0.md | 2 | 0 | 2 |
| 01_Canonical/Architecture/Multi-Model-Hybrid-LCM-v1.0.md | 10 | 0 | 10 |
| 01_Canonical/Architecture/Platform-Architecture-ADR-v1.0.md | 5 | 0 | 5 |
| 01_Canonical/Architecture/Vault-Architecture-ADR-v1.0.md | 4 | 0 | 4 |
| 01_Canonical/Architecture/Vector-Memory-Architecture-ADR-v1.0.md | 1 | 0 | 1 |
| 01_Canonical/Identity/AG-Cognitive-Profile.md | 0 | 1 | 1 |
| 01_Canonical/Identity/AG-Second-Brain-Index.md | 1 | 1 | 2 |
| 01_Canonical/Identity/Core-Axioms.md | 0 | 1 | 1 |
| 02_Functions/01_Strategy-and-Capital/Strategy-Blueprint-v1.0.md | 1 | 0 | 1 |
| 02_Functions/02_Research-and-Intelligence/Research-Cadence-and-Outputs-v1.0.md | 1 | 0 | 1 |
| 02_Functions/02_Research-and-Intelligence/Research-and-Intelligence-Blueprint-v1.0.md | 4 | 0 | 4 |
| 02_Functions/02_Research-and-Intelligence/Standing-Index-Registry-v1.0.md | 3 | 0 | 3 |
| 02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Architecture-v1.0.md | 1 | 0 | 1 |
| 02_Functions/03_Engineering-and-Technology/Build-Discipline/Build-Discipline-Framework-v1.0.md | 1 | 0 | 1 |
| 02_Functions/03_Engineering-and-Technology/Engineering-and-Technology-Blueprint-v1.0.md | 1 | 0 | 1 |
| 02_Functions/03_Engineering-and-Technology/Technical-Standards/Technical-Standards-and-Practices-v1.0.md | 2 | 0 | 2 |
| 02_Functions/05_Finance-and-Capital-Operations/Finance-and-Capital-Operations-Blueprint-v1.0.md | 1 | 0 | 1 |
| 02_Functions/06_Business-Sales-and-GTM/Business-Sales-and-GTM-Blueprint-v1.0.md | 2 | 0 | 2 |
| 02_Functions/07_Operations-and-PMO/Operations-and-PMO-Blueprint-v1.0.md | 1 | 0 | 1 |
| 02_Functions/08_Legal-and-Governance/Legal-and-Governance-Blueprint-v1.0.md | 5 | 0 | 5 |
| 02_Functions/09_Customer-and-Product-Experience/Customer-and-Product-Experience-Blueprint-v1.0.md | 1 | 0 | 1 |
| 03_Verticals/01_Distributor-OS/Product-Architecture/Distributor-OS-Engineering-Governance-v1.0.md | 2 | 0 | 2 |
| 03_Verticals/02_MindFleet-Academy/_system/Chapter-Authoring-Standard-v1.0.md | 1 | 0 | 1 |
| 03_Verticals/02_MindFleet-Academy/_system/Chapter-Authoring-Standard-v1.1.md | 1 | 0 | 1 |
| 03_Verticals/02_MindFleet-Academy/_system/Chapter-Authoring-Standard-v1.2.md | 1 | 0 | 1 |
| 03_Verticals/03_MindFleet-Academy-Platform/00_Recon/Vault-Recon-Summary-v1.0.md | 1 | 0 | 1 |
| 04_Personas/01_masterpod/masterpod-KB-Routing.md | 2 | 0 | 2 |
| 04_Personas/01_masterpod/masterpod-Scope-v1.0.md | 2 | 0 | 2 |
| 04_Personas/02_researchpod/researchpod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/02_researchpod/researchpod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/03_ctopod/ctopod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/03_ctopod/ctopod-Scope-v1.0.md | 2 | 0 | 2 |
| 04_Personas/04_chropod/chropod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/04_chropod/chropod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/05_cfopod/cfopod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/05_cfopod/cfopod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/06_salespod/salespod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/06_salespod/salespod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/07_cmopod/cmopod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/07_cmopod/cmopod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/08_pmopod/pmopod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/08_pmopod/pmopod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/09_legalpod/legalpod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/09_legalpod/legalpod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/10_supportpod/supportpod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/10_supportpod/supportpod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/11_designpod/designpod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/11_designpod/designpod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/12_ethicspod/ethicspod-KB-Routing.md | 1 | 0 | 1 |
| 04_Personas/12_ethicspod/ethicspod-Scope-v1.0.md | 1 | 0 | 1 |
| 04_Personas/13_coopod-Thaarai/coopod-KB-Routing.md | 1 | 0 | 1 |
| 07_Operations/Cowork-Packets/Stage-F+1-Multi-Model-Hybrid-LCM-Lock.md | 2 | 0 | 2 |
| 07_Operations/Project-Tracking/Master-P0-P1-P2-Action-Register-v1.0.md | 1 | 0 | 1 |
| 07_Operations/Recon-Reports/Persona-Stratum-Recon-2026-05-27.md | 26 | 0 | 26 |
| 07_Operations/Recon-Reports/Step-3.0-Platform-Recon-2026-06-01.md | 2 | 0 | 2 |
| 08_Templates/Research/Research-Briefing-Template-v1.0.md | 2 | 0 | 2 |
| 08_Templates/SOP-Template-v1.0.md | 3 | 0 | 3 |
| 08_Templates/persona-charter-template-v1.0.md | 1 | 0 | 1 |
| **TOTALS** | **119** | **5** | **124** |

---

## §5 — Self-Verify Results

| Check | Result |
|---|---|
| Residual `[[Vault-Master-Architecture-v1.1]]` or `v1.1\|` outside 09_Archive/ | **0** — PASS |
| `-superseded-` links outside Archive unchanged | **3** — PASS (VMA v1.2 `supersedes:` block, WRITE packet body, PROPOSE packet body) |
| `[[Vault-Master-Architecture-v1.2]]` occurrences now present outside Archive | **128** |
| Safety halt triggered (superseded count changed mid-script) | **0** files |

The 3 surviving `-superseded-` occurrences outside Archive are legitimate:
1. `00_Vault-System/Vault-Master-Architecture-v1.2.md` — `supersedes:` frontmatter (correct — names the archive file)
2. `07_Operations/Cowork-Packets/Step-3.1.A-WRITE-VMA-v1.2.md` — packet body documenting the added `supersedes` entry
3. `07_Operations/Cowork-Packets/Step-3.1.A-VMA-agent_scope-Amendment-Propose.md` — propose-packet draft diff

---

## §6 — Founder Git Actions

```bash
# Stage all 60 modified files + this self-save packet:
cd "<vault-root>"
git add -u   # stages all tracked modified files (the 60 swept .md files)
git add "07_Operations/Cowork-Packets/Step-3.1.A-FIX-VMA-wikilink-sweep.md"
git commit -m "fix: vault-wide wikilink sweep v1.1→v1.2 — 60 files, 124 replacements; superseded links frozen"
```

*Note: `git add -u` is safe here — the sweep modified only tracked files in-place; no deletions.
The self-save packet is new (untracked) and needs explicit staging.*

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-01 | Initial self-save packet for Step 3.1.A-FIX wikilink sweep | Founder via Cowork |
