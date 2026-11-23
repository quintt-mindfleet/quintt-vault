---
title: MindFleet Academy Chapter Authoring Standard
type: system-document
status: locked
version: v1.2.2
last_updated: 2026-05-30
owner: Anand Ganesan (Founder & MD)
classification: internal
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/_system/Chapter-Authoring-Standard-v1.2.md"
tags:
  - system-document
  - authoring-standard
  - curriculum
  - frontmatter
  - templates
  - internal-exclude
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[02_Hybrid-IP-Doctrine]]"
  - "[[03_Three-Layer-Canon-Composition]]"
  - "[[Canon-ID-Crosswalk-v1.0]]"
  - "[[Corpus-Parse-Check-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Chapter-Authoring-Standard-v1.1]]"
  - "[[Chapter-Authoring-Standard-v1.0]]"
---

# MindFleet Academy Chapter Authoring Standard

> **Purpose:** The single canonical reference governing how every curriculum chapter in the MindFleet Academy corpus is authored, structured, and formatted. As of v1.1, chapters are physically split into canon files (knowledge, agent_scope: tutor) and delivery files (teaching apparatus, agent_scope: internal-exclude). As of v1.2, routing flags RF-001–RF-005 are ratified, `type` is confirmed as a content descriptor (not an access filter), and the T2 canon skeleton is updated to include SMART Learning Outcomes and Capstone Brief. Compliance with this Standard is mandatory for all new chapters authored after 2026-05-30.
>
> **Scope:** All 29 existing normalised curriculum files + every future chapter. Does not govern _system documents, templates themselves, or operational vault docs.
>
> **Status:** `locked` — §4 skeleton and routing flags RF-001–RF-005 ratified by Founder, 2026-05-30. Step 1 closed. Future amendments require explicit Founder unlock instruction before Cowork may edit.

---

## 1. FRONTMATTER CONTRACT

### 1.1 Overview

Every curriculum chapter MUST carry valid YAML frontmatter that passes `yaml.safe_load()` without error. This is a hard requirement — the Tutor RAG pipeline calls `yaml.safe_load()` on every file's frontmatter block at index-build time. A file that fails this parse cannot have its metadata extracted for filtering, retrieval ranking, or agent_scope gating.

**Verification mandate:** Before committing any new or edited chapter, verify `yaml.safe_load()` succeeds on its frontmatter block.

### 1.2 Complete key-set

The table below is derived from the authoritative source: the 29 curriculum files that pass `yaml.safe_load()` after Task 5 remediation (per `Corpus-Parse-Check-v1.0` v1.1 section). All keys present in the passing files are included and reconciled. New required keys added by this Standard are marked ★.

**Tier 1 chapters (`doc_kind: tier1-chapter`):**

| Key | Required? | Allowed values / format | Notes |
|---|---|---|---|
| `title` | **Required** | String, human-readable | Full title without chapter ID prefix |
| `type` | **Required** | `canon-chapter` | Content-type descriptor. T1 canon files: `canon-chapter`. **NOT the Tutor RAG access filter** — `agent_scope` is the sole access filter (see §9, ratified RF-004). |
| `layer` | **Required** | `A` / `B` / `C` | Controlled vocab: A=Global Reference, B=Indian-Anchored, C=Quintuple Proprietary |
| `vertical` | **Required** | `V1` / `V2` / `V3` | V1=AI Risk Literacy, V2=AI Governance Architecture, V3=Data Governance Foundations |
| `subject` | **Required** | String, e.g. `S2.2` | Subject code within vertical |
| `chapter_id` | **Required** | Quoted string, e.g. `"2.2.1"` | Must match Canon-ID-Crosswalk ratified mapping; always quoted to prevent float parsing |
| `doc_kind` | **Required** | `tier1-chapter` | Fixed value for T1 files |
| `canon_role` ★ | **Required** | `standalone` / `sector-source` / `synthesis` | See §3 for multi-file chapter_id rule. Default = `standalone`. |
| `attribution` | Layer A/B required; C omit | String — the originating organisation/author | Required for external-source chapters; omit for Layer C proprietary frameworks |
| `source` | Layer A/B required; C omit | String — the primary source document citation | e.g. `"NIST AI Risk Management Framework (AI RMF 1.0), January 2023"` |
| `trademark` | Layer C proprietary only | String — trademark notice | e.g. `"Quintuple Governance Cycle™"` — only if framework carries trademark |
| `status` | **Required** | `draft` / `living` / `locked` / `superseded` | All new/normalised chapters start `draft`. Promotion to `locked` requires explicit Founder ratification per file or batch. Cowork MUST NOT promote unilaterally. |
| `version` | **Required** | `v1.0` format | New chapters start `v1.0`; edits increment to `v1.0.x`; locked version is frozen at promotion point |
| `last_updated` | **Required** | `YYYY-MM-DD` | Date of most recent edit |
| `owner` | **Required** | `Founder` | All curriculum chapters are Founder-owned |
| `classification` | **Required** | `internal` | All curriculum chapters are `internal` per RAG corpus boundary D11 — they are tutor-grounded, not publicly classified |
| `vault_path` | **Required** | Quoted string | See §1.3 for the mandated format |
| `agent_scope` | **Required** | `tutor` | Fixed value — gates which docs the Tutor RAG agent may use; ALL curriculum chapters are tutor-scoped |
| `canon_version` | Recommended | `v1.0` format | Reinforces lock-state signal; strongly recommended at chapter creation |
| `authoring_priority` | Optional | `P1-Priority-1-Framework` / `P2-Tier-1-Foundational` / `P3-Tier-2-Third-Batch` | Present in all existing files; retain for new chapters |
| `tags` | **Required** | YAML block list | See §1.4 for tagging convention |
| `lms_metadata` | **Required** | Nested YAML block | See §1.5 for sub-keys |
| `multi_modal_extensibility` | **Required** | Nested YAML block | See §1.6 for sub-keys |
| `related` | **Required** (if any cross-references exist) | YAML block list, quoted wikilinks | See §2 for the ONLY allowed format |

