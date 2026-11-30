---
title: "Academy Decision Readiness — Identity and authority"
version: "0.1"
status: draft
---

# Identity and authority

**Purpose:** decision-preparation draft for DT-03, DT-04, DT-05; expands [[academy-tech-pmo-task-packs-index-v0.1|approved working task packs]] and does not itself decide the open matters. Sources: [[academy-tech-task-pack-identity-policy-v0.1]]; [[academy-authorization-architecture-v1.6]].

**Decision boundary.** Select identity proofing and sign-in/session approach, trusted context construction and role/delegation details without widening the approved authority matrix. Decide separately how the currently combined Founder/Super Admin identities are represented and how future separation is handled.

**Recommended evaluation design.** Compare a managed identity provider with a locally operated option against account recovery, tenant isolation, supported factor and session revocation, administrative break-glass, cost and portability. The API must derive authority from verified identity, policy, relationships, scope and skills, not client-supplied role labels. A template assignment records version, scope, assigning authority and time; reporting grants no automatic access to private communications.

**Required evidence before selection.** Recovery threat model, exception/delegation matrix, provider data flows and residency, deletion/export terms, verified session invalidation plan, and direct DB/worker enforcement strategy. Use synthetic negative cases for forged tenant context, stale session and manager access; until policy is available, protected operations fail closed. **Owner:** Founder approves authority/exception decisions; assistant prepares technical options. **Dependencies:** approved policy model before DT-03/04; provider contract and physical enforcement are separate decisions.

## Decision record to complete later

Record the exact question and scope, options and trade-offs, evidence/date, dependencies, recommendation, deciding authority and approval, affected vault sources, test implications and any controlled amendment. Until then the item remains open. Nothing here authorises development, testing, physical schema, infrastructure deployment or release.
