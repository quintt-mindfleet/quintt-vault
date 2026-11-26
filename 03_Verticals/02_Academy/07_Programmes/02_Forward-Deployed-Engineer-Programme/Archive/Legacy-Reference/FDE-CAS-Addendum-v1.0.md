---
title: "FDE Chapter Authoring Standard — Addendum to CAS v1.2"
type: system-document
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-29
owner: Anand Ganesan (Founder & MD)
classification: internal
agent_scope: internal-exclude
priority: P0-foundational
persona_routing:
  - masterpod
  - ctopod
vault_path: "03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/FDE-CAS-Addendum-v1.0.md"
tags: [system-document, authoring-standard, fde, frontmatter, curriculum, academy, addendum, internal-exclude]
related:
  - "[Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md)"
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[03_Three-Layer-Canon-Composition-v1.1](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/00_Foundation/03_Three-Layer-Canon-Composition-v1.1.md)"
  - "[04_SMART-Gatekeeping-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/00_Foundation/04_SMART-Gatekeeping-Methodology.md)"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
---

# FDE Chapter Authoring Standard — Addendum to CAS v1.2

> **Purpose:** Extends `[Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md)` to govern the 36 chapters of
> the FDE Programme. CAS v1.2 remains authoritative for everything not changed here.
> Where this addendum is silent, CAS v1.2 governs.
>
> **Status:** v1.0 DRAFT · 2026-10-29 · Requires ratification before strand F1 authoring.

---

## §1 — RELATIONSHIP TO CAS v1.2

CAS v1.2 was authored for the AI Governance Programme: 27 chapters across three verticals,
two tiers, classroom delivery, trainer apparatus paired per chapter.

FDE is a different object. It is 36 chapters across five strands, twelve units, self-paced
delivery, no trainer, and a different assessment spine. It inherits CAS v1.2's *method*
and requires its own *contract*.

| Inherited unchanged from CAS v1.2 | Extended or changed by this addendum |
|---|---|
| `related:` block-list format (§2) | Frontmatter key set (§3, §4) |
| Chunk-boundary guidance (§6) | Folder structure (§6) |
| Citation convention (§5) | Segment budget (§8) |
| Chapter/delivery conceptual split (§10) | **Delivery-file pairing removed** (§2) |
| Naming discipline | Chapter ID convention (§5) |

---

## §2 — THE STRUCTURAL CHANGE: FDE IS CANON-ONLY

CAS v1.2 §10 requires every canon chapter to have a paired delivery file containing
trainer apparatus — hour-by-hour outlines, answer keys, marking rubrics, facilitation notes.

**FDE has no trainer. FDE therefore has no delivery files.**

The AI Governance Programme was authored for classroom delivery and decommissioned that
model. Carrying delivery-file pairing into FDE would recreate, in documentation, exactly
the trainer-scaling bottleneck the MindFleet Academy Platform exists to remove.

| Concern | AI Governance | FDE |
|---|---|---|
| Teaching content | canon file (`agent_scope: tutor`) | canon file (`agent_scope: tutor`) |
| Answer keys, rubrics | delivery file, paired, `internal-exclude` | **centralised apparatus**, `internal-exclude` |
| Pairing mechanism | `delivery_pair` wikilink | **none** |
| Trainers | faculty, FDP-certified | **none** — platform delivers |

**Consequences for authoring:**

1. The `delivery_pair` key is **not used** in any FDE chapter. Its absence is correct, not
   an omission.
2. FDE apparatus lives in `02_Apparatus/` as separate documents covering a whole strand or
   unit — not one file per chapter.
3. Nothing that would be trainer-only material may appear in a canon chapter. If a lesson
   needs an answer revealed to the student, that reveal is governed by the Assessment
   Engine (`canonical_answer` returned post-submit), not by a delivery file.

---

## §3 — COMPLETE FRONTMATTER KEY SET

**Required for every FDE lesson chapter:**

