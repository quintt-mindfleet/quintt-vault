---
title: "F2 Strand Register — Applied AI and Agentic Systems"
type: strand-register
programme: fde
strand: F2
strand_title: "Applied AI and Agentic Systems"
units: ["U3", "U4", "U5"]
weeks: "3-5"
doc_kind: fde-governance
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-29
owner: Founder
classification: internal
agent_scope: internal-exclude
strand_state: authoring
close_verification: not-started
chapter_count: 9
minutes_total: 1800
layer_plan: {A: 6, B: 0, C: 3}
layer_authored: {A: 5, B: 0, C: 2}
vault_path: "03_Verticals/09_FDE-Programme/_system/Strand-Registers/F2-Strand-Register-v1.0.md"
tags:
  - fde-governance
  - strand-register
  - strand-F2
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F1-Strand-Register-v1.0]]"
---

# F2 Strand Register — Applied AI and Agentic Systems

> **`agent_scope: internal-exclude`.** Build governance and authoring state; not teaching content, not indexed for the Tutor.
>
> **State: `authoring`.** Units U3 and U4 are complete (6 of 9 chapters). Unit U5 is not started. This register exists now — rather than at strand close, as with [[F1-Strand-Register-v1.0]] — because a Blueprint arithmetic gap had to be resolved *before* the affected chapters were written, not after.

---

## §1 — Strand Identity

| Attribute | Value |
|---|---|
| Strand | F2 — Applied AI and Agentic Systems |
| Units | U3 (week 3), U4 (week 4), U5 (week 5) |
| Lessons | 9 |
| Minutes | 1,800 (9 × 200) |
| Live teaching instance (Blueprint §1.2) | The Tutor pipeline — chunking, hybrid retrieval, reranking, citation, abstention |
| Layer target (§3.3) | A 6 · B 0 · C 3 |
| Runtime posture (§8.2) | Partly hands-on — prompt work, small-corpus retrieval, toy agent loops, client-side |
| State | `authoring` — U3 and U4 complete; U5 pending |

---

## §2 — Unit Plan and Layer Assignment

Blueprint §3.3 states F2 as **6 A / 0 B / 3 C** and names only **two** C chapters: *"F2.2.3 and F2.3.2 are C"*. Three C chapters are required to reach three. **This is O-F2-01 below**, and the resolution is fixed here before authoring, so the remaining six chapters are written to a decided plan.

| chapter_id | Title | Unit | Layer | Volatility | Status |
|---|---|---|---|---|---|
| F2.1.1 | Specifying the Task | U3 | A | durable | ✅ authored |
| F2.1.2 | Examples and Context | U3 | A | durable | ✅ authored |
| F2.1.3 | Structured Outputs and Rationale | U3 | A | durable | ✅ authored |
| F2.2.1 | Ingestion and Chunking | U4 | A | durable | ✅ authored |
| F2.2.2 | Embeddings and Retrieval | U4 | A | durable | ✅ authored |
| F2.2.3 | Grounded Generation and Citations | U4 | **C** | durable | ✅ authored — named C by §3.3 |
| F2.3.1 | Retrieval Quality and Reranking | U5 | A | durable | ⬜ pending |
| F2.3.2 | Tools, Loops and Control | U5 | **C** | durable | ⬜ pending — named C by §3.3 |
| F2.3.3 | ReAct, Multi-Agent Patterns and MCP | U5 | **C** | **fast** | ⬜ pending — **assigned C by O-F2-01** |

Totals on completion: A 6 · B 0 · C 3 — matching §3.3.

---

## §3 — O-F2-01 — The third Layer C chapter

**Severity: blocking for strand-level layer-mix compliance. Non-blocking for U3, which is unaffected (all A under either reading).**

**Finding.** Blueprint §3.3 assigns F2 six A, zero B and three C chapters, with the note *"RAG taught from the live Tutor pipeline; F2.2.3 and F2.3.2 are C"*. That note names two. The row's arithmetic requires three. Unlike F1 — where the single C chapter was explicitly named — F2's third C is unspecified, and the two named chapters plus the seven remaining A chapters total 7 A / 0 B / 2 C, which misses the assignment.

