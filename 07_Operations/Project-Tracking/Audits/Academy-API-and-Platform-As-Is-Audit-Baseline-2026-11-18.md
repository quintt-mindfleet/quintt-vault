---
title: "Academy API and Platform As-Is Audit Baseline"
type: development-baseline
status: approved-read-only-baseline
audit_date: 2026-11-18
scope: [academy-api, academy-platform, source-state, production-live-completion-planning]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-As-Is-Audit-2026-11-18]]"
  - "[[Academy-Platform-As-Is-Audit-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, audit-baseline, as-is, api, platform, production-live]
---

# Academy API and Platform As-Is Audit Baseline

## Decision and purpose

This is the approved **source-side As-Is baseline** for the next phase of targeted Quintuple Academy
completion work. It preserves the two independent, read-only Arena audits and defines how they must be
used for planning. It does **not** authorize a rebuild, a production deployment, a database migration,
or an infrastructure change.

The Founder-approved operating model is:

1. **Arena 1 / Vault** holds the consolidated evidence, decisions, acceptance criteria, release record,
   and the cross-repository production-live plan.
2. **Arena 2** works one assigned canonical source repository per instance. Each work item is bounded,
   reviewed, tested, and handed back with exact commit and rollback implications.
3. **Local Mac / authorised terminal** performs approved AWS, EC2, database-audit, deployment, smoke,
   and rollback operations only. It is not a parallel development/worktree plane.
4. **OpenCode**, while available, may assist read-only cross-repository analysis but is not an
   authoritative source editor, release system, or production operator.

The current baseline is deliberately for **completion/remediation of remaining activities**, not for a
whole-product reconstruction. Known-good learner content, AI Governance, FDE, progress, payments,
certificates, tenant boundaries, Aurora schema history, and working production paths remain protected.

## Audit artefacts

| Repository | Audited branch | Exact audited commit | Audit report |
|---|---|---|---|
| `academy-api` | `arena/d25201e9-academy-api` | `6c84d444211e07495154bc76d26aa6f3c3f73d41` | [[Academy-API-As-Is-Audit-2026-11-18]] |
| `academy-platform` | `arena/337fbe28-academy-platform` | `d59ba9019a1a30fa6467e2390f3dc7b3493db9d7` | [[Academy-Platform-As-Is-Audit-2026-11-18]] |

Both audits reported clean source working trees and made **no source, database, AWS, deployment, or
configuration changes**.

## Evidence authority and interpretation rules

| Evidence type | Authority and permitted use |
|---|---|
| Verified live evidence | Browser, EC2/Caddy, Aurora/RDS and approved AWS inventory evidence in the active production tracker is authoritative for actual runtime state. |
| API / Platform source audit | Establishes source contents, route/schema assumptions, likely ownership, test/release gaps, and what cannot be inferred. It does not by itself prove deployed behaviour. |
| Historical audits, OpenAPI, generated types, scripts and CI | Supporting source evidence only. They can be stale, partial, test-only, or tied to a different baseline. They must not override the executable deployed route/schema evidence. |
| AWS inventory | Non-secret control-plane map only. It can reconcile names/identifiers but does not prove application wiring, feature use, or resource ownership without direct evidence. |

When evidence conflicts, resolve it in this order:

1. current verified live evidence;
2. exact deployed source/artifact mapping;
3. source audit evidence at the recorded commit;
4. historical documentation and supplementary generated artefacts.

## Consolidated As-Is findings

### Confirmed alignment

- The API audit commit exactly matches the verified live API image source revision:
  `local/academy-api:cognito-6c84d44-arm64` →
  `6c84d444211e07495154bc76d26aa6f3c3f73d41`.
- The Platform audit tracks the supplied live Aurora ledger head
  `20261116000000 harden_fde_activity_evidence`; supplied analytics, FDE, payment, voiceover and
  access migration identifiers are present in source.
- Neither source audit contains the experimental migration identifiers
  `20261118000001`–`20261118000005` as current forward migration work.
- API uses PostgreSQL through `pg`, consistent with Aurora being the authoritative product database.
  Supabase source use is separated into identity and specific integration paths; it does not establish
  a live Supabase product database.
- Cognito source/configuration support is a controlled transition surface only. Supabase Auth remains
  the verified current live identity baseline.

### Source observations relevant to current remediation

