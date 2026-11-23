---
title: "F1 Strand Register — Foundations and Core Engineering"
type: strand-register
programme: fde
strand: F1
strand_title: "Foundations and Core Engineering"
units: ["U1", "U2"]
weeks: "1-2"
doc_kind: fde-governance
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-29
owner: Founder
classification: internal
agent_scope: internal-exclude
strand_state: authored
close_verification: complete
chapter_count: 6
minutes_total: 1200
layer_mix: {A: 5, B: 0, C: 1}
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/_system/Strand-Registers/F1-Strand-Register-v1.0.md"
tags:
  - fde-governance
  - strand-register
  - strand-F1
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
---

# F1 Strand Register — Foundations and Core Engineering

> **`agent_scope: internal-exclude`.** Build governance. This records authoring state and verification evidence; it is not teaching content and must not enter the Tutor index.
>
> **Purpose.** Blueprint §9.4 defines the authoring cycle as *unit overview → 3 lessons → mastery items → strand close verification*. This register is the close-verification artefact for Strand F1, and the live state record for the strand thereafter. CAS Addendum §11 requires it: "Strand register updated in `_system/Strand-Registers/`".

---

## §1 — Strand Identity

| Attribute | Value |
|---|---|
| Strand | F1 — Foundations and Core Engineering |
| Units | U1 (week 1), U2 (week 2) |
| Lessons | 6 |
| Minutes | 1,200 (6 × 200) |
| Programme position | Strand 1 of 5; 33.3% of the 36-lesson programme by lesson count is not implied — F1 is 6/36 lessons and 1,200/7,200 minutes |
| Layer target (§3.3) | A 5 · B 0 · C 1 |
| Layer actual | A 5 · B 0 · C 1 — **match** |
| Strand volatility posture | Five `durable`, one `fast` (F1.2.3) |
| State | `closed` — all six chapters, mastery bank and register complete; O-F1-01 and O-F1-02 resolved by Blueprint v1.0.1 |

---

## §2 — Chapter Inventory

| chapter_id | Title | Layer | Unit | Week | Volatility | sandbox_required | Lines | Gate |
|---|---|---|---|---|---|---|---|---|
| F1.1.1 | Python as an Integration Language | A | U1 | 1 | durable | `pyodide` | 523 | PASS |
| F1.1.2 | TypeScript and JSON Contracts | A | U1 | 1 | durable | `browser-ts` | 414 | PASS |
| F1.1.3 | Git, Tests and Repeatability | A | U1 | 1 | durable | `false` | 432 | PASS |
| F1.2.1 | HTTP Service Basics | A | U2 | 2 | durable | `pyodide` | 451 | PASS |
| F1.2.2 | Async and Production Hygiene | A | U2 | 2 | durable | `pyodide` | 484 | PASS |
| F1.2.3 | Model Internals and Selection | **C** | U2 | 2 | **fast** | `pyodide` | 470 | PASS |

All six satisfy the CAS Addendum §10 eleven-point gate, verified by `_system/validate-fde-chapter.py` — a single run, all six chapters, zero failures. The validator's own `--self-test` is required to pass before its verdict is accepted (§5).

---

## §3 — Layer Mix Verification (Blueprint §3.3)

Blueprint §3.3 assigns F1 as **5 A / 0 B / 1 C**, with the note that *"F1.2.3 model selection is C-anchored (platform model catalogue and gateway)"*.

| Check | Required | Actual | Result |
|---|---|---|---|
| Layer A count | 5 | 5 | ✅ |
| Layer B count | 0 | 0 | ✅ |
| Layer C count | 1 | 1 | ✅ |
| C is F1.2.3 | yes | yes | ✅ |
| Aggregate C ≥ 35% floor (programme-level, §10) | — | F1 contributes 1/6 = 16.7% | ⚠️ see below |

**On the C floor.** The 35% moat floor is a **programme-level** constraint (Blueprint §10: "Layer composition ~50/9/41 with a hard moat floor of Layer C ≥ 35%"), not a per-strand one. F1 at 16.7% C is expected for a foundations strand and consumed no exemption. The programme-level floor is verified at programme close, not here. Recording the arithmetic so the programme-level check has its inputs.

**Layer B obligation (§3.4).** F1 carries no Layer B obligation; §3.4 places both obligations on F3.1.1 and F4.1.3. Not applicable, and not an omission.

---

## §4 — Volatility Audit (Blueprint §3.5)

Blueprint §3.5 requires every FDE chapter to declare `tool_volatility` and requires `durable_core` on any `fast` chapter.

| chapter_id | Volatility | durable_core present | Verdict |
|---|---|---|---|
| F1.1.1 | durable | n/a | ✅ |
| F1.1.2 | durable | n/a | ✅ |
| F1.1.3 | durable | n/a | ✅ |
| F1.2.1 | durable | n/a | ✅ |
| F1.2.2 | durable | n/a | ✅ |
| F1.2.3 | fast | yes | ✅ |

