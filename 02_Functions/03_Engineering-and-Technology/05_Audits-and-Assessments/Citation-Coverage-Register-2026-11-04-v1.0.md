---
title: "Citation Coverage Register — criterion 5, measured 4 November 2026"
type: registry
status: living
version: v1.0
date: 2026-11-04
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/05_Audits-and-Assessments/Citation-Coverage-Register-2026-11-04-v1.0.md"
tags: [register, citations, criterion-5, ai-governance, audit]
related:
  - "[[Platform-Completion-Definition-2026-11-03-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-CONTENT-020-criteria-3-and-5-v1.0]]"

persona_routing:
  - ctopod
  - masterpod


# Citation Coverage Register

**Criterion 5 as written:** *"Every lesson that makes a claim shows its citation. **Grounded · Cited · Audited is a fact, not a badge.**"*

**This register measures that sentence against `public.lessons` on project `dqveqtiypwbgvwromfhd`, 4 November 2026.** Every number below is a query result, not an estimate.

---

## 1 — The headline

| Measure | Result |
|---|---|
| Lessons in the programme | **25** |
| Lessons that name at least one external instrument | **25 / 25** |
| Lessons containing a **URL** to an authoritative source | **2 / 25** |
| Lessons citing an instrument **by article or section number** | **5 / 25** |
| Lessons carrying only an **internal vault path** as their "Source" | **25 / 25** |
| **Lessons satisfying criterion 5 as written** | **0 / 25** |

**So the corpus makes externally-attributable claims in every lesson and links to an authoritative source in two of them.**

**The badge "Grounded · Cited · Audited" is displayed on the auth page and the dashboard. On this measurement that badge is a claim the corpus cannot currently support** — which is precisely the failure criterion 5 was written to catch, in its own words.

---

## 2 — What the "Source" lines actually are

Every lesson carries between one and six of these:

```
> **Source delivery guide:** `06_Delivery-Toolkit/Tier1/WS-T1-S02_AI-Risk-Periodic-Table-Part1.md`
> **Source canon:** `04_Canon-Layer-C/Priority-1-Frameworks/G1_...Canon.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_...`
> **Source:** T2.G1 §3 — Session 1, Case Study 1
```

**These are internal provenance markers.** They tell a curriculum author where the prose came from. **They do not tell a learner where a factual claim about NIST, the EU AI Act, the DPDPA, the RBI or IRDAI is grounded.**

**Two problems, and the second is the serious one:**

1. **They answer the wrong question.** A citation is for the reader who wants to check a claim, not for the editor who needs to find the file.
2. **They expose internal vault file paths on a commercial learner surface.** `04_Canon-Layer-C/...` and `06_Delivery-Toolkit/...` are internal structure and, by the programme's own classification, **Hybrid IP**. **Rendering them to a learner is avoidable IP disclosure** and reads as an unfinished product.

---

## 3 — The two lessons that do cite properly

| Lesson | Citation found | Form |
|---|---|---|
| **WS-T2-S06 — NIST AI RMF** | `https://doi.org/10.6028/NIST.AI.100-1` | ✅ DOI to the framework itself |
| **WS-T2-S05 — OWASP Top 10 for LLM** | `https://genai.owasp.org` | ✅ official project site |

**These two are the template.** A learner can check the claim in one click.

---

## 4 — The five that cite by number without a link

| Lesson | Numbered references | To what |
|---|---|---|
| **WS-T2-S11 — DPDPA 2023** | **36** | `Section 8(6)`, `Section 9`, `Section 16` … |
| **WS-T2-S07 — EU AI Act** | **55** | `Article 6`, `Article 43` … |
| **WS-T1-S07 — India's AI Regulatory Landscape** | **31** | DPDPA sections |
| **WS-T1-S08 — AI Governance Around the World** | **9** | EU AI Act articles |
| **WS-T2-S13 — IRDAI Guidelines** | **4** | section references |

**A numbered reference is a real citation** — better than none, and materially better than an internal path. **It is one link short of checkable.** Adding the authoritative URL to these five is the cheapest high-value work in the corpus.

---

## 5 — Instruments claimed across the corpus

Counted by pattern match over `lessons.content`. **Every lesson names between two and eight of these.**

| Instrument | Lessons naming it |
|---|---|
| **DPDPA 2023** | 22 |
| **ISO/IEC 42001** | 22 |
| **EU AI Act** | 21 |
| **RBI Master Direction** | 18 |
| **NIST AI RMF** | 17 |
| **IRDAI Guidelines** | 15 |
| **OWASP Top 10 for LLM** | 11 |
| **GDPR** | 6 |
| **FDA SaMD** | 2 |

**Seven instruments carry the regulatory weight of the programme, and exactly one of them (NIST) has a resolvable citation anywhere in the corpus.**

---

## 6 — What "complete" would require

**Three distinct jobs, in ascending cost. Only the first is required by the criterion.**

| # | Job | Scope | What it buys |
|---|---|---|---|
| **A** | **Add the authoritative URL to the 9 instrument-bearing references** | 9 URLs, defined once, cited wherever the instrument appears | Checkable claims on every regulatory lesson |
| **B** | **Stop rendering internal vault paths to learners** | 25 lessons × 1–6 lines | Removes IP disclosure; removes the "unfinished" read |
| **C** | **Per-claim citation** — every factual assertion carries its source | hours per lesson | The criterion in its strictest reading |

**Ruling: A and B complete criterion 5 as an acceptance test.** **C is a publishing standard, not a demo requirement** — and the definition's own test is *"demonstrable by a non-engineer in under five minutes"*, which a lesson-level source block satisfies and a per-sentence footnote apparatus does not improve on.

---

## 7 — The one decision this register forces

**`Grounded · Cited · Audited` is displayed now, and the corpus supports it in two lessons out of twenty-five.**

**Two honest resolutions, and they are mutually exclusive:**

1. **Do A and B** — then the badge is true at the level the definition asks for. **Effort: one content packet, no schema change.**
2. **Scope the badge** — display `Grounded · Audited` until citations land, or render the badge only on lessons that carry one. **Effort: a UI change, which is the next planned workstream anyway.**

**Doing neither leaves a visible claim on screen that the product cannot defend — and criterion 5 exists specifically to prevent that.**

---

## 8 — Method

All figures from `public.lessons` on `dqveqtiypwbgvwromfhd`, 4 November 2026:

- **URL presence:** `content ~ 'https?://'` → 2 rows.
- **Instrument naming:** cross join against a fixed instrument pattern list, `content ~* pattern`, counted per lesson.
- **Numbered references:** `regexp_replace` length arithmetic on `Article [0-9]+` and `Section [0-9]+`.
- **Internal paths:** `line ~* '(source|reference|citation|further reading)'` sampled per lesson.

**Not measured, and therefore not claimed:** whether any *individual sentence* is supported by the citation nearest it. **That is job C, and no query can answer it.**
