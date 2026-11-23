---
title: Tutor Corpus Parse-Verification v1.0
type: system-document
status: draft
version: v1.2
last_updated: 2026-05-30
owner: Anand Ganesan (Founder & MD)
classification: internal
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/_system/Corpus-Parse-Check-v1.0.md"
tags: [system-document, verification, corpus, tutor, frontmatter, parse-check, internal-exclude]
related:
  - "[[Academy-Vault-Completion-Register-v1.0]]"
  - "[[Canon-ID-Crosswalk-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
---

# Tutor Corpus Parse-Verification v1.0

> **Purpose:** Read-only verification pass over all 29 normalized curriculum files. Scope: YAML parse validity, required-key presence, status/agent_scope values, chapter_id correctness against the ratified Canon-ID-Crosswalk mapping, T1↔T2 cross-link completeness, and chapter coverage. Produced 2026-05-30 after Task 4 frontmatter normalization. No edits performed.

---

## EXECUTIVE SUMMARY

| Check | Result | Files affected |
|---|---|---|
| 1. YAML parses cleanly (strict parser) | ❌ FAIL — all 29 | All 29 |
| 2. Required keys present (title, type, status, version, chapter_id, layer, vertical, vault_path) | ✅ PASS | 29/29 |
| 2b. Required key: `doc_kind` | ❌ PARTIAL — T2 only | 16 T1 files missing |
| 2c. Required key: `agent_scope` (top-level) | ❌ FAIL — all 29 | All 29 |
| 3a. `status == "locked"` | ❌ FAIL — all 29 (all `draft`) | All 29 |
| 3b. `agent_scope == "tutor"` | ❌ FAIL — absent | All 29 |
| 4. `chapter_id` matches ratified mapping | ✅ PASS | 29/29 |
| 5. T1→T2 cross-links in `related` | ✅ PASS | 13/13 T1-with-T2 |
| 6. Coverage: distinct chapter_ids vs 12 expected | ✅ PASS | 12/12 |

**Blocker count by severity:**

- **P0 (breaks chunker):** 1 defect — `related:` bare wikilink YAML syntax, affects all 29 files
- **P1 (incomplete metadata):** 2 defects — `doc_kind` absent on T1 files; `agent_scope` absent on all files
- **P1 (governance):** 1 pending action — `status: draft` on all 29 (Founder ratification required to promote to `locked`)
- **P0 (positive):** `chapter_id` values are correct on all 29 files — drift corrections from Task 4 validated

---

## DEFECT 1 — P0: YAML PARSE FAILURE (ALL 29 FILES)

**Root cause:** The `related:` field uses bare Obsidian wikilink syntax on a single line:

```
related: [[01_Academy-Blueprint]], [[02_Hybrid-IP-Doctrine]], [[...]]
```

Strict YAML parsers (PyYAML, ruamel.yaml, YAML 1.2 spec-compliant parsers) interpret `[[File]]` as a nested flow sequence. After the closing `]]`, the parser expects end-of-line but encounters `, [[next]]` — triggering a block-mapping parse error. This pattern fails identically on all 29 files.

**Obsidian is unaffected** — Obsidian's internal YAML front matter parser is lenient about wikilinks and reads them correctly.

**What fails:** Any Python/Node.js-based RAG chunker that calls `yaml.safe_load()` on the frontmatter block will throw a `ScannerError` / `YAMLError` and skip or fail the file. This is a **complete P0 blocker for the Tutor RAG pipeline** unless addressed.

**Fix options (Founder ruling needed on approach):**

| Option | Example | Compatible with Obsidian |
|---|---|---|
| A — YAML block list (recommended) | `related:\n  - "[[File1]]"\n  - "[[File2]]"` | ✅ Yes (renders wikilinks) |
| B — Single quoted string | `related: "[[File1]], [[File2]]"` | ✅ Yes (Obsidian resolves wikilinks inside strings) |
| C — Chunker-side pre-processing | Strip/skip `related:` line before parse | ✅ No vault change needed |

