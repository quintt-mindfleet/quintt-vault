---
title: "Academy Learner Analytics — Privacy-Safe Browser Manifest"
type: authenticated-browser-route-manifest
status: captured-api-route-reconciliation-authorised
captured_date: 2026-11-13
execution_surface: founder-authenticated-browser
screen_scope: learner-analytics-initial-page-load
request_method: GET
observed_status: 404
observed_request_count: 7
certificate_path_disposition: frontend-path-drift-canonical-get-v1-certificates
absent_analytics_paths:
  - /v1/me/analytics
  - /v1/me/streak
  - /v1/me/time-spent
  - /v1/me/insights
  - /v1/me/recommendations
  - /v1/me/skills
frontend_drift_path: /v1/me/certificates
canonical_certificate_path: /v1/certificates
sanitization: method-path-status-screen-trigger-only
headers_tokens_cookies_query_values_request_bodies_response_bodies_learner_data: excluded
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-Learner-Analytics-Evidence-Review-2026-11-13]]"
  - "[[Academy-API-Learner-Analytics-Browser-Manifest-Review-Authority-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, api, learner-analytics, browser-manifest, privacy-safe]
---

# Academy Learner Analytics — Privacy-Safe Browser Manifest

## Captured browser facts

Founder observed seven `GET` requests made automatically on the learner Analytics initial page load or
refresh. All returned HTTP `404`. This record retains only the route method, path, screen trigger and
status. Headers, cookies, tokens, query values, request/response bodies, learner data and business data
were excluded.

| Browser scope | Method | Observed path | Status | Disposition for source review |
|---|---|---|---:|---|
| Learner Analytics initial load | `GET` | `/v1/me/analytics` | 404 | Absent-path reconciliation required. |
| Learner Analytics initial load | `GET` | `/v1/me/streak` | 404 | Absent-path reconciliation required. |
| Learner Analytics initial load | `GET` | `/v1/me/time-spent` | 404 | Absent-path reconciliation required. |
| Learner Analytics initial load | `GET` | `/v1/me/certificates` | 404 | Known frontend path drift; canonical source route is `GET /v1/certificates`. No alias is implied. |
| Learner Analytics initial load | `GET` | `/v1/me/insights` | 404 | Absent-path reconciliation required. |
| Learner Analytics initial load | `GET` | `/v1/me/recommendations` | 404 | Absent-path reconciliation required. |
| Learner Analytics initial load | `GET` | `/v1/me/skills` | 404 | Absent-path reconciliation required. |

## Interpretation boundary

This is a fresh authenticated-browser method/path/status manifest for the six absent Analytics requests
plus the separate certificate frontend-path drift. It authorises API source reconciliation only. It does
not establish a response schema, a replacement endpoint, component field requirements, entitlement model,
new API alias, Frontend change, database access or production release.

**BROWSER MANIFEST CAPTURED — ROUTE RECONCILIATION IS AUTHORISED. NO API/FRONTEND IMPLEMENTATION,
DATABASE/AWS/SECRET ACCESS, DEPLOYMENT OR PRODUCTION MUTATION IS AUTHORISED.**
