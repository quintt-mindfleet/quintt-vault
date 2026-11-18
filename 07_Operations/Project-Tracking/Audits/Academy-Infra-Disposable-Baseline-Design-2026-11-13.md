---
title: "Academy Infra Disposable Baseline No-Code Design"
type: infrastructure-baseline-design
status: provenance-decision-required-no-implementation-authorised
captured_date: 2026-11-13
repository: academy-infra
branch: arena/c2adea6b-academy-infra
source_revision: c0a98f9793e2fc0ba6cb0cd290d18132feadb79d
scope: [non-production-baseline, postgresql, rls-proof, platform-migration, api-regression]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Disposable-Baseline-Design-Authority-Approval-2026-11-13]]"
  - "[[Academy-Infra-Disposable-Baseline-Readiness-2026-11-13]]"
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infrastructure, postgresql, test-baseline, provenance, no-code]
---

# Academy Infra Disposable Baseline No-Code Design

## Inspection boundary

The Infra Lane completed the Founder-approved no-code design at clean revision
`c0a98f9793e2fc0ba6cb0cd290d18132feadb79d`. It used the prior source audit and supplied Platform
candidate evidence only. It created/modified no source, baseline, database, container, script, CI
workflow, Docker/Compose/Terraform artifact or test harness; it ran no cloud/database/network/test
command and accessed no production system, local Mac resource, secret, endpoint, connection string or
business/learner data.

## Required baseline capability contract

Any future proof environment must be an isolated, non-production, single-run PostgreSQL-compatible
baseline able to execute the real non-privileged `authenticated` role, transaction claim helpers,
`public.is_admin()`, entitlement RLS, constraints and exact column ACLs. It must prove the Platform
candidate's 15-column entitlement SELECT capability and denial of table-wide SELECT/unlisted `id`, the
unchanged Admin Students and Ledger Health `COUNT(*) FILTER` surfaces, `42501`, tenant isolation and
non-Admin denial.

The baseline must use synthetic data only and have no connection to Aurora, production Supabase, AWS,
EC2, Fly, Railway, Caddy, DNS, shared development databases or secret configuration. It must have a
hard single-run TTL, automated destruction of its container/anonymous volume, and sanitized evidence
retention only.

## Provenance assessment

The design rejects all of these: production data dump/restore, production clone, shared staging/development
reset, hand-written empty-schema stub, full historical migration replay, mock/superuser/BYPASSRLS
approximation, and an unapproved live schema-only extraction.

Only two potential provenance routes remain:

| Route | Status | Conditions |
|---|---|---|
| **Path A — Founder-authorized one-time sanitized schema-only DDL capture** | Possible only with separate Founder authority | Read-only, zero rows, scrubbed/frozen/Vault-reviewed artifact; no endpoint, secret, comment/default leakage; later loaded once into an isolated baseline before only the candidate migration. |
| **Path B — Platform canonical-artifact provenance evidence** | Insufficient evidence | A read-only Platform Lane packet must first establish whether a drift-free, non-replay, non-reconstructed, data-free canonical DDL artifact and role/helper/RLS compatibility manifest already exist. |

No compliant baseline can be selected or implemented until one route is explicitly resolved.

## Conditional target architecture

If and only if a compliant data-free artifact is later approved and reviewed, the target is one
network-isolated, ephemeral PostgreSQL/Supabase-compatible container. It loads the frozen pre-migration
artifact once, applies only candidate migration `20261118170637_admin_entitlements_read_columns`, and
uses deterministic synthetic fixtures. It neither replays migration history nor connects to production.

Ownership boundaries are fixed:

- **Infra:** ephemeral runtime/isolation, pre-flight contract, TTL/teardown and sanitized evidence rules;
- **Platform:** schema/role/helper/RLS/ACL provenance, candidate migration and SQL/RLS proof assertions;
- **API:** isolated HTTP regression definitions after Platform proof;
- **Vault:** artifact hygiene acceptance, proof/teardown evidence review, migration-sequence/rollback
  review and later PR/merge recommendation.

## Required pre-flight and evidence

Before a later proof run, the baseline must fail closed unless it confirms: local/isolated non-production
target; approved artifact hash; zero data/secrets/connection strings/production identifiers; approved
candidate migration and commit; non-superuser proof role; and `rolbypassrls = false`.

Retained evidence after teardown is restricted to sanitized artifact/candidate identifiers, metadata
pass/fail results, SQLSTATE/ACL assertion status, HTTP-status summary if later run, and container/volume
destruction confirmation. No row dumps or raw configuration may be retained.

## Decision required

Founder must choose one next provenance action before any implementation:

1. **Path B first — recommended:** authorize a read-only Platform Lane provenance-evidence packet to
   establish whether an existing canonical data-free artifact/compatibility manifest already exists.
   It makes no source, database or production change.
2. **Path A:** separately authorize a carefully bounded one-time, read-only sanitized schema-only DDL
   capture design/execution process. This is not presently authorised and cannot be sent to Terminal
   until its exact controlled procedure has been approved.
3. **Hold:** leave the Platform candidate blocked and unmerged.

**INFRA DISPOSABLE BASELINE DESIGN COMPLETE — NO SOURCE, DATABASE, AWS, OR DEPLOYMENT CHANGE WAS MADE.**