**Resolution (applied).** **F2.3.3 — ReAct, Multi-Agent Patterns and MCP** is assigned Layer C. Reasoning:

1. **It is the most platform-anchored lesson in the strand after the two already named.** Agent loops and tool protocols are taught from the platform's own gateway and tool surfaces, not from public canon alone.
2. **It is the only F2 chapter whose subject matter is fast-moving.** ReAct, multi-agent orchestration and MCP are protocol-level and version-volatile to a degree that retrieval and reranking are not. It therefore carries `tool_volatility: fast` with a `durable_core`, satisfying Blueprint §3.5 — and it is the only F2 chapter where that classification is honest.
3. **It preserves the 6/0/3 total** with the two chapters §3.3 explicitly names unchanged.

**Why this is recorded rather than silently applied.** An unstated third C would make the strand's layer mix appear to match §3.3 while the underlying assignment was invented at authoring time. Recording it means the programme-level aggregate in §3.3 can be audited against something written down. If the Founder prefers a different chapter, F2.2.2 (Embeddings and Retrieval, currently A) is the plausible alternative — it is platform-anchored through the canonical embedding model, but its content is durable and it would lose that classification.

**Recommended remedy for the Blueprint.** A v1.0.2 patch naming F2.3.3 explicitly in §3.3's F2 note, alongside the two existing names. Not applied here: the pattern in this programme is that Blueprint amendments are recorded as patches with a CHANGELOG row (as v1.0.1 did), and this one should carry the same treatment rather than being folded silently into v1.0.1 after the fact.

---

## §4 — U3 Completion Record

| chapter_id | Lines | Volatility | sandbox | Gate |
|---|---|---|---|---|
| F2.1.1 Specifying the Task | 423 | durable | `pyodide` | PASS |
| F2.1.2 Examples and Context | 418 | durable | `pyodide` | PASS |
| F2.1.3 Structured Outputs and Rationale | 441 | durable | `pyodide` | PASS |

All three satisfy the CAS Addendum §10 gate via `_system/validate-fde-chapter.py`, which now discovers every strand directory automatically rather than defaulting to F1.

### Pedagogical spine of U3

The unit is deliberately ordered as **specify → instantiate → constrain**, and each chapter closes a gap the previous one leaves open:

| Chapter | Closes | Leaves open |
|---|---|---|
| F2.1.1 | What the task must do (seven-field specification) | How behaviour is demonstrated |
| F2.1.2 | How behaviour is taught by example (curation, boundary pairs, the middle-of-context problem) | Whether output can be checked |
| F2.1.3 | Whether output can be checked (schema, validation, failure classes, repair policy) | Whether it is true, and whether it is good |

That final gap is the bridge into U4 (retrieval supplies truth) and Strand F4 (evaluation judges goodness). The dependency is intentional: a student who stops after U3 should know precisely what they have not yet built.

### One gate catch worth recording

F2.1.3's first draft described the platform's assessment item schema by naming its answer-key field literally, in student-facing prose. The gate flagged it as `canonical_answer` leakage. The prose mention was not an answer key, but the token would have entered the Tutor's C3 index, and the check is deliberately blunt. **The document was reworded rather than the check loosened** — describing the field functionally ("a reference answer revealed only after submission") costs nothing pedagogically and keeps the conservative rule intact. Loosening a leakage check to admit one's own content is how leakage rules decay.

---

## §5 — U4 Completion Record

| chapter_id | Lines | Layer | Volatility | sandbox | Gate |
|---|---|---|---|---|---|
| F2.2.1 Ingestion and Chunking | 393 | A | durable | `pyodide` | PASS |
| F2.2.2 Embeddings and Retrieval | 386 | A | durable | `pyodide` | PASS |
| F2.2.3 Grounded Generation and Citations | 418 | **C** | durable | `pyodide` | PASS |

