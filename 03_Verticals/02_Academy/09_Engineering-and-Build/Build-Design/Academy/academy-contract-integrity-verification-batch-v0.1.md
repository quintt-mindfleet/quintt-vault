---
title: "Academy — Contracts, Integrity and Verification Batch"
version: "0.1"
status: draft
---

# Contracts, integrity and verification — connected batch

Following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]], this batch develops eight interconnected design items. It is a **working draft**, not complete physical schema, runnable APIs, approved provider/package list, passed tests or permission to develop. Candidate cases are unexecuted; open business and technical choices remain open.

| # | Design item | Working detail |
|---|---|---|
| 1 | [[academy-build-api-operation-envelope-matrix-v0.1|API operations and envelopes]] | Trusted context, ten operation groups, safe outcomes and retries |
| 2 | [[academy-build-policy-resource-boundary-matrix-v0.1|Policy/resource boundary matrix]] | Scope, purpose and separately enforced DB, files, services and tools |
| 3 | [[academy-build-logical-record-integrity-map-v0.1|Logical record integrity map]] | Ownership, data relationships, constraints and unresolved record policies |
| 4 | [[academy-build-clock-and-credit-lifecycle-matrix-v0.1|Clock and credit lifecycle]] | Existing invitation, programme and FQP timing, removal bands and examples |
| 5 | [[academy-build-transaction-recovery-ledger-v0.1|Transaction and recovery ledger]] | Local vs external effects, races, uncertainty and safe retries |
| 6 | [[academy-build-event-disclosure-handoff-matrix-v0.1|Event and disclosure handoffs]] | Permitted recipients, accurate state and human routing |
| 7 | [[academy-build-cross-domain-verification-cases-v0.1|Cross-domain verification cases]] | 26 candidate negative, timing, concurrency and human-review checks |
| 8 | [[academy-build-shared-utilities-dependency-boundaries-v0.1|Shared utilities and dependency boundaries]] | Shared technical conventions without cross-domain authorisation bypass |

## Combined dependency trace

An API request to issue a sponsored invitation requires the role/policy matrix, organisation and entitlement checks, concurrency-safe local records, trustworthy issue/queue evidence, a dispatch intent and independent message delivery verification. Any timing and retry evidence must support the 168-hour rule without equating an intent with provider delivery. The test case must include the expiry boundary and acceptance/expiry race. Separately, a persona denied access requires distinct actor context, independent tool enforcement, minimal retained denial events and the Nex → Founder review path; correlation or an AI-generated explanation is not permission.

Outstanding pre-start FQP credit expiry, credit-use race and value, detailed retention, selected stack/models/providers, physical schema, task-level sequence and real runtime evidence remain open. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] and [[academy-tech-pmo-executive-dashboard-v0.1|dashboard]] track authoring independently of implementation and test execution. Founder-participatory frontend design and infrastructure selection follow the agreed planning process; no development has started.