| Key | Required | Value / format | Notes |
|---|---|---|---|
| `title` | Yes | String, no chapter-ID prefix | CAS v1.2 §4.1 |
| `type` | Yes | `canon-chapter` | Content descriptor, NOT the access filter. See §7. |
| `programme` | Yes | `fde` | New in this addendum. |
| `strand` | Yes | `F1` \| `F2` \| `F3` \| `F4` \| `F5` | |
| `strand_title` | Yes | String | Human-readable strand name. |
| `unit_id` | Yes | `U1` … `U12` | One unit = one platform module = one week. |
| `week` | Yes | Integer `1`–`12` | Must agree with `strand` per Blueprint §2.2. |
| `layer` | Yes | `A` \| `B` \| `C` | Per Blueprint §3.3 assignment. |
| `chapter_id` | Yes | Quoted string, `"F1.1.1"` | Always quoted. Prevents float parsing. |
| `doc_kind` | Yes | `fde-chapter` | See §4. |
| `canon_role` | Yes | `standalone` \| `synthesis` | `sector-source` not used in FDE. |
| `level` | Yes | `"5"` \| `"6"` \| `"7"` | Conceptual difficulty band, not academic level. Quoted. |
| `tool_volatility` | Yes | `durable` \| `fast` | Per Blueprint §3.5. |
| `durable_core` | **Yes when `fast`** | One sentence | Authoring gate. Absent on a `fast` chapter = non-compliant. |
| `sandbox_required` | Yes | `false` \| `pyodide` \| `browser-ts` \| `none-role-play` | Per Blueprint §8.2. |
| `total_minutes` | Yes | `200` | All FDE lessons are 200 minutes. |
| `segments` | Yes | YAML list | Must sum to `total_minutes`. See §8. |
| `status` | Yes | `draft` \| `living` \| `locked` \| `superseded` | New chapters start `draft`. Promotion requires Founder ratification. |
| `version` | Yes | `v1.0` | Frozen at promotion. |
| `last_updated` | Yes | `YYYY-MM-DD` | |
| `owner` | Yes | `Founder` | |
| `classification` | Yes | `internal` | FDE chapters are tutor-grounded, not publicly classified. |
| `agent_scope` | Yes | `tutor` | Sole C3 admission filter. Never `internal-exclude` on a lesson. |
| `vault_path` | Yes | Quoted, no `Quintuple-KB/` prefix | CAS v1.2 §1.3 dominant-corpus form. |
| `canon_version` | Recommended | `v1.0` | |
| `tags` | Yes | YAML block list | See §9. |
| `lms_metadata` | Yes | Nested block | See §9. |
| `multi_modal_extensibility` | Yes | Nested block | See §9. |
| `related` | Yes if cross-refs exist | Block list, quoted wikilinks | CAS v1.2 §2 format only. |
| `attribution` | Layer A/B only | String | Omit on Layer C. |
| `source` | Layer A/B only | String | Omit on Layer C. |
| `trademark` | Layer C only, if trademarked | String | |

**Keys that must NOT appear on an FDE chapter:**

`delivery_pair` · `parent_chapter` · `prerequisites_required` (use `lms_metadata.prerequisites`) ·
`vertical` · `subject` (AI Governance taxonomy — FDE uses `strand` / `unit_id`) ·
`tier` · `authoring_priority`

**Known enum gap (recorded, not fixed here):** `type: canon-chapter` is not in the VMA
type enum that `generate-vault-index.py` validates against, so FDE chapters will be flagged
`non-canonical-type`. All 29 existing Academy chapters already carry this flag. FDE is
consistent with the corpus rather than adding a new violation class. Tracked as open item
O6 in the Blueprint. Do not "fix" it by changing `type`.

---

## §4 — doc_kind VOCABULARY

| `doc_kind` | Applies to | `agent_scope` |
|---|---|---|
| `fde-chapter` | The 36 canon lessons | `tutor` |
| `fde-apparatus` | MCQ bank, SA bank, rubrics, faculty protocol | `internal-exclude` |
| `fde-capstone-brief` | Capstone scenarios A–D, student-facing | `tutor` |
| `fde-governance` | Blueprint, this addendum, strand registers | `internal-exclude` |

---

## §5 — NAMING AND ID CONVENTION

### 5.1 Chapter ID

Format: `F{strand}.{unit-within-strand}.{lesson}`

The middle number is the unit's index **within its strand**, not the global week. Both are
present in frontmatter (`chapter_id` and `week`), and they must agree with Blueprint §2.2.

Worked examples:

| `chapter_id` | `strand` | `unit_id` | `week` |
|---|---|---|---|
| `F1.1.1` | F1 | U1 | 1 |
| `F2.2.3` | F2 | U4 | 4 |
| `F3.1.2` | F3 | U6 | 6 |
| `F5.3.3` | F5 | U12 | 12 |

### 5.2 Filename

`{chapter_id}_{kebab-case-title}.md` — no spaces, no em-dashes.

| `chapter_id` | Filename |
|---|---|
| `F1.1.1` | `F1.1.1_Python-as-an-Integration-Language.md` |
| `F2.3.3` | `F2.3.3_ReAct-Multi-Agent-and-MCP.md` |

The full 36-row slug table is authoritative in Blueprint §2.4. Do not invent a slug.

---

## §6 — FOLDER STRUCTURE AND PLACEMENT

```text
03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/
├── FDE-Programme-Blueprint-v1.0.md governance
├── FDE-CAS-Addendum-v1.0.md governance (this file)
├── 01_Canon/
│ ├── F1-Foundations-and-Core-Engineering/
│ ├── F2-Applied-AI-and-Agentic-Systems/
│ ├── F3-Enterprise-Integration-and-Architecture/
│ ├── F4-Evaluation-Safety-and-Observability/
│ └── F5-Consulting-and-Customer-Delivery/
├── 02_Apparatus/ internal-exclude
│ ├── Assessment-Bank/
│ ├── Rubrics/
│ └── Faculty-Protocol/
├── 03_Capstone/ scenarios tutor · rubric apparatus
└── _system/
└── Strand-Registers/ per-strand authoring state
```

**Placement rule:** a document goes where its `agent_scope` says it may be read. Nothing
under `02_Apparatus/` may carry `agent_scope: tutor`. Nothing under `01_Canon/` may carry
`agent_scope: internal-exclude`.

Directories are created when the first file lands in them. Do not scaffold empty folders.

---

## §7 — agent_scope ASSIGNMENT

Governing document: `[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]`.
C3 admission is `agent_scope: tutor`; absent or any other value is excluded at index-build.
Filter on `agent_scope`, never on `type`.

| Artefact | `agent_scope` |
|---|---|
| Lesson chapters (36) | `tutor` |
| Capstone scenario briefs A–D | `tutor` |
| MCQ items and `correct_option` | `internal-exclude` |
| SA items and `canonical_answer` | `internal-exclude` |
| Capstone rubric and dimension anchors | `internal-exclude` |
| Faculty exception protocol | `internal-exclude` |
| Blueprint, addendum, strand registers | `internal-exclude` |

**The single highest-risk authoring error in this programme** is a lesson file that also
contains its quiz questions and answers. Once embedded, an answer key is reachable by any
semantically similar student query, and no query-time guard can compensate. If a lesson
draft contains questions, the questions come out before the file is named.

---

## §8 — SEGMENT BUDGET

Every FDE lesson is `total_minutes: 200`. `segments[]` is the renderer's instruction set
(`[[Lesson-Module-Architecture-v1.0]]` §7.1). Section boundaries in the body are `##`
headings whose text matches the segment title.

Validated shape:

```yaml
segments:
  - {type: hook,     title: "...", minutes: 15}
  - {type: content,  title: "...", minutes: 45}
  - {type: content,  title: "...", minutes: 40}
  - {type: activity, title: "...", minutes: 60}
  - {type: content,  title: "...", minutes: 25}
  - {type: closer,   title: "...", minutes: 15}
```

Rules:

- Sum must equal total_minutes exactly. 200.
- activity is the largest segment in FDE. This is a build programme, not a lecture.
- Component types are exactly hook / content / activity / closer.
- QuintupleCallout is an inline component, not a segment type.
- Every segment title must have a matching ## heading in the body, in order.

---

## §9 — lms_metadata, multi_modal_extensibility, TAGS

### 9.1 lms_metadata

```yaml
lms_metadata:
  chapter_id: "F1.1.1"
  programme: fde
  strand: F1
  unit_id: "U1"
  week: 1
  estimated_hours: 3.33
  prerequisites: []
  capstone_component: null
  assessment_artefact_count: 1
```

prerequisites holds chapter_id values. For FDE these are usually the preceding lessons
in the same or prior unit. Semester 1 prerequisites are expressed once in the Blueprint,
not repeated per chapter.

