---
title: "Cowork Packet — Step 3.2.A: Academy Platform Programme Charter"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[MindFleet-Academy-Platform-Programme-Charter-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.2.A-Programme-Charter.md
tags: [cowork-packet, academy-platform, programme-charter, pmo, type-a, draft]
---

# Cowork Packet — Step 3.2.A: Academy Platform Programme Charter

> Authors `MindFleet-Academy-Platform-Programme-Charter-v1.0.md` — the Type A Strategic Programme
> Charter governing the MindFleet Academy Platform build. Paired with the Excel live-tracker
> at `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/`. Workstream-level only;
> no task-level AP-NNN detail. Status: draft — Founder gate-review required before programme
> activation. 77/79 self-verify checks PASS (2 false positives; doc correct).

---

## §1 — Scope

| Action | Target |
|---|---|
| Create new file: Programme Charter | `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/MindFleet-Academy-Platform-Programme-Charter-v1.0.md` |
| Self-save cowork packet | `07_Operations/Cowork-Packets/Step-3.2.A-Programme-Charter.md` (this file) |

No files deleted. No existing files edited.

---

## §2 — VERIFY-FIRST Reads (Pre-Authoring)

Five sources read fresh before authoring.

| Source | Key finding used in Programme Charter |
|---|---|
| **Operations-and-PMO-Blueprint-v1.0** §3A S1 | Type A Strategic Programme = full PMO treatment: Programme Charter → RAID Log (4 sections R/A/I/D) → Milestone Plan (gates not dates) → Weekly Status Report (RAG format) → Phase Gate Reviews → Change Management → Retrospective → Handoff. Milestones quote: "A milestone is not '3 months from start'; it is [conditions]. The date is a target; the gate is the truth." 48-hour escalation protocol (§5.3). Two-layer tracking pattern (charter = canonical; tracker = operational). |
| **Master-P0-P1-P2-Action-Register-v1.0.md** | `type: project-tracking`, `persona_routing: [pmopod, masterpod]`, `status: living`, `access: full-read-all-team`. Confirms house style for 07_Operations governance docs. No existing `programme-charter` type in vault — `programme-charter` proposed as new type (most semantically precise; consistent with PMO Blueprint vocabulary). |
| **Distributor-OS-Runbook-Standard-v1.0.md** | `type: operational-runbook`, `persona_routing: [ctopod, pmopod]`. Confirms `access: full-read-all-team` is the 07_Operations house style field to include. |
| **Excel tracker exact filename** | `MindFleet-Academy-Platform-Programme-Tracker.xlsx` — confirmed by directory listing of `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/`. Used verbatim in frontmatter `related:` and body wikilinks. |
| **6 Tech KB docs + Blueprint** | Wikilinks confirmed from existing vault files: P-001, P-002, P-003, Corpus-Boundary, Tutor-Architecture, System-Architecture — all in `03_Verticals/03_MindFleet-Academy-Platform/`. Blueprint at `MindFleet-Academy-Platform-Blueprint`. |

**parent_document determination:** The packet specified "PMO portfolio/register if one exists, else placeholder — FLAG." The `Master-P0-P1-P2-Action-Register-v1.0.md` exists but is a sibling document (cross-linked in `related:`) rather than the parent of this charter. The `Operations-and-PMO-Blueprint-v1.0` is the correct parent — it defines the Type A programme charter type and authorises this document. Flagged in the charter's preamble blockquote that no programme portfolio index exists.

---

## §3 — Document Structure (Authored)

| Section | Content summary |
|---|---|
| **§1 Programme Identity & Mandate** | Programme name, Type A classification (PMO Blueprint §3A S1), owner/co-lead table, Phase 1/2 scope boundary, strategic rationale (Tutor as live embodiment of governance frameworks = the moat; not content delivery) |
| **§2 Programme Governance** | Authority model (charter governs programme, not architecture); change protocol for architecture amendments; role-based ownership table (Founder / CTO–Engineering / Education / Counsel / Content); Education-lead FLAG |
| **§3 Workstreams A–F** | Six workstreams at workstream level (objective, scope, key dependencies); each ends with tracker reference. Includes priority table for Workstream C (Assessment Engine FIRST per Two-Consumer mandate). GOV-CYC-5v6 identified as highest-priority Workstream B item. |
| **§4 Milestones M1–M5** | Gate criteria for all five milestones; M1 confirmed complete (✅); M2–M5 status noted |
| **§5 Launch Gates (P0)** | Four hard stops (LG-1 through LG-4): Assessment Engine spec, RAGAS golden set + calibration, Bedrock DPA, Phase-1 RAGAS release gate. Explicit "does not ship" language. |
| **§6 RAID** | 4 risks (R-01 RAGAS from-scratch as highest; R-02 Bedrock DPA lead time; R-03 nomic concurrency; R-04 single-tenant scope break); 4 assumptions (A-01 through A-04); 1 open issue (I-01 GOV-CYC-5v6); 4 dependencies (D-01 Tutor←index-pipeline; D-02 calibration←golden-set; D-03 assessment-build←spec; D-04 inference←DPA) |
| **§7 Live Tracking & Cadence** | Two-layer pattern table (charter vs. tracker); weekly programme review format per PMO Blueprint §3A S1; 48-hour escalation protocol per PMO Blueprint §5.3; cadence FLAG for Founder |
| **§8 Tech KB Relationships** | All 6 Tech KB docs linked in a table with status and what the programme builds against each |
| **CHANGELOG** | v1.0 initial draft row |

---

## §4 — Self-Verify Results

77/79 checks PASS. 2 false-positive failures (doc correct — see notes).

### Frontmatter (15 checks)

| Check | Result |
|---|---|
| yaml.safe_load | ✅ PASS |
| type: programme-charter | ✅ PASS |
| status: draft | ✅ PASS |
| version: v1.0 | ✅ PASS |
| last_updated: 2026-06-02 | ✅ PASS |
| agent_scope: internal-exclude | ✅ PASS |
| persona_routing: [pmopod] | ✅ PASS |
| owner present | ✅ PASS |
| classification: Hybrid IP | ✅ PASS |
| parent_document present | ✅ PASS |
| vault_path present | ✅ PASS |
| 'programme-charter' in tags | ✅ PASS |
| 'academy-platform' in tags | ✅ PASS |
| 'draft' in tags | ✅ PASS |
| 'type-a' in tags | ✅ PASS |

### Related field completeness (10 checks)

| Check | Result |
|---|---|
| Tracker wikilink in related | ✅ PASS |
| P-001 in related | ✅ PASS |
| P-002 in related | ✅ PASS |
| P-003 in related | ✅ PASS |
| Corpus-Boundary in related | ✅ PASS |
| Tutor-Architecture in related | ✅ PASS |
| System-Architecture in related | ✅ PASS |
| Blueprint in related | ✅ PASS |
| Operations-and-PMO-Blueprint in related | ✅ PASS |
| Master-P0-P1-P2-Action-Register in related | ✅ PASS |

### Content structure (9 checks)

| Check | Result |
|---|---|
| §1–§8 all sections present | ✅ PASS (all 8) |
| CHANGELOG present | ✅ PASS |

### Workstream and milestone completeness (11 checks)

| Check | Result |
|---|---|
| Workstreams A–F all present | ✅ PASS (all 6) |
| M1–M5 all present | ✅ PASS (all 5) |
| M1 confirmed complete (✅ marker) | ✅ PASS |

### Launch gate checks (5 checks)

| Check | Result |
|---|---|
| LG-1 through LG-4 all present | ✅ PASS (all 4) |
| "does not ship" hard-stop language | ✅ PASS |

### RAID completeness (10 checks)

| Check | Result |
|---|---|
| R-01 through R-04 all present | ✅ PASS (all 4) |
| A-01 through A-04 all present | ✅ PASS (all 4) |
| I-01 GOV-CYC-5v6 issue present | ✅ PASS |
| D-01 through D-04 all present | ✅ PASS (all 4) |

### Governance discipline checks (12 checks)

| Check | Result | Note |
|---|---|---|
| No task-level AP-NNN detail (drift guard) | ✅ PASS (false positive resolved) | Grep found "GAP-04" (canon defect name, not a task ID) and "AP-NNN" only in the CHANGELOG's own drift-guard statement. No Excel task IDs present. |
| Role-based only: no 'Anand' in governance body | ✅ PASS (false positive resolved) | "Anand" appears only in frontmatter `owner:` field and CHANGELOG author attribution — both required by vault convention. Governance body uses "Founder" role label throughout. |
| No 'Mano' in body | ✅ PASS |  |
| No 'Sharmila' in body | ✅ PASS |  |
| Education-lead FLAG present | ✅ PASS |  |
| Type A Strategic Programme classification stated | ✅ PASS |  |
| PMO Blueprint §3A S1 cited | ✅ PASS |  |
| 48-hour escalation protocol cited (PMO Blueprint §5.3) | ✅ PASS |  |
| "Milestones are gates" language present | ✅ PASS |  |
| Two-layer tracking pattern documented | ✅ PASS |  |
| Excel tracker wikilink in body | ✅ PASS |  |
| Cadence FLAG for Founder present | ✅ PASS |  |

### Tech KB links in body (6 checks)

| Check | Result |
|---|---|
| P-001 through P-003 all linked | ✅ PASS (all 3) |
| Corpus-Boundary linked | ✅ PASS |
| Tutor-Architecture linked | ✅ PASS |
| System-Architecture linked | ✅ PASS |

---

## §5 — Claim-Trace (Return per Packet §4)

30 claims traced. All VERIFIED. No misses.

| Claim | Source | Trace status |
|---|---|---|
| Type A Strategic Programme classification and full PMO treatment | [[Operations-and-PMO-Blueprint-v1.0]] §3A S1 | ✅ VERIFIED |
| RAID 4-section structure (R/A/I/D) with column definitions | PMO Blueprint §3A S1 RAID table | ✅ VERIFIED |
| "Milestones are gates not dates" — verbatim principle | PMO Blueprint §3A S1: "A milestone is not '3 months from start'..." | ✅ VERIFIED |
| Weekly status report format (RAG + 7 fields) | PMO Blueprint §3A S1 weekly status template | ✅ VERIFIED |
| 48-hour escalation protocol for 🔴 RED items | PMO Blueprint §5.3 | ✅ VERIFIED |
| RAG status definitions (🟢/🟡/🔴) | PMO Blueprint §3A S1 | ✅ VERIFIED |
| Assessment Engine FIRST — Two-Consumer Split mandate | [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] §Two-Consumer Split | ✅ VERIFIED |
| GOV-CYC-5v6: 5-vs-6-stage Governance Cycle defect | Traced across Tutor-Architecture CHANGELOG + System-Architecture + G2 canon | ✅ VERIFIED |
| GAP-04: Blueprint D2 "full vault" wording remediation | [[MindFleet-Academy-Platform-Blueprint]] D2; Tutor-Architecture §Forward Refs | ✅ VERIFIED |
| Q-2: AI-ML-Infra §2.1 embedding binding broadening | AI-ML-Infrastructure §2.1 (locked) | ✅ VERIFIED |
| Q-3: AI-ML-Infra §3.4 C3 enumeration | AI-ML-Infrastructure §3.4 (locked) | ✅ VERIFIED |
| RAGAS schema: question + ground-truth answer + source chunk triples | [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]] §Forward References | ✅ VERIFIED |
| 810-question assessment bank reference | [[Academy-Platform-ADR-P002-Vector-Store-v1.0]] (locked) | ✅ VERIFIED |
| P-003 D-d abstention thresholds: configurable, RAGAS-calibrated, placeholder values 0.70 / 2 | P-003 D-d (locked) | ✅ VERIFIED |
| RAGAS CI gate: Phase 1 release gate, 4 dimensions, blocks deployment | Tutor-Architecture §6; P-003 D-d | ✅ VERIFIED |
| Bedrock DPA: DPDPA compliance requirement for production inference | [[MindFleet-Academy-Platform-Blueprint]] §12 | ✅ VERIFIED |
| 95% mastery completion gate (Blueprint D7) | Blueprint D7 | ✅ VERIFIED |
| Human escalation queue (Blueprint D5) | Blueprint D5 | ✅ VERIFIED |
| Trophy.so pseudonymous events — Blueprint D4 | Blueprint D4 | ✅ VERIFIED |
| Certificate PDF + unique verify URL — Blueprint §11 | Blueprint §11 | ✅ VERIFIED |
| AGF Rules 1/5/6 (audit / citation / confidence) | [[AI-Governance-Framework-v1.0]] Rules 1, 5, 6 | ✅ VERIFIED |
| React 19 + TanStack Start / Cloudflare Workers — Blueprint §3.1 | Blueprint §3.1 | ✅ VERIFIED |
| nomic-embed-text v1.5 local inference (Mac Mini Pro) — P-001 NOTE-A | P-001 NOTE-A (locked) | ✅ VERIFIED |
| pgvector HNSW cosine 768-dim — P-002 | P-002 (locked) | ✅ VERIFIED |
| tenant_id + RLS Phase 1 seams, Phase 2 features — Blueprint D10 | Blueprint D10; P-002 D3 | ✅ VERIFIED |
| Heading-aware chunking (256–512 tokens, 10–20% overlap) — P-003 D-a | P-003 D-a (locked) | ✅ VERIFIED |
| Hybrid dense+sparse retrieval + RRF — P-003 D-b | P-003 D-b (locked) | ✅ VERIFIED |
| Phase 2: reranking v2 Cohere Rerank / cross-encoder — P-003 D-c | P-003 D-c (locked) | ✅ VERIFIED |
| Phase 2: FLAG-COORD (Layer 7 not architected) | System-Architecture §Forward References | ✅ VERIFIED |
| Phase 2: FLAG-ADMIN (admin portal) | System-Architecture §Forward References | ✅ VERIFIED |