### U4 spine — cut, find, cite

U4 is grounded in **ADR P-003 (RAG Pipeline)**, whose locked values are used as the worked example throughout rather than invented numbers:

| Parameter | Locked value (P-003) | Used in |
|---|---|---|
| Chunk strategy | Section-anchored, H2/H3 boundaries | F2.2.1 |
| Chunk size / overlap / ceiling | 512 tokens / 15% / 768 | F2.2.1 |
| Retrieval depth | `top_k` 8 | F2.2.2 |
| Abstention thresholds | `similarity_floor` 0.70, `min_chunk_count` 2 | F2.2.2, F2.2.3 |
| Fusion | RRF, k = 60, equal weights | F2.2.2 |
| Reranking | None in Phase 1; `rerank_scores` logged null | F2.2.2 |
| Evaluation gates | faithfulness ≥ 0.90, relevancy ≥ 0.85, precision ≥ 0.80, recall ≥ 0.80 | cited, measured in F4.1.2 |

**One detail of P-003 is used deliberately as teaching material:** the platform's context precision currently measures **0.656 against a 0.80 gate**. The chapter makes the student distinguish three causes — a retrieval problem, a calibration problem, or a coverage problem — because they have different remedies. Blueprint §1.2 states the principle: open defects are teaching material, and a passing test teaches less than a failing one.

### Layer C discipline, verified

F2.2.3 carries no `attribution` and no `source`, per CAS Addendum §9. The gate enforces this in both directions — a Layer C chapter with either field fails, as does a Layer A/B chapter without them. This makes F2.2.3 the first chapter in the canon to exercise the Layer C branch of that rule.

## §6 — Open Items

| ID | Item | Severity | Blocks |
|---|---|---|---|
| O-F2-01 | Third Layer C chapter unspecified by §3.3; resolved to F2.3.3 and recorded; Blueprint v1.0.2 patch recommended | Non-blocking for U3 | Nothing; strand mix follows the assignment in §2 |
| O-F1-04 | `type: canon-chapter` absent from VMA enum in `generate-vault-index.py` | Recorded | Vault-Index regeneration will flag all authored chapters `non-canonical-type`, consistent with 29 existing Academy chapters |
| — | `Vault-Index-v1.0.md` is stale: generated at 15:15, `file_count: 971`, contains zero `09_FDE-Programme` entries while nine FDE files are on `main` | Housekeeping | Nothing; needs a regeneration pass |

---

## §7 — Handover to U5

- **U5 is the strand's remaining unit:** F2.3.1 Retrieval Quality and Reranking (A), F2.3.2 Tools, Loops and Control (**C**, named by §3.3), F2.3.3 ReAct, Multi-Agent Patterns and MCP (**C**, `fast`, assigned by O-F2-01).
- **Runtime posture is unchanged:** client-side Python (Pyodide); toy agent loops only, no server-side execution.
- **Reranking gets its full treatment in F2.3.1**, having been deferred in F2.2.2 — including why the platform logs `rerank_scores` null rather than omitting the field.
- **F2.3.3 must carry a `durable_core`** (it is the strand's only `fast` chapter) and will exercise gate 8 for F2, as F1.2.3 did for F1.
- **The evaluation set built across U3 and U4 is the input to F4.1.1/F4.1.2.** Do not discard the lab artefacts.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-10-29 | U4 complete (F2.2.1, F2.2.2, F2.2.3) with P-003 locked values as the worked example; Layer C branch of the attribution rule exercised for the first time; layer_authored now A5/B0/C2. | masterpod (Strategy & Capital) — for Founder ratification |
| v1.0 | 2026-10-29 | Initial register, opened at U3 completion rather than strand close because O-F2-01 required resolution before U4/U5 authoring. Records the U3 completion, the specify→instantiate→constrain pedagogical spine, the F2.3.3 Layer C assignment and its reasoning, and three open items. | masterpod (Strategy & Capital) — for Founder ratification |
