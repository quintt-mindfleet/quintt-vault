---
title: "QA G1/P2 — FDE activity/evidence source-contract result"
type: result
status: source_contract_pass_production_evidence_blocked
version: v1.0
date: 2026-11-13
gate: G1
work_item: P2
repository: academy-platform
source_baseline: d94db1163126ba3264be053defe405b1e4b72519
execution_authority: Founder local terminal (read-only source inspection)
review_authority: Arena 1
production_authority: Founder local terminal only
classification: internal
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[BUILD-QA-G1-P2-ACTIVITY-EVIDENCE-CONTRACT-AUDIT-v1.0]]"
  - "[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
tags: [result, quintuple-academy, G1, P2, fde, activity-evidence, source-only]
---

# QA G1/P2 — FDE activity/evidence source-contract result

## Result

```text
P2_SOURCE_CONTRACT: PASS
P2_PRODUCTION_EVIDENCE: BLOCKED
G1: BLOCKED
```

The confirmed `academy-platform` GitHub `main` source baseline contains a bounded, durable,
data-only FDE activity-evidence contract. This source result does **not** establish that active
Aurora has applied the contract. P2 remains blocked for production evidence until the required
Founder local-terminal, read-only Aurora catalog and migration-ledger audit is recorded.

## Exact source and terminal preflight

| Datum | Evidence |
|---|---|
| Local Platform `HEAD` | `d94db1163126ba3264be053defe405b1e4b72519` |
| Direct GitHub `main` lookup | `d94db1163126ba3264be053defe405b1e4b72519` |
| Local branch | `main` |
| Worktree at preflight | clean |
| Preflight result | `QA_G1_P2_PREFLIGHT_PASS` |
| Execution method | Founder Mac terminal in the local `academy-platform` checkout; tracked-source inspection only |
| Database / runtime access | none |
| Source, migration, deployment, or environment change | none |

The local Platform checkout was fast-forwarded from `d2dec2a` to the direct GitHub-main result
above before this inspection. That fast-forward retrieved Platform PR #21 and its related FDE
hardening source; it did not apply any migration or alter a production environment.

## Source inventory

| Migration | SHA-256 | Relevant contract role |
|---|---|---|
| `supabase/migrations/0101_activity_submissions.sql` | `ac11c50efc973478964522fe9ef05a175ab827c960eb7bd5ea3f07882f7c654c` | Base activity-submission table, constraints, RLS policies, grants, and timestamp trigger |
| `supabase/migrations/20261116000000_harden_fde_activity_evidence.sql` | `e9a0605256513c5e3649c6ba195eae017545350159f267321b4009e6b3ab66b2` | Additive FDE-only durable identity, explicit evidence bound, validation, lifecycle sealing, and postconditions |

The first raw `rg` inventory falsely reported no hit because the repository ignores the migration
tree for that tool's default traversal. The corrected inspection used `git grep` over tracked
source and produced the inventory above. This was an inspection-instrument correction only; no
source absence or migration defect was inferred from the failed raw search.

## P2 source-contract matrix

| P2 question | Result | Source evidence |
|---|---|---|
| Atomic learner activity identity | **PASS** | Base migration has `UNIQUE (user_id, lesson_id, activity_key)`. The FDE hardening migration requires a deterministic `activity_id`, requires `activity_key = activity_id`, and adds a partial unique index on `(user_id, lesson_id, activity_id)` for non-null FDE identities. |
| Tenant and learner isolation | **PASS** | Base table has tenant/user/lesson foreign keys; RLS is enabled. Select, insert, and update policies bind to `current_tenant_id()` and `current_user_id()`. The FDE trigger further requires the submission tenant to equal the lesson module tenant. |
| Evidence is data, not execution | **PASS** | `answers` is JSONB. The FDE trigger validates structure, keys, values, identity, and lifecycle only; it does not compile, interpret, queue, shell out, or execute learner content. |
| Explicit submission state | **PASS** | Base `status` is constrained to `draft` or `submitted`, with a submitted-time invariant. The FDE trigger sets `submitted_at` from database time, keeps drafts unsubmitted, increments revision, and seals submitted FDE evidence against updates. |
| Bounded FDE payload | **PASS** | The FDE trigger rejects `answers::text` over `131072` bytes. |
| Durable FDE activity identity | **PASS** | Every FDE lesson's one activity is bound to `fde:<chapter_id>:activity:1`, derived from canonical chapter ID rather than title or display text. The migration verifies all 36 FDE activities before commit. |
| No answer-key or Tutor-corpus path added by this contract | **PASS** | The FDE migration does not insert into or otherwise write learner submissions to chunks, embeddings, or Tutor sources. Its postconditions assert the existing `chunks` row count is unchanged. The tracked ingestion pipeline reads Vault content into chunks; it does not read `activity_submissions` or accept learner submission data. |
| No server-side learner-code runner | **PASS** | The tracked deny-list found no learner code evaluator, compiler, Judge0, container runner, or shell execution of learner content. `scripts/e09-proof-payloads.ts` uses JavaScript regex `.exec(text)`. `pipeline/upsert.ts` uses a fixed `git rev-parse HEAD` subprocess solely to record a Vault commit in its ingestion manifest; it does not receive learner code. The pipeline is a privileged Vault/Tutor-content ingestion utility, not a learner submission path or learner-code runtime. |

## Runner-hit classification

| Source hit | Classification | P2 relevance |
|---|---|---|
| `scripts/e09-proof-payloads.ts` regex `.exec(text)` | Text parsing | Not process execution; no learner-code runtime |
| `pipeline/upsert.ts` import of `execSync` and fixed `git rev-parse HEAD` call | Vault ingestion provenance metadata | Fixed command, no learner input is used as a command; no connection or pipeline execution occurred in this inspection |
| `pipeline/upsert.ts` database/chunk and embedding functions | Privileged Tutor-content ingestion utility | Not an `activity_submissions` reader/writer and not a learner-code execution surface; it remains outside this P2 activity-evidence contract |

The source inspection encountered environment-variable names in the privileged ingestion utility but did
not open any environment file, retrieve any value, construct a connection, or make a runtime call.

## Production boundary and unchanged blocker

This result deliberately does **not** claim that migration `20261116000000` is present in live
Aurora, that its constraints/trigger/indexes exist there, or that active production RLS matches
source. It does not change P2's production state.

Before any production migration, deployment, or production-compatibility acceptance, the Founder
local terminal must run the separate safe read-only Aurora catalog and migration-ledger audit to
verify, at minimum:

1. whether migration `20261116000000` is present in the active ledger;
2. the live `activity_submissions` columns, constraints, indexes, trigger/function, RLS policies,
   grants, and lifecycle contract;
3. the live FDE activity IDs and the 36-lesson/12-module relationship; and
4. that no source-only conclusion is presented as live compatibility.

No migration execution, deployment, AWS/RDS mutation, secret retrieval, or learner-data inspection
is authorized by this source result.

## Next safe action

Author and execute a single Founder local-terminal, read-only Aurora P2 catalog/ledger audit packet
using an already authorized connection path without exposing a connection string, secret, token, or
learner/application data. Its result may establish P2 production evidence or record an explicit
blocker. No OpenCode implementation task exists unless that read-only audit proves source/live
divergence requiring a separately approved additive change.
