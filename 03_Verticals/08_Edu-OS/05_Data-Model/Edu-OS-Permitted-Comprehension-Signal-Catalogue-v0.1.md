---
title: "Edu OS — Permitted Comprehension-Signal Catalogue"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-06-25
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Tech-PMO-and-Execution-Register-v0.1]]"
tags: [edu-os, signals, comprehension-only, dpdp, catalogue, t-2.2, half-b]
---

# Edu OS — Permitted Comprehension-Signal Catalogue (R37)

> Closes T-2.2 Half-B. Instantiates ADR-P001 §5 (the comprehension-vs-behavioural line)
> as a DB-enforced closed allow-list governing what may be written to `signals.key`.
> The list IS the DD artifact: a `SELECT` on `signal_types` returns the complete, finite
> set of facts the platform may ever record as a per-student comprehension signal.

## §1 — Scope & Placement
Owns the permitted-`key` vocabulary for the `signals(tenant_id, consent_id, key, value)`
store (C8). Inherits the comprehension-only invariant (ADR-P001 §5), the consent-scope
seam (`provision_signal`, platform 0037), and the SPEC-P001 mastery model. Does NOT own:
the `signals` DDL (R21), the consent gate (R26 / T-2.1), or the canonical-role question
for `signals` (under-determined — §7; resolves at M5 regrain / T-2.4).

## §2 — Principle: Closed Allow-List, DB-Enforced
- **Allow-list, never deny-list.** A deny-list cannot be proven complete; a finite
  allow-list can. The permitted set is enumerated here and enforced as data.
- **DB-enforced.** `signals.key` carries an FK to `signal_types(key)`; `provision_signal`
  RAISEs a governance-worded refusal before INSERT for any key not in the catalogue. The
  FK is defense-in-depth — an unknown key cannot persist even if the seam were bypassed.
- **Comprehension-only.** Every permitted key is an academic outcome or a knowledge-state
  (ADR-P001 §5 PERMITTED). Engagement / activity / operational telemetry has no home in
  `signals` by construction.
- **Global, not per-tenant.** The comprehension line is a product-wide governance
  invariant; no institution may widen it. `signal_types` is a global reference table
  (no `tenant_id`); the same vocabulary binds every tenant.

## §3 — Permitted Set (closed; v0.1 = five)
| key | ADR-P001 §5 category | Basis |
|---|---|---|
| `concept_mastered` | mastery state | SPEC-P001 AR-D2 (binary per-concept mastery) |
| `concept_remediating` | mastery state — active struggle | SPEC-P001 AR-D3 + §6 ("struggle" = comprehension signal) |
| `concept_escalated` | knowledge gap surfaced to teacher | SPEC-P001 AR-D4 (remediation cap exhausted → teacher). Distinct from the tutor G3 abstention-escalation (different trigger, different table). |
| `module_completed` | progress against curriculum | SPEC-P001 (all concepts mastered → module complete) |
| `assessment_outcome` | assessment outcome | SPEC-P001 / `assessment_attempts` (graded result) |

`value` carries the comprehension referent (e.g. `concept_ref` for `concept_*`,
`module_ref` for `module_completed`, the graded outcome for `assessment_outcome`).
`value` is comprehension data — never an inference score.

## §4 — Explicitly Rejected (named — the exclusions are the proof)
- `concept_viewed` / `lesson_progressed` — activity / navigation, not outcome or
  knowledge-state. The `time_on_task` class (attention, not knowledge).
- `assessment_submitted` — an action event; the comprehension fact is the *outcome*,
  not the act of submitting.
- `time_on_task`, `engagement`, `attention`, `session_duration` — effort / attention
  metrics; state of mind, not state of knowledge.
- the entire behavioural / psychological / predictive class (`dropout_risk`, `at_risk`,
  `disengaged`, `sentiment`, …) — prohibited by ADR-P001 §5; structurally un-addable
  (fails the §5 classification gate at amendment time).

## §5 — Extensibility
Adding a key = one `signal_types` row + founder ratification, recorded in this changelog.
The classification gate is binding: a candidate is admissible only if it is an academic
outcome or a knowledge-state under ADR-P001 §5. A behavioural / predictive key can never
be added — the gate refuses it, not the schema. Under-inclusive is the chosen-safe
failure mode: a missing legitimate key surfaces as a refused write in test and is added
deliberately.

## §6 — Enforcement Surface
- `signal_types(key text PK, comprehension_category text, basis text, active bool,
  description text)` — global reference; `GRANT SELECT TO authenticated`; no client write
  grant (migration-seeded).
- `signals.key → signal_types(key)` FK (defense-in-depth).
- `provision_signal` (the 0037 seam): after consent resolution, before INSERT — reject any
  `key` absent from `signal_types WHERE active` with a governance-worded RAISE the api maps
  to 422. The single chokepoint for consent-scope (Half-A) and vocabulary (Half-B).

## §7 — Open / Forward
`signals`' canonical role (event source-of-truth vs derived mirror vs near-vestigial) is
under-determined: R21/C8 names it R11's comprehension store, but SPEC-P001 derives mastery
from `assessment_attempts` and never writes `signals`. Resolves at M5 regrain (T-2.4); the
exclusion guarantee in this catalogue holds regardless of how canonicality lands.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-25 | Initial. Closed five-key comprehension vocabulary instantiating ADR-P001 §5 as a DB-enforced allow-list; `signal_types` global catalogue + FK + `provision_signal` vocabulary guard (T-2.2 Half-B). Five-key set founder-ratified: `concept_mastered`, `concept_remediating`, `concept_escalated`, `module_completed`, `assessment_outcome`. `concept_viewed` / `assessment_submitted` / `lesson_progressed` considered and rejected as activity-not-outcome. | Founder (AG) — with Chief Product Architect |
