---
title: "Academy API — Learner Analytics Browser-Manifest Route Reconciliation Authority"
type: delegated-api-source-route-reconciliation-authority
status: authorised-awaiting-api-lane-source-only-review
recorded_date: 2026-11-13
packet_id: API-LEARNER-ANALYTICS-BROWSER-MANIFEST-REVIEW-01
owner_lane: arena-2-api-lane
repository: academy-api
immutable_api_main: 6c84d444211e07495154bc76d26aa6f3c3f73d41
browser_scope: learner-analytics-initial-page-load
absent_paths:
  - /v1/me/analytics
  - /v1/me/streak
  - /v1/me/time-spent
  - /v1/me/insights
  - /v1/me/recommendations
  - /v1/me/skills
certificate_frontend_drift_path: /v1/me/certificates
canonical_certificate_path: /v1/certificates
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Learner-Analytics-Browser-Manifest-2026-11-13]]"
  - "[[Academy-API-Learner-Analytics-Evidence-Review-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, api, learner-analytics, source-only, route-reconciliation]
---

# Academy API — Learner Analytics Browser-Manifest Route Reconciliation Authority

## Routing header

```text
PACKET ID: API-LEARNER-ANALYTICS-BROWSER-MANIFEST-REVIEW-01
PACKET NAME: Learner Analytics Browser-Manifest Route Reconciliation
RELAY TO ARENA 2 LANE: API Lane
LOCAL EXECUTION REQUIRED: No
LOCAL EXECUTION SURFACE: None
RETURN OUTPUT TO: Vault
```

## Browser evidence and exact source scope

A privacy-safe authenticated-browser observation established that the learner Analytics initial page load
makes seven `GET` requests, all returning HTTP `404`. Six are absent Analytics paths; the seventh,
`/v1/me/certificates`, is known frontend-path drift from canonical `GET /v1/certificates`.

Inspect only immutable API source at `6c84d444211e07495154bc76d26aa6f3c3f73d41`. Do not access
Frontend, Platform, Local Mac, database, AWS, network services, credentials, secrets, configuration or
production. Do not modify files, install dependencies, run tests, create a branch/PR, or expose raw source
or error output.

## Required route reconciliation

For each of the six absent paths, inspect API route registration and static handler source only to:

1. confirm whether a registered handler exists at the immutable API revision;
2. identify any existing canonical route candidate only where its documented source semantics match the
   browser request's apparent learner-Analytics purpose; and
3. identify the minimum missing browser/UI contract facts still required before any API design or source
   change could be safely scoped.

For `/v1/me/certificates`, confirm the canonical certificate route and preserve the decision that no
`/v1/me/certificates` API alias is authorised.

Do not infer that six 404 rows equal six endpoints to create. Do not substitute progress, billing,
profile, modules, lessons, enrolments, mastery or a resource-detail endpoint for an Analytics contract
without a documented semantic match. Preserve authenticated self/tenant scope and never propose a broad
or cross-tenant read.

## Sanitized return

Return only:

```text
API_LEARNER_ANALYTICS_MANIFEST_REVIEW_STATUS=PASS|FAILED
API_MAIN_SHA=6c84d444211e07495154bc76d26aa6f3c3f73d41
BROWSER_SCOPE=learner-analytics-initial-page-load
ABSENT_PATHS=/v1/me/analytics,/v1/me/streak,/v1/me/time-spent,/v1/me/insights,/v1/me/recommendations,/v1/me/skills
REGISTERED_HANDLERS_FOR_ABSENT_PATHS=NONE|MIXED
CERTIFICATE_PATH_DISPOSITION=FRONTEND_PATH_DRIFT_CANONICAL_GET_V1_CERTIFICATES
CANONICAL_ROUTE_CANDIDATES=<symbolic-map-or-none>
MISSING_BROWSER_UI_CONTRACT_FACTS=<comma-separated-symbols-or-none>
API_SOURCE_CHANGE_REQUIRED=YES|NO
PROPOSED_CHANGED_FILES=<known-paths-or-none>
AUTH_TENANT_BOUNDARY=PRESERVED|AT_RISK|NOT_APPLICABLE
WORKTREE_MUTATED=NO
PRODUCTION_ACCESS=NO
```

A PASS is source reconciliation only. Vault must separately review the result and, if needed, authorise a
bounded API design/implementation. No learner API/Frontend implementation, release or database operation
follows from this review.

**ONE API-ONLY ROUTE RECONCILIATION REVIEW IS AUTHORISED — NO SOURCE CHANGE, DATABASE/AWS/NETWORK/SECRET
ACCESS, LOCAL MAC OPERATION, DEPLOYMENT OR PRODUCTION MUTATION IS AUTHORISED.**
