---
title: "F4 Strand Register — Evaluation, Safety and Observability"
type: strand-register
programme: fde
strand: F4
strand_title: "Evaluation, Safety and Observability"
units: ["U8", "U9"]
weeks: "8-9"
doc_kind: fde-governance
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
strand_state: closed
close_verification: complete
chapter_count: 6
minutes_total: 1200
layer_plan: {A: 3, B: 1, C: 2}
layer_authored: {A: 3, B: 1, C: 2}
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/_system/Strand-Registers/F4-Strand-Register-v1.0.md"
tags:
  - fde-governance
  - strand-register
  - strand-F4
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F3-Strand-Register-v1.0]]"
---

# F4 Strand Register — Evaluation, Safety and Observability

> **`agent_scope: internal-exclude`.** Build governance and authoring state; not teaching content, not indexed for the Tutor.
>
> **State: `closed`.** All six chapters complete — 6 of 6 — at 1,200 minutes, plus the mastery bank. Layer mix is **A3 / B1 / C2**, matching Blueprint §3.3 exactly. **This strand discharges the programme's second and final Layer B obligation**, which means the risk §3.4 named — Layer B collapsing to ~3% of the canon — is now closed rather than pending. All four Blueprint §9.4 steps are satisfied.

---

## §1 — Strand Identity

| Attribute | Value |
|---|---|
| Strand | F4 — Evaluation, Safety and Observability |
| Units | U8 (week 8), U9 (week 9) |
| Lessons | 6 |
| Minutes | 1,200 (6 × 200) |
| Live teaching instance (Blueprint §1.2) | The Academy Platform's quality gate and thresholds, the production observability and release baseline, and INC-001 |
| Layer target (§3.3) | A 3 · B 1 · C 2 |
| Runtime posture (§8.2) | Demonstration and design — fixture-based harnesses, manifest and plan review, incident reconstruction |
| State | `closed` — 6 chapters and the mastery bank complete; all four §9.4 steps satisfied |

---

## §2 — Unit Plan and Layer Assignment

Blueprint §3.3 states F4 as **3 A / 1 B / 2 C** and names all three non-A chapters in the row's note: *"F4.1.2 C (live RAGAS gate); F4.2.3 C (INC-001); F4.1.3 carries DPDPA applied B"*. §3.4 restates the F4.1.3 obligation as one of the programme's two. §5 names all six titles and slugs, enforced by gate 5 of `validate-fde-chapter.py`. **No layer was assigned at authoring time; every one was named in the ratified Blueprint.**

| chapter_id | Title | Unit | Layer | Volatility | Lines | Gate |
|---|---|---|---|---|---|---|
| F4.1.1 | Evaluation Starts with Intended Use | U8 | A | durable | 457 | PASS |
| F4.1.2 | RAG and Agent Evaluation | U8 | **C** | **fast** | 469 | PASS |
| F4.1.3 | Security, Privacy and Compliance | U8 | **B** | durable | 461 | PASS |
| F4.2.1 | Logs, Metrics and Traces | U9 | A | durable | 433 | PASS |
| F4.2.2 | Continuous Delivery and Release Gates | U9 | A | durable | 422 | PASS |
| F4.2.3 | Incident Response | U9 | **C** | durable | 421 | PASS |

Totals on completion: **A 3 · B 1 · C 2** — exact match to §3.3. All six at 7 segments and 200 minutes.

**Volatility.** F4.1.2 is the strand's only `fast` chapter, carrying a `durable_core` that states what survives the tool: per-dimension rather than composite evaluation, the answer-side/retrieval-side split, the rule that a floor cannot be averaged away, the judge as a calibrated and versioned instrument, the gate that refuses and fails on shrinkage, and the separation of an agent's trajectory from its outcome. Recommend re-review at six months or on a change of evaluation framework, whichever is sooner.

---

## §3 — Layer B discharged: the programme's risk closed

Blueprint §3.4 called Layer B *"the at-risk layer"* and named two obligations, warning that generic Layer A authoring of either would collapse Layer B to ~3% and cost the canon its regional claim. Both are now authored:

| Obligation | Chapter | Status |
|---|---|---|
| Indian enterprise-integration anchor | F3.1.1 (Strand F3) | ✅ Layer B, cited from Semester 1 canon |
| DPDPA applied to engineering | F4.1.3 (this strand) | ✅ Layer B, cited by section and converted to artefacts |

**F4.1.3 satisfies §3.4's four named requirements explicitly:**

| §3.4 requirement | Where it is discharged |
|---|---|
| PII redaction failures | Five escape routes; redaction placed at sinks with a canary assertion; the exception handler named as the predictable leak |
| Retention in logs and telemetry | The seven places a record lives; the retention schedule as a schema artefact with an owner per store; backup restore as a resurrecting event |
| Cross-border processor terms | §16 cited; the instrument treated as a launch gate enforced at the gateway, with synthetic data as the unblocking path |
| Consent capture as code, not policy | An append-only, purpose-bound consent event with notice version and mechanism; equal-ease withdrawal as a testable property |

