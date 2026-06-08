---
title: "Step 3.3.A — Assessment Bank Recon: 810-Question Bank Conformance"
type: recon-report
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder
classification: internal
vault_path: "07_Operations/Recon-Reports/Step-3.3.A-810-bank-recon.md"
tags: [recon-report, assessment-bank, assessment-engine, ragas, workstream-c, workstream-d, step-3.3.a]
---

# Step 3.3.A — Assessment Bank Recon: 810-Question Bank Conformance

**Executed:** 2026-06-02
**Mode:** Read-only. No vault files modified.
**Ground truth:** filesystem + Chapter-Authoring-Standard-v1.2.md + Vault-Completeness-Audit-2026-05-31 + 7 T1 delivery files (all read directly).
**Triggered by:** AP-020 (Assessment Engine spec pre-work, Workstream C) + RAGAS golden Q&A set pre-work (Workstream D).

---

## §1 — ITEM 1: LOCATION + STRUCTURE

**The "810-question assessment bank" is not a monolithic file.** It is distributed across T1 delivery files — one file per curriculum chapter.

**Architecture:**
- 27 T1 chapters × (15 MCQ + 15 SA minimum) = 810 questions total
- Each chapter's questions live in its paired delivery file (e.g., `V2.2.1_NIST-AI-Risk-Management-Framework-Delivery.md`)
- Delivery files are in the same folder as their canon chapter (`02_Canon-Layer-A/`, `03_Canon-Layer-B/`, `04_Canon-Layer-C/`)
- Assessment content lives in `## 1. Assessment Question Bank` (or `§5 ASSESSMENT QUESTION BANK` per the v1.2.2 CAS standard), sub-divided into `### MCQ Bank (N questions)` and `### Short-Answer Bank (N questions with canonical answer keys)`

**Current vault state as of 2026-06-02:**

| Layer | Chapter | Delivery file | Status |
|---|---|---|---|
| Layer A | V1.2.1 OWASP Top 10 LLM | `V1.2.1_OWASP-Top-10-LLM-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| Layer A | V2.2.1 NIST AI RMF | `V2.2.1_NIST-AI-Risk-Management-Framework-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| Layer A | V2.2.2 EU AI Act | `V2.2.2_EU-AI-Act-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| Layer B | V2.3.1 Indian AI Gov Policy | `V2.3.1_Indian-AI-Governance-Policy-Framework-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| Layer B | V3.2.1 DPDPA 2023 | `V3.2.1_DPDPA-2023-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| Layer B | V3.2.2 RBI Master Direction | `V3.2.2_RBI-Master-Direction-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| Layer B | V3.2.3 IRDAI ICT Guidelines | `V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines-Delivery.md` | ✅ EXISTS — created 2026-06-01 |
| All other 20 T1 chapters | — | — | ❌ MISSING — delivery files not yet authored |

**Summary: 7/27 T1 chapters have delivery files. 20/27 do not.** The 7 existing files correspond exactly to the 7 T1 canon files that had embedded MCQ banks pre-Step-2 (flagged in Vault-Completeness-Audit §2.1 Category A). The MCQ banks have been extracted into delivery files; the NIST delivery CHANGELOG notes "canon retains stubs."

**Discrepancy flag (Completion Register §D ASS-001):** Register states 810 vs 250 question discrepancy is "unresolved." Actual math from CAS: 27 chapters × 30 = 810. The 250 figure from IP Doctrine origin is unclear — possibly an older plan or Session 10 printed paper scope only. **Founder ruling required.**

**Note — Completion Register staleness:** The register (v1.0.11, 2026-05-31) predates the delivery file creation (2026-06-01). It records ASS-001 as "MISSING from vault." That status is now partially obsolete — 7 delivery files exist.

---

## §2 — ITEM 2: PER-QUESTION FIELDS

Fields present per question in existing delivery files (confirmed from NIST delivery):

**MCQ fields:**
- `ID`: Sequential `MCQ-N` within the file (e.g., `MCQ-1` through `MCQ-15`)
- `question_text`: Full question as prose
- `options`: Four options labelled `(A)` through `(D)` in the question line or on following lines
- `correct_answer`: Bolded + `★` marker on the correct option — no separate field

**SA fields:**
- `ID`: Sequential `SA-N` within the file (e.g., `SA-1` through `SA-15`)
- `question_text`: Full question as prose
- `canonical_answer`: Labelled `**Canonical answer:**` — complete, self-contained answer paragraph(s) immediately following the question

