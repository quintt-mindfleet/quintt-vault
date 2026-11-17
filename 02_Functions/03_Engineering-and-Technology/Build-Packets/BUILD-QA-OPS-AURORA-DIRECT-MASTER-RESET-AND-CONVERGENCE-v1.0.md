---
title: "BUILD-QA-OPS — direct Aurora master reset and API/Tutor convergence"
type: build-packet
status: pass
version: v1.0
date: 2026-11-13
owner: Founder local terminal
review_owner: Arena 1
classification: restricted-ops
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[RESULTS-QA-OPS-AURORA-ROTATION-PREFLIGHT-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P2-LIVE-AURORA-CATALOG-AUDIT-v1.0]]"
tags: [build-packet, academy, aurora, master-password-reset, api, tutor, founder-only]
---

# BUILD-QA-OPS — direct Aurora master reset and API/Tutor convergence

> **Packet class: Founder-directed production credential recovery.** It records the Founder's
> direct instruction to reset the official Aurora master credential first and then manually
> converge API and Tutor. This is a new packet: the earlier value-free convergence preflight
> stopped and its approval remains expired.

## 1. Authorization and acknowledged order

On 2026-11-13, the Founder explicitly directed the following order: change the master database
password using a private manual prompt, then rotate API and Tutor using a private manual prompt.
The Founder holds the sole encrypted record of the candidate password.

The Founder acknowledges that database-dependent API/Tutor connections can experience a bounded
interruption between a successful Aurora reset and successful runtime convergence. No reset occurs
unless the Founder personally enters the candidate at the no-echo prompt; the value is never
provided to Arena.

## 2. Scope

This packet authorizes only:

1. a direct control-plane reset of `academy-prod`'s `academy_admin` master credential;
2. waiting for the Aurora cluster to become available again;
3. blind, manual API/Tutor convergence using the same Founder-entered candidate; and
4. secret-free verification, cleanup, then the separately approved P2 read-only audit.

It does not authorize password retrieval, old-password testing, secret/configuration-value display,
AWS topology/security changes, database schema/data change, application-code deployment, or an IAM
database-authentication redesign.

## 3. Password-handling controls

- The Founder must paste the previously saved 48-character alphanumeric candidate into a no-echo
  prompt only. The prompt is local to the Founder's terminal; no value is printed.
- The password must travel to the AWS CLI only as standard input to `--cli-input-json file:///dev/stdin`,
  never as a command argument, exported environment variable, shell-history entry, or temporary
  file.
- A command may report only the defined secret-free marker. Its variables are unset before it
  returns.
- The later service-convergence procedure must again request the password at a no-echo prompt;
  it must not transmit a local shell value to the host or print an old/new connection value.

## 4. Ordered execution and markers

| Stage | Action | Permitted result |
|---|---|---|
| 2A | Founder enters candidate at local no-echo prompt; AWS CLI submits the live master-password reset for `academy-prod` with immediate apply | `AURORA_MASTER_PASSWORD_RESET_ACCEPTED` or `AURORA_MASTER_PASSWORD_RESET_STOP` |
| 2B | Read-only status wait confirms the same cluster is available | `AURORA_MASTER_PASSWORD_AVAILABLE` or `AURORA_MASTER_PASSWORD_AVAILABILITY_STOP` |
| 2C | Founder enters the same candidate at a remote no-echo prompt; a reviewed blind rewrite converges API/Tutor and recreates each service | `AURORA_ROTATION_API_PASS` and `AURORA_ROTATION_TUTOR_PASS`, or `AURORA_ROTATION_SERVICE_STOP` |
| 2D | Private `psql` accepts the Founder-entered candidate; cleanup completes | `AURORA_ROTATION_PSQL_PASS` and `AURORA_ROTATION_CLEANUP_PASS`, or `AURORA_ROTATION_PSQL_STOP` / `AURORA_ROTATION_SERVICE_STOP` |

Each following stage is prohibited until the prior stage's `PASS` marker is recorded. A `STOP`
requires no retry, target substitution, secret inspection, or extra password reset without a fresh
Founder decision.

