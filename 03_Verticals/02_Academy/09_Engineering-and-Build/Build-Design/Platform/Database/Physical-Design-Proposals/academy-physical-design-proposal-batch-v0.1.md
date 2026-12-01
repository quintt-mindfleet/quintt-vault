---
title: "Academy — PostgreSQL Physical Design Proposal Batch"
version: "0.1"
status: draft
---

# PostgreSQL physical design proposals — eight domains

Following [[academy-record-contract-batch-approval-v1.0|D-595]], these eight files translate approved working logical contracts into proposed entity groupings, semantic constraints, transactions and failure checks. They are **not** SQL migrations, a final schema, test execution, service selection or development authorisation. Single PostgreSQL with module ownership and restricted access is the approved direction; schema/role mechanics, RLS and database products/services remain unselected.

| Domain | Proposal |
|---|---|
| Identity and assignment | [[academy-physical-proposal-identity-v0.1|Entity and transaction proposal]] |
| Organisation, seats and invitations | [[academy-physical-proposal-organisation-v0.1|Entity and transaction proposal]] |
| Payments and reconciliation | [[academy-physical-proposal-payment-v0.1|Entity and transaction proposal]] |
| Programme starts and credits | [[academy-physical-proposal-entitlements-v0.1|Entity and transaction proposal]] |
| Curriculum and learning | [[academy-physical-proposal-content-v0.1|Entity and transaction proposal]] |
| Assessment, completion and credentials | [[academy-physical-proposal-assessment-v0.1|Entity and transaction proposal]] |
| Persona, support and audit | [[academy-physical-proposal-governance-v0.1|Entity and transaction proposal]] |
| Cross-domain transaction, event and access design | [[academy-physical-proposal-shared-v0.1|Entity and transaction proposal]] |

## Shared completion dependencies

Choose identifiers, exact data types/time precision, trusted context propagation, physical roles, transaction isolation and migration tooling after security, operational and compatible-technology review. Set retention and legal hold with qualified input. Unresolved commercial and identity exceptions remain unresolved; the proposed entities cannot settle them. Prove policy independently at API, direct database, worker, file, search and tool boundaries; no implementation or tests have been started. Map controlled requirements clause-by-clause before final detailed design submission. Frontend/onboarding and Founder approval of the completed Tech PMO still precede development in the separate chat; release remains separate.

**Further working detail:** [[academy-record-integrity-specifications-batch-v0.1|25 record integrity specifications]] are approved at working scope (D-631) and specify conditional facts, key semantics, access and race handling; these do not approve DDL, database technology or product tests.