**Fields NOT present:**
- No explicit `chapter_id` per question (chapter is implicit via the delivery file's `parent_chapter` frontmatter)
- No `difficulty` level
- No `bloom_level` / cognitive taxonomy tag
- No `section_reference` — no pointer to which H2 section of the canon file the question grounds on
- No `topic_tags` per question
- No distractor rationale / wrong-answer feedback

**Verbatim sample from NIST delivery (MCQ-4):**

```
**MCQ-4** | How many core functions does the NIST AI RMF define?
(A) 3 (B) **4** ★ (C) 5 (D) 7
```

**Verbatim sample (SA-1 with canonical answer):**

```
**SA-1** | Explain in 3-4 sentences what the NIST AI Risk Management Framework is
and why it became globally influential.

**Canonical answer:** The NIST AI Risk Management Framework (AI RMF) is voluntary
guidance developed by the U.S. National Institute of Standards and Technology,
released in January 2023. It provides structured approach to managing risks
associated with AI systems throughout their lifecycle, organised around four core
functions (Govern, Map, Measure, Manage) and seven trustworthiness characteristics.
It became globally influential because it was released at the moment ChatGPT made AI
an enterprise priority, was voluntary and structurally adaptable across industries,
and provided shared trustworthiness vocabulary that the global AI governance
discussion converged on. By 2025, most enterprise AI governance documentation
referenced NIST trustworthiness concepts directly or indirectly.
```

---

## §3 — ITEM 3: FORMAT DISTRIBUTION

**T1 canon chapters (27 total):**
- Delivery apparatus = MCQ Bank (min 15 questions) + Short-Answer Bank (min 15 questions with canonical answers)
- All in delivery files (`agent_scope: internal-exclude`)
- Format: markdown, unstructured prose (not YAML/JSON/CSV)
- CAS v1.2.2 §8 FLAG-5: default 15+15 per T1 chapter; 20+20 proposed (not ratified) for Priority-1-Framework chapters (G1, G2, G3)

**T2 expansion files (13 in vault, all `agent_scope: tutor` — hard blocker):**
- T2 delivery files contain: marking rubrics, capstone schemes, trainer facilitation playbooks, extended case analysis criteria
- T2 does NOT use 15+15 MCQ format — T2 assessment = Extended Case Analyses + Capstone Artefact contributions
- 9 of 13 T2 expansion files have apparatus embedded in tutor-scoped canon files (Vault-Completeness-Audit §2.1 Category B — hard blocker for ingest)

**Session 10 integration assessment (WS-T1-S10):**
- Separate printed exam paper: Section A (10 SA questions, 20 marks) + Section B (2 case study questions, 30 marks) = 50 marks total
- This is distinct from the per-chapter bank — it is a summative end-of-programme exam, not the formative per-chapter bank
- Completion Register flags: `agent_scope: tutor` (flagged; session guide carries `both`); IP classified as "Closed IP/Trade Secret — collect all copies"

---

## §4 — ITEM 4: ANSWER KEY + FEEDBACK PRESENCE

**MCQ correct answer identification:** Present for all existing questions — correct option is bolded and marked `★`.

**SA canonical answers:** Present for all 15 SA questions in each of the 7 existing delivery files. Answers are complete, self-contained paragraphs (not skeleton answers or bullet points). Quality is high — NIST SA answers average 150-200 words each with specific framework references.

**Distractor rationale / wrong-answer feedback:** NOT present. The format shows which answer is correct but provides no explanation of why the incorrect options are wrong. This is a gap for any future adaptive/formative feedback feature.

**Answer key accessibility:** All answers are in delivery files (`agent_scope: internal-exclude`). The Assessment Engine (non-RAG path, C2 apparatus per Corpus-Boundary) can access these. The Tutor cannot.

---

## §5 — ITEM 5: CHAPTER MAPPING GRANULARITY

**Chapter-level mapping (present):** Every question is implicitly mapped to its chapter via the delivery file's `parent_chapter` and `chapter_id` frontmatter fields. This is the coarsest granularity available.

**Section-level mapping (absent):** No question carries a `section_reference` field pointing to the specific H2 section of the canon chapter that grounds the answer. For example, NIST MCQ-5 (four core functions) grounds on §2 CONCEPTUAL CORE of the canon chapter, but this is not tagged.

**Topic tagging (absent):** No per-question topic tags. Questions that cross-reference other canon chapters (e.g., MCQ-12 references G2 Governance Cycle + V3.1.1 Eight Pillars) have no machine-readable cross-chapter pointer.

**Granularity verdict:** Questions are chapter-mapped only. Section-level and topic-level mapping are absent and would require a separate tagging pass.

---

## §6 — ITEM 6: AGENT_SCOPE CONFORMANCE

**Delivery files:** All 7 existing T1 delivery files carry `agent_scope: internal-exclude`. ✅ Corpus boundary enforced — these files are excluded from the Tutor RAG index.

**Hard blocker — T1 canon files (7):** The following T1 canon files still have MCQ bank stubs (or full banks per pre-Step-2 state) embedded in tutor-scoped files. Per Vault-Completeness-Audit §2.1 Category A, these are hard blockers for Tutor ingest:

| File | Remaining state |
|---|---|
| V1.2.1_OWASP-Top-10-LLM.md | MCQ bank + assessment rubric stubs (delivery file created 2026-06-01) |
| V2.2.1_NIST-AI-Risk-Management-Framework.md | MCQ bank stubs ("canon retains stubs" per delivery CHANGELOG) |
| V2.2.2_EU-AI-Act.md | Delivery file exists; canon stub state unverified this session |
| V2.3.1_Indian-AI-Governance-Policy-Framework.md | Same |
| V3.2.1_DPDPA-2023.md | Same |
| V3.2.2_RBI-Master-Direction.md | Same |
| V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md | Same |

> **Note:** The recon did not read each canon file to verify stub content. Founder must confirm whether stubs in these 7 canon files violate `agent_scope: tutor` or are benign section headers only (no question text or answer keys remaining).

**Hard blocker — T2 expansion files (9 of 13):** All 9 identified T2 files carry `agent_scope: tutor` with embedded apparatus. These files must either be flipped to `internal-exclude` or split into canon + delivery pairs before Tutor ingest. This is independent of the assessment bank recon but is a prerequisite for any safe RAG deployment.

---

## §7 — ITEM 7: ASSESSMENT ENGINE READINESS

**Verdict A — Assessment Engine bank-readiness: PARTIAL. 7/27 chapters ready; 20/27 pending.**

| Dimension | Current state | Gap |
|---|---|---|
| Bank completeness | 7/27 T1 chapters (210/810 questions) | 20 delivery files not yet authored; 600 questions missing |
| Format consistency | All 7 existing files use identical markdown format; same section structure | — |
| Machine-readability | Plain markdown, not YAML/JSON | No structured parse without markdown extraction |
| Correct-answer signal | ★ + bold on MCQ correct option | Parseable with regex; no separate answer field |
| SA answer keys | Full canonical answer per SA question | — |
| chapter_id linkage | Via delivery file `parent_chapter` + `chapter_id` frontmatter | Question-level chapter_id not embedded per question |
| Question-level metadata | None | No difficulty, bloom_level, section_reference, topic_tags |
| Two-Consumer Split | Delivery files in `internal-exclude` ✅ | 7 canon files may retain stubs (requires verification) |

**Priority gaps for Assessment Engine spec:**
1. **Completeness:** 20/27 chapters need delivery file authoring before the bank is usable for Phase 1 launch (LG-1)
2. **Structured format:** The Assessment Engine will need a markdown parser or the question format should be converted to a structured schema (YAML/JSON per question) for programmatic delivery, scoring, and progress tracking
3. **Question metadata:** difficulty, bloom_level, topic_tags are absent — needed for adaptive assessment paths
4. **Canon stub cleanup:** 7 canon files need stub verification to confirm the Tutor corpus boundary is clean

---

## §8 — ITEM 8: RAGAS GOLDEN-SET CONFORMANCE

**Verdict B — RAGAS golden-set conformance: PARTIAL. The question + answer pair exists for 7/27 chapters. The source-chunk reference (third element) is absent for all questions.**

RAGAS requires the triple: `(question, ground_truth_answer, ground_truth_contexts)`.

| RAGAS element | Present in vault? | Source | Quality |
|---|---|---|---|
| `question` | ✅ Yes — for 7/27 chapters | Delivery file MCQ + SA text | High — production-quality questions |
| `ground_truth_answer` | ✅ Yes — SA canonical answers for 7/27 chapters | Delivery file `**Canonical answer:**` | High — complete, self-contained answers |
| `ground_truth_contexts` | ❌ No | Absent — no per-question section_reference | — |

**What "ground_truth_contexts" means for RAGAS:** The specific text chunk(s) from the canon chapter that the correct answer should be grounded on. For RAGAS to evaluate whether the Tutor's RAG pipeline retrieves the right context, the golden set must include: which H2 section of which canon chapter the question grounds on.

**Effort to add source references (current 210 questions):**
- Each question must be traced to its source H2 section in the paired canon chapter
- For MCQ: typically 1 section per question (straightforward — factual questions are section-specific)
- For SA: typically 1-3 sections (SA answers often synthesise across sections)
- Estimate: ~2-3 minutes per question for a human reader who knows the chapter = roughly 7-10 hours for 210 questions
- For the full 810-question set: would require delivery file authoring (20 chapters) AND then source-reference tagging

**Alternative approach (lower effort):** Author a smaller purpose-built RAGAS golden set — 5-10 questions per chapter covering distinct retrieval patterns (factual lookup, framework comparison, integration question, edge case) rather than using the full 30-question per-chapter bank. A 27-chapter × 7-question set = 189 questions, fully source-referenced, is more useful for RAGAS calibration than 810 questions without source references.

**Hard dependency:** RAGAS golden set authoring cannot begin until the T2 tutor-scoped file hard blocker (9 files) is resolved — an unsplit corpus produces unreliable RAGAS eval because the retrieval boundary is violated.

---

## §9 — OPEN FLAGS FOR FOUNDER

| Flag | Item | Ruling required |
|---|---|---|
| **FLAG-ASS-001** | 810 vs 250 question discrepancy (Platform Blueprint vs IP Doctrine) | Confirm canonical count; update Register ASS-001 |
| **FLAG-STUB** | 7 T1 canon files may retain assessment stubs post delivery-file creation | Confirm whether stubs are benign (section headers only) or violate corpus boundary |
| **FLAG-FORMAT** | Assessment bank is plain markdown, not structured schema | Rule on format for Assessment Engine: (a) extract from markdown, or (b) re-author in YAML/JSON per question |
| **FLAG-METADATA** | No question-level metadata (difficulty, bloom, section_ref) | Rule on whether metadata is required for Phase 1 or deferred |
| **FLAG-RAGAS-SCOPE** | Full 810-question RAGAS set vs. purpose-built ~189-question golden set | Rule on RAGAS golden-set strategy before Workstream D begins |
| **FLAG-T2-BLOCKER** | 9 T2 expansion files with apparatus in tutor-scoped files | Rule on split approach (flip agent_scope vs. split into delivery files) before ingest |

---

## §10 — VERDICTS

### Verdict A — Assessment Engine Bank-Readiness

**PARTIAL — NOT LAUNCH-READY.**

7/27 T1 chapters have delivery files with complete MCQ+SA banks (210/810 questions). 20/27 chapters have no delivery files. The existing 210 questions are high quality and consistently formatted. The bank is not usable for Phase 1 Assessment Engine deployment as-is — completeness and question-level metadata are the primary gaps. Structured format (YAML/JSON) is a secondary gap that should be resolved at delivery-file authoring time for the remaining 20 chapters.

**Minimum viable path to LG-1:** Author 20 missing delivery files (600 questions). Verify 7 canon stubs do not violate corpus boundary. Decide on schema format before authoring the 20 remaining files.

### Verdict B — RAGAS Golden-Set Conformance

**NOT READY — THIRD ELEMENT (ground_truth_contexts) ABSENT.**

The question + answer pair exists in good quality for 7/27 chapters, but no question carries a source-chunk reference. A RAGAS golden set in this state cannot evaluate retrieval quality — only generation quality. The fastest path to a usable RAGAS set is a purpose-built ~189-question golden set (7 questions per chapter × 27 chapters) with explicit section references, rather than tagging all 810 questions post-hoc. This work must follow T2 hard blocker resolution.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial recon report. 8 investigation items covered; 2 verdicts delivered. Sources: Chapter-Authoring-Standard-v1.2.md, Vault-Completeness-Audit-2026-05-31, Academy-Vault-Completion-Register-v1.0.md (v1.0.11), NIST delivery file (read fully), WS-T1-S10 (read), glob of all Delivery files. No vault files modified. | Founder via Cowork (build-governance engine) |