**Tier 2 chapters (`doc_kind: tier2-expansion`) — additional keys:**

| Key | Required? | Notes |
|---|---|---|
| `doc_kind` | **Required** | `tier2-expansion` (not `tier1-chapter`) |
| `canon_role` ★ | **Required** | Same controlled vocabulary; most T2 files = `standalone` |
| `parent_chapter` | **Required** | The vault filename stem of the T1 parent, e.g. `"V2.2.1"` |
| `prerequisites_required` | **Required** | List of prerequisite chapters |

### 1.3 vault_path format

**Mandated convention (dominant form across all 29 passing files):**

```yaml
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/PATH/FILENAME.md"
```

- **Quoted** (double quotes)
- **Without "Quintuple-KB/" prefix** (despite VMA §8.1 example showing prefix)
- Starts with `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/`

> ⚑ **VARIANCE FLAG (Founder ratification required):** VMA §8.1 shows the example format `Quintuple-KB/relative/path/to/file.md` — with prefix. The 29 curriculum corpus files consistently use without prefix. This Standard mandates the without-prefix form for curriculum chapters as the dominant-corpus convention. If VMA §8 is amended to align, update this Standard accordingly.

### 1.4 tags convention

Tags are a YAML block list (not flow sequence). Every curriculum chapter tag list must include:

- `canon` — all curriculum chapters
- `layer-A` / `layer-B` / `layer-C` — the chapter's layer
- `vertical-1` / `vertical-2` / `vertical-3` — the chapter's vertical
- `subject-S0.0` — the subject code
- `tier-1-foundational` (T1) or `tier-2-expansion` (T2) — chapter tier
- `academy` — always present
- One or more topic tags (e.g., `nist`, `dpdpa`, `governance-cycle`, `quintuple-proprietary`, `indian-anchored`)

### 1.5 lms_metadata sub-keys

```yaml
lms_metadata:
  chapter_id: "0.0.0"          # mirrors top-level chapter_id
  vertical_id: "V0"            # mirrors top-level vertical
  subject_id: "S0.0"           # mirrors top-level subject
  tier_1_session_count: 1      # integer; number of Tier 1 delivery sessions
  tier_2_session_count: 1      # integer; number of Tier 2 sessions (0 if T2 not yet authored)
  tier_3_extension: false      # boolean; true if Builder Cohort extension exists
  prerequisites: []            # list of chapter_ids required before this chapter
  estimated_hours: 3           # integer; total contact hours for this chapter
  capstone_checkpoint: "V0.Capstone-Name"   # string; capstone artefact checkpoint
  assessment_artefact_count: 1              # integer; number of assessed artefacts
```

For T2 files, replace `chapter_id` with `parent_chapter_id`.

### 1.6 multi_modal_extensibility sub-keys

```yaml
multi_modal_extensibility:
  video_script_ready: false       # boolean
  scenario_compatible: true       # boolean
  live_anchor_required: false     # boolean; true if chapter requires live system demonstration
  capstone_artefact_compatible: true  # boolean
```

### 1.7 Delivery-file frontmatter contract

Every delivery file paired with a canon chapter MUST carry:

| Key | Required? | Allowed values / format | Notes |
|---|---|---|---|
| `title` | **Required** | String: "[Canon Title]: Delivery Guide" | Matches the canon chapter title + "Delivery Guide" suffix |
| `type` | **Required** | `delivery-guide` | Fixed value; distinguishes delivery files from canon |
| `doc_kind` | **Required** | `delivery-guide` | Fixed value |
| `parent_chapter` | **Required** | Quoted string — the canon file's filename stem, e.g. `"V2.2.1_NIST-AI-Risk-Management-Framework"` | Links delivery to its canon partner |
| `chapter_id` | **Required** | Same quoted string as the paired canon file | Shared chapter_id is the pairing signal |
| `status` | **Required** | `draft` / `living` / `locked` / `superseded` | Same lifecycle as canon partner |
| `version` | **Required** | `v1.0` format | Incremented independently of canon version |
| `last_updated` | **Required** | `YYYY-MM-DD` | |
| `owner` | **Required** | `Founder` | |
| `classification` | **Required** | `internal` | |
| `vault_path` | **Required** | Quoted; same convention as canon (without prefix) | File must reside adjacent to its canon partner |
| `agent_scope` | **Required** | `internal-exclude` | **Hard boundary.** Tutor RAG index excludes all files with `agent_scope: internal-exclude`. Answer keys, trainer notes, and Q&A prompts are unreachable by the Tutor agent. |
| `tags` | **Required** | YAML block list including `delivery-guide`, `internal-exclude`, and the same layer/vertical/subject tags as the canon file | |
| `related` | **Required** | Block list; MUST include the paired canon file's wikilink | Both files link to each other |