Option A is the standard YAML approach used elsewhere in the vault (e.g., the `_system/` documents use the block list format with quoted wikilinks). Scope of fix: targeted `related:` line replacement on all 29 files.

---

## DEFECT 2 — P1: `doc_kind` ABSENT ON ALL 16 TIER-1 FILES

`doc_kind: tier2-expansion` was correctly added to all 13 T2 files in Task 4. However, no `doc_kind` value was specified for T1 files. All 16 T1 files lack this key.

**Suggested value:** `doc_kind: tier1-chapter` for all Layer A/B/C T1 files.

**Affected files (16):** V1.1.1, V1.2.1, V2.2.1, V2.2.2, V2.3.1, V3.2.1, V3.2.2, V3.2.3, V3.2.4, V3.2.5, V3.2.6, V2.4.1, V3.1.1, G1, G2, G3.

---

## DEFECT 3 — P1: `agent_scope` ABSENT FROM ALL 29 FILES (TOP-LEVEL)

`agent_scope: tutor` was not added to any file's top-level frontmatter during Task 4 (it was not in the Task 4 key-set specification). All 29 files are missing this key at the top level. It does not appear inside `lms_metadata` either.

**Affected files:** All 29.

---

## DEFECT 4 — P1 GOVERNANCE: `status: draft` ON ALL 29 FILES

All 29 files carry `status: draft`. The task check asked for `status: locked`. This is **not a defect in the normalization work** — VMA §8 requires new/re-normalized files to start at `draft`; promotion to `locked` requires explicit Founder ratification. No file should be promoted unilaterally by Cowork.

**Action required:** Founder reviews each chapter and issues a batch `locked` promotion when content is ratified. Until then, RAG ingestion should treat `draft` as the signal that these chapters are corpus-ready-pending-ratification (not blocked from indexing — only blocked from `locked` badge display).

---

## PER-FILE PASS/FAIL TABLE

> Columns: YAML = strict YAML parse; Keys = required scalars (title/type/status/version/chapter_id/layer/vertical/vault_path) all present; doc_kind = present at top level; agent_scope = present at top level; chapter_id = matches ratified mapping; T2_link = T1 has correct T2 wikilink in related (N/A for T2 files and T1 files without T2 expansion).
>
> ✅ = pass · ❌ = fail · — = not applicable

| # | File | Tier | YAML | Keys | doc_kind | agent_scope | chapter_id | T2_link |
|---|---|---|---|---|---|---|---|---|
| 1 | V1.1.1_AI-Risk-Periodic-Table.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 1.1.1 | ✅ |
| 2 | V1.2.1_OWASP-Top-10-LLM.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 1.2.1 | ✅ |
| 3 | V2.2.1_NIST-AI-Risk-Management-Framework.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.2.1 | ✅ |
| 4 | V2.2.2_EU-AI-Act.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.2.2 | ✅ |
| 5 | V2.3.1_Indian-AI-Governance-Policy-Framework.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.3.1 | ✅ |
| 6 | V2.4.1_Autonomous-Enterprise-Category.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.1.1 | ✅ |
| 7 | V3.1.1_Eight-Pillars-of-Data-Governance.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 3.1.1 | ✅ |
| 8 | V3.2.1_DPDPA-2023.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 3.3.1 | ✅ |
| 9 | V3.2.2_RBI-Master-Direction.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.3.4 | ✅ |
| 10 | V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.3.4 | ✅ |
| 11 | V3.2.4_SEBI-AI-Governance.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.3.4 | — |
| 12 | V3.2.5_Companies-Act-AI-Governance.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.3.4 | — |
| 13 | V3.2.6_Indian-Regulatory-Sector-Summary.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.3.4 | — |
| 14 | G1_Quintuple-Persona-Mesh-Architecture.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.4.5 | ✅ |
| 15 | G2_Quintuple-Governance-Cycle.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.4.3 | ✅ |
| 16 | G3_Quintuple-Protocol-Stack.md | T1 | ❌ | ✅ | ❌ | ❌ | ✅ 2.4.4 | ✅ |
| 17 | T2.G1_Quintuple-Persona-Mesh_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.4.5 | — |
| 18 | T2.G2_Quintuple-Governance-Cycle_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.4.3 | — |
| 19 | T2.G3_Quintuple-Protocol-Stack_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.4.4 | — |
| 20 | T2.V1.1.1_AI-Risk-Periodic-Table_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 1.1.1 | — |
| 21 | T2.V1.2.1_OWASP-Top-10-LLM_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 1.2.1 | — |
| 22 | T2.V2.2.1_NIST-AI-Risk-Management-Framework_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.2.1 | — |
| 23 | T2.V2.2.2_EU-AI-Act_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.2.2 | — |
| 24 | T2.V2.3.1_Indian-AI-Governance-Policy_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.3.1 | — |
| 25 | T2.V2.4.1_Autonomous-Enterprise_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.1.1 | — |
| 26 | T2.V3.1.1_Eight-Pillars_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 3.1.1 | — |
| 27 | T2.V3.2.1_DPDPA-2023_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 3.3.1 | — |
| 28 | T2.V3.2.2_RBI-Master-Direction_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.3.4 | — |
| 29 | T2.V3.2.3_IRDAI-Guidelines_Tier-2.md | T2 | ❌ | ✅ | ✅ | ❌ | ✅ 2.3.4 | — |

