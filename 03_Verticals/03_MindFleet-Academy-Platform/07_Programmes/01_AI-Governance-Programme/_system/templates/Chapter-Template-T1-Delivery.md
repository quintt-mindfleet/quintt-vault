---
title: "PLACEHOLDER — Chapter Title: Delivery Guide"
type: delivery-guide
doc_kind: delivery-guide
parent_chapter: "PLACEHOLDER_CANON_FILENAME_STEM"
chapter_id: "0.0.0"
status: draft
version: v1.0
last_updated: "YYYY-MM-DD"
owner: Founder
classification: internal
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/PLACEHOLDER_SUBFOLDER/PLACEHOLDER_FILENAME-Delivery.md"
agent_scope: internal-exclude
tags:
  - delivery-guide
  - internal-exclude
  - layer-A
  - vertical-1
  - subject-S0.0
  - PLACEHOLDER_TOPIC_TAG
  - academy
related:
  - "[[PLACEHOLDER_CANON_FILENAME]]"
---

<!-- ============================================================
     CHAPTER-TEMPLATE-T1-DELIVERY.md
     MindFleet Academy — Tier 1 DELIVERY FILE Skeleton
     Version: v1.0  |  2026-05-30
     Standard: Chapter-Authoring-Standard-v1.2.md

     DELIVERY FILE PRINCIPLE:
     agent_scope: internal-exclude
     This file is EXCLUDED from the Tutor RAG index at index-build time.
     The Tutor agent CANNOT access this file regardless of query content.
     Students do NOT see this file.

     This file contains TEACHING APPARATUS ONLY:
     - Lecture outlines and Q&A prompts (Hour 1)
     - Case analysis with trainer discussion guides (Hour 2)
     - Optional capstone session (Hour 3)
     - Trainer guidance notes
     - Assessment question bank with answer keys

     DO NOT place canonical knowledge content here.
     Conceptual definitions, framework diagrams, and integration
     maps belong in the paired canon file:
     PLACEHOLDER_FILENAME.md (agent_scope: tutor)

     AUTHOR INSTRUCTIONS (remove this block before submission):
     1. Replace every PLACEHOLDER_* with the actual value.
     2. Set `parent_chapter` to the canon file's filename stem (no extension).
     3. Set `chapter_id` to match the paired canon file's chapter_id.
     4. Ensure `related:` includes the paired canon file wikilink.
     5. Update tags to match the paired canon file's layer/vertical/subject tags.
     6. Hour 3 (§3) is OPTIONAL — include only if tier_3_extension: true
        OR tier_2_session_count >= 3 in the canon file. Delete §3 if not applicable.
     7. CHANGELOG: add one row at the bottom for your initial v1.0 authoring.
     8. VERIFY: yaml.safe_load() must pass on the frontmatter block before commit.
     ============================================================ -->

---

## 1. HOUR 1 — CONCEPT TEACHING CONTENT

<!-- REQUIRED. Hour 1 = live lecture + structured Q&A.
     Trainer-facing content: lecture outline with time allocations and pre-prepared questions.
     This section MUST NOT appear in the canon file. -->

> **Hour 1 pedagogical mode: PLACEHOLDER (e.g., explanatory + Socratic / explanatory with explicit attribution throughout)**

### Hour 1 Lecture Outline (50 min)

<!-- Time-allocated outline. Total must sum to ~50 min.
     Include verbatim opening and closing statements in blockquotes. -->

**Opening (5 min):** PLACEHOLDER

> *"PLACEHOLDER — Verbatim opening statement positioning the chapter for students."*

**PLACEHOLDER segment (N min):** PLACEHOLDER

**PLACEHOLDER segment (N min):** PLACEHOLDER

**Synthesis (3 min):**

> *"PLACEHOLDER — Verbatim closing synthesis statement."*

**Q&A pauses:** At minutes PLACEHOLDER, PLACEHOLDER, PLACEHOLDER.

### Pre-prepared Q&A questions

<!-- Trainer pauses at these moments and poses questions to the class.
     These are not student-facing — they are trainer prompts. -->

| Pause | Question to pose to class |
|---|---|
| **Pause 1 (N min)** | PLACEHOLDER — question that surfaces a common confusion about the framework |
| **Pause 2 (N min)** | PLACEHOLDER — question that connects framework to Quintuple canon |
| **Pause 3 (N min)** | PLACEHOLDER — question requiring applied reasoning |

---

## 2. HOUR 2 — CASE ANALYSIS

<!-- REQUIRED. Hour 2 = applied case analysis.
     Two cases minimum. Each case: Setting → Student question → Discussion guide → Learning takeaway.
     Discussion guides are trainer-facing. Students see the Setting and question; not the guide. -->

> **Hour 2 mode: CASE ANALYSIS. Pedagogical mode: Socratic discussion + structured case dissection.**

### Case 1 — PLACEHOLDER_CASE_TITLE

**Setting:** PLACEHOLDER — scenario description, context, and relevant facts.

**The student question:**

> *"PLACEHOLDER — The question posed to students."*

**Discussion guide for trainer:**