### 4.1 Stage 2A stop reconciliation

The Founder reported `AURORA_MASTER_PASSWORD_RESET_STOP` after entering the candidate at the local
no-echo prompt. This marker proves neither that the Aurora control plane accepted the reset nor
that it rejected it: the initial command intentionally suppressed command diagnostics and reported
only a safe marker. Do not re-enter the candidate or make any service change.

One immediate, read-only reconciliation is authorized: obtain only the official cluster lifecycle
state using `DescribeDBClusters`, with no password input, password test, environment/configuration
read, or mutation. It returns only one of:

```text
AURORA_MASTER_RESET_STATE_PENDING
AURORA_MASTER_RESET_STATE_AVAILABLE
AURORA_MASTER_RESET_STATE_STOP
```

`PENDING` or `AVAILABLE` does not prove the password changed. It only determines whether an
asynchronous Aurora control-plane operation is visibly in progress.

The Founder reported `AURORA_MASTER_RESET_STATE_AVAILABLE`. The cluster was not visibly
mid-operation, but reset acceptance remained unproven. The subsequent private `psql` proof returned
`AURORA_MASTER_PASSWORD_LOGIN_STOP`: PostgreSQL rejected the password that was entered at its
prompt. The result does not reveal or establish which value was entered, and no old/current
password must be supplied to reset an Aurora master credential.

The candidate was not proven active at that point, and API/Tutor convergence did not begin. The
Founder then directly operated the AWS RDS Console and reported that `academy-prod` was successfully
modified. The Founder retains sole knowledge of which password was entered. This Console operation
is the new reset attempt authorized by the Founder's direct console action; no old password was
requested or disclosed.

The console success notice establishes that the modification request was accepted, not that the new
password is active. The Founder then confirmed in the AWS RDS Console that both `academy-prod` and
its writer instance report `Available`. The Founder entered the Founder-held candidate at the
private `psql` prompt and reached an authenticated PostgreSQL prompt over TLS. No SQL was issued.
This proves the replacement master password is active. API/Tutor convergence was then attempted
with a blind helper, which returned `AURORA_ROTATION_SERVICE_STOP`. That aggregate marker does not
establish whether it stopped before configuration replacement, after replacement but before either
restart, after the API restart, or after the Tutor restart. Do not rerun the helper, enter the
candidate again, inspect configuration values, or perform an additional password reset.

The sole permitted immediate response is a no-password, no-value runtime proof: it may inspect
container health state and execute only a suppressed in-container `SELECT 1` using each service's
already-running configuration. The Founder ran that proof; API, Tutor, and aggregate markers all
returned `STOP`. It establishes neither the currently persisted configuration shape nor the image
reference form that stopped the first helper.

The value-free convergence diagnostic returned: API environment shape `STOP`; API container,
image-shape, and health `PASS`; Tutor environment shape, container, image-shape, and health all
`PASS`; aggregate `STOP`. This does not identify or reveal the API configuration value. It confirms
that the next question is limited to API's database-variable **classification**, not its value.

One final value-free API classification is permitted before a repair decision. It may return only
one marker describing whether exactly one `DATABASE_URL` uses the `postgres://academy_admin`,
`postgresql://academy_admin`, another non-disclosed form, is absent, or is ambiguous. The Founder
reported `AURORA_DIAG_API_URL_FORM_OTHER`. It establishes only that the one line is neither of the
two expected literal prefixes; it does not reveal a connection value or identify whether its
scheme, user component, password component, or quoting differs.

One final component classification is permitted before a repair decision. It may return only
scheme class, user class, password-component presence, and authority presence. The Founder reported
that scheme, user, password, and authority are all `ABSENT`. The API's one `DATABASE_URL` is
therefore not a parseable PostgreSQL URI; no value was disclosed. Tutor retains the expected
academy-admin PostgreSQL URI shape.

