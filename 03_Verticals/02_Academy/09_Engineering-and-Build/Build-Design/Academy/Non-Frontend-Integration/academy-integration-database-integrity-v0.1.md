---
title: "Academy — Database ownership and transactional invariants"
version: "0.1"
status: draft
---

# Database ownership and transactional invariants

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Existing PMO items advanced:** BD-F01, BD-P02. Sources: [[academy-transaction-boundaries-batch-v0.1]]; [[academy-data-lifecycle-batch-v0.1]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Baseline:** one PostgreSQL database, module-owned records and restricted access; no schema-per-module or particular ORM is selected. Each domain declares its authoritative records and supported operations. Other modules consume authorised contracts rather than performing unrestricted writes. References to learner, organisation, version and originating evidence remain stable enough to reconstruct decisions; their physical type and deletion approach are not yet chosen.

**Invariants:** guard concurrent last-seat reservations and invitation acceptance against expiry/cancellation; prevent duplicate evidence/submission finalisation, duplicate credit consumption and repeated credential issuance; keep each credit's origin and expiry; preserve version-specific human decisions. Enforce the chosen invariants with database constraints and transaction isolation/locking appropriate to the eventual design, tested under concurrency; merely checking in application code before a write is insufficient. Do not assume that transactions span payment provider, storage or message delivery.

**Security and migrations:** trusted actor context must not be supplied directly by clients; privilege, pooled-connection reset, migration/owner roles, background workers and potential RLS bypass paths must be designed and verified independently. RLS is not selected or automatically effective for privileged paths. Migrations are versioned and reviewable; destructive or irreversible changes require approved recovery/rollback handling, not a promise that every migration can be reversed. Unexecuted: parallel last-seat, duplicate credit, tenant boundary through privileged role, pooled context leakage. Open: schema, isolation, identity propagation, RLS and migration tooling.

**Further working detail:** [[academy-data-change-migration-contracts-batch-v0.1|25 data change and migration contracts]] are approved at working scope (D-624) and detail safe version changes, domain mappings, reconciliation and recovery without assuming existing production or authorising implementation.