**Score card:** YAML 0/29 · Keys 29/29 · doc_kind 13/29 · agent_scope 0/29 · chapter_id 29/29 · T2_link 13/13

---

## COVERAGE TABLE — CHAPTER_ID vs 12 EXPECTED

> 12 Three-Layer canonical chapter IDs expected to have vault backing. Source: Canon-ID-Crosswalk-v1.0.

| Three-Layer ID | Backing vault files (T1 + T2) | Status |
|---|---|---|
| 1.1.1 | V1.1.1 + T2.V1.1.1 | ✅ |
| 1.2.1 | V1.2.1 + T2.V1.2.1 | ✅ |
| 2.1.1 | V2.4.1 + T2.V2.4.1 | ✅ (filename drift; chapter_id correct) |
| 2.2.1 | V2.2.1 + T2.V2.2.1 | ✅ |
| 2.2.2 | V2.2.2 + T2.V2.2.2 | ✅ |
| 2.3.1 | V2.3.1 + T2.V2.3.1 | ✅ |
| 2.3.4 | V3.2.2, V3.2.3, V3.2.4, V3.2.5, V3.2.6 (T1) + T2.V3.2.2, T2.V3.2.3 (T2) | ✅ (sector sources + synthesis; V3.2.6 = synthesis) |
| 2.4.3 | G2 + T2.G2 | ✅ |
| 2.4.4 | G3 + T2.G3 | ✅ |
| 2.4.5 | G1 + T2.G1 | ✅ |
| 3.1.1 | V3.1.1 + T2.V3.1.1 | ✅ |
| 3.3.1 | V3.2.1 + T2.V3.2.1 | ✅ (filename drift; chapter_id correct) |

**Coverage: 12/12** ✅ — All expected backed chapters are present in the corpus.

---

## CHUNKER RISK ASSESSMENT

Any frontmatter-aware chunker will encounter the following failure modes in this corpus:

**Mode 1 — Hard parse failure (P0):** A chunker that calls `yaml.safe_load()` or equivalent on the raw frontmatter block will throw `ScannerError` on the `related:` line and either skip the file entirely or index it without metadata. This affects all 29 files uniformly. The chunker cannot recover metadata for filtering (e.g., `agent_scope == tutor` filter at query time).

**Mode 2 — Silent metadata gap (P1):** Even if the chunker falls back to regex-based key extraction (bypassing the YAML failure), it will find `agent_scope` and `doc_kind` absent from frontmatter. Chunks cannot be tagged or filtered by these fields at index-build time.

