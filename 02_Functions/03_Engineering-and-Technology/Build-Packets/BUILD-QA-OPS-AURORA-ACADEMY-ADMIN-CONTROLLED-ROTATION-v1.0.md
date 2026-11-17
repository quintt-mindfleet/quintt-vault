---
title: "BUILD-QA-OPS — Aurora academy_admin controlled credential rotation"
type: build-packet
status: blocked-convergence-preflight-stop
version: v1.0
date: 2026-11-13
owner: Founder local terminal and AWS Console
review_owner: Arena 1
classification: restricted-ops
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[RESULTS-QA-G1-P2-LIVE-AURORA-PREFLIGHT-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P2-LIVE-AURORA-CATALOG-AUDIT-v1.0]]"
tags: [build-packet, academy, aurora, credential-rotation, founder-only, controlled-change]
---

# BUILD-QA-OPS — Aurora `academy_admin` controlled credential rotation

> **Packet class: Founder-controlled production credential change.** This packet is intentionally
> inactive until the Founder supplies contemporaneous approval of this exact packet name. It does
> not contain, request, derive, retrieve, print, record, or transmit any secret value.

## 1. Approval and custody boundary

The Founder has confirmed privately that a newly generated candidate password was copied locally
and saved in the Founder's encrypted record. That confirmation is **not** the password and does
not prove an Aurora change has occurred.

Before any production operation begins, the Founder must reply exactly:

```text
APPROVE BUILD-QA-OPS-AURORA-ACADEMY-ADMIN-CONTROLLED-ROTATION-v1.0
```

This approval authorizes only the bounded sequence in §4. It expires if the sequence is stopped,
the target cannot be verified, a preflight fails, or the Founder withdraws approval. A later retry
requires a fresh explicit approval.

### Approval record

- **2026-11-13:** Founder supplied the exact approval phrase for this packet in the Arena control
  conversation. Stage 1A returned `AURORA_ROTATION_TARGET_PASS`: the Founder-local, read-only AWS
  control-plane check confirmed the intended `academy-prod` target was available with the expected
  master username. Stage 1B then returned `AURORA_ROTATION_CONVERGENCE_STOP`. The deliberately
  value-free preflight marker does not identify which protected local/host/service invariant failed,
  and no secret-bearing diagnostic is authorized by this packet. The approval is therefore expired;
  a later retry or diagnostic requires a new, explicitly approved named packet. No AWS/Aurora
  mutation, service configuration rewrite, restart, migration, deployment, or database query
  occurred under this approval.

The Founder keeps exclusive custody of the candidate password throughout the operation. It is
entered only into the authorized AWS Console password fields and private, no-echo local/remote
prompts. It must never be pasted into chat, a Vault document, source control, command arguments,
process environment, terminal history, a temporary file, or an unencrypted local note.

## 2. Objective and non-objectives

### Objective

Restore controlled authentication to the official Academy Aurora master role and converge the
approved API and Tutor database connection configuration to the Founder-held replacement
credential. Then obtain an authenticated private `psql` session needed to run the already-approved,
read-only P2 catalog/ledger audit.

### Explicit non-objectives

This packet does **not** authorize:

- retrieval, recovery, display, or comparison of any current/old password;
- reading secret values from containers, environment files, local configuration, or cloud secret
  stores;
- an Aurora migration, schema DDL/DML, deployment of new application code, RDS topology/security
  changes, or an IAM-authentication redesign;
- a claim that P2, G1, production compatibility, or any application gate has passed; or
- an API/Tutor configuration rewrite until the Founder verifies the live target and the safe
  service-convergence preflight passes.

The future-dated/historical rotation runbook is not evidence of current credentials and is not an
execution authority for this packet.

## 3. Required safe preflight evidence

Before the Aurora reset, the Founder must collect the following **secret-free, display-minimized**
evidence from their local machine and production operator access:

1. The authenticated AWS Console identifies the intended official Aurora cluster as
   `academy-prod`, reports it as available, and identifies `academy_admin` as the master username.
   If any value differs, stop without changing it.
2. The Founder confirms the encrypted password-manager entry is present and can be pasted locally;
   no password value, length, hash, or screenshot is returned to Arena.
3. The existing private route/SSH access is available to the Founder, and an API/Tutor convergence
   preflight confirms only that the approved services and their configured database-variable
   **names** can be addressed. It must not print database URLs, values, file content, container
   environment values, or any other secret.
4. The Founder has a service rollback procedure that restores only the previous application image
   or service process; it must not restore a configuration copy containing an old database
   credential.

The staged preflight returns only the following secret-free markers to Arena:

```text
Stage 1A: AURORA_ROTATION_TARGET_PASS or AURORA_ROTATION_TARGET_STOP
Stage 1B: AURORA_ROTATION_SERVICE_ROUTE_PASS or AURORA_ROTATION_CONVERGENCE_STOP
After both stages pass: AURORA_ROTATION_PREFLIGHT_PASS
```

Any `STOP` means no Aurora password entry, reset, runtime rewrite, restart, migration, or
deployment may occur. Arena will issue no workaround that retrieves or exposes a secret.

## 4. Authorized sequence after preflight pass

The detailed no-secret Founder-terminal instructions are issued one stage at a time only after the
packet receives exact approval and the prior stage reports `PASS`.

1. **Target confirmation:** Founder alone confirms the official production cluster/master-role
   identity in the AWS Console. A mismatch is a stop, not a substitution opportunity.
2. **Aurora control-plane reset:** Founder pastes the candidate password directly from the encrypted
   password manager into the AWS Console's master-password/reset fields, selects immediate
   application only if the Console offers that explicit choice, and waits for the cluster to return
   to available. No value is given to Arena or entered in a command line.
3. **Blind service convergence:** Founder enters the same candidate only at a private no-echo
   prompt in a reviewed, local/remote procedure. That procedure may update the approved API and
   Tutor configuration only by blind replacement of the database password component; it may not
   print, export, back up, or otherwise disclose either old or new credential. It must render/check
   configuration without emitting values, recreate API and Tutor one at a time, and preserve an
   image-only rollback route.
4. **Verification:** Founder verifies only secret-free outcomes: authenticated `psql` through the
   private route, API health, Tutor health, and one container-local database `SELECT 1` proof for
   each re-created dependent service. No query result may include learner/application rows.
5. **Cleanup:** Founder clears the clipboard, removes any non-secret helper/override artifacts,
   confirms no temporary file ever held a password, and retains the password-manager record as the
   sole durable credential record. Old credential configuration backups must not be used as
   rollback material.
6. **Result:** Arena records only stage markers, timestamps, application image identifiers, and
   redacted health outcomes. The next permitted P2 action is the separate read-only catalog/ledger
   audit packet.

## 5. Mandatory stop and recovery rules

Stop immediately and report a secret-free marker if any condition below occurs:

| Condition | Required marker | Allowed response |
|---|---|---|
| AWS target/name/status mismatch or unavailable cluster | `AURORA_ROTATION_TARGET_STOP` | No reset; investigate target identity only. |
| Candidate password cannot be privately pasted from encrypted custody | `AURORA_ROTATION_CUSTODY_STOP` | No reset; recreate a locally held candidate outside chat. |
| Service convergence preflight cannot prove a value-free update route | `AURORA_ROTATION_CONVERGENCE_STOP` | No reset; design a new value-free procedure. |
| Aurora control-plane reset fails or does not return to available | `AURORA_ROTATION_AWS_STOP` | Do not retry/change targets; retain candidate locally and assess AWS status. |
| API/Tutor configuration update, restart, health, or private database proof fails | `AURORA_ROTATION_SERVICE_STOP` | Stop; use only the approved image/process rollback, never an old-secret configuration restore. |
| Private `psql` rejects the newly entered credential | `AURORA_ROTATION_PSQL_STOP` | Do not make another password change; record the redacted failure class. |

No automatic second reset, old-password test, old-secret recovery, database mutation, schema
operation, or configuration-value inspection is permitted.

## 6. Acceptance/result boundary

This packet is `PASS` only if the Founder reports all of the following without secret values:

```text
AURORA_ROTATION_PREFLIGHT_PASS
AURORA_ROTATION_AWS_PASS
AURORA_ROTATION_API_PASS
AURORA_ROTATION_TUTOR_PASS
AURORA_ROTATION_PSQL_PASS
AURORA_ROTATION_CLEANUP_PASS
```

A successful credential rotation restores the ability to attempt P2's existing read-only catalog
and migration-ledger audit. It does not itself satisfy that audit or alter the present disposition:

```text
P2_SOURCE_CONTRACT: PASS
P2_PRODUCTION_EVIDENCE: BLOCKED until the separate read-only audit passes
G1: BLOCKED
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial Founder-only, credential-safe controlled rotation packet. Requires exact contemporaneous approval, encrypted Founder custody, target/convergence preflight, blind service update, secret-free verification, cleanup, and a separate P2 audit afterwards. |
| v1.0 | 2026-11-13 | Records exact Founder approval and clarifies the secret-free Stage 1A target and Stage 1B service-route markers. This does not expand the approved scope or authorize a credential value disclosure. |
| v1.0 | 2026-11-13 | Stage 1A passed. Stage 1B returned `AURORA_ROTATION_CONVERGENCE_STOP`; the value-free marker does not identify a cause. Approval is expired, and no credential/Aurora/service mutation occurred. |