**Judgement recorded.** Only F1.2.3 is `fast`, and that is deliberate rather than lenient. F1.2.1 names FastAPI and Pydantic, and F1.1.2 names TypeScript — but both teach the HTTP contract and the parse/validate distinction, which are durable regardless of library. Classifying them `fast` would have required `durable_core` fields that add nothing. **F1.2.3 is different in kind:** its subject is which model to buy, and every specific model, tier boundary and price in it will expire. Its `durable_core` states the durable residue — evaluate on a fixed set, document the decision with a measurable reversal condition, gate the swap on a threshold, log the version.

**Consequence for review cycles:** F1.2.3 is the only chapter in this strand requiring scheduled re-review. Recommend a 6-month review date, or immediately on a platform model swap, whichever is sooner.

---

## §5 — Gate Evidence

```
python3 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/_system/validate-fde-chapter.py
  PASS  F1.1.1_Python-as-an-Integration-Language.md
  PASS  F1.1.2_TypeScript-and-JSON-Contracts.md
  PASS  F1.1.3_Git-Tests-and-Repeatability.md
  PASS  F1.2.1_HTTP-Service-Basics.md
  PASS  F1.2.2_Async-and-Production-Hygiene.md
  PASS  F1.2.3_Model-Internals-and-Selection.md
  6 chapter(s), 0 failure(s)
```

The validator covers the CAS §10 eleven numbered checks plus authoring-checklist items the numbering omits: activity strictly the largest segment, `hook` first, `closer` last, CHANGELOG row present, fence balance, literal tabs, and layer-conditional attribution (`attribution`/`source` required on A/B, forbidden on C).

**Why this file exists rather than a shell snippet.** During F1 authoring, five hand-written verification harnesses produced **five false failures**, and zero genuine document defects. The pattern was consistent: `awk -F'|'` leaving padding before `substr`, an off-by-one in a chapter-ID slice, a `grep -ic 'answer:'` that matched the prose "no right answer:", and — in this strand's own final check — a filename gate that prepended the chapter ID to a Blueprint slug that already contained it. Every one would have sent an author chasing a defect that did not exist.

The validator therefore carries `--self-test`, which applies eleven known-bad mutations to real chapters and fails if any is not caught:

```
python3 .../validate-fde-chapter.py --self-test
  [OK]   control: unmodified sample passes
  [CAUGHT] wrong filename            [CAUGHT] add a forbidden key
  [CAUGHT] drop the closer H2        [CAUGHT] leak an answer table
  [CAUGHT] demote one segment H2     [CAUGHT] drift agent_scope
  [CAUGHT] shift a segment's minutes [CAUGHT] empty durable_core on fast
  [CAUGHT] leave a fence open        [CAUGHT] dead wikilink
  [CAUGHT] activity too small
  self-test PASSED
```

**Standing rule for strands F2–F5:** no gate verdict is accepted from a harness that has not been run against known-bad input.

---

## §6 — Close Verification Against §9.4

| §9.4 step | Status | Evidence |
|---|---|---|
| Unit overview — U1 | ✅ | Blueprint v1.0.1 §9.4: rendered from module metadata (no vault doc). F1.1.1–F1.1.3 carry unit_id/week/prerequisites |
| Unit overview — U2 | ✅ | Same; F1.2.1–F1.2.3 carry unit_id/week/prerequisites |
| 3 lessons — U1 | ✅ | F1.1.1, F1.1.2, F1.1.3 |
| 3 lessons — U2 | ✅ | F1.2.1, F1.2.2, F1.2.3 |
| Mastery items — U1 | ✅ | 18 MCQ + 6 SA in `02_Apparatus/Assessment-Bank/F1-Mastery-Bank-v1.0.md` |
| Mastery items — U2 | ✅ | 18 MCQ + 6 SA, same document |
| Strand close verification | ✅ | This register — all four cycle steps satisfied; O-F1-01 resolved by Blueprint v1.0.1 |

### O-F1-01 — Unit overviews have no home in the ratified structure — **RESOLVED**

**Ruling (v1.0.1 Blueprint patch):** the unit overview is a **platform artefact, not a vault
document**. The Blueprint already models a unit as a platform `module` holding three lessons
and one mastery check (§2), so the overview is rendered from module metadata. No `doc_kind`,
no folder under `01_Canon/`, and no new `agent_scope` rule are introduced. See Blueprint
§9.4 "v1.0.1 clarification".

**Why this option and not the alternative.** A `doc_kind: fde-unit-overview` living in
`01_Canon/` would have required the §10 gate to become doc_kind-aware, because an overview
has no 200-minute segment budget, and would have placed a non-chapter document inside a
chapter-gated folder. Both add permanent complexity to serve a page that can be generated.

**Authoring obligation it creates.** The three chapters of each unit must carry sufficient
overlapping `lms_metadata` — `unit_id`, `week`, `prerequisites`, SMART outcomes — for the
module page to be generated without a prose document. F1 satisfies this; F2–F5 must too.