**Two sections were read as index requirements rather than prose obligations**, which is the chapter's structural contribution: §11 requires processors by data subject, and §8(6) requires data subjects by incident. Both must be answerable from data within a deadline, and a system that cannot answer them cannot comply in time — which is the same "claim versus artefact" test the whole programme runs on.

**Attribution discipline held.** F4.1.3 cites the Act by section and defers to Semester 1's `V3.2.1_DPDPA-2023` for the full treatment, per §1.3. Its timing note is deliberately honest: obligations are stated against sections, with an instruction that any delivery must verify current commencement and subordinate rules rather than assume them.

---

## §4 — U8 Completion Record — evaluate, gate, protect

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F4.1.1 Evaluation Starts with Intended Use | A | What the system is for, and what would count as evidence | Whether it is any good on a live pipeline |
| F4.1.2 RAG and Agent Evaluation | **C** | Whether it is good, per dimension, per mode, judged and gated | What must not be recorded, and what is owed to a person |
| F4.1.3 Security, Privacy and Compliance | **B** | What the system may hold, where, for how long, and on whose authority | How any of it is observed or shipped |

The unit's ordering is deliberate: **define the evidence → measure against it → constrain what may be collected.** Each chapter closes a gap the previous one leaves open, and the third is the one most often skipped by teams that treat compliance as a document rather than a schema.

### Pedagogical spine of U8

- **F4.1.1** opens with a 0.94 score followed by a confident answer built on a superseded circular, and traces it to three properties of the *set* rather than any defect. Its method is intended use as four generating fields, with the boundary field producing the refusal stratum no traffic sample can supply; resolution as a design constraint on item count; and construct validity expressed as *write the sentence the score entitles you to say*.
- **F4.1.2** is taught from the live gate. Its hook is an aggregate faithfulness of 0.92 concealing a mode at 0.84, and its correction is a rule rather than a threshold: every mode clears the floor independently. The platform's open context-precision shortfall (0.656 against 0.80) is used as the four-way diagnosis — retrieval, calibration, coverage, definition — rather than presented as a passing number.
- **F4.1.3** opens with a competent deletion after which the person survives in four stores, then converts twelve obligations into artefacts. Its sharpest lines are that erasure is an inventory rather than an operation, and that derived does not mean exempt.

### Gate catches in U8

**F4.1.2** failed gate 8 on first validation: `tool_volatility: fast` requires a non-empty `durable_core` per Blueprint §3.5. Seven durable properties were added at the content. This is the first time the volatility rule fired in the programme, and it fired correctly — the chapter would otherwise have claimed fast-moving material without stating what survives its replacement.

---

## §5 — U9 Completion Record — see, ship, recover

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F4.2.1 Logs, Metrics and Traces | A | What can be known about a running system, and what may not be recorded | Whether what is running is what you think |
| F4.2.2 Continuous Delivery and Release Gates | A | What is running, whether it passed, and how to go back | What to do when it is still wrong |
| F4.2.3 Incident Response | **C** | Scope, hypothesis discipline, the shape of a fix, honest closure | — |

### Pedagogical spine of U9

- **F4.2.1** opens with three accurate signals that cannot answer "which learners are affected", and attributes the failure to four attributes never attached. Its content is capability rather than definitions: metrics cannot name individuals because cardinality is the cost; traces describe only their sample; the correlation contract is what lets the three be joined. The lab answers twelve questions under a twelve-minute clock.
- **F4.2.2** opens with a ticket closed against a commit that never deployed, compounded by a drifted rollback target. Its four questions — what am I shipping, did it pass, what is running, what is my way back — are followed by the rule that makes them evidence: a pipeline reports its execution, a service reports reality, and only the comparison is proof. Gates are refusals with three outcomes, one of which is *invalid*, and the way back is established before the way forward.
- **F4.2.3** is taught from INC-001. Its hook is a plausible hypothesis disproven by read-only verification before it could become a remediation, including the near-miss of weakening an access control to remove a symptom. It closes on numbered closure criteria and the residual risk recorded rather than implied.

### One gate catch in U9

**F4.2.3** was flagged by the assessment-leakage detector for a table column headed `Question` in a scoping table. This is the second occurrence of the same false positive (F2.3.3 was the first). Following the same precedent, the header became `Scoping question` — the content changed and the detector stayed blunt. Both times the rewording also read better.

---

## §6 — O-F4-01 — the answer-clustering defect, closed at source

**Severity: process. The defect did not reach a shipped chapter, but its repair had twice introduced a second defect.**

**The pattern.** Four occurrences of the same failure:

| Strand | Occurrence | Found by |
|---|---|---|
| F1 | 31 of 36 on option B | Counting, after the file was written |
| F2 | 51 of 54 on option B | Counting, after the file was written |
| F3 | 47 of 54 on option B | Counting, after the file was written |
| F4 | 46 of 54 on option B | The balancing tool, before writing |

Four occurrences of the same authoring method failing is a property of the method, not of attention. Each of the first three required a manual repair pass, and two of those passes caused new damage: F2 left a rationale referring to option positions that the permutation had falsified, and F3 silently dropped the blank lines between stems, options and key lines.

**Resolution applied.** `_system/balance-mcq-key.py` replaces the manual pass. It captures each item's correct answer *text* from its existing key before moving anything, so no answer can change meaning; it moves that text to a position from a balanced deterministic sequence; it restores block spacing as part of the permutation rather than as a follow-up repair; and it verifies by re-parsing the written file — block count, keyed option against captured ground truth, duplicate options, all three spacing rules, and a positional-language scan on every rationale. It carries a `--self-test` covering balance, idempotence, positional detection, duplicate rejection and missing-key rejection.

**Evidence it works.** On its first real use it refused to write the F4 bank because a rationale contained *"the first answer"* — legitimate domain language about an agent's initial response, indistinguishable to the scan from a reference to option A. The phrase was reworded, the file was written, and the result was verified independently from disk at A14/B14/C13/D13 across 54 items with 18 SA items and intact section structure. A second run is idempotent. Run in `--dry-run` against the committed F3 bank, it independently re-verifies that file too.

**Standing rule, now enforced by tooling.** Do not write a distribution into a bank and do not repair one by hand. Run the tool, read its before-count, and let its verification decide whether the file is written.

---

## §7 — Open Items

| ID | Item | Severity | Blocks |
|---|---|---|---|
| O-F4-01 | ~~Answer-clustering defect recurs~~ — **RESOLVED at source**: `balance-mcq-key.py` authored, self-tested, and used for the F4 bank; F3 bank re-verified with it | Resolved | — |
| O-F3-01 | Data-plane material (three clocks, watermarks) has no slot in the ratified 36-lesson spine; Founder decision on 36-vs-37 recorded in the F3 register | Non-blocking | Nothing |
| O-F2-01 | Blueprint v1.0.2 patch still recommended to name F2.3.3 in §3.3 | Housekeeping | Nothing |
| O-F1-04 | `type: canon-chapter` absent from `CANONICAL_TYPES` in `generate-vault-index.py` | Recorded | Vault-Index regeneration flags all authored chapters |
| — | `Vault-Index-v1.0.md` still stale (`file_count: 971`, zero FDE entries) while 27 FDE chapters are now pushed | Housekeeping | Nothing |

---

## §8 — Handover to F5

- **F4 is six chapters, 1,200 minutes, A3/B1/C2, closed.** Exact match to §3.3, every layer named by the Blueprint rather than assigned at authoring. **Programme: 27 of 36 chapters, 5,400 of 7,200 minutes; four of six strands closed.**
- **Layer B is complete.** Both §3.4 obligations are discharged (F3.1.1 and F4.1.3). At strand close, verify the programme aggregate: §3.3 targets 18 A / 2 B / 16 C, and F1–F4 currently contribute A 18 / B 2 / C 9 across 27 chapters. **F5 is F5's own problem:** §3.3 assigns all nine F5 chapters to Layer C, meaning the strand is entirely Quintuple-authored with no external attribution, which is the largest single authoring task left.
- **F5 has no external canon at all.** That is the point of the strand and the reason it is last: it converts every technical capability in the programme into a working engagement. Its risk is the opposite of Layer B's — with no source documents, the temptation is generic consulting content. The precedent to hold is that F3's Layer C chapters were taught from real platform decisions; F5 must be taught from the programme's own delivery method, not from public frameworks.
- **F5 begins at U10**, nine lessons across U10–U12: interview for workflow evidence, process mapping, success criteria and scope; audience-specific communication, scope and objections, value realization; validating the integrated system.
- **Reusable apparatus, do not rebuild:** `validate-fde-chapter.py` (auto-discovery, self-test), `balance-mcq-key.py` (key balancing, self-test), the strand-register format, the mastery-bank pattern, and the completion-record structure used in F2–F4.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial register. F4 authoritative at 6/6 with layer mix A3/B1/C2 matching §3.3 and every layer named by the Blueprint. Records the discharged Layer B obligation with §3.4's four requirements mapped to where each is addressed, O-F4-01 (the answer-clustering defect, closed at source by a self-testing tool after four occurrences), and the handover to F5 as the programme's only wholly Quintuple-authored strand. Strand `closed`; all four §9.4 steps satisfied. | masterpod (Strategy & Capital) — for Founder ratification |
