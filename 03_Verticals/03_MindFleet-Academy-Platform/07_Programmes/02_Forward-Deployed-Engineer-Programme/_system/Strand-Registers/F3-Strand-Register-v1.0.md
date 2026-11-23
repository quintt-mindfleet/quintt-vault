---
title: "F3 Strand Register — Enterprise Integration and Architecture"
type: strand-register
programme: fde
strand: F3
strand_title: "Enterprise Integration and Architecture"
units: ["U6", "U7"]
weeks: "6-7"
doc_kind: fde-governance
status: draft
version: v1.1
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
strand_state: closed
close_verification: complete
chapter_count: 6
minutes_total: 1200
layer_plan: {A: 4, B: 1, C: 1}
layer_authored: {A: 4, B: 1, C: 1}
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/_system/Strand-Registers/F3-Strand-Register-v1.0.md"
tags:
  - fde-governance
  - strand-register
  - strand-F3
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F2-Strand-Register-v1.0]]"
---

# F3 Strand Register — Enterprise Integration and Architecture

> **`agent_scope: internal-exclude`.** Build governance and authoring state; not teaching content, not indexed for the Tutor.
>
> **State: `closed`.** All six chapters complete — 6 of 6 — at 1,200 minutes, plus the mastery bank. Layer mix is **A4 / B1 / C1**, matching Blueprint §3.3 exactly with **no assignment invented**: unlike F2, §3.3 names all six F3 chapters by title and slug in §5, and both the B and the C obligations are named in §3.3 itself. All four Blueprint §9.4 steps are satisfied.

---

## §1 — Strand Identity

| Attribute | Value |
|---|---|
| Strand | F3 — Enterprise Integration and Architecture |
| Units | U6 (week 6), U7 (week 7) |
| Lessons | 6 |
| Minutes | 1,200 (6 × 200) |
| Live teaching instance (Blueprint §1.2) | Distributor OS API-governance ADRs; the platform's gateway, tenancy and index-build pipeline; Semester 1 Layer B canon for cited statute |
| Layer target (§3.3) | A 4 · B 1 · C 1 |
| Runtime posture (§8.2) | Demonstration and design — mock APIs, fixture-based integration, architecture review of real manifests |
| State | `closed` — 6 chapters and the mastery bank complete; all four §9.4 steps satisfied |

---

## §2 — Unit Plan and Layer Assignment

Blueprint §3.3 states F3 as **4 A / 1 B / 1 C** and names both obligations in the row's note: *"F3.1.1 carries the Indian enterprise-system anchor; F3.1.2 is C (Distributor OS contracts)"*. §3.4 restates the B obligation as one of the programme's two, with an explicit consequence if it is missed. §5 names all six titles and slugs, and gate 5 of `validate-fde-chapter.py` enforces the slugs — so this strand had no layer assignment to invent and no slug to choose.

| chapter_id | Title | Unit | Layer | Volatility | Lines | Gate |
|---|---|---|---|---|---|---|
| F3.1.1 | Integration Patterns | U6 | **B** | durable | 486 | PASS |
| F3.1.2 | Reliability and Contracts | U6 | **C** | durable | 432 | PASS |
| F3.1.3 | Identity and Authorization | U6 | A | durable | 445 | PASS |
| F3.2.1 | Boundaries and Deployment Shape | U7 | A | durable | 411 | PASS |
| F3.2.2 | Cloud Landing Zones and Containers | U7 | A | durable | 443 | PASS |
| F3.2.3 | Infrastructure as Code and Resilience | U7 | A | durable | 483 | PASS |

Totals on completion: **A 4 · B 1 · C 1** — exact match to §3.3. All six `tool_volatility: durable`; all six `sandbox_required: pyodide` at 7 segments and 200 minutes.

---

## §3 — The Layer B obligation, discharged

Blueprint §3.4 called Layer B *"the at-risk layer"* and made F3.1.1 one of two named obligations, with the stated consequence: *"If either is authored as generic Layer A content, Layer B collapses to ~3% and the canon loses its regional claim."*

**F3.1.1 was authored as Layer B, and the anchor is cited rather than composed.** Per Blueprint §1.3, the statutory and scheme content is cited from Semester 1 `03_Canon-Layer-B/` rather than restated:

| Anchor | Source in the vault | What the chapter does with it |
|---|---|---|
| DPDPA 2023 §16 negative-list transfer regime | `V3.2.1_DPDPA-2023.md` | Derives a **routing** property: destinations as configuration, not as a constant |
| RBI April 2018 *Storage of Payment System Data* + Nov 2023 Master Direction | `V3.2.2_RBI-Master-Direction.md` | Produces the data-class table, including the rows where no requirement exists |
| IndiaAI Mission as executive scheme, not statute | `V2.3.3_IndiaAI-Mission-Canon.md` | ₹10,371.92 crore, 7 March 2024, seven pillars, **creates no obligation on private entities** — taught as the third layer of a legal stack |

Three load-bearing claims were verified line-by-line against the cited canon before commit. The three-layer stack — **statute (DPDPA) → regulator (RBI) → executive scheme (IndiaAI)** — is the chapter's structural contribution, because it teaches a student why "there is no law about this" and "there is no obligation" are different statements.

**The dated-figures discipline holds.** IndiaAI's compute trajectory (10,000 GPU target, 7 March 2024 → 34,333 procured/allocated, 30 May 2025 → 38,000+ live via 14 empanelled providers plus 20,000 in procurement, 13 March 2026) is presented with each date attached, per the standing rule that these figures are never quoted undated.

**One drafting defect caught by eye, not by the gate.** F3.1.1's `attribution` field initially carried the fragment *"Clausewitz-free"* — drafting debris that passed the gate because the gate checks structure, not sense. Removed and replaced with the actual source list before commit. This is now a standing check: re-read `attribution` and `source` by eye after every authoring pass.

---

## §4 — U6 Completion Record — three questions about one boundary

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F3.1.1 Integration Patterns | **B** | Where may this data go, and whose consent authorises it | Whether an effect can be produced twice |
| F3.1.2 Reliability and Contracts | **C** | Whether a consequence can be duplicated, and how exactly-once is an effect property | Who may invoke the operation at all |
| F3.1.3 Identity and Authorization | A | Who may invoke this, and why the boundary must be structural rather than remembered | Where all of it physically runs |

The unit's ordering is deliberate: **jurisdiction → duplication → authority**. Each chapter is a question an enterprise architect asks about a boundary, and each answer is deliberately checkable rather than asserted.

### Pedagogical spine of U6

- **F3.1.1** teaches integration as four coupling decisions — direction, timing, coupling, failure ownership — and then grounds them in five Indian surfaces: GSTN (deadline-driven batch), UPI (callback settlement, not request-response), ONDC (protocol as product), Account Aggregator (consent as an architectural primitive), DigiLocker (reference, not copy). The load-bearing sentence is that **consent is enforced at the provider, not at the caller** — a design consequence with no Layer A equivalent.
- **F3.1.2** opens with a timed-out approval retried into a double confirm, then separates its three causes: no stable identity, no version check, no idempotent consequence. Optimistic concurrency is taught as a **governance control** — a `409` is never blind-retried. "Exactly once" is constructed as an effect property: at-least-once delivery plus an intent-derived key written atomically with the effect. Ten-test lab includes a crash between the effect and the key write, in both directions.
- **F3.1.3** opens with the fetch-then-compare endpoint — the most common shape of authorization code in the world — and names four defects that do not read as bugs, the last being that the query has no tenant predicate. Ends on three honest limits: data leaving the store, policy written wrongly, and the human holding the bypass role.

### Two gate catches in U6

**F3.1.3** had a table column headed `Question`, flagged by the assessment-leakage detector. It was a definitional table, not assessment content. Following the F2.3.3 precedent, the **content** was changed — the header became `| The question asked |` — rather than the detector narrowed. A leakage rule loosened to admit one's own table is a leakage rule that no longer means anything.

**F3.2.2** was caught by gate 5 for a reason worth recording in full — see §6.

---