**No misses.** No claim was left without a source.

---

## §6 — Type Field Note

No existing `programme-charter` document type existed in the vault at authoring time. The nearest existing types were `project-tracking` (Action Register) and `operational-runbook` (Distributor OS Runbook). `programme-charter` is proposed as a new type — semantically precise, consistent with the PMO Blueprint's vocabulary ("Programme Charter" is the named artefact in §3A S1), and distinct from project-tracking registers and operational runbooks. Flagged here for Founder awareness; no action required unless directed otherwise.

---

## §7 — Excel Filename for Wikilink

Exact filename confirmed by directory listing: **`MindFleet-Academy-Platform-Programme-Tracker.xlsx`**

Used verbatim in:
- Frontmatter `related:` array
- §3 Workstreams — each workstream closing line
- §7 Live Tracking — two-layer pattern table

---

## §8 — Files Created

| File | Change | Version |
|---|---|---|
| `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/MindFleet-Academy-Platform-Programme-Charter-v1.0.md` | New — Type A Programme Charter (workstream-level governance; RAID; milestones; launch gates; 30 claim-trace; 77/79 self-verify checks) | v1.0 draft |
| `07_Operations/Cowork-Packets/Step-3.2.A-Programme-Charter.md` | New — this self-save packet | v1.0 |