**Mode 3 — Status filter ambiguity (governance/P1):** If the chunker filters for `status: locked` to identify ratified corpus, all 29 files are excluded (`status: draft`). The pipeline design needs to define the ingestion gate: ingest on `draft` (current state) or hold until Founder promotes to `locked`.

**Mode 4 — H1 heading presence (no issue):** All 29 files have a valid H1 heading directly after the frontmatter block. No heading-aware chunker failure expected.

**Mode 5 — Encoding (no issue):** All files are UTF-8. No BOM characters detected.

---

## RECOMMENDED REMEDIATION PACKET (TASK 5)

Three targeted fixes are needed before the pipeline can ingest cleanly. Propose as a single atomic Task 5 packet, Founder-approved before dispatch.

**Fix A — `related:` YAML format (P0 — blocks chunker):**
Convert all 29 `related:` lines from bare wikilink inline format to YAML block-list format with quoted strings. Pattern:

```yaml
# Before (fails strict YAML):
related: [[File1]], [[File2]], [[File3]]

# After (valid YAML; Obsidian still renders wikilinks):
related:
  - "[[File1]]"
  - "[[File2]]"
  - "[[File3]]"
```

This is the same format already used in the `_system/` documents. Scope: 29 targeted `related:` block replacements.

**Fix B — `doc_kind` on T1 files (P1):**
Add `doc_kind: tier1-chapter` to the frontmatter of all 16 T1 files (between `chapter_id` and `status` lines for consistency). Scope: 16 targeted single-line insertions.

**Fix C — `agent_scope` on all files (P1):**
Add `agent_scope: tutor` to the frontmatter of all 29 files (after `vault_path` line, before `canon_version`). Scope: 29 targeted single-line insertions.

**Fix D — `status` promotion (governance — Founder action, not Cowork):**
Promote from `draft` → `locked` on each chapter once content is ratified. Cowork executes targeted status-line replacements on Founder instruction per file or batch. Not included in Fix A–C above.

---

## WHAT IS CLEAN (POSITIVE FINDINGS)

Despite the four defects above, the following checks pass fully:

All 29 `chapter_id` values are correct per the Canon-ID-Crosswalk ratified mapping. All 4 drift corrections from Task 4 (V2.4.1→2.1.1, V3.2.1→3.3.1, V3.2.x→2.3.4, G-series→2.4.x) are confirmed present in all affected files. All 13 T1 files that have a T2 counterpart contain the correct T2 wikilink in their `related:` field. All 12 expected backed chapter IDs are represented in the corpus. All 8 required scalar keys (title, type, status, version, chapter_id, layer, vertical, vault_path) are present and non-empty on all 29 files. H1 headings are present on all 29 files. No encoding defects. No file failed to have a frontmatter block — the 7 previously no-FM files all have frontmatter.

---

---

## POST-TASK 5 VERIFICATION — v1.1 RESULTS

> **Scope:** Re-run of all parse checks after Task 5 Fixes A/B/C applied to all 29 curriculum files (2026-05-30). Fixes A–C were applied atomically via a single Python script with YAML validation before each write. This section supersedes the defect findings in the v1.0 sections above for the three addressed defects.

### Executive Summary — Post-Fix

| Check | v1.0 Result | v1.1 Result | Change |
|---|---|---|---|
| 1. YAML parses cleanly (strict parser) | ❌ FAIL — all 29 | ✅ PASS — 29/29 | Fix A |
| 2b. `doc_kind` present | ❌ PARTIAL — T2 only | ✅ PASS — 29/29 | Fix B (T1 files); already present on T2 |
| 2c. `agent_scope` present | ❌ FAIL — all 29 | ✅ PASS — 29/29 | Fix C |
| 3b. `agent_scope == "tutor"` | ❌ FAIL — absent | ✅ PASS — 29/29 | Fix C |
| 4. `chapter_id` correct | ✅ PASS — 29/29 | ✅ PASS — 29/29 | No change |
| 5. T1→T2 cross-links | ✅ PASS — 13/13 | ✅ PASS — 13/13 | No change |
| 6. Coverage 12/12 | ✅ PASS | ✅ PASS | No change |
| 3a. `status == "locked"` | ❌ FAIL — all 29 `draft` | ❌ UNCHANGED — all 29 `draft` | Intentional — Founder ratification required |

