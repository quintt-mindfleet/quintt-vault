---
title: Version Control Discipline
type: system-document
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-05-10
owner: Founder
tags: [system, version-control, change-management]
---

# Version Control Discipline

> **Purpose:** Defines the canon update protocol for MindFleet Academy. Every chapter, decision, framework, and document follows this discipline. Mirrors the version-control approach established in `Canonical-Facts.md` of the Quintuple-KB.
>
> **Operating principle:** When any external document conflicts with this vault, this vault wins. When any vault file conflicts with [[Canon-Decisions-Log]], the Decisions Log wins. Versions track change provenance — they are never deleted, only superseded with explicit notation.

---

## VERSION TAXONOMY

MindFleet Academy uses a three-tier version numbering system, locked per [[Canon-Decisions-Log]] D6.

### Major Version (v1.0, v2.0, v3.0)
**Definition:** Substantial architectural change to the canon. New chapters added, chapters restructured, verticals modified, or fundamental framework revisions.

**Examples that warrant major version increment:**
- Adding new chapter (e.g., Priority 2 framework G4 Decision Lineage Architecture moves from deferred to active in canon v2.0)
- Restructuring vertical composition (e.g., splitting Data Governance Foundations into two verticals)
- Adopting new operating model (e.g., adding a Tier 2.5 between Tier 2 and Tier 3)
- Reversing a locked decision (e.g., F4 reversal to per-regulator chapters)

**Cadence:** Major versions targeted annually, aligned with academic calendar.
**Approval required:** Founder + Education Lead joint approval, documented in [[Canon-Decisions-Log]]

### Minor Version (v1.1, v1.2, v1.3)
**Definition:** Content updates within existing canon structure. No architectural changes; only refresh or refinement of existing chapters.

**Examples that warrant minor version increment:**
- Updated regulatory citations (DPDPA implementing rules, RBI sector circulars)
- Updated case studies from Quintuple production deployment
- Quintuple commentary refresh on Layer A external frameworks (NIST AI RMF, EU AI Act, etc.)
- Corrected errata, improved learning outcomes, refined assessment rubrics

**Cadence:** Every 6 months (April, October).
**Approval required:** Education Lead approval; Founder review for content involving Layer C proprietary frameworks.

### Patch Version (v1.0.1, v1.0.2)
**Definition:** Tactical fixes — typos, broken links, formatting corrections, missed cross-references.

**Cadence:** As needed, typically batched weekly.
**Approval required:** Document owner only.

---

## CANON v1.0 BASELINE (LOCKED 2026-05-10)

**Contents at v1.0:**
- 3 Verticals (AI Risk Literacy / AI Governance Architecture / Data Governance Foundations)
- 11 Subjects across the 3 verticals
- 27 confirmed chapters + 3 Tier-3 reserve chapters = 30 total
- Tier 1 / Tier 2 / Tier 3 distributions per [[03_Tier-Maps]]
- Layer composition: 9 Layer A (Global), 6 Layer B (Indian-Anchored), 12 Layer C (Quintuple Proprietary)
- Capstone-readiness checkpoints per Approval 6-B integrated
- Three Priority 1 framework authoring targets (G1, G2, G3) with workload estimates

**v1.0 supersedes:**
- All prior Mindfleet Academy proposal versions
- Initial vague three-tier ₹1,000 fellowship model (per Session Summary "DISPROVED 1")

---

## ROADMAP — PLANNED VERSION INCREMENTS

### Canon v1.0 → v1.1 (October 2026)
**Trigger:** First 6-month interval post-launch.
**Expected updates:**
- DPDPA implementation rule clarifications post-November 2025 notification
- RBI sector circular updates
- Quintuple Year 1 production case studies added to Layer C chapters
- Errata and improvements based on first SIASC cohort feedback

### Canon v1.1 → v1.2 (April 2027)
**Trigger:** Pre-Year 2 launch refresh.
**Expected updates:**
- SIASC Year 1 cohort outcomes documented
- FDP curriculum refinements based on faculty feedback
- New Layer A framework citations (NIST AI RMF profile updates, EU AI Act high-risk implementation guidance)

### Canon v1.x → v2.0 (June 2027 — Year 2 launch)
**Major version increment.** Triggered by Year 2 unlock gate per [[05_Five-Year-Operating-Arc]].

**Expected major changes:**
- Priority 2 framework chapters added (G4 Decision Lineage Architecture, G5 Anomaly Governance Cycle, G6 Persona Architecture for Enterprise AI)
- Indian Sector Regulators chapter potentially expanded (revisit F4 decision)
- India-Specific AI Risk Patterns becomes its own chapter (DPI-anchored AI / Multilingual AI / Agricultural AI deeper treatment)
- G7 (DPI-Anchored AI Governance) authored and added per F5
- Tier 2 expansion to 54-60 hours operationalised (per Approval 4-B)
- Tier 3 reserve chapters potentially expanded to 5-6 from current 3

**Approval gates for v2.0:**
- Year 1 Foundation gate must close (NPS ≥ 8 / 3 capstones / FDP delivered / Canon v1.0 documented)
- Founder + Education Lead joint approval
- Documented in [[Canon-Decisions-Log]] with full v2.0 changelog

### Canon v2.0 → v3.0 (June 2028 — Year 3 launch)
**Triggered by Year 3 Multiplication unlock gate.** Expected to align with TNSDC / AICTE / NSDC empanelment positioning.

---

