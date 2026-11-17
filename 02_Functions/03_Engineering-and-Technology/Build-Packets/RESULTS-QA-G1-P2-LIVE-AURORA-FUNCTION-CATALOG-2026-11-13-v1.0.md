---
title: "RESULTS-QA-G1-P2 — live Aurora FDE function catalog diagnostic"
type: results
status: definitive-live-hardening-mismatch
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
execution_owner: Founder local terminal
review_owner: Arena 1
classification: internal
related:
  - "[[BUILD-QA-G1-P2-LIVE-AURORA-FUNCTION-CATALOG-DIAGNOSTIC-v1.0]]"
  - "[[RESULTS-QA-G1-P2-LIVE-AURORA-CATALOG-PREFLIGHT-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P2-SOURCE-CONTRACT-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [results, quintuple-academy, G1, P2, aurora, read-only, function-catalog, remediation-required]
---

# RESULTS-QA-G1-P2 — live Aurora FDE function catalog diagnostic

## 1. Authorized read-only execution

The Founder ran `BUILD-QA-G1-P2-LIVE-AURORA-FUNCTION-CATALOG-DIAGNOSTIC-v1.0` in the authenticated
private TLS `psql` session against `academy_production` as one transaction:

```text
BEGIN TRANSACTION READ ONLY
→ function/trigger/target-migration catalog metadata only
→ ROLLBACK
```

The session measured `academy_production` and `transaction_read_only = on`. No learner/application
row, activity submission, answer, secret, connection property, migration, DDL/DML, service action,
or deployment was returned or performed.

## 2. Measured safe outcomes

| Catalog check | Measured result |
|---|---|
| `public` functions named `activity_submissions%` | Only `activity_submissions_touch()` |
| `activity_submissions_touch()` return / security / volatility | `trigger` / not security-definer / volatile |
| Non-internal `public.activity_submissions` triggers | Only `activity_submissions_touch_trg` |
| Trigger binding | `BEFORE UPDATE` → `activity_submissions_touch()` |
| Migration ledger rows at version `20261116000000` | `0` |

No zero-argument `activity_submissions_fde_enforce()` function, FDE enforcement trigger, or target
hardening ledger entry was returned.

## 3. Definitive P2 live disposition

The source contract requires migration
`20261116000000_harden_fde_activity_evidence.sql` and its FDE enforcement function/trigger. The
live catalog instead exposes only the pre-hardening update-touch function/trigger, and the target
ledger-version count is zero.

```text
P2_SOURCE_CONTRACT: PASS
P2_LIVE_HARDENING: NOT APPLIED / MISMATCH CONFIRMED
P2_PRODUCTION_EVIDENCE: BLOCKED
G1: BLOCKED
```

This is a schema-state finding, not a password, tunnel, TLS, API, Tutor, or source-only failure.

## 4. Mandatory next boundary

Do not extend the diagnostic or execute an ad hoc function/table/trigger change. No migration,
manual SQL repair, deployment, or live-compatibility claim is authorized by this result.

The only next implementation path is a separate reviewed, Founder-approved P2 remediation packet
that identifies the official Platform migration execution mechanism, uses the exact reviewed
migration chain at the confirmed source baseline, defines backup/rollback and postconditions, and
includes bounded post-apply catalog/aggregate acceptance evidence. The earlier full P2 catalog audit
must be resumed only through that separate packet after remediation, not by continuing this stopped
diagnostic.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Records the Founder-run read-only function/trigger/ledger diagnostic: the FDE hardening migration/function/trigger is not applied live and P2 remediation is required. |
