---
title: "Academy Tech PMO — Arena 2 Round 56 API-preview regression run"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round55-fix-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-56, regression]
---

# Arena 2 — consolidated no-DB API-preview regression verification

## Objective

Verify the Round 55 fixes together on the combined Academy platform tip reported at `b80c87b` (or later tip containing `e2bc385`, `e99c1e0`, `901bfbd`, `b80c87b`). Resolve the prior E2E failures and mapping limitations without a database.

## Required paths and checks

1. **T12:** use API-backed development preview (not fixture mode) with completed AG-FQP lesson and verify overall total and each programme card agree; test loading/empty/error and confirm error view has no false zero or misleading illustrative-data claim.
2. **T07:** on API-mocked verification route, force `/v1/auth/me` 503, verify explicit unavailable state/retry and no normal verification form/success claim; cover complete/name_required/notice_required and confirm only complete reaches home.
3. **T15:** API-backed lesson route where available: verify mapped audio remains gated; separately verify FDE-FQP M01 L01 Step 5 unmapped audio exposes text continuation without false completion; verify neutral disabled styling on a gated step. State clearly that forced transport failure is still unit-test-only if no browser transport fault can be induced.
4. **Return context:** activate lesson return on AG-FQP and FDE-FQP and verify the correct programme learning path; unknown lesson fallback must not go to generic My Learning.
5. **T16/route coverage:** verify authored practice routes and scenario route map. Explicitly separate AG-FQP M04/integrated application (no scenario selector) from FDE practice scenario flows; do not claim the AG-FQP practice itself exercised scenario selection.
6. **T14 boundary:** request representative valid learner payloads and invalid internal/provenance marker payloads; verify rejects and no leakage.

Use API mode for content paths when possible; fixture mode only for paths unavailable via the repository API, clearly labelled. Preserve synthetic dev-only access. No DB/Supabase, migrations, seeds, installs, code/content edits, publication, deployment, release, matrix/status changes, or AT claims.

## Execution/reporting

Use existing Playwright/browser infrastructure and dependencies only. Record exact platform HEAD, Node/package-manager/browser versions, source mode per test, routes, assertions, screenshots/artifacts, console/network errors, and results. Declared toolchain is Node 26.14.0/pnpm 11.5.2; if unavailable, do not bypass or install—mark results preliminary and report mismatch. Run focused suites and one combined no-DB regression spec, not full DB-dependent tests. Return results and any gaps to Arena 1. No task acceptance, WCAG 2.2 AA, or Phase 3 exit claim.