### 9.2 multi_modal_extensibility

```yaml
multi_modal_extensibility:
  narration_compatible: true
  visual_diagram_required: true
  video_script_ready: false
  live_anchor_required: false
  code_walkthrough: true
  capstone_artefact_compatible: true
```

live_anchor_required: true means the lesson points at the live MindFleet Academy Platform
or a Quintuple deployment as its teaching instance. Per Blueprint §1.4, most Layer C
lessons carry it. narration_compatible and code_walkthrough are new for FDE.

### 9.3 tags

Every FDE lesson tag list includes: canon · fde · strand-F1…F5 ·
layer-A/layer-B/layer-C · unit-U1…U12 · academy · one or more topic tags.

---

## §10 — VALIDATION GATE

Run before staging any FDE chapter. All must pass.

| # | Check | Command intent |
|---|---|---|
| 1 | Frontmatter parses as YAML | yaml.safe_load |
| 2 | segments[] present and sums to total_minutes | arithmetic |
| 3 | chapter_id matches ^F[1-5]\.[1-3]\.[1-3]$ | regex |
| 4 | chapter_id is in the Blueprint §2.4 inventory | lookup |
| 5 | filename = {chapter_id}_{slug}.md with Blueprint slug | string |
| 6 | strand ↔ week agrees with Blueprint §2.2 | range check |
| 7 | agent_scope: tutor and no question/answer content in body | grep + read |
| 8 | tool_volatility: fast implies durable_core present | conditional |
| 9 | Every ## heading has a matching segment, in order | ordered compare |
| 10 | Every [[wikilink]] resolves to a tracked file | vault sweep |
| 11 | No delivery_pair, parent_chapter, vertical, subject | absence check |

---

## §11 — AUTHORING CHECKLIST

Per chapter:

- chapter_id and slug taken from Blueprint §2.4, not invented
- Layer assigned per Blueprint §3.3
- tool_volatility assigned; durable_core written if fast
- sandbox_required matches Blueprint §8.2 posture for that strand
- segments[] sums to 200; activity is the largest segment
- ## headings match segment titles in order
- No MCQ or SA content in the body — apparatus only
- SMART learning outcomes present, per [04_SMART-Gatekeeping-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/00_Foundation/04_SMART-Gatekeeping-Methodology.md)
- Layer A/B chapters carry attribution and source
- Semester 1 frameworks cited, not restated (Blueprint §1.3)
- related: uses block-list quoted wikilinks only
- All wikilinks resolve
- status: draft, version: v1.0
- CHANGELOG row present

Per strand:

- Layer mix verified against Blueprint §3.3; Layer C ≥ 35% floor
- Layer B obligation met if strand carries it (Blueprint §3.4)
- Strand register updated in _system/Strand-Registers/

---

## §12 — WHAT THIS ADDENDUM DOES NOT CHANGE

Unchanged and still governed by CAS v1.2 in full:

- related: block-list format and the prohibition on inline flow lists
- Heading skeleton (§4.1–§4.5 of CAS), including the mandatory layer-specific discipline
  statement as the last line of the H1 callout
- H2 as atomic chunk boundary
- Table and mermaid integrity rules
- Citation convention and the Tutor anti-conflation rule
- Section length guidance
- Self-contained Q&A and case-study closure rules
- Wikilink-safe frontmatter

Where CAS v1.2 and this addendum appear to conflict, this addendum governs for FDE
documents only. The conflict is a signal to raise a correction packet, not to edit
either document silently.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial addendum. Declares FDE canon-only with delivery-file pairing removed and apparatus centralised; establishes the complete FDE frontmatter key set including programme, strand, unit_id, week, level, tool_volatility, durable_core, sandbox_required; defines fde-chapter / fde-apparatus / fde-capstone-brief / fde-governance doc_kinds; fixes the F{strand}.{unit}.{lesson} ID convention and filename form; specifies folder structure and the agent_scope placement rule; sets the 200-minute segment budget with activity as the largest segment; records the known type: canon-chapter VMA enum gap (Blueprint O6) without fixing it; defines an 11-point per-chapter validation gate and per-chapter/per-strand authoring checklists. | masterpod (Strategy & Capital) — for Founder ratification |
