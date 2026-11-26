---
title: "Vault Index Update Proposal v1.0"
type: audit
status: superseded
version: v1.0
last_updated: "2026-08-08"
owner: "Founder"
classification: "Internal — Authoritative"
vault_path: "07_Operations/Recon-Reports/Vault-Index-Update-Proposal-v1.0.md"
tags:
  - vault-system
  - vault-index
  - proposal
  - audit
related:
  - "[[Vault-Index-v1.0]]"
  - "[Academy-Vault-Completion-Register-v1.0](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Academy-Vault-Completion-Register-v1.0.md)"
  - "[[00_Source-Research-Register]]"
---

# Vault Index Update Proposal v1.0

> **STATUS: PROPOSAL ONLY — No write to Vault-Index-v1.0.md has occurred.**
> Awaiting Founder ratification before any index edit.
>
> **Produced by:** Claude (build-governance engine), 2026-05-31
> **Task scope:** One-time explicitly-authorised inspection; does NOT widen standing write-scope.

---

## 1. Index Status

**Canonical Vault-Index path:** `00_Vault-System/Vault-Index-v1.0.md`
**Confirmed exactly one canonical copy:** YES

| Property | Value |
|---|---|
| Generated | 2026-05-27 21:39 |
| Generator | `00_Vault-System/scripts/generate-vault-index.py` v1.1 |
| File count at generation | 220 |
| Days stale (as of 2026-05-31) | 4 days |
| Current actual file count | ~320+ markdown files (see totals below) |

**Stray duplicate found:** `--help/00_Vault-System/Vault-Index-v1.0.md` (27 lines, truncated).  
This folder (`--help/`) is a shell-command artifact. Cannot be deleted by build-governance agent per NEVER-delete rule. **Flagged for manual deletion by Founder.** (See §5, Item 1.)

**Other whole-KB navigation/index files found:**

| File | Type | Notes |
|---|---|---|
| `00_Vault-System/Vault-Master-Architecture-v1.1.md` | structural | Already in index |
| `01_Canonical/AG-Second-Brain-Index.md` | map-of-content | Already in index |
| `02_Functions/07_Operations-and-PMO/Standing-Index-Registry-v1.0.md` | registry | Already in index |
| `03_Verticals/01_Distributor-OS/Distributor-OS-Master-KB-v1.0.md` | vertical KB front door | Already in index |
| `03_Verticals/02_MindFleet-Academy/_system/README.md` | system-document | Already in index |

No additional whole-KB navigation file was found that is not already tracked.

---

## 2. Recommended Mechanism

The Vault-Index is a **generated file** with a script (`generate-vault-index.py`). The correct update path is:

> **Re-run the generator** after the pending git commit resolves (HEAD.lock / index.lock held by Obsidian — see git status from session). This is safer and faster than hand-editing the index.

The diff below exists to (a) inform Founder of the scope of changes and (b) serve as a checklist to verify the regeneration was complete. If the generator is blocked, the diff provides the exact additions for a manual patch.

---

## 3. Stale Entries (remove on regeneration)

One file referenced in the current index no longer exists on the filesystem:

| Section in Index | File | Issue |
|---|---|---|
| `08_Templates` | `Research-Briefing-Template-v1.0.md` | **DELETED** — file absent from filesystem; git working-tree shows ` D` status. Index row must be dropped. |

The file was moved/deleted; `08_Templates/Research/vertical-intelligence-brief-template-v1.0.md` is the apparent replacement (new, not yet in index).

---

## 4. Missing Entries (add on regeneration)

Files confirmed to exist on the filesystem that are absent from the current index, grouped by vault section. All files are newer than the index generation timestamp (2026-05-27 21:39).

---

### 4.1 `01_Canonical` — 1 new file

| ADD | File | Notes |
|---|---|---|
| + | `01_Canonical/Architecture/Multi-Model-Hybrid-LCM-v1.0.md` | New architecture file, post-index |

---

### 4.2 `02_Functions` — 3 new files

| ADD | File | Notes |
|---|---|---|
| + | `02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Architecture-v1.0.md` | Added 2026-05-28 |
| + | `02_Functions/03_Engineering-and-Technology/Observability-and-Audit-Infrastructure-v1.0.md` | Added 2026-05-28 |
| + | `02_Functions/08_Legal-and-Governance/IP-Doctrine/I-equals-MC2-Doctrine-Extension.md` | IP doctrine extension, new region |

Note: `02_Functions/03_Engineering-and-Technology/Engineering-and-Technology-Blueprint-v1.0.md` is **already in the index** but was modified 2026-05-28 — its version/updated fields are stale. The generator will refresh these automatically.

---

### 4.3 `03_Verticals` — Academy canon additions (17 new canon files)

