---
title: "BUILD-QA-G1-P3 — analytics gap source/owner disposition"
type: decision-packet
status: pass
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
execution_owner: Founder decision
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-AUDITED-ANALYTICS-SOURCE-CHANGE-v1.0]]"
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

The Founder selected the **map authoritative source and owner** path and directed Arena to check
and validate candidate sources before requesting a decision. This packet therefore starts with
narrow, tracked-source-only discovery. It does not access a live environment, inspect a secret,
query a database, deploy, migrate, or modify an Academy repository.

## 2. Candidate-source evidence required before a decision

For each category, discovery must identify a candidate durable source and its repository/system
owner—or establish that no such candidate is present. A generic session/error log or current payment
status is not an acceptable substitute.

| Required category | Existing P3 finding | Candidate evidence required |
|---|---|---|
| Tutor usage/failure | No Tutor-attributed event exists in current Platform source; generic sessions/system errors lack attribution | Candidate tracked source file(s) defining an attributed usage/failure event or durable event store; repository/system boundary; tenant boundary evidence; and source-owner clues. |
| Commerce transition history | No tenant-scoped payment transition-history event exists in current Platform source; current status is not history | Candidate tracked source file(s) defining payment/webhook/commerce transition events or a durable history relation; repository/system boundary; tenant boundary evidence; and source-owner clues. |

### S1 — narrow tracked-source candidate discovery (authorized, no mutation)

**Machine / terminal:** Founder Mac, a new Terminal window. No authenticated `psql`, AWS, or
service terminal is used.

**Purpose:** list only candidate tracked source **filenames** in `academy-tutor` and `academy-api`.
The commands do not print source lines, configuration, environment values, secrets, learner data, or
runtime output. They do not alter either repository.

```zsh
tutor_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-tutor'
api_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'

if [ -d "$tutor_root/.git" ]; then
  cd "$tutor_root"
  tutor_status="$(git status --porcelain 2>/dev/null)"
  printf '%s\n' 'P3_TUTOR_SOURCE_HEAD_BEGIN'
  git rev-parse HEAD
  printf '%s\n' "$tutor_status"
  if [ -z "$tutor_status" ]; then
    git grep -l -i -E 'analytics|telemetry|usage|failure|event|audit|tenant' -- '*.ts' '*.tsx' '*.js' '*.mjs' '*.py' '*.sql' '*.md' 2>/dev/null | sed -n '1,160p'
    printf '%s\n' 'P3_TUTOR_SOURCE_CANDIDATE_FILES_END'
  else
    printf '%s\n' 'P3_TUTOR_SOURCE_CANDIDATE_STOP'
  fi
else
  printf '%s\n' 'P3_TUTOR_SOURCE_CANDIDATE_STOP'
fi

if [ -d "$api_root/.git" ]; then
  cd "$api_root"
  api_status="$(git status --porcelain 2>/dev/null)"
  printf '%s\n' 'P3_API_SOURCE_HEAD_BEGIN'
  git rev-parse HEAD
  printf '%s\n' "$api_status"
  if [ -z "$api_status" ]; then
    git grep -l -i -E 'payment|commerce|stripe|webhook|transition|history|event|tutor|analytics|tenant' -- '*.ts' '*.tsx' '*.js' '*.mjs' '*.py' '*.sql' '*.md' 2>/dev/null | sed -n '1,200p'
    printf '%s\n' 'P3_API_SOURCE_CANDIDATE_FILES_END'
  else
    printf '%s\n' 'P3_API_SOURCE_CANDIDATE_STOP'
  fi
else
  printf '%s\n' 'P3_API_SOURCE_CANDIDATE_STOP'
fi

unset tutor_root api_root tutor_status api_status
```

**Expected:** two source heads/statuses and candidate file paths only. **Stop:** if either local
repository is unavailable, dirty, or the candidate list is empty, return the safe marker/head/status
and filenames only; do not search configuration, environment, secrets, cloud systems, or a database.
After S1, Arena narrows any candidate to exact tracked source context and validates whether it meets
the P3 event/history boundary before requesting any authoritative disposition.