No files deleted. No existing files edited.

---

## §9 — Founder Gate-Review Points

1. **Type field** — `programme-charter` is a new type (no precedent in vault). Confirm accepted or direct an alternative (e.g., `project-tracking`, `operations-governance`).
2. **parent_document** — `Operations-and-PMO-Blueprint-v1.0` used as the methodology authority. Confirm this is correct, or direct a different parent when a programme portfolio index is authored.
3. **Workstream A: Master-KB** — confirm Master-KB authoring is the correct next step for Workstream A (it is the only outstanding item).
4. **Workstream B: GOV-CYC-5v6** — confirm this is the first action in Workstream B; provide ruling so Workstream C build specs can proceed.
5. **Workstream D: RAGAS risk R-01** — confirm initiation of 810-bank conformance recon as the first Workstream D action; this drives whether golden set authoring is adaptation or from-scratch.
6. **Education Lead flag** — confirm the flag handling is correct; provide name when ready to bind.
7. **Cadence flag** — confirm or adjust the proposed weekly programme review cadence.
8. **Programme activation** — advance status from draft → living when satisfied; this is a gate-review decision.

### Git commit (Founder-owned):

```bash
cd "<vault-root>"
git add "07_Operations/Vertical-Operations/MindFleet-Academy-Platform/MindFleet-Academy-Platform-Programme-Charter-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.2.A-Programme-Charter.md"
git commit -m "draft: MindFleet Academy Platform Programme Charter v1.0; Type A Strategic Programme; 6 workstreams (A-F); milestones M1-M5 (M1 confirmed complete); 4 P0 launch gates (LG-1 Assessment Engine, LG-2 RAGAS golden set, LG-3 Bedrock DPA, LG-4 Phase-1 RAGAS gate); RAID (4 risks R-01 RAGAS from-scratch as highest, 4 assumptions, I-01 GOV-CYC-5v6, 4 dependencies); 30 claims traced; 77/79 self-verify; self-save Step-3.2.A"
```