**Pairing rule (invariant):**
1. Canon file's `related:` MUST include a wikilink to its delivery file: `"[[FILENAME-Delivery]]"`
2. Delivery file's `related:` MUST include a wikilink to its canon file: `"[[CANONICAL_FILENAME]]"`
3. Canon and delivery files share the same `chapter_id`
4. Delivery file's `parent_chapter` field names the canon file's filename stem (without extension)

**No additional keys** from the T1/T2 canon frontmatter contract (lms_metadata, multi_modal_extensibility, layer, vertical, subject, canon_role, attribution, source, trademark, agent_scope: tutor) appear in delivery files. Delivery files are apparatus only.

---

## 2. related: FORMAT — MANDATORY BLOCK LIST

### 2.1 The only allowed format

```yaml
related:
  - "[[Document-Name-Without-Extension]]"
  - "[[Another-Document-Name]]"
  - "[[Third-Document]]"
```

**Rules:**
- Block list (newline + `  - ` prefix per entry)
- Each entry is a quoted string containing the Obsidian wikilink
- Wikilink inside double quotes: `"[[Filename]]"`
- No file extension in wikilinks
- No pipe aliases in related field (use in-body prose, not frontmatter)

### 2.2 Prohibited form — explicitly banned

```yaml
# THIS IS PROHIBITED — breaks yaml.safe_load:
related: [[File1]], [[File2]], [[File3]]
```

**Why prohibited:** YAML parsers interpret `[[File1]]` as a nested flow sequence. After the closing `]]`, the parser encounters `, [[File2]]` and throws `ScannerError`. This breaks the Tutor RAG pipeline's `yaml.safe_load()` call, silently excluding the file from metadata extraction. This was the root P0 defect across all 29 files in the initial corpus (see `Corpus-Parse-Check-v1.0` v1.0 section, Defect 1). Obsidian renders wikilinks inside quoted strings correctly — the user experience in Obsidian is identical. The RAG pipeline is not.

**Every new chapter MUST parse under yaml.safe_load without error.**

---

## 3. MULTI-FILE chapter_id RULE

### 3.1 The 2.3.4 case

Chapter ID `2.3.4` (Indian Sector Regulators) is backed by five T1 files and two T2 files:

| File | Role |
|---|---|
| `V3.2.6_Indian-Regulatory-Sector-Summary.md` | `canon_role: synthesis` |
| `V3.2.2_RBI-Master-Direction.md` | `canon_role: sector-source` |
| `V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md` | `canon_role: sector-source` |
| `V3.2.4_SEBI-AI-Governance.md` | `canon_role: sector-source` |
| `V3.2.5_Companies-Act-AI-Governance.md` | `canon_role: sector-source` |
| `T2.V3.2.2_RBI-Master-Direction_Tier-2.md` | T2 expansion of sector-source |
| `T2.V3.2.3_IRDAI-Guidelines_Tier-2.md` | T2 expansion of sector-source |

### 3.2 Mandatory canon_role assignment

When multiple files share one `chapter_id`:

| canon_role | Definition | Retrieval intent |
|---|---|---|
| `synthesis` | **One file per chapter_id.** The canonical/primary answer for that chapter_id. Provides the integrated view across all sector sources. | **Retrieval-primary:** the chunker ranks this file highest when a query is scoped to this chapter_id |
| `sector-source` | **One or more files per chapter_id.** Supporting, depth-extending sources for a specific regulation or instrument within the chapter_id scope. | **Retrieval-secondary:** returned on demand when a query specifically targets that sector, or when ranked recall depth is sufficient |
| `standalone` | **Default.** The chapter_id has exactly one backing T1 file. No synthesis/sector distinction needed. | Neutral; retrieved on chapter_id match |

**Rule:** Every multi-file `chapter_id` group MUST have exactly ONE file with `canon_role: synthesis` and one or more with `canon_role: sector-source`. A chapter_id backed by a single file always uses `canon_role: standalone`.

### 3.3 Cross-file linking in multi-file groups

The synthesis file's `related:` MUST include wikilinks to all its sector-source files. Each sector-source file's `related:` MUST include a wikilink to the synthesis file.

---

## 4. HEADING + SECTION SKELETON

### 4.1 H1 — chapter title (mandatory)

Exactly one H1 immediately after the frontmatter closing `---`. No blank line between closing `---` and `#`.

```markdown
# [Framework/Chapter Title — without chapter ID prefix]

> **[Short positioning statement — what this chapter is and why it matters]**
>
> **Chapter [ID]** · [Vertical name] · [Subject name] · [Layer designation]
>
> **[Source attribution line — Layer A/B: named source authority; Layer C: "Authored by: Quintuple Technology Private Limited"]**
>
> **Canonical Status:** [version] [status] · [date]
>
> **[Layer-specific discipline statement — see §4.2]**
```

The callout block immediately after H1 is mandatory. It anchors the chapter's identity and attribution discipline.

### 4.2 Layer-specific discipline statement (H1 callout, last line)

| Layer | Required statement |
|---|---|
| **A** | Explicit disclaimer: "This chapter teaches and contextualises a framework Quintuple did not author. [Source organisation] is the source material; this chapter provides structured learning and integration with Quintuple's operational canon. All conceptual frameworks attributed to [Source] throughout." |
| **B** | Attribution to the government/regulatory source. State the primary instruments covered. |
| **C** | "Authored by Quintuple Technology Private Limited." If trademarked, include trademark notice. |

### 4.3 CANON FILE SKELETON

The canon file contains only KNOWLEDGE — what the framework is, how it works, and how it integrates with Quintuple canon. No trainer prompts, no answer keys, no discussion guides.

