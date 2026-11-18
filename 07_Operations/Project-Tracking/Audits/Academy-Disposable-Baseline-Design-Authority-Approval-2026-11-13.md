---
title: "Academy Disposable Baseline Design Authority — Founder Approval"
type: founder-governance-approval
status: approved-no-code-infra-design-only
approved_date: 2026-11-13
scope: [academy-infra, disposable-baseline, postgresql, rls-proof]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Infra-Disposable-Baseline-Readiness-2026-11-13]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, founder-approved, infrastructure, test-baseline, no-code]
---

# Academy Disposable Baseline Design Authority — Founder Approval

## Approved scope

Founder approved a **no-code Infra Lane design only** for a future dedicated, isolated,
non-production, PostgreSQL-compatible disposable baseline needed to prove the Platform entitlement-read
candidate and later API HTTP regressions.

The design may define provenance, isolation, lifecycle, teardown, ownership, pre-flight validation and
evidence requirements. It may not create or modify infrastructure, source, databases, test harnesses,
AWS resources, deployments, configuration, secret stores or production state.

## Mandatory constraints

The design must preserve all existing programme boundaries:

- no production connection, production data, production clone or learner/business data;
- no empty-schema reconstruction, historical migration replay or shared-development reset;
- no secret/raw environment inspection or disclosure;
- no direct database grant/migration/query;
- no Platform/API/Frontend/Tutor source change;
- no AWS/EC2/Caddy/DNS/network/IAM/deployment action; and
- no local Mac operation.

It must define how a later baseline could exercise the actual PostgreSQL `authenticated` role,
transaction claim helpers and entitlement RLS path for the approved 15-column read migration, while
keeping the Platform candidate unmerged and un-released until proof completes.

## Explicit exclusion

This approval is **not** authority to design and implement simultaneously. Any future baseline
implementation requires a distinct Founder approval after Vault reviews the Infra design.

**FOUNDER DESIGN AUTHORITY RECORDED — INFRA NO-CODE DESIGN ONLY; NO SOURCE, DATABASE, AWS, OR
DEPLOYMENT ACTION IS AUTHORISED.**