**Pass bar result:** yaml.safe_load 29/29 ✅ · doc_kind 29/29 ✅ · agent_scope==tutor 29/29 ✅ — **ALL THREE BARS MET. ZERO FILES FAILED.**

### Per-File Post-Fix Table

> Columns: YAML = strict YAML parse; doc_kind = correct value present; agent_scope = present and == "tutor"; chapter_id = unchanged correct. Status column shows fix applied.

| # | File | Tier | YAML | doc_kind | agent_scope | chapter_id | Fixes applied |
|---|---|---|---|---|---|---|---|
| 1 | V1.1.1_AI-Risk-Periodic-Table.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 1.1.1 | A (9 entries), B, C |
| 2 | V1.2.1_OWASP-Top-10-LLM.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 1.2.1 | A (12 entries), B, C |
| 3 | V2.2.1_NIST-AI-Risk-Management-Framework.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.2.1 | A (12 entries), B, C |
| 4 | V2.2.2_EU-AI-Act.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.2.2 | A (14 entries), B, C |
| 5 | V2.3.1_Indian-AI-Governance-Policy-Framework.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.3.1 | A (18 entries), B, C |
| 6 | V2.4.1_Autonomous-Enterprise-Category.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.1.1 | A (12 entries), B, C |
| 7 | V3.1.1_Eight-Pillars-of-Data-Governance.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 3.1.1 | A (14 entries), B, C |
| 8 | V3.2.1_DPDPA-2023.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 3.3.1 | A (13 entries), B, C |
| 9 | V3.2.2_RBI-Master-Direction.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.3.4 | A (17 entries), B, C |
| 10 | V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.3.4 | A (16 entries), B, C |
| 11 | V3.2.4_SEBI-AI-Governance.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.3.4 | A (8 entries), B, C |
| 12 | V3.2.5_Companies-Act-AI-Governance.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.3.4 | A (7 entries), B, C |
| 13 | V3.2.6_Indian-Regulatory-Sector-Summary.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.3.4 | A (9 entries), B, C |
| 14 | G1_Quintuple-Persona-Mesh-Architecture.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.4.5 | A (11 entries), B, C |
| 15 | G2_Quintuple-Governance-Cycle.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.4.3 | A (10 entries), B, C |
| 16 | G3_Quintuple-Protocol-Stack.md | T1 | ✅ | ✅ tier1-chapter | ✅ tutor | ✅ 2.4.4 | A (9 entries), B, C |
| 17 | T2.G1_Quintuple-Persona-Mesh_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.4.5 | A (20 entries), C |
| 18 | T2.G2_Quintuple-Governance-Cycle_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.4.3 | A (21 entries), C |
| 19 | T2.G3_Quintuple-Protocol-Stack_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.4.4 | A (21 entries), C |
| 20 | T2.V1.1.1_AI-Risk-Periodic-Table_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 1.1.1 | A (15 entries), C |
| 21 | T2.V1.2.1_OWASP-Top-10-LLM_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 1.2.1 | A (6 entries), C |
| 22 | T2.V2.2.1_NIST-AI-Risk-Management-Framework_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.2.1 | A (7 entries), C |
| 23 | T2.V2.2.2_EU-AI-Act_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.2.2 | A (8 entries), C |
| 24 | T2.V2.3.1_Indian-AI-Governance-Policy_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.3.1 | A (7 entries), C |
| 25 | T2.V2.4.1_Autonomous-Enterprise_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.1.1 | A (16 entries), C |
| 26 | T2.V3.1.1_Eight-Pillars_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 3.1.1 | A (19 entries), C |
| 27 | T2.V3.2.1_DPDPA-2023_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 3.3.1 | A (19 entries), C |
| 28 | T2.V3.2.2_RBI-Master-Direction_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.3.4 | A (18 entries), C |
| 29 | T2.V3.2.3_IRDAI-Guidelines_Tier-2.md | T2 | ✅ | ✅ tier2-expansion | ✅ tutor | ✅ 2.3.4 | A (19 entries), C |

