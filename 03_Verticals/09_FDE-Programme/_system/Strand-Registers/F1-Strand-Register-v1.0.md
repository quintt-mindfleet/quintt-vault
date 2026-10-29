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
close_verification: pending-founder-ratification
chapter_count: 6
minutes_total: 1200
layer_mix: {A: 5, B: 0, C: 1}
vault_path: "03_Verticals/09_FDE-Programme/_system/Strand-Registers/F1-Strand-Register-v1.0.md"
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
| State | `authored` — all six chapters and the mastery bank written; awaiting Founder ratification |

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
python3 03_Verticals/09_FDE-Programme/_system/validate-fde-chapter.py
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
| Unit overview — U1 | ⚠️ **GAP** | See O-F1-01 |
| Unit overview — U2 | ⚠️ **GAP** | See O-F1-01 |
| 3 lessons — U1 | ✅ | F1.1.1, F1.1.2, F1.1.3 |
| 3 lessons — U2 | ✅ | F1.2.1, F1.2.2, F1.2.3 |
| Mastery items — U1 | ✅ | 18 MCQ + 6 SA in `02_Apparatus/Assessment-Bank/F1-Mastery-Bank-v1.0.md` |
| Mastery items — U2 | ✅ | 18 MCQ + 6 SA, same document |
| Strand close verification | ⚠️ | This register — verification performed, one gap open, awaiting ratification |

### O-F1-01 — Unit overviews have no home in the ratified structure

**Severity: blocking for §9.4 cycle compliance; non-blocking for chapter quality.**

Blueprint §9.4 requires a *unit overview* as the first step of the strand cycle. Neither the Blueprint nor the CAS Addendum defines:

- a `doc_kind` for it — §4's vocabulary is `fde-chapter` / `fde-apparatus` / `fde-capstone-brief` / `fde-governance`, and a unit overview is none of these;
- a folder for it — §6 places canon lessons in `01_Canon/`, apparatus in `02_Apparatus/` (which may not carry `agent_scope: tutor`), and capstone in `03_Capstone/`;
- an `agent_scope` — a student-facing overview must be `tutor` (C3 admission), but `01_Canon/` is the only tutor-readable folder and its contents are gated as chapters.

**Why this was not invented.** CAS Addendum §12 is explicit: where the addendum is silent or in apparent conflict, *"the conflict is a signal to raise a correction packet, not to edit either document silently."* Fabricating a `doc_kind` and a folder would create precedent by accident, and the next strand would inherit it. The gap is therefore recorded, not papered over.

**Proposed remedy — for Founder ruling, not yet executed.** Two viable options:

1. **Amend CAS §4 and §6** to add `doc_kind: fde-unit-overview` with `agent_scope: tutor`, living in `01_Canon/F{strand}-.../` as `F1.0.1_Unit-Overview...` (requires the §10 gate to become doc_kind-aware, since a unit overview has no 200-minute segment budget).
2. **Declare the unit overview a platform artefact** rather than a vault document — the Blueprint already models a unit as a `module` that "holds 3 lessons and one mastery check" (§2), so the overview may be rendered from module metadata and never exist as a vault file.

Option 2 is cheaper and consistent with the platform's existing module model; option 1 keeps the overview under vault governance. **Recommendation: option 2**, recorded here — but this is a governance amendment and is not applied unilaterally.

---

## §7 — Open Items

| ID | Item | Severity | Owner | Blocks |
|---|---|---|---|---|
| O-F1-01 | Unit overviews undefined in ratified structure (§6 above) | Blocking for §9.4 compliance | Founder ruling | F2 authoring under strict §9.4 |
| O-F1-02 | Blueprint §3.1 (~50/9/41) contradicts §3.3 (50/6/44) | Non-blocking | Founder | Nothing; §3.3 is the operational table and §3.4 already acknowledges the shortfall |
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
| v1.0 | 2026-10-29 | Initial register. Records six authored chapters with gate evidence, layer mix verified against Blueprint §3.3 (5/0/1 match), volatility audit with the single `fast` chapter justified, §9.4 close verification with one open gap (O-F1-01 unit overviews undefined), four open items, and the ratified authoring-channel deviation. | masterpod (Strategy & Capital) — for Founder ratification |