## CHANGE-MANAGEMENT PROTOCOL

When any vault file is updated:

### 1. Update YAML Frontmatter
```yaml
last_updated: YYYY-MM-DD
canon_version: v1.X
status: [draft | review | locked]
```

### 2. Append to Changelog Section
Every MD file ends with a Changelog table:
```markdown
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-10 | Initial creation | [Author] |
| v1.0.1 | 2026-05-15 | Fixed broken cross-link to Naming-Conventions | [Author] |
| v1.1 | 2026-10-15 | Added SIASC Year 1 cohort feedback section | [Author] |
```

### 3. Cross-Reference Update
If the change affects relationships between files:
- Update `prerequisites:` and `related:` in YAML frontmatter
- Verify Obsidian backlinks remain valid
- Update parent index files (e.g., `_Vertical-1-Index.md`)

### 4. Decision Log Update (for major changes)
Major version increments require entry in [[Canon-Decisions-Log]] with:
- Decision ID
- Date
- Decision text
- Rationale
- Status: LOCKED v2.0 (or whatever version)
- Cross-reference to affected chapters

### 5. Open Questions Register Update
If a change resolves an open question, move it from [[Open-Questions-Register]] to [[Canon-Decisions-Log]] with explicit cross-reference.

---

## NEVER-DELETE PRINCIPLE

> **Files are never deleted from the vault. Only superseded.**

**When a chapter is removed from canon (e.g., merged into another):**
- The MD file is moved to `99_Archive/` folder
- YAML frontmatter status changed to `superseded`
- Header note added: `> SUPERSEDED — see [[New-Location-Chapter]]. Original content preserved for historical reference.`
- Cross-references in active vault redirected

**When a decision is reversed:**
- Original Decisions Log entry marked SUPERSEDED with notation
- New entry created with explicit reference to superseded decision
- Both remain in the log; never delete

**Why this matters:** Canon authorship requires defensibility. Future regulatory questions, accreditation audits, or competitor analyses may reference earlier framings. Preservation of intellectual history is non-negotiable.

---

## VERSION TRACKING IN OBSIDIAN

Each MD file's version is tracked in three places:

1. **YAML frontmatter** — `canon_version: v1.0`
2. **Changelog table** at end of file
3. **Cross-references** to other files include version-aware links where relevant

**Obsidian queries enabled by this discipline:**
- Show all files at `canon_version: v1.0`
- Show all files updated in last 30 days
- Show all files marked `status: superseded`
- Show all `#status/draft` files needing v1.0 finalisation

---

## FRAMEWORK VERSION TRACKING (FOR LAYER C QUINTUPLE PROPRIETARY)

Quintuple proprietary frameworks have their own version discipline, tracked separately from canon versions:

| Framework | Current Version | Last Updated | Notes |
|---|---|---|---|
| 8-Layer Architecture | v1.0 | 2026-04 | Authored in Quintuple-KB |
| LCM (Brain/Eyes/Hands) | v1.0 | 2026-04 | Authored in Quintuple-KB |
| Autonomous Enterprise category | v1.0 | 2026-04 | Authored in Quintuple-KB |
| I = MC² | v1.0 | 2026-04 | Authored in Quintuple-KB |
| Three-Layer Context Model | v1.0 | 2026-04 | Authored in Quintuple-KB |
| Balloon Principle | v1.0 | 2026-04 | Authored in Quintuple-KB |
| Founder Risk Model | v1.0 | 2026-04 | Authored in Quintuple-KB |
| AI Risk Periodic Table (Quintuple-branded) | v0.x — Authoring pending | TBD | Quintuple-branded transformation of open-source visual |
| AI Governance Framework (Quintuple-branded) | v0.x — Authoring pending | TBD | Quintuple-branded transformation |
| 8 Pillars of Data Governance (Quintuple-branded) | v0.x — Authoring pending | TBD | Quintuple-branded transformation |
| 6-Stage Governance Cycle (G2) | v0.x — Authoring pending | TBD | Priority 1 authoring target |
| MindFleet Protocol Stack (G3) | v0.x — Authoring pending | TBD | Priority 1 authoring target |
| MindFleet Persona Mesh Architecture (G1) | v0.x — Authoring pending | TBD | Priority 1 authoring target |

**Discipline:** When a framework version updates, the chapter teaching it in the canon must be reviewed for v1.x or v2.0 increment as appropriate.

---

## DOCUMENTATION PRODUCTION WAVE TRACKING

Wave-based production allows progressive vault build-out:

| Wave | Scope | Target |
|---|---|---|
| **Wave 1** | Foundation documentation (`_system/` + `00_Foundation/` = 11 files) | 2026-05-10 (this batch) |
| **Wave 2** | Workstream completion (WS2.4, WS2.5, WS2.6 outputs added) | After WS2.4-2.6 execute |
| **Wave 3** | Chapter content (full content for 27 chapters + 3 reserve) | After G1/G2/G3 authoring + Wave 2 |
| **Wave 4** | Tier maps + capstone specifications + FDP curriculum | Pre-SIASC June 2026 launch |
| **Wave 5** | Operational templates (MoU, FDP delivery, hackathon design, internship pipeline) | As workstreams 3-7 complete |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-10 | Initial Version Control Discipline document created during Wave 1 Foundation Documentation | Foundation team |

---

> **End of Version Control Discipline.** Reference this document before making any update to canon content. Update [[Canon-Decisions-Log]] for any version increment.