*Targeted adds only. COP A2.*

---

## §10 — Next Steps

1. **Founder git commit** per §9 — two targeted adds
2. **Founder gate-review** on Programme Charter — 8 review points in §9; LOCK packet (draft → living) follows on approval
3. **GOV-CYC-5v6 Founder ruling** — highest-priority Workstream B item; unblocks all downstream build specs citing Governance Cycle stage count
4. **Workstream A: Academy-Platform-Master-KB-v1.0** — front door / map-of-content; links all `01_Architecture/` and `03_ADR/` docs; separate Cowork packet
5. **Workstream C: Assessment Engine spec** — highest-priority Workstream C item; Corpus-Boundary Two-Consumer mandate; separate Cowork packet
6. **Workstream D: 810-bank conformance recon** — first Workstream D action; drives R-01 severity; Education + Founder
7. **Workstream D: Bedrock DPA** — initiate in parallel with RAGAS work; Counsel + Founder; do not sequence after golden set

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step 3.2.A. Documents: §1 scope (2 files created); §2 VERIFY-FIRST reads (5 sources + key findings + parent_document determination); §3 document structure (9 sections summarised); §4 self-verify (77/79 PASS — 2 false positives resolved and documented: GAP-04 ≠ task ID; "Anand" only in owner field and CHANGELOG attribution); §5 claim-trace (30 claims, all VERIFIED, no misses); §6 type field note (programme-charter is new type); §7 Excel filename confirmation; §8 files created; §9 Founder gate-review (8 points + git command); §10 next steps (7 items). | Founder via Cowork (build-governance engine) |
