---
title: "Academy Build Design — PostgreSQL ownership and enforcement"
version: "0.1"
status: draft
---

# PostgreSQL ownership and enforcement

> **Working draft, not approved design or implementation.** This expands the D-557 working-design cohort and prior approved requirements. It does not authorise code, services, database changes, test execution, production data or release. All candidate tests are unexecuted.

## Scope and authority

The Founder selected one initial PostgreSQL database with clear logical ownership; this is not executable DDL, final table design or approval of an AWS database service. Existing [[academy-postgresql-enforcement-policy-design-v1.2|PostgreSQL enforcement design]] and [[academy-developer-design-shared-conventions-v1.1|developer conventions]] remain inputs. Data held in PostgreSQL must have applicable policy enforced there, with independently verified API, file, service and tool controls. Database owner, superuser, BYPASSRLS, security-definer functions, migrations, background jobs and operational paths require explicit least-privilege handling and verification; do not trust user-set session variables or assume connection pools reset themselves.

## Logical data ownership

| Owning area | Candidate facts | Restriction / dependency |
|---|---|---|
| Auth / Organisations | Human and service identity, account relationship, delegated membership, organisation/seat/invitation | No role or org membership alone grants access to every row; personal and sponsored histories remain separate. |
| Entitlements / Payments | Verified purchase evidence, programme clock, allocation, programme-specific removal/credit | Payment is not access; exact expiry, weights, partial credits and concurrent consumption require controlled evidence. |
| Curriculum / Learning | Reviewed lesson version, publication state, activity/progress, separately controlled asset references | Authoritative curriculum in DB; source version and protected corpus access are independent; no unrestricted read via a vector or object key. |
| Assessment / Qualifications | Evidence metadata, independent human outcome, certificate/qualification state | Restrict review, evidence and sponsor disclosure; preserve version/correction history. |
| Persona / Governance / Support | Scoped task and decision evidence, trace, support case | Minimise sensitive data; no ordinary audit deletion; separate lawful disposal and correction. |
| Cross-cutting proposed records | Actor identity, object reference, operation receipt, dispatch intent | Conceptual only; separately protect each, bind actual scope, do not expose secrets or grant access by possession. |

## Constraints and safe concurrency

Propose unique identities under correct scopes, foreign keys and guarded state transitions; verify composite tenant/account references and use suitable locking/conditional changes for last seat, invitation expiry versus acceptance and credit consumption. Avoid floats for money/weighted ratios; exact numeric scale and legal financial terms remain open. Bind migrations to reviewed schema/policy change and safe rollback; a restore and policy test are separate from a successful migration. Use synthetic development data. Retention and lawful disposal remain to be decided; append-only audit is not indefinite retention.

## Verification and unresolved design

Candidate negative tests include direct SQL as application/service/worker roles, cross-org reads and writes, forged context, pool leakage, migration/admin bypass, content/files, duplicate actions, invitation and credit races, and rollback/restore. Unexecuted. Exact physical schema, policies, role model, context propagation, pgvector, encryption, backup, database service and package versions remain open.