| Dimension / Sub-question | Expected student response | Trainer probe |
|---|---|---|
| PLACEHOLDER | PLACEHOLDER | PLACEHOLDER |
| PLACEHOLDER | PLACEHOLDER | PLACEHOLDER |

**Learning takeaway:** PLACEHOLDER — explicit statement of what concept the case teaches and how it connects to the chapter framework.

---

### Case 2 — PLACEHOLDER_CASE_TITLE

**Setting:** PLACEHOLDER

**The student question:**

> *"PLACEHOLDER"*

**Discussion guide for trainer:**

| Dimension / Sub-question | Expected student response | Trainer probe |
|---|---|---|
| PLACEHOLDER | PLACEHOLDER | PLACEHOLDER |

**Learning takeaway:** PLACEHOLDER

---

## 3. [HOUR 3 — CAPSTONE PROGRESSION ARTEFACT] (OPTIONAL)

<!-- OPTIONAL. Include this section ONLY if tier_3_extension: true
     OR tier_2_session_count >= 3 in the canon file's lms_metadata.
     Otherwise DELETE this entire H2 section.

     Hour 3 = capstone scaffolding; artefact specification; persona deployment scenarios.
     This is trainer-facing guidance for running the capstone session. -->

### Artefact specification

**Title:** PLACEHOLDER_CAPSTONE_TITLE

**Student task:** PLACEHOLDER — one paragraph describing what students produce in this session and what it demonstrates.

### Persona deployment scenarios

<!-- Students select one scenario. List 6-8 options. -->

- PLACEHOLDER — Scenario 1: organisation type, context, constraint
- PLACEHOLDER — Scenario 2
- PLACEHOLDER — Scenario 3
- PLACEHOLDER — Scenario 4
- PLACEHOLDER — Scenario 5
- PLACEHOLDER — Scenario 6

### Required artefact structure

```yaml
artefact_title: "PLACEHOLDER"
student_name: "PLACEHOLDER"
scenario_selected: "PLACEHOLDER"
sections:
  - section_name: "PLACEHOLDER"
    content: "PLACEHOLDER"
  - section_name: "PLACEHOLDER"
    content: "PLACEHOLDER"
```

### Assessment rubric

| Dimension | Weight | Criteria |
|---|---|---|
| PLACEHOLDER — framework accuracy | PLACEHOLDER% | PLACEHOLDER — what constitutes correct application |
| PLACEHOLDER — operational specificity | PLACEHOLDER% | PLACEHOLDER — depth standard |
| PLACEHOLDER — attribution discipline | PLACEHOLDER% | PLACEHOLDER — Layer-specific standard |

---

## 4. TRAINER GUIDANCE NOTES

<!-- REQUIRED. Trainer-facing preparation and delivery guidance.
     This section MUST NOT appear in the canon file. -->

### Pre-session preparation

- PLACEHOLDER — specific resource to read (with URL if applicable)
- PLACEHOLDER — specific content to review
- PLACEHOLDER — material to prepare for student distribution

### In-session delivery cautions

| Common pitfall | How to avoid |
|---|---|
| PLACEHOLDER — a misunderstanding students commonly have | PLACEHOLDER — how the trainer corrects it |
| PLACEHOLDER | PLACEHOLDER |
| PLACEHOLDER | PLACEHOLDER |

### Capstone mentorship notes

- PLACEHOLDER — relationship to Tier 2 capstone artefact
- Founder samples 25% per D-WS2.4-7
- Master Trainer audits 5% for AI-graded assessment calibration

---

## 5. ASSESSMENT QUESTION BANK

<!-- REQUIRED. Minimum 15 MCQ + 15 short-answer questions.
     Answer keys (★ and Canonical answer:) are delivery-only.
     These MUST NOT appear in the canon file.

     MCQ format: **MCQ-N** then question on next line, then answer options.
     Mark correct answer with ★.
     SA format: **SA-N** then question, then **Canonical answer:** block.
     Every Canonical answer is self-contained — no "see section X" pointers. -->

### MCQ Bank (minimum 15 questions)

**MCQ-1** | PLACEHOLDER question?
(A) PLACEHOLDER (B) PLACEHOLDER (C) **PLACEHOLDER** ★ (D) PLACEHOLDER

**MCQ-2** | PLACEHOLDER question?
(A) PLACEHOLDER (B) **PLACEHOLDER** ★ (C) PLACEHOLDER (D) PLACEHOLDER

<!-- Add MCQ-3 through MCQ-15 following the same format. -->

---

### Short-Answer Bank (minimum 15 questions with canonical answer keys)

**SA-1** | PLACEHOLDER — question requiring 3-4 sentence answer.

**Canonical answer:** PLACEHOLDER — complete canonical answer. Do not use "see section X" — every canonical answer is self-contained.

**SA-2** | PLACEHOLDER

**Canonical answer:** PLACEHOLDER

<!-- Add SA-3 through SA-15 following the same format. -->

---

## 6. CHANGELOG

<!-- REQUIRED. One row per meaningful change. First row = initial v1.0 authoring.
     CHANGELOG is always the final section in the delivery file. -->

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | PLACEHOLDER_DATE | Initial delivery guide — PLACEHOLDER brief description of scope. Paired canon file: PLACEHOLDER_CANON_FILENAME.md. | Founder |