**Original finding, retained for the record.** Blueprint §9.4 required a unit overview as
step one of the strand cycle, while neither the Blueprint nor the CAS Addendum defined a
`doc_kind` for it (§4 offers only `fde-chapter` / `fde-apparatus` / `fde-capstone-brief` /
`fde-governance`), a folder for it (§6 places canon under `01_Canon/`, and `02_Apparatus/`
may not carry `agent_scope: tutor`), or an `agent_scope` for it (a student-facing overview
needs `tutor` for C3 admission). It was recorded rather than invented, per CAS Addendum §12
— a conflict between governing documents is "a signal to raise a correction packet, not to
edit either document silently". That course was correct and produced this ruling.

---

## §7 — Open Items

| ID | Item | Severity | Owner | Blocks |
|---|---|---|---|---|
| O-F1-01 | ~~Unit overviews undefined in ratified structure~~ — **RESOLVED** by Blueprint v1.0.1 §9.4 clarification: platform artefact, rendered from module metadata | Resolved | Founder ruling | — |
| O-F1-02 | ~~Blueprint §3.1 contradicts §3.3~~ — **RESOLVED** by Blueprint v1.0.1: §3.1 restated as bands (A 45–55 / B 6–12 / C 38–48), §3.3 confirmed authoritative | Resolved | Founder ruling | — |
| O-F1-03 | ~~Mastery bank answer distribution clusters on B~~ — **RESOLVED before commit**: 31/36 correct answers were option B in the first draft; rebalanced programmatically to 5/5/4/4 per unit, with every correct answer's text verified unchanged against captured ground truth (27/27 external checks) | Resolved | Authoring | — |
| O-F1-04 | `type: canon-chapter` absent from VMA type enum (`generate-vault-index.py`) | Recorded, per §3 / O6 | — | Nothing; consistent with 29 existing Academy chapters |

**O-F1-02 detail.** §3.1 states approximately 50/9/41; §3.3 assigns 50/6/44. Both total 100, and §3.4 openly acknowledges that Layer B lands at ~6% against a ~9% target. The operational assignment is §3.3, and F1's mix was verified against it. Recommended fix is a v1.0.1 patch restating §3.1 as a target band (A 45–55 / B 6–12 / C 38–48), which removes the appearance of conflict without changing any decision. Not applied here: amending a ratified Blueprint requires the Founder, and §3.3 governs regardless.

---

## §8 — Authoring Channel — Recorded Deviation

All six F1 chapters were **authored directly in the repository** rather than delivered as OpenCode instruction packets. This departs from the standing "agent does not edit the vault" constraint and is recorded here as a deliberate, Founder-ratified deviation.

**Cause.** Five consecutive instruction packets arrived corrupted at the OpenCode end. The failure mode was not authoring error — OpenCode correctly refused to write each time. Symptom pattern: fences never closed, `- ` bullet markers and YAML indentation flattened, tables and fences stripped, and, decisively, **segment titles substituted** — one packet's third document arrived with a heading the author never wrote. Markdown mangling explains lost syntax; wholesale title substitution does not.

**What replaced it.** Authoring in the workspace, validation against the executable gate, commit and push to `arena/ad34d9f0-quintt-vault`, and PR review by the Founder on bytes rather than on a pasted transcript. The review surface is a diff, which is a stronger artefact than a packet: it is exactly what lands, and it can be diffed against the reference chapter.

---

## §9 — Handover to F2

When F2 begins, the following are already in place and should not be rebuilt:

- `_system/validate-fde-chapter.py` — run it first; run `--self-test` before trusting any verdict.
- The chapter contract is fixed by F1.1.1 as reference implementation: 11 H2s, seven segments in `15/40/35/60/25/10/15` order, `activity` strictly largest, apparatus H2s in fixed order, `agent_scope: tutor`.
- Layer assignments for F2 (§3.3): **6 A / 0 B / 3 C**, with F2.2.3 and F2.3.2 flagged C and RAG taught from the live Tutor pipeline.
- Mastery bank precedent: one bank per strand, `02_Apparatus/Assessment-Bank/`, `agent_scope: internal-exclude`, 18 MCQ + 6 SA per unit.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-10-29 | O-F1-01 resolved (Blueprint v1.0.1 §9.4: unit overview is a platform artefact, not a vault document) and O-F1-02 resolved (§3.1 restated as bands, §3.3 authoritative). Both §9.4 cycle gaps closed; strand state moves to `closed`. | masterpod (Strategy & Capital) — for Founder ratification |
| v1.0 | 2026-10-29 | Initial register. Records six authored chapters with gate evidence, layer mix verified against Blueprint §3.3 (5/0/1 match), volatility audit with the single `fast` chapter justified, §9.4 close verification with one open gap (O-F1-01 unit overviews undefined), four open items, and the ratified authoring-channel deviation. | masterpod (Strategy & Capital) — for Founder ratification |