**Post-fix score card:** YAML 29/29 · doc_kind 29/29 · agent_scope 29/29 · chapter_id 29/29 · T2_link 13/13

### Remaining Open Items (unchanged by Task 5)

1. **`status: draft` on all 29 files** — intentional; no Cowork action permitted until Founder batch-ratifies. Pipeline must gate on `draft` or hold ingestion pending ratification. See Defect 4 above.
2. **Filename drift on V3.2.6** — `V3.2.6_Indian-Regulatory-Sector-Summary.md` should be renamed to canonical naming; `chapter_id` is already correct at `2.3.4`. A6 operation, Founder-executed in Obsidian.

---

---

## POST-TASK 8 VERIFICATION — v1.2 RESULTS

> **Scope:** Re-run of all parse checks after Task 8 canon_role normalization applied to all 29 curriculum files (2026-05-30). Operations: (1) canon_role added to 24 files lacking it; (2) vault_path verified clean across all 29; (3) type field audited for consistency. No content changes. No file renames. Frontmatter-only atomic packet.

### Executive Summary — Task 8

| Operation | Result |
|---|---|
| FIX A — canon_role added | 24 files updated; 5 pre-existing (files 6–10: sector-source × 4, synthesis × 1) |
| FIX B — vault_path check | 29/29 clean — no prefix issues, all start with `03_Verticals/` |
| FIX C — type field audit | 16 files: `canon-chapter`; 13 files: `tier-2-expansion` — consistent, no unexpected values |

**Scorecard:** yaml.safe_load 29/29 ✅ · canon_role present 29/29 ✅ · type consistent 29/29 ✅

### TYPE CHECK RESULTS

- T1 files (16): `type: canon-chapter` — all correct
- T2 files (13): `type: tier-2-expansion` — FLAG RF-004 — systematic type name difference vs T1; do not change pending Founder ruling. T2 files use `tier-2-expansion` while T1 files use `canon-chapter`. Changing this value could break the RAG pipeline's type-based filters.

### canon_role Distribution After Task 8

| canon_role value | Files | File list |
|---|---|---|
| `standalone` | 27 | Files 1–5, 11–27 (all T1 standalone + all T2 standalone) |
| `sector-source` | 6 | V3.2.2, V3.2.3, V3.2.4, V3.2.5 (T1) + T2.V3.2.2, T2.V3.2.3 (T2) |
| `synthesis` | 1 | V3.2.6_Indian-Regulatory-Sector-Summary.md |

### vault_path Verification — All 29 Files

All 29 files have `vault_path` values that:
- Start with `03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/`
- Do NOT contain a `Quintuple-KB/` prefix
- Are correctly quoted strings

No remediation required.

### Per-File canon_role Table — Post-Task 8