#### Canon Layer A — 7 new files (all with valid frontmatter, `doc_kind: tier1-chapter`, `agent_scope: tutor`)

| ADD | File |
|---|---|
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V1.1.2_Trustworthy-AI-Characteristics-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V1.2.2_OWASP-Top-10-Agentic-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V1.2.3_MITRE-ATLAS-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V2.2.3_ISO-IEC-42001-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V3.2.1_Model-Cards-System-Cards-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V3.2.2_Datasheets-for-Datasets-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/02_Canon-Layer-A/V3.2.3_AIBOM-Canon.md` |

#### Canon Layer B — 3 new files (all with valid frontmatter, `doc_kind: tier1-chapter`, `agent_scope: tutor`)

| ADD | File |
|---|---|
| + | `03_Verticals/02_MindFleet-Academy/03_Canon-Layer-B/V1.3.1_RBI-FREE-AI-Risk-Taxonomy-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/03_Canon-Layer-B/V2.3.2_RBI-FREE-AI-Framework-Canon.md` |
| + | `03_Verticals/02_MindFleet-Academy/03_Canon-Layer-B/V2.3.3_IndiaAI-Mission-Canon.md` |

#### Canon Layer C — 7 new files

| ADD | File | Notes |
|---|---|---|
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Foundational-Frameworks/V2.1.2_LCM-Architecture-Canon.md` | LCM chapter |
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Foundational-Frameworks/V2.1.3_I-equals-MC2-Canon.md` | I=MC² chapter |
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Foundational-Frameworks/V2.4.2_8-Layer-Architecture-Canon.md` | 8-Layer chapter |
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Priority-1-Frameworks/G0_Quintuple-AI-Governance-Framework-Canon.md` | New G0 canon |
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Priority-1-Frameworks/G1_Quintuple-Persona-Mesh-Architecture-Canon.md` | Canon replacement for G1 (old G1 without -Canon suffix still exists — see §5, Item 2) |
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md` | Canon replacement for G2 |
| + | `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md` | Canon replacement for G3 |

**Note on task spec discrepancy:** The task described "Layer-C family 2.4.1/2.4.2/2.4.3/2.4.4/2.4.5" — files V2.4.3, V2.4.4, V2.4.5 do NOT exist. This was confirmed by inspection. The Academy-Vault-Completion-Register is the authoritative source; the task spec was aspirational. Total Layer-C additions = 7, not 5+.

---

### 4.4 `03_Verticals` — Academy _system additions (6 new files)

| ADD | File |
|---|---|
| + | `03_Verticals/02_MindFleet-Academy/_system/Academy-Vault-Completion-Register-v1.0.md` |
| + | `03_Verticals/02_MindFleet-Academy/_system/Canon-ID-Crosswalk-v1.0.md` |
| + | `03_Verticals/02_MindFleet-Academy/_system/Chapter-Authoring-Standard-v1.0.md` |
| + | `03_Verticals/02_MindFleet-Academy/_system/Chapter-Authoring-Standard-v1.1.md` |
| + | `03_Verticals/02_MindFleet-Academy/_system/Chapter-Authoring-Standard-v1.2.md` |
| + | `03_Verticals/02_MindFleet-Academy/_system/Corpus-Parse-Check-v1.0.md` |

Additionally, 4 new chapter templates in `_system/templates/` and 2 superseded templates — see §5, Item 3 for Founder ruling on whether templates within Academy _system/ should appear in the Vault-Index.

---

### 4.5 `03_Verticals` — Platform vertical (entirely new section)

The entire `03_Verticals/03_MindFleet-Academy-Platform/` folder is absent from the index. Contents:

| ADD | File | Notes |
|---|---|---|
| + | `03_Verticals/03_MindFleet-Academy-Platform/MindFleet-Academy-Platform-Blueprint.md` | Platform blueprint |
| + | `03_Verticals/03_MindFleet-Academy-Platform/MindFleet-Academy-B2C-Blueprint-6Month.md` | Planning doc |
| + | `03_Verticals/03_MindFleet-Academy-Platform/MindFleet-Academy-B2C-Sprint-15Day.md` | Planning doc |
| + | `03_Verticals/03_MindFleet-Academy-Platform/00_Recon/Session-Recap-2026-05-30-Academy-Vault-Step1.md` | Step-1 session recap |
| + | `03_Verticals/03_MindFleet-Academy-Platform/00_Recon/Vault-Recon-Summary-v1.0.md` | Recon summary |

---

### 4.6 `03_Verticals` — New vertical stubs (5 new files)

Five new vertical front-door files exist that are entirely absent from the index:

| ADD | File |
|---|---|
| + | `03_Verticals/04_Pharma-OS/pharma-os-vertical-intelligence-brief-v1.0.md` |
| + | `03_Verticals/05_Logistics-OS/logistics-os-vertical-intelligence-brief-v1.0.md` |
| + | `03_Verticals/06_Collections-OS/collections-os-vertical-intelligence-brief-v1.0.md` |
| + | `03_Verticals/07_Clinic-OS/clinic-os-vertical-intelligence-brief-v1.0.md` |
| + | `03_Verticals/08_Edu-OS/edu-os-vertical-intelligence-brief-v1.0.md` |

---

### 4.7 `06_Research` — Source corpus additions

The current index shows only `College-Customer-Intelligence-Index-v1.0.md` under `06_Research`. The following are absent:

#### Academy Source-Research (11 normalized evidence reports + register):

| ADD | File |
|---|---|
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/00_Source-Research-Register.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-002_NIST-AI-RMF-1.0_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-004_OWASP-LLM-and-Agentic_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-005_MITRE-ATLAS_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-006_RBI-FREE-AI-Risk-Taxonomy_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-012_ISO-IEC-42001-2023_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-014_RBI-FREE-AI-Framework_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-015_IndiaAI-Mission_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-024_Model-Cards-and-System-Cards_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-025_Datasheets-for-Datasets_Evidence-Report.md` |
| + | `06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-026_AIBOM_Evidence-Report.md` |