**Tier 1 canon mandatory sections (in order):**

```
§ 1   STRATEGIC FRAMING — WHY THIS [FRAMEWORK / CHAPTER] EXISTS
§ 2   CONCEPTUAL CORE — [FRAMEWORK NAME]: [SHORT DESCRIPTOR]
§ 3+  [FRAMEWORK-SPECIFIC CONTENT SECTIONS]
§ N   [FRAMEWORK/TOPIC]—QUINTUPLE GOVERNANCE INTEGRATION MAP
§ M   SMART LEARNING OUTCOMES
§ M+1 CANONICAL CITATION FORMAT
§ M+2 CANONICAL DEFINITIONS GLOSSARY
§ LAST CHANGELOG
```

CHANGELOG is always the final section in the canon file.

**Tier 2 canon mandatory sections (in order):**

```
§ 1   CHAPTER OVERVIEW (What T1 established · What T2 adds · T2 chapter structure)
§ 2   SMART LEARNING OUTCOMES (TIER 2) — outcome statements + assessment vehicles (ratified RF-002)
§ 3   CAPSTONE BRIEF (artefact name · description · sections students complete) (ratified RF-003)
§ 4   INTEGRATION WITH OTHER CANON CHAPTERS
§ 5   CANONICAL CITATION FORMAT
§ 6   CANONICAL DEFINITIONS GLOSSARY (ADDITIONS)
§ LAST CHANGELOG
```

### 4.4 DELIVERY FILE SKELETON

The delivery file contains only TEACHING APPARATUS — what trainers need to deliver the chapter. Students do not access this file. The Tutor RAG agent cannot access this file (agent_scope: internal-exclude).

**Tier 1 delivery mandatory sections (in order):**

```
§ 1   HOUR 1 — CONCEPT TEACHING CONTENT
        H3: Lecture Outline (50 min, with time allocation)
        H3: Pre-prepared Q&A questions (table: Pause | Question to pose to class)
§ 2   HOUR 2 — CASE ANALYSIS
        H3: Case 1 (Setting · Student question · Discussion guide table · Learning takeaway)
        H3: Case 2 (same structure)
§ 3   [HOUR 3 — CAPSTONE PROGRESSION ARTEFACT]  ← optional; see §4.6
§ 4   TRAINER GUIDANCE NOTES
        H3: Pre-session preparation
        H3: In-session delivery cautions (table: Pitfall | Avoidance)
        H3: Capstone mentorship notes
§ 5   ASSESSMENT QUESTION BANK
        H3: MCQ Bank (minimum 15 questions; format: **MCQ-N** | Question / (A) / (B) ★correct / (C) / (D))
        H3: Short-Answer Bank (minimum 15 questions; each followed by **Canonical answer:** complete self-contained answer)
§ LAST CHANGELOG
```

> ⚑ **FLAG (Founder ratification required):** Assessment bank default is delivery-only. If future Tutor design requires practice questions exposed to students, assessment content can be promoted to canon. Until then: ALL MCQ questions, ALL short-answer questions, and ALL canonical answer keys reside in the delivery file only.

**Tier 2 delivery mandatory sections (in order):**

```
§ 1   SESSION 1 — [TOPIC]
        H3: Session overview (duration, core tension)
        H3: Case Study 1.1 (context · exercise · facilitator guide table · learning takeaway)
        H3: Case Study 1.2 (same structure)
§ 2   SESSION 2 — [TOPIC]  (same structure as Session 1)
§ 3   [SESSION 3 — TOPIC]  ← optional
§ 4   CAPSTONE SCAFFOLD (mentorship checkpoints · marking standards · facilitator guidance · cross-chapter notes)
§ 5   ASSESSMENT — EXTENDED CASE ANALYSIS (ECQs with answer criteria / marking standards)
§ 6   TRAINER GUIDANCE NOTES
§ LAST CHANGELOG
```

> **Note (ratified RF-002 + RF-003):** T2 SMART Learning Outcomes (outcome statements + assessment vehicles) are CANON — they reside in §2 of the T2 canon file, not in the delivery file. T2 Capstone Brief (artefact name, description, sections students complete) is CANON — it resides in §3 of the T2 canon file. This delivery file contains only trainer apparatus: mentorship checkpoints, marking standards, facilitator scaffold, and quality markers.

### 4.5 Mandatory sub-structure within fixed sections

