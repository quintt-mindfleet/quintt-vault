---
title: "BUILD-QA-G1-P3 — analytics gap source/owner disposition"
type: decision-packet
status: awaiting-founder-source-owner-decision
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
execution_owner: Founder decision
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P2-AURORA-HARDENING-REMEDIATION-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P3, analytics, source-owner, decision]
---

# BUILD-QA-G1-P3 — analytics gap source/owner disposition

## 1. Purpose and current boundary

P2 is now `PASS`; P3 remains `IMPLEMENTED_MAIN`, not `PASS`. The published Platform analytics
contract intentionally did not invent two required categories absent from the authoritative Platform
source:

1. Tutor-attributed usage and failure events; and
2. tenant-scoped commerce transition history.

The Founder selected the **map authoritative source and owner** path. This packet captures the
minimum authoritative decisions needed before any additional P3 implementation packet is drafted.
It is a decision/source-contract packet only: it does not access a live environment, inspect a
secret, query a database, deploy, migrate, or modify an Academy repository.

## 2. Required Founder source/owner decisions

For each category, the Founder must identify an authoritative, durable source and accountable owner.
A generic session/error log or current payment status is not an acceptable substitute.

| Required category | Existing P3 finding | Founder must decide |
|---|---|---|
| Tutor usage/failure | No Tutor-attributed event exists in current Platform source; generic sessions/system errors lack attribution | Owning repository/system, accountable owner, durable event/relation identity, tenant boundary, required aggregate fields, and whether the owner will create the source contract or emit events to an existing authoritative store |
| Commerce transition history | No tenant-scoped payment transition-history event exists in current Platform source; current status is not history | Owning repository/system, accountable owner, durable transition event/relation identity, tenant boundary, allowed aggregate fields, and authoritative transition lifecycle/retention posture |

## 3. Non-negotiable P3 data boundaries

A later implementation may expose aggregates only. Neither source definition nor read model may
select, retain, or expose learner answer bodies, answer keys, learner code, tokens, credentials,
raw email, or unnecessary direct learner identity fields.

Every authorized source must declare:

1. an immutable/append-only or otherwise auditable event identity and event time;
2. tenant ownership at write time and tenant-safe aggregation boundary;
3. a documented event taxonomy sufficient to distinguish Tutor usage from Tutor failure, and
   commerce initiation/state transitions/failures/refunds as applicable;
4. an accountable source owner and implementation repository;
5. permitted aggregate dimensions/measures and retention/erasure posture; and
6. a source-only validation path that never contacts production before a separate approved gate.

## 4. Prohibited shortcuts

Do not mark P3 `PASS`, infer either category from generic logs/current state, create synthetic
history, or use RDS, AWS, deployed Tutor/API runtime, cloud analytics, payment-provider consoles,
Supabase cloud, credentials, environment files, or learner/application data to answer this packet.

No implementation, migration, deployment, or live query follows from selecting an owner. A later
source-only implementation packet requires the completed decisions above and separately bounded
acceptance criteria.

## 5. Current disposition

```text
P2: PASS
P3: IMPLEMENTED_MAIN / SOURCE-OWNER DECISION ACTIVE
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder selected the P3 authoritative-source/owner mapping path after P2 production evidence passed. Packet records the two unresolved categories and required decision/evidence boundaries without source mutation or production access. |