#### Vertical Intelligence Briefs + Research (10 files, 5 verticals):

| ADD | File |
|---|---|
| + | `06_Research/03_Vertical-Intelligence/Clinic/Source-Research/clinic-os-deep-research-report-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Clinic/Source-Research/clinic-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Clinic/clinic-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Collections/Source-Research/collections-os-deep-research-report-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Collections/Source-Research/collections-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Collections/collections-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Education/Source-Research/edu-os-deep-research-report-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Education/Source-Research/edu-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Education/edu-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Logistics/Source-Research/logistics-os-deep-research-report-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Logistics/Source-Research/logistics-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Logistics/logistics-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Pharma/Source-Research/pharma-os-deep-research-report-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Pharma/Source-Research/pharma-os-vertical-intelligence-brief-v1.0.md` |
| + | `06_Research/03_Vertical-Intelligence/Pharma/pharma-os-vertical-intelligence-brief-v1.0.md` |

---

### 4.8 `07_Operations` — 3 new recon reports

| ADD | File |
|---|---|
| + | `07_Operations/Recon-Reports/Stage-H.0-P1-018-Upstream-Recon-2026-05-28.md` |
| + | `07_Operations/Recon-Reports/Stage-H.0b-P1-018-Governance-Recon-2026-05-28.md` |
| + | `07_Operations/Recon-Reports/Stage-J.0-P1-021-Observability-Recon-2026-05-28.md` |

---

### 4.9 `08_Templates` — 1 new file

| ADD | File | Notes |
|---|---|---|
| + | `08_Templates/Research/vertical-intelligence-brief-template-v1.0.md` | Apparent replacement home for deleted Research-Briefing-Template |

---

## 5. Ambiguous Items — Founder Ruling Required

The following items need a decision before the index can be finalized. The generator will include them IF they have parseable frontmatter and are in its scan path; the question is whether that is the desired behaviour.

---

**Item 1 — `--help/` stray folder (Action required — cannot auto-resolve)**

`--help/00_Vault-System/Vault-Index-v1.0.md` is a 27-line truncated copy of the Vault-Index, sitting in a `--help/` folder at the vault root. The build-governance agent cannot delete files. **Founder should manually delete `--help/` from the vault root.** The Vault-Index generator may or may not scan it; confirm after deletion.

---

**Item 2 — Superseded G1/G2/G3 originals in Priority-1-Frameworks**

The files `G1_Quintuple-Persona-Mesh-Architecture.md`, `G2_Quintuple-Governance-Cycle.md`, and `G3_Quintuple-Protocol-Stack.md` still exist alongside their new `-Canon.md` replacements. They have yaml-errors (were in the old index with that flag). **Ruling needed:** Should the originals be set to `status: superseded` in their frontmatter and linked to the Canon replacements? Or deleted? Currently both exist and the generator would show both.

---

**Item 3 — Academy _system templates (4 new + 2 superseded)**

`03_Verticals/02_MindFleet-Academy/_system/templates/` contains:
- `Chapter-Template-T1-Canon.md`, `Chapter-Template-T1-Delivery.md`, `Chapter-Template-T2-Canon.md`, `Chapter-Template-T2-Delivery.md` — active templates
- `_superseded/Chapter-Template-Tier1.md`, `_superseded/Chapter-Template-Tier2.md` — superseded

