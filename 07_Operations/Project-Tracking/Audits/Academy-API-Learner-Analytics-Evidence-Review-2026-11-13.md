---
title: "Academy API Learner Analytics Evidence Review"
type: api-contract-evidence-review
status: insufficient-browser-evidence-no-code-authorised
captured_date: 2026-11-13
repository: academy-api
scope: [learner-analytics, browser-contract, certificates]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, api, learner-analytics, browser-evidence, certificates, read-only]
---

# Academy API Learner Analytics Evidence Review

## Evidence boundary

The API Lane reviewed the supplied learner Analytics evidence. It did not receive a fresh,
sanitized browser capture or an identified deployed Frontend consumer. It made no source, browser
state, production configuration, database, AWS or deployment change.

The six reported learner Analytics failures are placeholders for distinct 404s under `/v1/me/*`; no
row contains a verified method, normalized path, component/call site, user trigger, request ID,
expected response fields, empty-state behaviour, denied-state behaviour or deployed Frontend revision.
A dash in the underlying report means unavailable evidence, not an asserted absent response value.

## Determinations

| Evidence item | Determination | Consequence |
|---|---|---|
| Learner Analytics calls 1–6 | **BACKEND CONTRACT NOT YET SPECIFIED** | No endpoint, alias, payload, aggregation, grouping, time window, identifier rule or test can be designed from the current evidence. The six 404s do not establish that six endpoints are needed. |
| Reported certificate call `/v1/me/certificates` | **FRONTEND PATH DRIFT — CORRECT LATER** | Canonical source contract is `GET /v1/certificates`. Do not add a `/v1/me/certificates` API alias. A later Frontend-only correction remains blocked until the caller/build is identified and backend readiness is accepted. |

The canonical certificate response is `{ certificates }`; its items include `program_title` and a
nullable `download_url`. The live caller's expected fields and UI empty/denied behaviour remain
unverified, so this source fact is not a substitute for browser evidence.

## Required evidence before learner Analytics implementation

A fresh, privacy-safe browser manifest is required for each affected request. For every row it must
contain only:

- screen/component and user trigger;
- HTTP method and normalized path;
- HTTP status, safe error code and safe request ID if available;
- expected response field names;
- expected empty and denied UI behaviour; and
- deployed Frontend build/revision if safely visible.

It must not contain headers, tokens, cookies, browser storage, request/response bodies, learner IDs,
emails, query values, payment data or screenshots with learner/business data. The collection itself is
manual browser observation; it is not a Terminal task and it is not evidence that can be inferred by an
Arena lane.

## Routing outcome

No learner Analytics implementation packet is authorised. After a fresh manifest is collected, relay
it to the **Arena 2 API Lane** for a source-contract determination. Do not send a learner endpoint
implementation task to API, Platform or Frontend before that outcome is reviewed in Vault.

**LEARNER ANALYTICS EVIDENCE REVIEW COMPLETE — NO SOURCE, BROWSER STATE, OR PRODUCTION CONFIGURATION CHANGE WAS MADE.**