**§1 STRATEGIC FRAMING — required H3s:**
- What [this framework / this problem] is
- Why it became important (or why India's approach matters)
- Why every MindFleet student must understand it (table recommended: Reason | Implication)
- Layer discipline statement (what this chapter does and does not do)

**§2 CONCEPTUAL CORE — required elements:**
- Definition block: a single bolded definitional sentence
- Structural overview diagram (Mermaid)
- Key component breakdown

**§N QUINTUPLE GOVERNANCE INTEGRATION MAP — required elements:**
- For every external framework (Layer A/B): a table mapping each framework element to its Quintuple operational implementation
- For Layer C: a table mapping the framework's components to other Quintuple canonical frameworks
- Integration diagram (Mermaid): directed graph showing both (a) framework-element → Quintuple-implementation links and (b) cross-chapter canon links in one section. Style: current chapter = `fill:#FFD700` (gold); Layer C = `fill:#E0E0FF`; Layer A = `fill:#FFE4B5`; Layer B = `fill:#90EE90`

**§M SMART LEARNING OUTCOMES (T1 canon) — required H3s:**
- Tier 1 Learning Outcomes (1 session) — table: # | Learning outcome | Assessment
- Tier 3 Learning Outcomes (Builder Cohort) — optional

> **Note (ratified RF-002):** Tier 2 Learning Outcomes are single-sourced in the T2 canon file (§2 of T2 canon skeleton). Do NOT include T2 outcomes in the T1 canon SMART LOs section.

**§M+1 CANONICAL CITATION FORMAT:**
- Primary source citation (Layer A/B): academic format with DOI where available
- MindFleet Academy chapter citation (all layers): `Ganesan, A. / MindFleet Academy. ([YEAR]). *[TITLE]*. MindFleet Academy Canonical Frameworks, v1.0. Quintuple Technology Private Limited, Chennai.`
- Attribution discipline note (Layer A): "MindFleet Academy attribution preserved throughout; Quintuple authoring claim limited to chapter pedagogy and integration."

**§M+2 CANONICAL DEFINITIONS GLOSSARY:**
- Table: `| Term | Definition |` for Layer C
- Table: `| Term | [Framework] Definition | Source |` for Layer A (attribute each term to the source framework)

**§LAST CHANGELOG:**
- Table: `| Version | Date | Change | Author |`
- One row per meaningful change; first row = v1.0 initial authoring

### 4.6 HOUR 3 — CAPSTONE PROGRESSION ARTEFACT (optional section)

Present when `tier_3_extension: true` OR when `tier_2_session_count >= 3`. Resides in the **delivery file** (§3 of the T1 delivery skeleton). Contains:
- Artefact specification (title + student task description)
- Persona deployment scenarios (list of 6-8 scenarios, students select one)
- Required artefact structure (YAML schema)
- Assessment rubric (table: Dimension | Weight | Criteria)

### 4.7 H2 as atomic chunk boundary

Each H2 section is the atomic unit for RAG chunking. Rules:

1. **H2 = independent unit.** Each H2 section must be self-contained enough that a reader encountering it without context can understand its content. Do not rely on state set in a previous H2 without a brief restatement.
2. **Never split a framework table or Mermaid diagram across an H2 boundary.** Tables and diagrams must reside entirely within one H2 section.
3. **H3 = subsection within an H2.** H3s elaborate their parent H2; they are not independently chunked.
4. **Maximum section length guidance:** H2 sections should not exceed ~2,000 words of prose (excluding tables and code blocks). Longer sections should be split into additional H2 sections or the content structure reconsidered.
5. **H4 and deeper:** Avoid. If a subsection requires a sub-subsection, the H2 section is too large — split it.

---

## 5. CITATION CONVENTION

### 5.1 Primary vs Quintuple citation — the brand + accuracy requirement

**Rule:** Every use of an external framework's concepts in a chapter MUST be attributable to the primary source. Quintuple's contribution is pedagogy and operational integration — never the underlying framework itself.

| Citation type | Purpose | Format |
|---|---|---|
| **Primary source citation** (Layer A/B) | Attributes the framework, regulation, or standard to its actual author/issuer | Academic format: `Author/Organisation. (Year). *Title* (Document identifier). Publisher. URL/DOI.` |
| **MindFleet Academy chapter citation** | Attributes Quintuple's pedagogical contribution — the chapter itself | `Ganesan, A. / MindFleet Academy. (Year). *Chapter title: Subtitle*. MindFleet Academy Canonical Frameworks, v1.0. Quintuple Technology Private Limited, Chennai.` |
| **In-body attribution** | Tags a concept in prose to its source | `[NIST AI RMF T1]`, `[per [[02_Hybrid-IP-Doctrine]]]`, `attributed to NIST throughout` |

### 5.2 Attribution discipline by layer

| Layer | Attribution requirement |
|---|---|
| **A — Global Reference** | Every concept attributed to the source framework in the H1 callout block AND in the §M+1 Citation section. In-body: use source vocabulary correctly; do not paraphrase in ways that shift authorship. Glossary entries include `Source` column. |
| **B — Indian-Anchored** | Every instrument attributed to its issuing ministry/regulator in the H1 callout block AND in §M+1. Multiple instruments in one chapter = multiple citation entries. |
| **C — Quintuple Proprietary** | No external attribution needed. Academic citation attributes to Ganesan/Quintuple. Where Layer C framework builds on external research, acknowledge in the strategic framing section without elevating to formal citation. |

### 5.3 The Tutor anti-conflation rule

The Tutor AI MUST NOT conflate a primary source framework with Quintuple's implementation of it. To prevent conflation:

1. When a chapter explains a Layer A/B concept, it must be clearly stated which concept belongs to the source framework and which is Quintuple's operational interpretation.
2. The integration table format (§4.5, §N INTEGRATION MAP) is the canonical pattern: `| [Source] Element | Quintuple Operational Implementation |` — the two columns make the attribution boundary visible.
3. The `attribution` and `source` frontmatter fields make this boundary machine-readable for the RAG pipeline.

---

## 6. CHUNK-BOUNDARY GUIDANCE

Rules for authors that ensure chunker-coherent chapters:

### 6.1 H2 atomicity (see §4.7)
Every H2 section must be self-contained. Do not write "As described in the previous section..." — restate the relevant context briefly.

### 6.2 Table integrity
Never split a table across H2 boundaries. If a table is too long for one section, split the table logically (e.g., by rows representing distinct concepts) and give each sub-table its own H3.

### 6.3 Mermaid diagram integrity
A Mermaid `graph` block must reside entirely within one H2 section. Do not place the diagram in one H2 and its description in the next.

### 6.4 Section length
Target H2 sections between 200-1500 words of prose. Below 200 = likely should be merged; above 1,500 = likely should be split. Exception: ASSESSMENT QUESTION BANK may be up to ~3,000 words given its 30-question minimum.

### 6.5 Self-contained Q&A
Each question in the MCQ and Short-Answer banks must be independently answerable from the chapter's content without cross-referencing other question responses. Every `Canonical answer:` is a complete answer, not a pointer.

### 6.6 Case study closure
Each Hour 2 case study must close with a `**Learning takeaway:**` paragraph explicitly stating what concept the case teaches and how it connects to the chapter's core framework. This ensures chunked case content includes its own interpretive anchor.

### 6.7 Wikilink-safe frontmatter
As mandated in §2: `related:` must use block-list with quoted wikilinks. Any `related:` field not complying with §2 will break `yaml.safe_load()` and exclude the file from RAG metadata processing. Check compliance before committing.

---

## 7. TIER-1 vs TIER-2 ANATOMY

### 7.1 Purpose distinction

| Dimension | Tier 1 | Tier 2 |
|---|---|---|
| **Goal** | Conceptual understanding; literacy; framework comprehension | Operational mastery; deployment capability; applied case work |
| **Session count** | 1 session (T1) | 2-3 sessions (T2) |
| **Hours** | 3 hours | 6-9 hours |
| `doc_kind` | `tier1-chapter` | `tier2-expansion` |
| **chapter_id** | Same as T2 counterpart | Same as T1 parent |
| **H1 prefix** | Chapter title only | `T2.[Parent-ID] — [Chapter Title]: Tier 2 Expansion` |
| **Depth** | Framework architecture + key concepts + Quintuple integration | Stage-by-stage operational mastery + multi-stage cases + deployment decisions |
| **Case studies** | Pedagogical scenarios introducing framework concepts | Applied scenarios requiring deployment decisions under real constraints |
| **Assessment** | MCQ + short-answer (15+15 per Tier 1 chapter) | Extended case analyses + capstone artefact contributions |

### 7.2 Shared chapter_id — the pairing rule

Every Tier 2 file MUST carry the same `chapter_id` value as its Tier 1 parent. The `parent_chapter` field names the T1 parent by filename stem.

**Retrieval relationship:** The T1 file provides framework comprehension; the T2 file provides operational depth on the same chapter_id. Both are retrieved when a query targets that chapter_id, with ranking determined by query type (conceptual → T1 preferred; operational/applied → T2 preferred).

### 7.3 Mandatory cross-links

| File | Required wikilink in related: |
|---|---|
| T1 file | `"[[T2.FILENAME_Tier-2]]"` — wikilink to its T2 expansion (required when T2 exists) |
| T2 file | `"[[T1_PARENT_FILENAME]]"` — wikilink to the T1 parent (always required) |

This cross-link was verified present in 13/13 T1-with-T2 pairs in the current corpus (see `Corpus-Parse-Check-v1.0`). Authors must maintain this invariant.

### 7.4 T2 content anatomy

The T2 chapter structure follows a compressed version of the T1 skeleton:

- **Session overview:** What T1 established + what T2 adds
- **Session 1, 2, [3]:** Each session has its own heading; contains deep-dive cases, operational decision exercises, or deployment specification work
- **Capstone scaffolding:** T2 chapters contribute to Tier 2 capstone artefacts; the relationship must be explicit
- **SMART Learning Outcomes:** T2-level outcomes (applied, not recall-level)
- **Assessment:** Extended short-answer + capstone artefact rubric (not 15+15 MCQ format — MCQ is T1)
- **CHANGELOG**

T2 files do NOT carry the full T1 section skeleton (no Hour 1 lecture outline, no trainer lecture notes — T2 is case-work and mentoring, not lecture).

### 7.5 Canon/delivery split by tier

| Content type | Tier 1 routing | Tier 2 routing |
|---|---|---|
| Strategic framing | Canon | — (T2 has Chapter Overview instead) |
| Conceptual core | Canon | — (T2 deepens, not re-introduces) |
| Framework-specific sections | Canon | Canon (T2 adds operational depth in canon) |
| Quintuple Governance Integration Map | Canon | Canon |
| Chapter Overview (T2 only) | — | Canon (ratified RF-001) |
| Integration with other canon chapters | Canon | Canon |
| SMART Learning Outcomes (T1) | Canon (ratified RF-005) | — |
| SMART Learning Outcomes (T2) | — | Canon (ratified RF-002) |
| Canonical Citation Format | Canon | Canon |
| Canonical Definitions Glossary | Canon | Canon (additions only) |
| Capstone Brief (artefact name, description, sections students complete) | — | Canon (ratified RF-003) |
| Hour 1 / Hour 2 / Hour 3 | Delivery | — |
| Session 1 / Session 2 / Session 3 | — | Delivery |
| Trainer Guidance Notes | Delivery | Delivery |
| Assessment Bank (MCQ + SA + keys) | Delivery | Delivery |
| Capstone Scaffold (mentorship checkpoints, marking standards, facilitator guidance) | — | Delivery (ratified RF-003) |
| CHANGELOG | Both (each file has own CHANGELOG) | Both |

---

## 8. OPEN FLAGS FOR FOUNDER RATIFICATION

The following items are PROPOSED by this Standard but require Founder ratification before becoming locked:

| Flag ID | Item | Proposed resolution | Alternatives |
|---|---|---|---|
| **FLAG-1** | `vault_path` format — with or without "Quintuple-KB/" prefix | **WITHOUT prefix** (dominant in 29/29 passing files: `"03_Verticals/..."`) | WITH prefix to align with VMA §8.1 example |
| **FLAG-2** | Combined vs. separate final sections (Citation Format + Glossary + Changelog) | **Separate sections** (3/4 sampled chapters) | Combined as single final section (1/4 sampled chapters: V2.3.1) |
| **FLAG-3** | `canon_role` field — existing 29 files do not yet have this key | **Add via Fix D batch** (targeted single-line insertion on all 29 files after Founder assigns synthesis/sector-source designations) | Leave absent from existing files; enforce only for new chapters |
| **FLAG-4** | HOUR 3 threshold — when is it mandatory vs. optional | **Optional; present when `tier_3_extension: true` OR `tier_2_session_count >= 3`** | Mandatory for all Layer C chapters only |
| **FLAG-5** | Assessment bank size — 15+15 (current) or larger for priority frameworks | **15+15 (Tier 1)** per current corpus | 20+20 for Priority-1-Framework chapters (G1, G2, G3) |

---

## 9. RAG CORPUS BOUNDARY (Blueprint D11)

The Tutor RAG agent grounds ONLY on:
- Curriculum chapters with `agent_scope: tutor` (T1 files: `type: canon-chapter`; T2 files: `type: tier-2-expansion`)
- Named canonical frameworks referenced in the curriculum (AI Risk Periodic Table, 8 Pillars, Governance Cycle, Persona Mesh, Protocol Stack)
- NIST/EU/DPDPA/RBI/IRDAI layer source frameworks as taught in the curriculum

The Tutor MUST NEVER ground on:
- Operational vault documents (`type: system-document`, `type: function-blueprint`, `type: policy`, etc.)
- HR, Finance, Legal, People, Personas (`05_People/`, `04_Personas/`)
- Platform-governance documentation (`03_Verticals/03_MindFleet-Academy-Platform/`)
- Internal-exclude tags: `[internal-exclude]`

The `agent_scope: tutor` key on curriculum chapters, combined with `classification: internal`, is the machine-readable enforcement mechanism. The Tutor pipeline MUST filter on `agent_scope == "tutor"` to build its index.

**Physical enforcement (v1.1):** The Tutor RAG pipeline enforces this boundary by filtering on `agent_scope`. Only files with `agent_scope: tutor` are included in the Tutor index. Delivery files carry `agent_scope: internal-exclude` and are physically unreachable by the Tutor agent — they are excluded at index-build time, not at query time. No delivery file can be accidentally retrieved regardless of query content.

**Tutor index filter (canonical — ratified RF-004, 2026-05-30):** `agent_scope == "tutor"` is the sole access control filter. `type` is a content descriptor only — not an access filter. T1 canon files: `type: canon-chapter`; T2 canon files: `type: tier-2-expansion`; delivery files: `type: delivery-guide`. The Tutor pipeline MUST filter on `agent_scope == "tutor"` exclusively. Filtering on `type` would silently exclude T2 canon files.

---

## 10. SELF-VERIFICATION CHECKLIST (PRE-COMMIT)

Before committing any new or edited curriculum chapter, the author MUST verify:

- [ ] `yaml.safe_load()` succeeds on the frontmatter block (run via Python or bash)
- [ ] All required keys present (see §1.2 table)
- [ ] `related:` uses block-list quoted-wikilink format (see §2)
- [ ] `chapter_id` matches Canon-ID-Crosswalk ratified mapping
- [ ] If T1 file has T2 counterpart: T2 wikilink present in `related:`
- [ ] `status: draft` (do not promote to `locked` without Founder ratification)
- [ ] `agent_scope: tutor` present at top level
- [ ] `doc_kind` correct: `tier1-chapter` or `tier2-expansion`
- [ ] `canon_role` assigned: `standalone`, `sector-source`, or `synthesis`
- [ ] H1 heading immediately after frontmatter closing `---`
- [ ] All mandatory sections present in correct order (§4.3)
- [ ] CHANGELOG section is the final section
- [ ] `vault_path` is quoted, without "Quintuple-KB/" prefix

**Canon/delivery split checks:**
- [ ] Canon file contains NO trainer-only content (no Hour 1/2 lecture outline, no Q&A prompts, no answer keys, no case discussion guides with trainer-facing notes)
- [ ] Delivery file contains NO canonical knowledge content (no conceptual definitions, no framework diagrams, no integration maps that belong in the canon)
- [ ] Assessment questions AND answer keys are in the delivery file only
- [ ] Canon file's `related:` includes the paired delivery file wikilink
- [ ] Delivery file's `related:` includes the paired canon file wikilink
- [ ] Delivery file carries `agent_scope: internal-exclude`
- [ ] Delivery file carries `type: delivery-guide` and `doc_kind: delivery-guide`
- [ ] Delivery file's `parent_chapter` names the canon file's filename stem

---

## 11. ROUTING FLAGS — CANON vs DELIVERY (Ratified 2026-05-30)

All five routing flags below are RATIFIED. Each is binding. The ratification governing rule: content TOLD TO STUDENTS = canon (`agent_scope: tutor`); how the trainer TEACHES or GRADES = delivery (`agent_scope: internal-exclude`).

| Flag ID | Section | **Ratified routing** | Rationale | Ratified date |
|---|---|---|---|---|
| **RF-001** | T2 Chapter Overview (What T1 established · What T2 adds · T2 structure) | **Canon** | Students interacting with the Tutor need orientation on what T2 adds. Chapter Overview is knowledge content, not trainer apparatus. | 2026-05-30 |
| **RF-002** | T2 SMART Learning Outcomes | **Canon** *(reversed from proposed Delivery)* | Learning outcomes are told to students — they describe what the student will gain. Outcome statements + assessment vehicle names are knowledge content. Actual marking standards and rubrics remain delivery-only. | 2026-05-30 |
| **RF-003** | T2 Capstone | **Split — Brief = Canon; Scaffold = Delivery** | The capstone BRIEF (artefact name, description, sections students complete) is told to students — it is their task specification. The capstone SCAFFOLD (mentorship checkpoints, marking standards, facilitator guidance, cross-chapter notes) is trainer apparatus. | 2026-05-30 |
| **RF-004** | T2 file `type` field + Tutor RAG filter | **`agent_scope` is the sole Tutor index filter. `type` is a content descriptor only.** T2 canon files retain `type: tier-2-expansion`. T1 canon files: `type: canon-chapter`. Delivery files: `type: delivery-guide`. The Tutor pipeline MUST NOT filter on `type`. | Filtering on `type: canon-chapter` would silently exclude all T2 files from the Tutor index. | 2026-05-30 |
| **RF-005** | T1 SMART Learning Outcomes | **Canon** | T1 learning outcomes are told to students — they describe what the student will gain from Tier 1. Confirmed ratified. | 2026-05-30 |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-30 | Initial Chapter Authoring Standard. Derived from: Corpus-Parse-Check-v1.0 v1.1 section (authoritative frontmatter key-set), 4 sampled T1 chapters (V2.2.1, V2.3.1, V3.1.1, G2) + their T2 expansions (T2.V2.2.1, T2.G2), Three-Layer-Canon-Composition-v1.1, Canon-ID-Crosswalk-v1.0, VMA §8. Covers: frontmatter contract (all keys reconciled including new canon_role★), related: format mandate (bare wikilink prohibition), multi-file chapter_id rule (synthesis-primary, sources-secondary), heading skeleton (14-section canonical structure), citation convention (attribution discipline by layer), chunk-boundary guidance (H2 atomicity, table integrity, section length), T1 vs T2 anatomy. Five FLAGS raised for Founder ratification. | Founder via Cowork |
| v1.1 | 2026-05-30 | Canon/delivery split: added §1.7 (delivery-file frontmatter contract), §4.4 (delivery skeleton), §7.5 (routing table by tier), updated §9 (physical enforcement + agent_scope filter), updated §10 (canon/delivery checklist items), added §11 (routing flags RF-001 through RF-005). Old templates superseded; four new templates created (T1-Canon, T1-Delivery, T2-Canon, T2-Delivery). | Founder via Cowork |
| v1.2.2 | 2026-05-30 | Status: draft → locked. §4 canon/delivery skeleton ratified (§4.3 T1 + T2 canon, §4.4 T1 + T2 delivery). All routing flags RF-001–RF-005 ratified. Step 1 structural standardisation closed. No content changes from v1.2.1. | Founder |
| v1.2.1 | 2026-05-30 | Fix 1 (§4.5 label alignment): merged §M+3 INTEGRATION standalone block into §N QUINTUPLE GOVERNANCE INTEGRATION MAP bullet (cross-chapter Mermaid style guidance now part of §N, matching T1-Canon template §5 which holds both elements in one section). Renumbered §M+4→§M+1 (Citation) and §M+5→§M+2 (Glossary), bringing §4.5 into agreement with §4.3 T1 skeleton. Updated §5.2 §M+4 references → §M+1 (2 occurrences). Fix 2 (template comment blocks): bumped Standard version reference from v1.1 to v1.2 in all 4 active templates (T1-Canon, T1-Delivery, T2-Canon, T2-Delivery). No routing or content decisions changed. | Founder via Cowork |
| v1.2 | 2026-05-30 | RF-004 filter fix: `type` confirmed as content descriptor only; `agent_scope == "tutor"` is the sole Tutor index access filter (§9 updated). RF-001–RF-005 all ratified (§11 updated from "proposed" to "ratified"). RF-002 reversal: T2 SMART LOs = canon (was proposed delivery). RF-003 split: Capstone Brief (artefact name, description, sections students complete) = canon; Capstone Scaffold (mentorship/marking) = delivery. RF-005: T1 SMART LOs = canon confirmed. RF-001: T2 Chapter Overview = canon confirmed. §4.3 T2 canon skeleton updated: added §2 SMART LOs (T2) + §3 Capstone Brief; old §2–§4 renumbered to §4–§6. §4.4 T2 delivery skeleton updated: removed §5 SMART LOs; §4 Capstone renamed to Capstone Scaffold (mentorship/marking only); §6→§5, §7→§6. §4.5 §M sub-structure: removed T2 outcomes H3; added note directing to T2 canon. §7.5 routing table: updated SMART LOs rows (split by tier) and Capstone rows (Brief=canon, Scaffold=delivery). Templates propagated: T1-Canon §6 (removed T2 LO table), T2-Canon (new §2 SMART LOs + §3 Capstone Brief, renumbered), T2-Delivery (§5 removed, §4 scaffold-only, renumbered). Superseded templates relocated to _superseded/. | Founder via Cowork |
