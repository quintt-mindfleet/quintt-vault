---
title: "Academy Dependency Plan — Runtime and API recommendation"
version: "0.1"
status: draft
---

# Runtime and API recommendation

**Decision preparation only.** [[academy-technical-options-batch-v0.1|Existing options]], [[academy-tech-dependency-candidate-register-v0.1|candidate metadata]], [[academy-retrieval-design-batch-v0.1|retrieval design]] and controlled requirements apply. Recommendations are comparison baselines, not approved technology, a version pin, a deployment, an installed dependency or authorisation to develop. No product tests or benchmarks have run. Verify compatibility, current support, security, legal terms and actual operating cost before selection.

## Recommendation for evaluation
Evaluate a **Node.js 26 LTS line + TypeScript + a focused Fastify API**, in the approved modular Platform repository, against a more structured TypeScript framework. It offers a single candidate language for API and workers, clear seams and a relatively small conceptual surface; it is not a claim that a particular package version works on the Founder's machine or meets security needs. [[academy-api-platform-repository-decision-v1.0|D-606]] keeps the API in Platform at `apps/api` initially; any later extraction requires a separate decision. The Founder-led frontend discussion determines frontend architecture independently.

The Node.js Release project schedule inspected on 2026-11-23 lists Node 26 LTS start 2026-10-28, maintenance start 2027-10-20 and end 2029-04-30; Node 24 is already in maintenance and scheduled to end 2028-04-30; Node 22 ends 2027-04-30. Source: https://github.com/nodejs/Release/blob/main/schedule.json (repository blob SHA recorded in [[academy-dependency-plan-metadata-v0.1|metadata]]). Dates are planned, not a guarantee of production support. Confirm release schedule, distribution availability and supported macOS/Intel and Linux CI targets at decision time.

At the same observation, npm registry lists TypeScript 7.0.2, Fastify 5.12.8 and npm 12.2.3. `npm` declares Node `^22.22.2 || ^24.15.0 || >=26.0.0`; Fastify's returned manifest declares no Node engine. No engine field is **not** evidence of compatibility. Verify Fastify's own supported-version policy and actual plugin peer ranges, TypeScript compatibility, npm lifecycle and release provenance; do not promote latest values to pins.

## Boundary and decision tests
Compare candidate against alternative on module ownership, runtime validation, auth context and API error handling, deployment simplicity, team capability, operational security and dependency burden. Contracts shared in `packages/contracts` describe inputs/outcomes; runtime validates untrusted data and server-side policy independently authorises the exact action. Workers must also derive trusted context. One language or shared types do not eliminate cross-module trust boundaries.

**Acceptance evidence before selection:** supported versions and Intel/macOS Tahoe plus Linux platform availability; exact minimum patch and package engine intersection; plugin support; clean synthetic workspace build and representative negative authorization/validation examples, reviewed only when build work is authorised. Retain observed dependency versions, provenance and compatibility proof. If Node 26 compatibility is not established, compare a supported alternative rather than assuming older is safe; changing candidates requires explicit review. No benchmark, package installation or API implementation performed.