### S1 outcome and S2 narrow tracked-context validation (authorized, no mutation)

S1 passed. The clean Tutor checkout is at `a62a033060961e235f5b24bd19476ca0db684674`; the clean
API checkout is at `6c84d444211e07495154bc76d26aa6f3c3f73d41`. Candidate filenames establish:

- Tutor has controller, audit-pipeline, and typed-contract candidates, but filenames alone do not
  prove a tenant-attributed durable usage/failure event.
- API has payment, generic events, system-error, and metrics candidates. A payment/webhook filename
  does not prove durable tenant-scoped transition history; a system-error filename does not prove
  Tutor attribution.

S2 reads only narrow contexts in selected tracked source files. It deliberately excludes
configuration, webhook/payment-provider integration, environment, and credential-bearing files.

**Machine / terminal:** Founder Mac, same source-only terminal. Both checkouts must remain clean at
the S1 heads.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-tutor'
if [ "$(git rev-parse HEAD 2>/dev/null)" = 'a62a033060961e235f5b24bd19476ca0db684674' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 3 -E 'audit|usage|failure|event|tenant|session|error' -- \
    src/api/tutor.controller.ts \
    src/pipeline/audit.service.ts \
    src/types/contracts.ts 2>/dev/null | sed -n '1,260p'
  printf '%s\n' 'P3_TUTOR_SOURCE_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_TUTOR_SOURCE_CONTEXT_STOP'
fi

cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '6c84d444211e07495154bc76d26aa6f3c3f73d41' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 3 -E 'payment|transition|history|status|event|tenant|tutor|failure|error' -- \
    src/repositories/PaymentRepository.ts \
    src/repositories/SystemErrorRepository.ts \
    src/routes/events.ts \
    src/metrics/metrics.ts \
    src/types/contracts.ts 2>/dev/null | sed -n '1,360p'
  printf '%s\n' 'P3_API_SOURCE_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_SOURCE_CONTEXT_STOP'
fi
```

**Expected:** source context only and both `*_CONTEXT_CAPTURED` markers. **Stop:** any stop marker
or source contradiction ends S2; do not widen the search to configuration, provider/webhook code,
cloud systems, logs, production, or a database. Arena will classify only the displayed contract and
repository evidence before determining whether a durable source owner can be validated.

### S2 outcome and S3 route/persistence filename discovery (authorized, no mutation)

S2 produced the following bounded source evidence:

- Tutor derives a tenant ID from its verified JWT and emits answer/abstain/error decisions with an
  `audit_ref`, but its controller explicitly says durable audit is handled upstream by the relay.
  Its `AuditClient` posts a governance payload to the API `/v1/tutor/audit` path; the displayed
  payload does not itself establish durable tenant attribution or the receiving persistence route.
- API defines a tenant-scoped `auditEventSchema`, relay/audit metrics, and a generic
  `system_errors` repository. Metrics are process counters and generic system errors lack Tutor
  attribution, so neither is yet a P3 durable Tutor usage/failure source.
- API `PaymentRepository` appends tenant-scoped `pending` and `succeeded` payment rows and writes a
  `PAYMENT_VERIFIED` audit record. This is a credible commerce-history candidate, but source context
  has not yet established the complete receiving route/event taxonomy or whether all relevant
  transition states are durably represented.
- The generic `/events` route records gamification events only and is not evidence of Tutor or
  commerce-transition history.

S3 lists filenames only for the API receiving route/persistence path and all direct audit/payment
call sites. It does not display source lines, configuration, provider/webhook logic, environment,
credentials, learner data, or runtime information.

**Machine / terminal:** Founder Mac, same clean source-only terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-tutor'
if [ "$(git rev-parse HEAD 2>/dev/null)" = 'a62a033060961e235f5b24bd19476ca0db684674' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -l -i -E 'AuditClient|recordTurn|/v1/tutor/audit|audit_ref' -- \
    src/api src/pipeline src/types 2>/dev/null | sed -n '1,120p'
  printf '%s\n' 'P3_TUTOR_AUDIT_PATH_FILES_CAPTURED'
else
  printf '%s\n' 'P3_TUTOR_AUDIT_PATH_FILES_STOP'
fi

cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '6c84d444211e07495154bc76d26aa6f3c3f73d41' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -l -i -E 'auditEventSchema|tutor/audit|audit_log|PAYMENT_VERIFIED|INSERT INTO payments' -- \
    src/routes src/repositories src/services src/types 2>/dev/null | sed -n '1,160p'
  printf '%s\n' 'P3_API_AUDIT_PAYMENT_PATH_FILES_CAPTURED'
else
  printf '%s\n' 'P3_API_AUDIT_PAYMENT_PATH_FILES_STOP'
fi
```

**Expected:** filename lists and both `*_FILES_CAPTURED` markers. **Stop:** on a stop marker or no
API matching files, return the safe source-only output; do not open provider/webhook/configuration
files or infer a durable source. After S3, Arena will read only the exact candidate route/repository
contexts required to prove or reject each P3 category.

### S3 outcome and S4 exact route/repository context validation (authorized, no mutation)

S3 found these direct tracked candidates:

- Tutor: `tutor.controller`, its test, `audit.service`, its test, and typed contracts.
- API: `AuditRepository`, `PaymentRepository`, admin audit/payment routes, and typed contracts.

This narrows the potential durable sources to API audit/payment persistence. It does **not** prove
that Tutor's `/v1/tutor/audit` call is routed/persisted, that every Tutor outcome is recorded, or
that API payment records cover an authoritative transition taxonomy. S4 therefore reads only the
specific audit/payment contract and repository/admin-route contexts required to establish or reject
those assertions. Provider/webhook, configuration, environment, service integration, and runtime
code remain excluded.

**Machine / terminal:** Founder Mac, same clean source-only terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-tutor'
if [ "$(git rev-parse HEAD 2>/dev/null)" = 'a62a033060961e235f5b24bd19476ca0db684674' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 4 -E 'AuditClient|recordTurn|AuditPayload|audit_ref|/v1/tutor/audit' -- \
    src/api/tutor.controller.ts \
    src/pipeline/audit.service.ts \
    src/types/contracts.ts 2>/dev/null | sed -n '1,300p'
  printf '%s\n' 'P3_TUTOR_AUDIT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_TUTOR_AUDIT_CONTEXT_STOP'
fi

cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '6c84d444211e07495154bc76d26aa6f3c3f73d41' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 4 -E 'AuditRepository|audit_log|PAYMENT_VERIFIED|appendPayment|verifyPayment|tenantId|transition|status' -- \
    src/repositories/AuditRepository.ts \
    src/repositories/PaymentRepository.ts \
    src/routes/admin/audit.ts \
    src/routes/admin/payments.ts \
    src/types/contracts.ts 2>/dev/null | sed -n '1,460p'
  printf '%s\n' 'P3_API_AUDIT_PAYMENT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_AUDIT_PAYMENT_CONTEXT_STOP'
fi
```

**Expected:** selected source context and both `*_CONTEXT_CAPTURED` markers. **Stop:** if no
receiving Tutor route/persistence or no tenant-scoped payment/audit evidence appears, record that
source-only result; do not infer a source, inspect excluded files, query a database, or modify code.
Arena will classify the evidence and either map a validated owner or record the remaining gap.

### S4 outcome and S5 relay/taxonomy validation (authorized, no mutation)

S4 establishes:

- Tutor emits `audit_ref` values and declares a governance `AuditClient`, but the displayed
  controller does not show a `recordTurn` call. Its `AuditPayload` lacks tenant identity and its
  target API path has not yet been tied to a receiving route.
- API `AuditRepository` can atomically append tenant-scoped immutable audit records, and admin audit
  reads are tenant-scoped. This is a durable persistence primitive but is not by itself proof that
  Tutor turns/failures reach it.
- API `PaymentRepository` appends tenant-scoped `pending` then `succeeded` payment rows and records
  `PAYMENT_VERIFIED` atomically with activation. This proves a bounded payment history candidate;
  it does not yet prove coverage for every transition needed by P3 (for example failure, reversal,
  refund, or cancellation if applicable).

S1 previously identified `src/routes/relay.ts` as a candidate, but S2/S4 did not inspect it. S5
corrects that omission by inspecting only the relay's audit binding and application route mount,
while separately listing any additional tracked payment transition taxonomy files by filename. It
does not inspect provider/webhook/configuration/environment code or run anything.

**Machine / terminal:** Founder Mac, same clean source-only terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-tutor'
if [ "$(git rev-parse HEAD 2>/dev/null)" = 'a62a033060961e235f5b24bd19476ca0db684674' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 3 -E 'new AuditClient|\.recordTurn\(' -- \
    src/api/tutor.controller.ts \
    src/pipeline/audit.service.ts 2>/dev/null | sed -n '1,160p'
  printf '%s\n' 'P3_TUTOR_AUDIT_CALLSITE_CAPTURED'
else
  printf '%s\n' 'P3_TUTOR_AUDIT_CALLSITE_STOP'
fi

cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '6c84d444211e07495154bc76d26aa6f3c3f73d41' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 4 -E 'auditRepository|appendAuditLog|TUTOR_RELAY|audit|tenant|decision|failure|tutor' -- \
    src/routes/relay.ts \
    src/app.ts \
    src/types/contracts.ts 2>/dev/null | sed -n '1,360p'
  printf '%s\n' 'P3_API_RELAY_AUDIT_CONTEXT_CAPTURED'

  git grep -l -i -E 'PAYMENT_[A-Z_]+|failed|refunded|refund|cancelled|canceled|chargeback' -- \
    src/repositories/PaymentRepository.ts \
    src/routes/admin/payments.ts \
    src/routes/payments.ts \
    src/services 2>/dev/null | sed -n '1,160p'
  printf '%s\n' 'P3_API_PAYMENT_TAXONOMY_FILES_CAPTURED'
else
  printf '%s\n' 'P3_API_RELAY_AUDIT_CONTEXT_STOP'
  printf '%s\n' 'P3_API_PAYMENT_TAXONOMY_FILES_STOP'
fi
```

**Expected:** both Tutor/API audit markers and a payment-taxonomy filename list. **Stop:** if the
relay has no tenant-scoped immutable audit bind, or no additional taxonomy source is found, record
that evidence; do not infer missing events, inspect provider/webhook/configuration code, access a
runtime, or modify source. Arena will classify whether API is an authoritative source for either
category and state any remaining implementation boundary.

### S5 outcome and S6 Platform contract alignment (authorized, source-only)

S5 validates Academy API as the source-system candidate for both P3 categories:

- `POST /v1/tutor/relay` is tenant-authenticated/RLS-scoped, passes tenant context to Tutor, and
  persists an immutable tenant-scoped `audit_log` record with action `TUTOR_RELAY`, decision,
  turn/session identifiers, hashed query reference, latency, and abstention/error information before
  returning a normal Tutor response. It separately records the recognized `tutor_unavailable` 503
  as `decision: error`. This is a valid durable source for audited Tutor usage and recognized
  unavailable failures.
- The same source reveals a remaining failure boundary: generic upstream errors return before the
  normal audit write. That un-audited class cannot be claimed as covered until a future bounded API
  source change defines/persists it.
- `PaymentRepository` appends tenant-scoped `pending` and `succeeded` payment ledger rows and
  atomically writes `PAYMENT_VERIFIED`; the admin verification route uses the same transaction. This
  is a valid durable source for the currently represented payment transitions. S5 did not discover
  an additional payment-transition taxonomy in the selected source scope, so unavailable states
  such as refunds/chargebacks may not be inferred.

Before accepting the mapping, check that Platform's already-merged aggregate contract can bind these
shared durable relations without exposing prohibited fields, and identify the exact source-only
contract delta needed for the explicitly remaining Tutor generic-upstream-error boundary. This reads
only the known static analytics contract files in the clean published Platform checkout.

**Machine / terminal:** Founder Mac, same source-only terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '33794c9f3984236b8e6b2ce75f5634ac81bfd44f' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  git grep -n -i -C 4 -E 'audit_log|payments|tutor|relay|commerce|transition|status|tenant' -- \
    contracts/analytics/read-models.mjs \
    contracts/analytics/read-models.test.mjs \
    contracts/analytics/README.md 2>/dev/null | sed -n '1,420p'
  printf '%s\n' 'P3_PLATFORM_ANALYTICS_CONTRACT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_PLATFORM_ANALYTICS_CONTRACT_CONTEXT_STOP'
fi
```

**Expected:** static contract/test/documentation context and the capture marker. **Stop:** on a
stop marker or if no tenant-safe aggregate path exists, do not alter source, open a database, access
API/Tutor runtime/configuration, or infer a contract. Arena will record only the measured alignment
and bounded source-change need, if any.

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
P3: IMPLEMENTED_MAIN / SOURCE-OWNER MAPPING PASS / SOURCE-ONLY CHANGE PREFLIGHT READY
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder selected the P3 authoritative-source/owner mapping path after P2 production evidence passed. Packet records the two unresolved categories and required decision/evidence boundaries without source mutation or production access. |
| v1.0 | 2026-11-13 | Founder directed Arena to check and validate before requesting an owner decision. S1 is constrained to filename-only, tracked-source candidate discovery in the two potential source-owner repositories; it has no production, secret, configuration, or source-mutation access. |
| v1.0 | 2026-11-13 | S1 passed clean at Tutor `a62a033` and API `6c84d444`; filename candidates do not yet prove either required durable source. S2 is limited to selected tracked controller/audit/contracts and payment/events/error/metrics/contracts contexts, expressly excluding configuration and provider/webhook code. |
| v1.0 | 2026-11-13 | S2 proves a potential Tutor audit handoff from Tutor to an API path and a credible tenant-scoped payment/audit persistence candidate in API, but neither is accepted as authoritative yet. S3 is filename-only discovery for exact audit route/persistence and payment call sites; metrics, generic errors, and gamification events are excluded as non-evidence. |
| v1.0 | 2026-11-13 | S3 located the exact Tutor audit service/controller/contracts and API audit/payment repositories/admin routes/contracts. S4 limits inspection to those selected contexts to prove or reject actual receiving persistence, tenant attribution, and payment transition coverage—without opening provider/webhook or configuration code. |
| v1.0 | 2026-11-13 | S4 establishes a tenant-scoped immutable API audit primitive and a bounded pending/succeeded/verified payment history candidate, but not a durable Tutor call path or complete commerce taxonomy. S5 corrects the earlier omission of the known API relay route and performs filename-only discovery for other payment transitions. |
| v1.0 | 2026-11-13 | S5 validates Academy API relay/audit persistence as the durable source for audited Tutor usage and recognized unavailable failures, and API payment/audit persistence for currently represented payment transitions. Generic upstream Tutor errors remain un-audited and no additional payment taxonomy was found. S6 checks the Platform static aggregate contract before any source-change plan. |
| v1.0 | 2026-11-13 | S6 passed: Platform contract is tenant-safe/aggregate-only but can only count total audit rows and payment current states, so it cannot safely derive Tutor outcomes from payload or commerce history from state. Source-owner mapping is `PASS`; a bounded action-coded API/Platform source-change preflight is ready. |