The Founder-directed repair is now authorized: use the existing Tutor URI only as a private
in-memory template, replace its password component with the Founder-held candidate, write that
complete updated URI to API's one `DATABASE_URL` and Tutor's one `DATABASE_URL`, then recreate and
prove API before Tutor. The endpoint/database/TLS components are preserved from Tutor and never
printed. Any precheck failure stops before the password prompt or write. Any post-write failure
stops with a component marker; no old-secret configuration restore is permitted.

The Founder entered the candidate at the repair's private prompt. It returned
`AURORA_ROTATION_API_PASS`, `AURORA_ROTATION_TUTOR_PASS`, and
`AURORA_TUTOR_TEMPLATE_REPAIR_PASS`. This proves each recreated container reached healthy state
and its in-container Node PostgreSQL client completed `SELECT 1` with the active configuration.
The helper erased itself and its password variable; no secret value was emitted. The Founder then
ran the password-free public-health check, which returned API, Tutor, and aggregate `PASS` markers.
Credential convergence is complete: the new master password is private to Founder custody, Aurora
login is proven, API/Tutor container database proofs and public health are proven, and no
old-secret configuration restore is permitted.

## 5. Gate boundary

A completed reset/convergence may restore access needed for P2, but is not P2 catalog/ledger
evidence. The disposition remains:

```text
P2_SOURCE_CONTRACT: PASS
P2_PRODUCTION_EVIDENCE: BLOCKED until the separate read-only audit passes
G1: BLOCKED
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Founder-directed direct master-password reset first, followed by manual API/Tutor convergence. Records no-echo/stdin-only custody and strict per-stage stop boundaries. |
| v1.0 | 2026-11-13 | Records the Stage 2A safe stop marker and permits only a password-free Aurora lifecycle-state reconciliation; reset acceptance remains unconfirmed. |
| v1.0 | 2026-11-13 | Records `AURORA_MASTER_RESET_STATE_AVAILABLE`; permits one private no-row `psql` candidate-login proof before any API/Tutor convergence. |
| v1.0 | 2026-11-13 | The private proof returned `AURORA_MASTER_PASSWORD_LOGIN_STOP`. Reset acceptance remains unconfirmed; no API/Tutor convergence is authorized, and a later reset requires fresh Founder authorization without an old-password request. |
| v1.0 | 2026-11-13 | Founder reported direct AWS RDS Console modification success. Await cluster `Available` status, then perform one private candidate-login proof before API/Tutor convergence. |
| v1.0 | 2026-11-13 | Founder confirmed both cluster and writer `Available` in RDS Console. A private candidate-login proof is now active; no API/Tutor convergence has occurred. |
| v1.0 | 2026-11-13 | Founder reached an authenticated TLS `psql` prompt using the Founder-held candidate. Master reset is proven active; API/Tutor convergence is authorized and pending. |
| v1.0 | 2026-11-13 | Blind API/Tutor helper returned `AURORA_ROTATION_SERVICE_STOP`. No helper retry is authorized; a no-password, no-value runtime proof must establish service state before a repair decision. |
| v1.0 | 2026-11-13 | API/Tutor/aggregate runtime proof markers returned `STOP`. A value-free convergence diagnostic is the only permitted next action before a repair decision. |
| v1.0 | 2026-11-13 | Value-free diagnostic found API environment-shape `STOP`, while container/image/health and Tutor environment-shape markers passed. One value-free API form classification is pending. |
| v1.0 | 2026-11-13 | API form classification returned `OTHER`, without a value disclosure. One value-free component classification is pending. |
| v1.0 | 2026-11-13 | API component classification reported no parseable URI components. Authorizes blind Tutor-template repair: preserve undisclosed endpoint/database/TLS components, replace candidate password, then recreate/prove API before Tutor. |
| v1.0 | 2026-11-13 | Tutor-template repair returned API/Tutor pass markers with healthy container plus in-container `SELECT 1` proof. Password-free public-health confirmation is pending. |
| v1.0 | 2026-11-13 | API/Tutor/aggregate public-health markers passed. Credential recovery and API/Tutor convergence are complete; P2 audit remains distinct and pending. |
