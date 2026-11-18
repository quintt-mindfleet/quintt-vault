---
title: "Academy Infra Disposable Baseline Readiness Audit"
type: infrastructure-readiness-audit
status: no-safe-baseline-identified-founder-governance-decision-required
captured_date: 2026-11-13
repository: academy-infra
branch: arena/c2adea6b-academy-infra
source_revision: c0a98f9793e2fc0ba6cb0cd290d18132feadb79d
scope: [non-production-baseline, postgresql, rls-proof, platform-migration, api-regression]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Academy-Admin-Entitlement-Compatibility-Approval-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, infrastructure, postgresql, test-baseline, rls, no-production]
---

# Academy Infra Disposable Baseline Readiness Audit

## Inspection boundary

The Arena 2 Infra Lane performed a read-only source audit at
`arena/c2adea6b-academy-infra`, revision `c0a98f9793e2fc0ba6cb0cd290d18132feadb79d`, with a clean
worktree. It inspected repository documentation, CI definitions, Compose/Docker layouts, environment
reference documentation, runbooks and placeholder test scaffolds. It made no source/Git change and ran
no AWS, psql, Docker, Compose, Terraform, dependency, test, external-network or deployment command.
No secret value, endpoint address, connection string, learner data or business data was inspected or
recorded.

## Determination

**NO SAFE DISPOSABLE BASELINE IDENTIFIED.**

No source-declared non-production, PostgreSQL-compatible disposable baseline exists in `academy-infra`
that can prove the Platform candidate under the real `authenticated` role, transaction claims,
helpers and entitlement RLS boundary without prohibited reset/replay/reconstruction or production
access.

| Candidate class | Determination | Reason |
|---|---|---|
| Production Supabase/RDS target and production configuration references | Does not qualify | Explicitly production, shared, externally connected and unsuitable for unmerged migration proof. |
| AWS Compose stack | Does not qualify | No PostgreSQL/Supabase service, no disposable lifecycle and source references production configuration boundary. |
| Metabase/Fly configuration | Does not qualify | H2 is not PostgreSQL/RLS compatible; its PostgreSQL data-source references are production-facing. |
| External `TEST_DATABASE_URL` / E2E variable references | Does not qualify | Infra contains no target, isolation, lifecycle, schema or role/RLS evidence. |
| Capacity/staging policy references | Does not qualify | Governance/load-test material only; no database baseline or SQL-role path. |
| Test/CI placeholders and image-build workflows | Does not qualify | No database engine, local Supabase config, CI Postgres job or teardown script. |
| Dedicated disposable PostgreSQL-compatible baseline | No candidate found | No source-declared baseline, provenance, lifecycle or compatibility path exists. |

## Impact on approved Platform candidate

The reported Platform migration commit `51115f8a` remains a source candidate only. It must not be
merged or released. The following remain unproven:

- actual `authenticated` column privilege behaviour;
- real transaction claims, helper and entitlement RLS behaviour;
- unchanged Ledger Health `COUNT(*) FILTER` aggregate;
- missing-access `42501` regression;
- tenant isolation/non-Admin denial; and
- API HTTP route behaviour.

No local or production test action is authorized to replace this proof.

## Founder governance decision required

Before a safe baseline can be designed, Founder must choose the governance boundary for a dedicated,
non-production, disposable PostgreSQL-compatible proof environment:

1. **Design authority:** whether Infra Lane may produce a no-code design for a dedicated isolated
   baseline only; this would not create infrastructure, modify source or access a service.
2. **Schema/state provenance:** approved source of a Platform-compatible schema/fixture baseline that
   preserves actual roles, claim helpers and RLS without empty-schema reconstruction, full historical
   migration replay, shared-development reset, production clone or production learner data.
3. **Ownership/lifecycle:** whether `academy-infra` or `academy-platform` owns any later implementation,
   pre-flight metadata validation, expiry/teardown and evidence record.

A direct creation/provisioning action is not approved by this audit.

## Next safe routing

If Founder approves design authority, relay a strictly no-code
`INFRA-DISPOSABLE-BASELINE-DESIGN-01` packet to the **Arena 2 Infra Lane**. The design must remain
non-production, no-secret, no-data, no-replay and no-implementation. Vault will then present a separate
implementation decision.

**INFRA READINESS AUDIT COMPLETE — NO SAFE BASELINE EXISTS; NO SOURCE, DATABASE, AWS, OR DEPLOYMENT
CHANGE WAS MADE.**