## §5 — U7 Completion Record — from drawing to rebuild

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F3.2.1 Boundaries and Deployment Shape | A | What should be separate, and in which region each part comes to rest | What environment it lands in |
| F3.2.2 Cloud Landing Zones and Containers | A | What it can reach, as what it is permitted to reach | Whether any of it can be rebuilt |
| F3.2.3 Infrastructure as Code and Resilience | A | Whether it reconstructs from its own definition, and what happens when part of it stops existing | — |

### Pedagogical spine of U7

- **F3.2.1** prices a boundary: four forces justify one, six costs are what it charges, and no force means no boundary. Region is the chapter's load-bearing point — it appears in no code and is satisfied or violated at provisioning, so it must be both a required field on every data-holding box and a CI assertion against a per-class allowlist. Availability is priced in purchasable units, including the row nobody writes: **multi-region replication for India-only data is a compliance incident with an uptime justification.** When resilience and residency conflict, residency wins.
- **F3.2.2** teaches the landing zone as four decisions with their reversal costs, so the subject is *make these early* rather than *use these services*. The egress allowlist is taught as **discovery, not restriction**: default-deny is how a system's true dependency graph gets enumerated, and the first attempt always surfaces two or three forgotten destinations. Containers buy reproducibility and replaceability — **not isolation**, because a shared kernel is not a boundary.
- **F3.2.3** opens with a four-hour infrastructure restore against a nine-day system restore, traced to a broker topic, a certificate and a scheduled job that were never in the definition. States the asymmetry plainly: **IaC restores the ability to hold data, not the data; green means running, not restored.** Drift is named as the real enemy with emergency fixes as its main source, and write-back as part of incident closure — the one place the strand asks for a process rather than a structure. Closes with the strand's six-row arc, each lesson as one checkable question.

Regions and residency recur across all six chapters deliberately, from DPDPA §16 in F3.1.1 to the failover conflict in F3.2.3. That recurrence is the strand's regional claim: not a single India chapter, but a constraint that keeps reappearing in engineering decisions.

---

## §6 — O-F3-01 — the off-spine draft, withdrawn and folded

**Severity: process. Non-blocking; no shipped content was affected.**

**What happened.** Before checking Blueprint §5, the agent authored a chapter titled *Data Architecture and the Serving Path* into the F3.2.2 slot — 200 minutes on event time versus arrival time, watermarks, the rebuild test, and serving-path/ingest decoupling. It was written to the canonical template and would likely have passed every content gate.

**Gate 5 stopped it.** `validate-fde-chapter.py` compares each filename against the slug column of the ratified Blueprint, and reported `F3.2.2_Data-Architecture… != Blueprint slug 'F3.2.2_Cloud-Landing-Zones-and-Containers'`. The Blueprint names **all six** F3 chapters, titles and slugs, in §5. The agent's working assumption — carried from F2, where §3.3 named only two of three C chapters — was that F3's titles were also provisional. They were not.

**Resolution applied.** The draft was deleted rather than allowed to displace a ratified title. Its load-bearing material was folded, not discarded:

| Idea from the draft | Where it now lives |
|---|---|
| Ingest and serving must be separate paths; a request must never schedule background work | F3.2.2, workload-shape section — request-serving and background workloads as different deployment shapes |
| The rebuild test: delete a derived store and reconstruct it from source | F3.2.3 — the reconstruction test extended to derived data, and the "green is not restored" distinction |
| Source of truth versus derived, and the store that is secretly both | F3.2.3 — the four-layer recovery table, with derived data explicitly rebuildable |
| Late data arriving after a period is reported | Not carried forward — no F3 slot, and §2's F2 coverage of ingestion does not reach it |

**What is genuinely uncovered.** The three-clocks distinction (event time, arrival time, processing time) and the watermark discipline have no home in the 36-lesson spine. This is a real coverage gap in an integration strand: F3.1.1 teaches that GSTN delivers batch and UPI delivers callbacks *within one integration*, which is precisely the condition that produces out-of-order data, and no lesson follows that consequence into aggregation.

**Recommendation, for Founder decision — not applied.** Either (a) accept the gap and note it in the Blueprint as a known coverage boundary, or (b) amend to 37 lessons by inserting a data-plane chapter into U7. Not applied here because the lesson spine is Founder-ratified and a 36→37 change moves the programme's stated totals, minute count and bank arithmetic. **The precedent from O-F2-01 holds: resolve an open question in the register, never invent a Blueprint row.**

