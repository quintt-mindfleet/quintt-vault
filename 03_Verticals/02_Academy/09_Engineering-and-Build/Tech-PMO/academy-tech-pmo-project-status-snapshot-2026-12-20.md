---
title: "Academy Tech PMO — project status snapshot, 2026-12-20"
type: vertical-kb
status: active
version: v1.0
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
  - "[[academy-tech-pmo-phase3-round56-regression-reconciliation]]"
  - "[[academy-tech-pmo-phase3-round57-reflow-reconciliation]]"
  - "[[academy-tech-pmo-phase3-external-host-blocker-followup]]"
tags: [academy, tech-pmo, project-status, phase-3]
---

# Project status snapshot — 2026-12-20

## Executive answer

**Academy is still in Phase 3, Learner Experience. Phase 3 is not accepted or ready to close.** There is substantial implementation and positive reported functional test evidence, but the exit gate requires an end-to-end synthetic learner journey and WCAG 2.2 AA evidence. The latest browser/test reports ran on Node 22, not the declared Node 26.14.0/pnpm 11.5.2 toolchain; an actual screen-reader session has not been completed; and T07's `notice_required` branch awaits approved Academy notice text and acknowledgement rules.

There is no reliable project-wide completion percentage. In the current reconciled task ledger, the six Phase 3 task IDs T07/T09/T12/T14/T15/T16 are implemented or substantially implemented but **none has been promoted to Verified/Accepted against the current baseline**. This does not mean the code is absent; it means phase/task exit evidence and authority are still incomplete. See the sole current ledger [[academy-tech-pmo-restart-status-and-log]].

## Phase position

| Phase | Status | Snapshot |
|---|---|---|
| 0 Restart foundation | Not accepted | Clean install/test/reset repeat evidence missing. |
| 1 Content in local DB | Historically accepted | Prior Phase 1 acceptance remains tied to its recorded commit/scope; not revalidated here. |
| 2 Identity and access | Historically accepted | Prior Founder phase acceptance remains tied to recorded evidence/scope. |
| 3 Learner experience | **In progress** | Current focus; substantial code, reported E2E/reflow tests, unresolved T07 notice/AT/toolchain gates. |
| 4 Commercial and assessment | Frozen/scaffold | Not active until phase sequencing gates permit. |
| 5 AI and support | Frozen/scaffold | Not active until phase sequencing gates permit. |
| 6 Mac consolidation | Void | D-52; no phase work. |
| 7 AWS validation | Not started | Requires prior gates and explicit AWS authority. |
| 8 B2B | Frozen/scaffold | Not active. |
| 9 Platform operations | Frozen/scaffold | Not active. |
| 10 Production and launch | Not started | Separate G4 and production authority. |

## Phase 3: implemented / reported progress

The following are **Arena 2 reports** from the Academy platform branch, not independently rerun by Arena 1. They demonstrate implementation progress, not formal acceptance:

| Work item | Reported implementation / evidence | Remaining limitation |
|---|---|---|
| T07 onboarding | `name_required` display-name form uses existing profile API, validates, retries, and only enters home after fresh `complete`; onboarding states distinguished; IntroWalk dialog/focus semantics tested. | `notice_required` stays blocked pending approved Academy privacy notice + acknowledgment. No real API/account-store validation; toolchain mismatch. |
| T09 shared shell/accessibility | Round 57 reports 320px text-spacing reflow reduced from 44/91 sampled shapes overflowing to 0/225; 9 browser tests and desktop visual comparisons passed. | AT absent; wide tables scroll inside focusable regions; declared-toolchain rerun unavailable. |
| T12 learner progress | API preview cards and overall total agree (1/77, with 1/8 under AG-FQP); loading, real empty, 503/error/retry states tested. | Reports use Node 22; not current-baseline task acceptance. |
| T14 content/API | 9 read-only content endpoints, 4 programmes, 77 lessons, 82 practice rows, 12 scenario packs reported; learner-safe filtering and additional runtime markers. | Production content service intentionally not part of this Phase 3 no-DB scope; engine-matched validation unavailable. |
| T15 lesson delivery | Audio failure/unmapped text fallback, mapped-audio gate, device-local lesson-position checkpoint, return-to-programme context, focus fix. | Resume is local-only, not account/cross-device; API mode reports audio unavailable; forced transport failure unit-only; no AT. |
| T16 formative practice/scenarios | Stale manifest hash test fixed; authored FQP practice routes and FDE scenario chooser/handoff tested. | Local browser drafts/selection only. AG-FQP M04/integrated pages do not contain scenario selectors, so they were not represented as scenario-selection coverage. |

## Accessibility and test evidence

- Reported content-scope matrix: **41 Pass / 14 N/A / 0 Not run** for reviewed learner-safe content. This is **not** an overall WCAG 2.2 AA claim.
- WCAG 1.3.3 received scoped content dispositions for reviewed AG/FDE and FQP scope; internal evidence and limitations are in the reconciliation notes.
- Round 56 reports 13/13 Playwright checks, 27 boundary tests, 42 route/provenance tests, full frontend 87 files/895 tests, and typecheck pass.
- Round 57 reports 9/9 browser reflow checks, 0/225 route shapes overflowing, Round56 journeys 13/13, and full frontend 87 files/895 tests.
- T07 report separately says full frontend 87 files/902 tests, 5 Playwright checks, and Round56/57 reruns pass.
- **All recent runs are preliminary:** Node 22.22.3/npm 10.9.8; declared Node 26.14.0/pnpm 11.5.2. The exact declared-toolchain check is blocked before execution, not failed.
- **AT: zero screen-reader checks completed.** No VoiceOver/NVDA/JAWS session, no AT pass. Browser/jsdom/DOM/CDP are not AT evidence.
- Prior 320px text-spacing overflow is reported fixed, but engine-matched validation remains outstanding. Existing scoped report still records reflow focus and internal data-table scroll treatment.

## What is pending, in order

1. **T07 notice input (external content/legal approval):** approved, versioned Academy learner privacy notice and acknowledgement rules following qualified Indian privacy/legal review. The website draft is explicitly not reusable. Until provided, keep `notice_required` blocked; do not invent or bypass.
2. **Declared-toolchain verification (external host):** already-provisioned Node 26.14.0/pnpm 11.5.2, existing dependencies, and browser infrastructure. Arena 2 has no such host in this sandbox. Do not repeat tests under Node 22 as a substitute; no installs or engine bypass.
3. **Real AT session (external host/operator):** graphical desktop + native bridge + VoiceOver, NVDA, or JAWS. Run the ten-route procedure; no screen-reader pass exists.
4. **After 1–3:** implement the approved notice/acknowledgement only, run T07 against the actual API contract, rerun consolidated E2E under the declared toolchain, reconcile all evidence, then evaluate Phase 3 exit against the controlling plan. Phase 4 must not start before Phase 3 acceptance.

## Arena 1 operating decision

Do not dispatch further duplicate sandbox checks for unavailable hosts. Continue independent repository-backed development work only where requirements and approved content are available. Keep the phase in progress, preserve all boundaries (no DB, migrations/seeds, publication, deployment, or release), and update this snapshot when new evidence or approved notice inputs arrive.
