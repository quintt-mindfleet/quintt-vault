---
title: "MindFleet Academy Platform — Production Release & Observability Baseline"
type: vertical-kb
status: living
version: v1.1
last_updated: 2026-08-20
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[PMO-academy-infra-v1.0]]"
  - "[[MindFleet-Academy-Session-AP-S12-2026-08-20]]"
tags: [academy-platform, production, release-policy, observability, rollback]
---

# Production Release & Observability Baseline

## Purpose

This document is the operating baseline for the first commercial production version of MindFleet Academy. It applies to all future Academy releases unless superseded by a Founder-approved policy revision.

The baseline is intentionally stricter than a feature-development checklist. A paid learner must not be exposed to an untraceable, unvalidated, or irreversible release.

## Release policy

All production work begins on a non-main branch. A release must identify an exact commit SHA, pass repository typecheck/build/test gates, preserve a verified rollback target, and be deployed through an approved controlled process. A `git push` is not evidence of deployment; the deployed release version and runtime SHA must be verified before live testing.

Frontend and API changes that share a request contract are deployed as a coordinated release. Database migrations are applied only through the platform migration workflow after the pending migration set is inspected. Unrelated migrations are never applied opportunistically.

Production acceptance requires health checks, authenticated critical-path smoke tests, safe observability evidence, and a canary window. `main` is never used as a bypass for review, rollback, or validation.

## Verified baseline at adoption

| Component | Evidence | Status |
|---|---|---|
| Frontend production | Fly release v22, commit `ea377ad5d81ee473ad56c8610eabdc4d1a472a5e`, two Singapore machines | Verified |
| API observability | Phase 2 commit `6afcbb2ba0828d29e13f31382673fe4ba76418b6` | Verified deployed in coordination with frontend observability |
| Frontend observability predecessor | Commit `af959678c9d0899d13e6992ce1553c876a7bfb39` | Verified prior release / rollback reference |
| Frontend resilience | Phase 3 commit `ea377ad5d81ee473ad56c8610eabdc4d1a472a5e` | Deployed; failure-matrix evidence remains a gate before Phase 4 |
| Production domain | `https://learn.quintt.co.in` | Live |
| Transactional email | Zoho ZeptoMail via Supabase Custom SMTP | Configured and domain verified |
| DNS migration | Cloudflare nameserver migration | Deliberately not performed |

## Observability contract

Every frontend API request receives a stable request ID across retry attempts. The frontend records safe route, method, status, duration, outcome, and retry count. The API accepts or generates the request ID, returns it in `X-Request-ID`, and logs request ID, method, path, status, and duration.

Observability records must not include passwords, access tokens, service-role keys, request bodies, response bodies, full email addresses, payment secrets, or raw learner content. Correlation evidence should be expressed using request IDs, endpoint paths, status codes, durations, release SHAs, and safe outcome labels.

## Resilience rules

Idempotent reads (`GET`, `HEAD`, and `OPTIONS`) may use bounded retries for network failures, timeouts, 408, 429, and 5xx responses. Retry count and backoff are bounded, and valid `Retry-After` values are respected. Mutations—including enrollment, payment, progress, profile, consent, assessment, and tutor writes—are not automatically retried.

A 401 may trigger one session refresh and one retry of the original idempotent read. 402, 403, and 404 responses retain their business meaning and are not converted into generic retryable failures. Navigation cancellation must prevent stale responses from overwriting the active route.

## Acceptance gates

A release is accepted only when the exact deployed SHA is verified, the rollback release is identified, health checks pass, authenticated Dashboard → Module → Lesson smoke tests pass, request correlation is visible end to end, and no payment, entitlement, progress, lesson-access, or authentication regression is observed.

Failure-matrix tests for timeout, network failure, 408, 429, 5xx, 401 refresh, non-retryable 402/403/404, mutation non-retry, and cancellation are mandatory before progressing to the next resilience phase. Failure injection belongs in staging or a controlled harness, not in production.

## Rollback

Every deployment records the prior release version and exact image/reference. If the deployed SHA is wrong, paid access regresses, writes duplicate or disappear, a retry loop occurs, 401 handling redirects repeatedly, or material 5xx/latency/auth errors increase, rollback is immediate. Recovery uses the verified previous release; no invented image labels are permitted.

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-08-20 | **API v18 accepted.** Exact commit `0de37b731bbd4abf9503b6075302e5f53c929de` deployed as `mindfleet-academy-api:0de37b7`, digest `sha256:82a6f613b81f00b056519e385035bdca93c8500e75809ec767f371e3932607da`, with v17 image `deployment-01M0DPRAE5WH2WZ4F2XK828RWH` retained as rollback. Admin students returned 200 with 17 students, search and 401 guard passed, and learner regression checks passed. INC-001 resolved for list/search; grant-access idempotency remains a separately tracked follow-up. | Manus AI / Founder-approved work record |
| v1.0 | 2026-08-20 | Initial production release, observability, resilience, acceptance-gate, and rollback baseline for commercial Academy operation. | Manus AI / Founder-approved work record |