**Ruling needed:** Should the Academy-internal templates be tracked in the Vault-Index under `03_Verticals` (consistent with the generator's flat-per-section approach), or are they internal authoring infra that should be excluded from the index via a generator exclusion rule?

---

**Item 4 — Raw/unnormalized source files (6 files, no canonical frontmatter)**

The following files exist in `06_Research/03_Vertical-Intelligence/Academy/Source-Research/` but have non-canonical filenames and likely no proper frontmatter. They would appear as exceptions (no-frontmatter / yaml-error) in the regenerated index:

- `Artificial Intelligence Management System-research-report.md`
- `CC-015 — THE INDIAAI MISSION.md` (raw; normalized version exists as `CC-015_IndiaAI-Mission_Evidence-Report.md`)
- `CC-022 — Comparative Governance Approaches of Frontier AI Vendors.md` (untracked — CC-022 evidence report not yet normalized)
- `CC-024 Model Cards and System Cards for AI Transparency.md` (raw)
- `CC-025 — DATASHEETS FOR DATASETS.md` (raw)
- `CC-026 — AI Bill of Materials (AIBOM).md` (raw)

**Ruling needed:** (a) Should the raw files be normalized (renamed + frontmatter prepended) to match the `CC-NNN_..._Evidence-Report.md` pattern, or left as-is? (b) The CC-022 raw file is the only remaining Wave 3.3 evidence source — it needs normalization before CC-022 canon authoring can begin.

---

**Item 5 — `07_Operations/Cowork-Packets/` (10 files)**

Ten session operational packets exist:
`Stage-F+1-Multi-Model-Hybrid-LCM-Lock.md`, `Stage-G-Corrective-Engineering-Blueprint-v1.0.2-Patch.md`, `Stage-H.0` through `Stage-J.2`

**Ruling needed:** Are Cowork-Packets intended to be tracked in the Vault-Index, or treated as operational scratch (excluded)? They have no standardised frontmatter type.

---

**Item 6 — VI briefs duplicated across `03_Verticals/` and `06_Research/`**

Each vertical intelligence brief (Clinic, Collections, Education, Logistics, Pharma) appears in both:
- `03_Verticals/{04-08}/{vertical}-os-vertical-intelligence-brief-v1.0.md` — stub in the vertical folder
- `06_Research/03_Vertical-Intelligence/{Vertical}/` — canonical research location (with accompanying deep-research-report)

**Ruling needed:** Are both paths tracked in the index, or only the 06_Research canonical location? If the `03_Verticals/04-08/` copies are stubs/symlinks, one should be the single source of truth.

---

**Item 7 — `02_Functions/08_Legal-and-Governance/IP-Doctrine/source-research/` raw file**

`I = MC2 - Pressure-Testing the Energy-Intensity and De-Concentration Thesis.md` is a raw research document inside the IP-Doctrine source-research subfolder. **Ruling needed:** Is this in scope for the Vault-Index, or internal-exclude research infrastructure (similar to Academy Source-Research)?

---

**Item 8 — `_primary-docs/README.md`**

`06_Research/03_Vertical-Intelligence/Academy/Source-Research/_primary-docs/README.md` is a README for the NIST PDF archive folder. **Ruling needed:** Index or exclude?

---

## 6. Change Count Summary

| Category | Count |
|---|---|
| Stale entries to remove | 1 |
| Definite new entries to add | ~65 |
| Ambiguous entries pending ruling | ~25 |
| **Total file delta** | **~320 vs 220 in index** |

Breakdown of definite new entries: 01_Canonical (1) + 02_Functions (3) + 03_Verticals Academy canon (17) + 03_Verticals Academy _system (6) + 03_Verticals Platform (5) + 03_Verticals new vertical stubs (5) + 06_Research Academy evidence corpus (11) + 06_Research VI briefs/reports (15) + 07_Operations recon (3) + 08_Templates (1) = **67 definite new entries**.

---

## 7. Recommendation

1. **Resolve HEAD.lock / index.lock** (close Obsidian or run `rm .git/HEAD.lock .git/index.lock` from terminal) and commit the staged changes.
2. **Founder rules on Items 1–8** above before regeneration.
3. **Re-run `00_Vault-System/scripts/generate-vault-index.py`** — this is the correct, low-risk update path. The generator will automatically incorporate all 67+ new files, drop the deleted `Research-Briefing-Template`, and refresh stale version/date fields for modified files.
4. **Verify** the regenerated index file count exceeds 320 and all new canon files appear cleanly (no yaml-error flags for the Wave 3.3 files authored this session).

**NO write to Vault-Index-v1.0.md has occurred.** This proposal file is the only new file created.

---

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-08 | Status corrected draft → superseded: proposal actioned by commit 52c9d54 (2026-05-31) and index regenerated; frontmatter had silently lagged. | masterpod |
| v1.0 | 2026-05-31 | Initial proposal. Index recon covering all Wave 3.3 additions, IP-Doctrine region, Platform vertical, VI briefs, ops additions. 8 ambiguous items flagged. | Founder via Claude |