- The API `/v1/me` router is limited to preferences and billing. It is not a general learner analytics
  router. The canonical certificate list is `GET /v1/certificates`.
- The two observed Admin endpoints are mounted, authenticated, RLS-scoped, Admin-gated and
  database-backed. Both have source paths that read entitlement-related data, but the audits do not
  make an independent production root-cause claim.
- Platform provides the persistence/RLS/integrity substrate but does not own API route registration or
  frontend callers. Platform schema presence alone does not establish the intended HTTP response
  contract.
- Existing source tests and health probes are incomplete for the named live-flow outcomes. A healthy
  process or unrelated route is not acceptance evidence for the affected Admin queries.
- API build/source mapping is strong for the current live API image; its general promotion/digest/
  rollback path remains incomplete. Platform has no approved Aurora forward-release lane in this
  source snapshot; the tracked Supabase workflow and reset/replay scripts are explicitly unsuitable
  for the live Aurora baseline.

### Planning constraints confirmed by audit

- Do not infer a missing route, failing SQL column, missing RLS grant, or Cognito/SES/S3 issue from a
  status code alone.
- Do not fix an Admin read by bypassing RLS, using a service role, adding broad production grants, or
  weakening tenant predicates.
- Do not use `db:migrate`, reset/replay, local clone/restore, historical migration replay, ledger
  surgery, or empty-schema reconstruction for production acceptance.
- Do not bundle Cognito cutover, SES/mail changes, S3 convergence, Tutor/embedding redesign, DNS,
  network or broad frontend changes into Analytics/Admin completion unless a verified trace makes that
  dependency explicit.

## Development entry rule

Development may now proceed as narrow, evidence-led completion work. Before an Arena 2 instance edits
source, the assigned task must name:

1. the exact affected user outcome and production evidence;
2. the owning repository and any dependent repository;
3. the known-good behaviour that must not regress;
4. the expected contract, tenant/role boundary and acceptance evidence;
5. test strategy using approved synthetic/non-production data where needed;
6. release identity, focused smoke checks and rollback implication.

An unresolved infrastructure control is a release gate only when the changed feature depends on that
specific boundary. It is not a reason to rebuild or delay unrelated source remediation.

## Initial work sequencing from this baseline

| Order | Workstream | Lead owner | Required before code change | Non-goal |
|---:|---|---|---|---|
| 1 | Reconcile exact learner requests with deployed API route contracts and frontend consumers. | API + Frontend | Sanitized method/path/status/request-correlation evidence and deployed frontend mapping. | Adding speculative duplicate `/v1/me/*` endpoints. |
| 2 | Trace the two Admin `500` outcomes independently to first failing stage. | API + operations; Platform metadata support | Sanitized handler stage/error classification/SQLSTATE and metadata-only dependency comparison. | Broad grants, RLS bypass, DB reconstruction or role changes. |
| 3 | Compare only proven affected API projections/helpers/request context with Aurora baseline metadata. | Platform + API | Named objects, intended roster/health semantics, effective role evidence. | A general Platform migration or historical replay. |
| 4 | Implement only the confirmed bounded reader/caller/contract fix. | Assigned source owner | Approved task contract, focused regression plan, protected baseline list. | Unrelated infrastructure, identity, mail, asset or Tutor work. |
| 5 | Produce a release candidate with exact provenance and focused smoke/rollback evidence. | API/Frontend/Infra as applicable | Candidate/prior artifact identity, deploy path and rollback plan. | Treating a Git merge as a production deployment. |

## Deferred evidence and audits

The following remain separate evidence tracks and should not be re-audited merely to start the bounded
API/Platform work:

- EC2/Caddy/AWS networking and runtime controls already recorded in the active tracker;
- Cognito cutover, identity linking and browser canary evidence;
- SES sender, failed custom MAIL FROM, event-destination and support-path evidence;
- S3 policy/lifecycle/authorised-delivery evidence;
- Tutor source provenance, route, embedding/corpus and safety architecture;
- Frontend source-to-image provenance and UI contract audit, once a named API contract requires it;
- release pipeline/image promotion/rollback provenance for all services.

## Completion standard for this baseline

This baseline is complete as an As-Is planning record. It should be amended only when a later audit
supersedes one of its source facts, a verified runtime finding resolves a stated unknown, or an approved
completion workstream records a material release result. Do not use it as a running scratchpad for
intermediate agent notes.
