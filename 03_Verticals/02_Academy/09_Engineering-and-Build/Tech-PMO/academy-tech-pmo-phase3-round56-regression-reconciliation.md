---
title: "Academy Tech PMO — Phase 3 Round 56 regression reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-round56-api-preview-regression-dispatch]]"
  - "[[academy-tech-pmo-phase3-round55-fix-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-56, regression]
---

# Round 56 — consolidated regression reconciliation

## Evidence attribution

This note records the report supplied in chat. Arena 1 has not independently inspected Academy platform commit `b80c87b5b0e44e0b8924a16f118f4fa42c7b4cc8` or run the tests. The report identifies evidence at `docs/evidence/phase3-round56/round56-api-preview-regression.md` with nine screenshots, final spec, and Playwright config. The reported platform branch contains `e2bc385`, `e99c1e0`, `901bfbd`, `b80c87b`.

Reported results: 13/13 Playwright tests; 27 API-boundary tests; 42 route-coverage/provenance tests; full frontend 87 files/895 tests; typecheck pass. Execution was Node 22.22.3/npm 10.9.8 with pnpm absent, versus Node 26.14.0/pnpm 11.5.2 declared; results remain preliminary. No code/content/DB/PMO edits or AT evidence.

## Reported coverage and outcomes

- T12 API-backed progress cards reconcile: AG 0/25, FDE 0/36, AG-FQP 1/8, FDE-FQP 0/8; overall 1/77. Loading, real empty, error, and retry states covered; error has no false zero/illustrative-data claim.
- T07 mocked `/v1/auth/me` 503 shows explicit unavailable/retry state; complete reaches home; name_required/notice_required remain blocked without success claim.
- T15 API lesson has no fixture badge/leakage. Fixture: mapped AG audio stays gated; FDE-FQP Step 5 has text continuation and neutral disabled style. Forced audio transport failure remains unit-only; API mode reports audioAvailable=false.
- Return context confirmed for AG-FQP, FDE-FQP, and unknown lesson fallback.
- T16 confirmed that AG-FQP M04/integrated and AG module application do not have scenario selectors; FDE scenario selection/details/practice was tested separately. Do not claim scenario selection coverage for AG-FQP practice.
- T14 six valid payloads clean; five internal/traversal identifiers return 404/400 with error-only JSON. Direct marker-payload rejection remains unit-tested, not exercised through writable API.

## Status and next action

Round 56 materially improves current functional evidence but does not promote tasks or phase to Accepted. Round results are not engine-matched, no actual AT was done, and the prior 320px WCAG text-spacing horizontal-scroll residual remains to be resolved or formally dispositioned. T07 name_required/display-name and notice_required/privacy acknowledgement still lack approved UX/content inputs. Arena 1 dispatches a no-DB CSS/browser remediation for the text-spacing reflow residual; see [[academy-tech-pmo-arena2-phase3-text-spacing-remediation-dispatch]].

WCAG matrix stays 41 Pass / 14 N/A / 0 Not run for reviewed learner-safe content scope; no overall WCAG 2.2 AA claim. AT remains open. Phase 3 remains in progress; no task/phase acceptance.