| # | File | Tier | YAML | canon_role | type | vault_path |
|---|---|---|---|---|---|---|
| 1 | V1.2.1_OWASP-Top-10-LLM.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 2 | V2.2.1_NIST-AI-Risk-Management-Framework.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 3 | V2.2.2_EU-AI-Act.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 4 | V2.3.1_Indian-AI-Governance-Policy-Framework.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 5 | V3.2.1_DPDPA-2023.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 6 | V3.2.2_RBI-Master-Direction.md | T1 | ✅ | ✅ sector-source (pre-existing) | canon-chapter | ✅ |
| 7 | V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md | T1 | ✅ | ✅ sector-source (pre-existing) | canon-chapter | ✅ |
| 8 | V3.2.4_SEBI-AI-Governance.md | T1 | ✅ | ✅ sector-source (pre-existing) | canon-chapter | ✅ |
| 9 | V3.2.5_Companies-Act-AI-Governance.md | T1 | ✅ | ✅ sector-source (pre-existing) | canon-chapter | ✅ |
| 10 | V3.2.6_Indian-Regulatory-Sector-Summary.md | T1 | ✅ | ✅ synthesis (pre-existing) | canon-chapter | ✅ |
| 11 | V1.1.1_AI-Risk-Periodic-Table.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 12 | V2.4.1_Autonomous-Enterprise-Category.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 13 | V3.1.1_Eight-Pillars-of-Data-Governance.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 14 | G1_Quintuple-Persona-Mesh-Architecture.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 15 | G2_Quintuple-Governance-Cycle.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 16 | G3_Quintuple-Protocol-Stack.md | T1 | ✅ | ✅ standalone (added) | canon-chapter | ✅ |
| 17 | T2.G1_Quintuple-Persona-Mesh_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 18 | T2.G2_Quintuple-Governance-Cycle_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 19 | T2.G3_Quintuple-Protocol-Stack_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 20 | T2.V1.1.1_AI-Risk-Periodic-Table_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 21 | T2.V1.2.1_OWASP-Top-10-LLM_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 22 | T2.V2.2.1_NIST-AI-Risk-Management-Framework_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 23 | T2.V2.2.2_EU-AI-Act_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 24 | T2.V2.3.1_Indian-AI-Governance-Policy_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 25 | T2.V2.4.1_Autonomous-Enterprise_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 26 | T2.V3.1.1_Eight-Pillars_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 27 | T2.V3.2.1_DPDPA-2023_Tier-2.md | T2 | ✅ | ✅ standalone (added) | tier-2-expansion | ✅ |
| 28 | T2.V3.2.2_RBI-Master-Direction_Tier-2.md | T2 | ✅ | ✅ sector-source (added — inherits parent) | tier-2-expansion | ✅ |
| 29 | T2.V3.2.3_IRDAI-Guidelines_Tier-2.md | T2 | ✅ | ✅ sector-source (added — inherits parent) | tier-2-expansion | ✅ |

**Post-Task 8 score card:** yaml.safe_load 29/29 · canon_role 29/29 · type consistent 29/29 (16 canon-chapter + 13 tier-2-expansion, no unexpected values)

### Open Items Carried Forward (unchanged by Task 8)

1. **`status: draft` on all 29 files** — unchanged; Founder ratification required to promote to `locked`.
2. **RF-004 — type field split** — T1 uses `canon-chapter`, T2 uses `tier-2-expansion`. Systematic; do not change pending Founder ruling on whether RAG pipeline requires a unified type value.
3. **V3.2.6 filename drift** — already noted in v1.1; Founder-executed rename in Obsidian when ready.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2 | 2026-05-30 | Task 8 complete — canon_role added to 24 files (5 pre-existing); vault_path verified 29/29 clean; type check: 16 canon-chapter + 13 tier-2-expansion (RF-004 flagged). | Founder via Cowork |
| v1.1 | 2026-05-30 | Task 5 complete — Appended post-fix verification results. Fix A (related: wikilinks → block list) applied to all 29 files. Fix B (doc_kind: tier1-chapter) applied to 16 T1 files. Fix C (agent_scope: tutor) applied to all 29 files. Pass bar met: yaml.safe_load 29/29, doc_kind 29/29, agent_scope==tutor 29/29. Zero failures. Remaining open: status: draft (Founder ratification required), V3.2.6 filename rename (Founder action). | Founder via Cowork |
| v1.0 | 2026-05-30 | Initial parse-verification. Read-only. Sources: all 29 curriculum files read and verified via regex + PyYAML. Identifies 1 P0 YAML defect (related: wikilinks), 2 P1 missing-key defects (doc_kind, agent_scope), 1 P1 governance pending (status: draft). chapter_id, T2 links, and coverage all pass. | Founder via Cowork |
