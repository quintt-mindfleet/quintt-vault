---
title: "Academy Build Design — Shared utilities and dependency boundaries"
version: "0.1"
status: draft
---

# Shared utilities and dependency boundaries

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Purpose

The `packages/shared` grouping is for genuinely shared technical utilities, not a cross-domain data backdoor or a place to duplicate business rules. `packages/contracts` owns agreed interfaces. This file proposes responsibilities, **not selected libraries or package versions**. The Founder wants expected dependencies planned before development; build a verified manifest after choosing stack and interfaces, with rationale, version/support, licence, compatibility, supply-chain, privacy, cost and upgrade/rollback considerations. Unknown versions remain blank rather than invented.

| Capability | Candidate shared responsibility | Must not do |
|---|---|---|
| Correlation | Carry scoped trace identifiers across approved calls | Act as a credential or replace idempotency. |
| Idempotency conventions | Define key/fingerprint scoping interfaces used by owning operations | Blindly retry remote non-idempotent effects or expose old outcomes without current authority. |
| Time handling | Represent trusted instant and distinguish elapsed time and anniversary rules | Replace payment/acceptance/start evidence or decide unresolved expiry inclusivity. |
| Error vocabulary | Map safe generic failure categories without revealing protected data | Hide actual persona denial or equate unavailable check to authorisation. |
| Configuration and secret references | Validate configuration structure and references | Store credential values in Git, logs, test fixtures or documents. |
| Input and output validation | Enforce operation shape at boundary | Turn client-supplied role, actor, tenant or programme into trusted authority. |
| Observability conventions | Connect minimised event metadata to approved trace | Automatically store whole chats or let ordinary actors delete audit evidence. |

Business rules (credit bands, programme gates, access decisions, review outcomes) remain in owning domains and approved policy. Candidate dependencies such as database access, API, jobs, object storage, model/embedding and UI tooling need independently assessed choices; do not assume pgvector, an AI vendor, a runtime or infra tool is approved. Tests should show no module can bypass independent enforcement through a shared helper. All tests unexecuted.