**Standing lesson.** Gate 5 exists because a slug is a promise. Reading §5 before authoring the first chapter of a strand costs one minute and would have prevented a 200-minute draft from being written to the wrong title.

---

## §7 — Open Items

| ID | Item | Severity | Blocks |
|---|---|---|---|
| O-F3-01 | Data-plane material (three clocks, watermarks) has no slot in the ratified 36-lesson spine; off-spine draft withdrawn and folded; Founder decision on 36-vs-37 recorded above | Non-blocking | Nothing |
| O-F3-02 | ~~F3 mastery bank not yet authored~~ — **RESOLVED**: 54 MCQ + 18 SA authored (27 and 9 per unit; 9 and 3 per chapter), distribution A14/B14/C13/D13 measured and verified after permutation, 54/54 blocks confirmed against captured ground truth | Resolved | — |
| O-F2-01 | Blueprint v1.0.2 patch still recommended to name F2.3.3 in §3.3 | Housekeeping | Nothing |
| O-F1-04 | `type: canon-chapter` absent from `CANONICAL_TYPES` in `generate-vault-index.py` | Recorded | Vault-Index regeneration flags all authored chapters, consistent with 29 existing Academy chapters |
| — | `Vault-Index-v1.0.md` still stale (`file_count: 971`, zero FDE entries) while 21 FDE chapters are now pushed | Housekeeping | Nothing |

---

## §8 — Handover to F4

- **F3 is six chapters, 1,200 minutes, A4/B1/C1, closed.** Exact match to §3.3, with no assignment invented. **Programme: 21 of 36 chapters, 4,200 of 7,200 minutes; three of six strands closed.**
- **One of the two Layer B obligations is now discharged.** The remaining one is **F4.1.3 — Security, Privacy and Compliance**, which §3.4 requires to carry DPDPA applied to engineering: PII redaction failures, retention in logs and telemetry, cross-border processor terms, and consent capture as a code concern rather than a policy document. If it is authored as generic Layer A, Layer B falls to ~3%.
- **F3.1.1 establishes the citation pattern F4.1.3 should reuse:** cite Semester 1 Layer B canon rather than restate it (§1.3), and verify each load-bearing claim against the cited document before commit.
- **F4 begins at U8.** Six lessons: F4.1.1–F4.1.3 (week 8), F4.2.1–F4.2.3 (week 9). Layer plan A3/B1/C2, with §3.3 naming F4.1.2 (RAGAS gate) and F4.2.3 (INC-001) as C.
- **Runtime posture stays demonstration-and-design** through F4 per §8.2, so labs remain fixture- and review-based rather than deployed.
- **The mastery-bank defect to watch:** the F1 answer-clustering failure has now recurred **twice** (F2's first draft at 51/54, F3's at 47/54). Three occurrences make it a property of the authoring method, not an accident — items are naturally written with the correct answer first and the key is never rebalanced. Do not write a distribution into a bank; measure it, permute from captured ground truth, and scan rationales for positional language afterwards. Both the permutation and the spacing rules need verification, because the F3 pass broke formatting while fixing the key.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-10-30 | F3 mastery bank authored (54 MCQ + 18 SA), O-F3-02 resolved. **The F1 answer-clustering defect recurred for the third time — 47 of 54 on option B** — found by counting, repaired by capturing each item's correct text before permuting it to a pre-declared letter sequence, 54/54 verified. A second scripting error dropped block spacing and was caught by a spacing audit. Strand `closed`, all four §9.4 steps satisfied. | masterpod (Strategy & Capital) — for Founder ratification |
| v1.0 | 2026-10-30 | Initial register, opened at strand completion rather than mid-strand: F3 required no layer assignment, so there was nothing to resolve before authoring. Records U6 and U7 completion, the discharged Layer B obligation with its three cited anchors, O-F3-01 (off-spine draft withdrawn and folded, with the coverage gap surfaced for a Founder decision), and O-F3-02 (mastery bank outstanding). | masterpod (Strategy & Capital) — for Founder ratification |
