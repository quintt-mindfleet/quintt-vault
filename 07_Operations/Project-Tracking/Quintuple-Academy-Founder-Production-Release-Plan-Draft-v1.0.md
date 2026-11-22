---
title: "Quintuple Academy — Founder Production Release Plan Draft"
type: production-release-plan
status: blocked-draft
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP — restricted operational planning
access: founder-and-authorised-release-operators
agent_scope: internal-exclude
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, production, release-plan, rollback, founder-review, blocked]
---

# Quintuple Academy — Founder Production Release Plan Draft

> **Status:** Drafted for Founder review only. It is **not** an executable runbook and does not authorise
> a production deployment, image transfer, service action, migration, data action, or provider action.
>
> **Current conclusion:**
> `PRODUCTION RELEASE PLAN: BLOCKED — artefact provenance, release/rollback procedure, and all-service rollback target are not yet established.`

---

## 1. Purpose and authority boundary

This draft converts the completed source and bounded production-topology discovery into the decision gates
that must be satisfied before an executable production release/rollback runbook can be approved.

It applies only to the existing Quintuple Academy production baseline. It does not change that baseline,
rebuild it from an empty schema, or authorise a substitute environment.

| Role | Recorded authority | Current state |
|---|---|---|
| **Founder & MD** | Sole go/no-go, release, rollback and release-window health decision authority; terminal operator. | **Recorded** |
| **Product services** | API, frontend, Tutor and their declared delivery dependencies. | **No release authority** |
| **Final image transfer** | Founder-performed manual action only, after approval of an exact image manifest. | **Reserved; not approved** |
| **Agent / planning support** | Draft, validate and interpret redacted evidence only. | **No production execution authority** |

No approval of this draft is an approval to execute a command against production. A separate explicit
Founder production-release decision is required after every blocking gate in this document is closed.

---

## 2. Evidence basis and discovery boundary

### 2.1 Source baseline

The source baseline remains frozen and source-validated only:

| Repository | Required source SHA |
|---|---|
| `academy-platform` | `739294e7fbe5dfb6a6977ee3c527ce57920c7472` |
| `academy-api` | `4bf2ebe41e67279005fe941de99d5762fb094fc4` |
| `academy-frontend` | `eb3fdd36ffca5e1416e382f087f536d4c176063e` |
| `academy-infra` | `b925e980be6bf9476eff6bcbec6b22eaad7132ce` |
| `academy-tutor` | `f0bc39458c3bf519ae0672945b8f0e03f2a01f91` |

This proves no production runtime state, image provenance, configuration correctness, provider health,
private-object availability, data condition, or launch readiness.

### 2.2 Bounded production discovery completed

Founder-authorised production discovery established the following without inspecting secrets, environment
values, logs, application data, database data, payment/provider data, or private-object contents:

- AWS terminal identity was verified in `ap-south-1` through the approved SSO path.
- The application host is a single Amazon Linux 2023 EC2 host using Docker and Caddy.
- Direct Founder local SSH access to the host is verified using the Founder-held Academy PEM and the
  Amazon Linux `ec2-user` account. EC2 Instance Connect was also used for bounded inspection.
- Host commands were limited to operating-system summaries, service/process names, listener summaries,
  directory/file metadata, Git-marker checks, Docker labels/mount paths/image metadata, configuration
  fingerprints, whitelisted Compose structure, and whitelisted Caddy routing directives.
- No deployment, upload, migration, database action, service restart/reload, image build/pull/tag/load,
  container action, configuration edit, environment-file read, log read, provider action, or source edit
  occurred on the host.

The remote-access discovery is evidence of topology only. It is not HTTPS/Cognito learner acceptance,
release acceptance, rollback evidence, or MVP launch evidence.

---

## 3. Verified production topology

| Layer | Verified state | Release-planning implication |
|---|---|---|
| **Application host** | One production EC2 application host; no load balancer or autoscaling evidence. | Release is a single-host change with no horizontal failover. |
| **Operating system / access** | Amazon Linux 2023; Founder direct SSH access is available. | A later approved runbook may use this established host path; it must not assume Ubuntu, PM2, or a host-level application service. |
| **Runtime** | Docker is active. API, frontend, Tutor, embeddings and Caddy containers are present. | Docker is the application control plane. |
| **Compose-controlled services** | The host Compose file defines API, frontend, Tutor, LiteLLM and embeddings services. | The actual release procedure must reconcile the declared service set with the running service set before it can be used. |
| **Ingress** | A separate Caddy container owns HTTPS ingress and has a host-mounted Caddyfile. | Caddy is not part of the identified Compose project and needs its own release/rollback treatment. |
| **Routing** | Learner frontend routes to local frontend service; API routes to local API service; the Tutor path routes to local Tutor service. | Future health checks must validate all three public routes after a release. |
| **Source directories** | Identified API, frontend and Tutor source directories are not Git worktrees. | Host source paths cannot attest deployed commit identity. |
| **Release layout** | No release symlink was found. One older API release directory exists without a Git marker. | There is no proven atomic current/previous release switch or all-service rollback layout. |
| **Disk headroom** | Root disk was about 78% used with roughly 4–5 GiB free at inspection. | Image staging, pulling, building, tagging or rollback requires an approved storage preflight. |

### 3.1 Recorded configuration fingerprints

These values identify the inspected configuration files only; they do not prove source provenance or
configuration correctness.

| File role | SHA-256 at discovery |
|---|---|
| Docker Compose definition | `f4b2a6946a84f774ff74ae7486db6b8821a7d545a380e6923b51c3ea044d5fcb` |
| Caddy routing definition | `7765d33c22bc1cdfb9d6e5a2b02c2c6df4e6aa9f70020459383c56e179538133` |

Any later release proposal must record whether either fingerprint is expected to change, why, and the
corresponding rollback fingerprint.

---

## 4. Material release-control findings

### 4.1 Current image provenance is insufficient

The running application images use local tags. The inspected images have no OCI revision/version labels
that bind them to the frozen source manifest. Multiple local API and frontend image candidates exist, and
Tutor has more than one local image tag; those facts do **not** identify a known-good all-service baseline.

The Compose definition uses parameterised registry/tag references for API, frontend, Tutor and LiteLLM,
whereas currently running service tags differ across components. LiteLLM is declared in Compose but was not
present in the inspected running-container set. Therefore:

- the current runtime and current Compose definition are not reconciled;
- no local image may be assumed to be the approved redesign artefact;
- no image may be selected as a rollback target merely because it remains on disk; and
- running Compose commands would be an unreviewed production change.

### 4.2 Caddy is an independent change boundary

Caddy is a separately managed container with a host-mounted Caddyfile and persistent Docker volumes.
It has an `unless-stopped` restart policy and no Docker health check. A Compose-only procedure cannot be
considered a complete application release or rollback procedure.

### 4.3 Health and observability are incomplete

API and Tutor containers report Docker health. Frontend and Caddy do not expose Docker health checks.
CloudWatch alarms and Route 53 health checks were previously found absent. Founder-owned manual observation
is recorded as a decision role, but it is not a substitute for defined release-window health signals,
stop criteria, and an executable rollback procedure.

### 4.4 Backup position

Aurora automated retention was previously observed as seven days. The Founder selected an
existing-backup-evidence approach rather than creating a fresh recovery point. Existing retention or
snapshot metadata is **not restore evidence**. Before release review, the plan must state the accepted
recovery risk, latest available backup metadata, restore owner, and the explicit fact that no restore
exercise is evidenced.

---

## 5. Mandatory release-plan gates

Every item below must be **SATISFIED** and recorded in a separate reviewed executable runbook before a
production release decision can be requested.

| Gate | Required evidence | Current state | Owner |
|---|---|---|---|
| **RP-01 Immutable artefact manifest** | Per-component image repository, immutable digest, architecture, build timestamp, SHA-256 where transferred, and exact mapping to the five frozen source SHAs. | **BLOCKED** — no source-attested all-service image set. | Founder + release operator |
| **RP-02 Compose/runtime reconciliation** | Explain or correct the mismatch between the static Compose definition, declared LiteLLM service, and current running local image tags. | **BLOCKED** | Founder + release operator |
| **RP-03 Proven rollback baseline** | One distinct known-good API/frontend/Tutor/supporting-service set, Caddy configuration fingerprint, compatibility statement, and executable rollback order. | **BLOCKED** | Founder |
| **RP-04 Exact executable procedure** | Reviewed release, verify, stop, rollback and post-rollback command sequence; all command inputs fixed and redacted from evidence. | **BLOCKED** | Founder |
| **RP-05 Storage preflight** | Measured free space, expected image transfer/pull/build footprint, threshold, and cleanup prohibition/approval policy. | **BLOCKED** | Founder |
| **RP-06 Caddy control** | Decide whether Caddy is intentionally unchanged; otherwise provide reviewed Caddy artefact, fingerprint, command procedure and rollback configuration. | **BLOCKED** | Founder |
| **RP-07 Health/alert plan** | Defined manual/public health checks for learner, API and Tutor routes; observation window; stop criteria; alert/health evidence owner. | **BLOCKED** | Founder |
| **RP-08 Backup/recovery decision** | Latest metadata, owner, explicit existing-backup-only risk acceptance, and restoration limitations. | **BLOCKED** | Founder |
| **RP-09 Final manual image-upload manifest** | Exact files, SHA-256 values, approved destination/path or volume, permissions/ownership, pre-transfer backup/rollback location, and post-transfer verification. | **BLOCKED** | Founder performs transfer |
| **RP-10 Restricted runtime acceptance** | Founder-approved post-release HTTPS/Cognito acceptance plan with no direct database, secret, or provider access. | **BLOCKED** | Founder |

---

## 6. Required immutable artefact manifest

No image may be transferred, pulled, tagged, loaded, started, or declared deployable until this manifest is
filled, reviewed, and approved. Blank fields are blockers, not prompts to infer values.

| Component | Frozen source SHA / source authority | Immutable image digest | Architecture | Registry or approved staging source | Transfer SHA-256 | Existing known-good rollback digest | Evidence status |
|---|---|---|---|---|---|---|---|
| API | `academy-api` `4bf2ebe41e67279005fe941de99d5762fb094fc4` | **TBD** | **TBD** | **TBD** | **TBD** | **TBD** | BLOCKED |
| Frontend | `academy-frontend` `eb3fdd36ffca5e1416e382f087f536d4c176063e` | **TBD** | **TBD** | **TBD** | **TBD** | **TBD** | BLOCKED |
| Tutor | `academy-tutor` `f0bc39458c3bf519ae0672945b8f0e03f2a01f91` | **TBD** | **TBD** | **TBD** | **TBD** | **TBD** | BLOCKED |
| LiteLLM / declared support service | Reconcile against approved architecture and current Compose declaration. | **TBD** | **TBD** | **TBD** | **TBD** | **TBD** | BLOCKED |
| Embeddings service | Reconcile approved retained version, image digest, volume compatibility and rollback state. | **TBD** | **TBD** | **TBD** | **TBD** | **TBD** | BLOCKED |
| Caddy | Approved Caddyfile fingerprint and container image digest. | **TBD** | **TBD** | **TBD** | **TBD** | Current recorded fingerprint is not a rollback target | BLOCKED |

Platform and Infra source SHAs remain release-contract authorities. They must be represented in the
compatibility evidence, even where they do not map one-to-one to a running image.

---

## 7. Founder manual image-upload control

The final image transfer remains a Founder-only manual step. It is not authorised by this draft.

Before any transfer, attach an approved manifest containing:

1. exact local file names and sizes;
2. SHA-256 checksum for every transferred file;
3. source attestation to the immutable artefact manifest in Section 6;
4. approved destination host, destination directory or Docker volume, and ownership/permission mode;
5. available-space calculation before transfer;
6. pre-transfer backup or preserved rollback location;
7. explicit prohibition on overwriting a rollback candidate;
8. post-transfer checksum/image-digest verification;
9. release command reference and rollback command reference; and
10. Founder approval timestamp and decision.

No design-reference file under the Vault `designs/` directory is a production product asset or approved
upload input.

---

## 8. Future executable-runbook structure

The future runbook must be created only after the gates above are satisfied. It must have five separately
reviewable hold points:

1. **Hold A — pre-change freeze:** source manifest, artefact manifest, host fingerprint, disk preflight,
   backup-risk acceptance, and Founder approval are all current.
2. **Hold B — staging:** manual Founder image transfer is checksum-verified without replacing a rollback
   artefact.
3. **Hold C — controlled release:** exact reviewed commands only; no migration, schema action, data seed,
   cache flush, unreviewed Caddy action, or unapproved provider action.
4. **Hold D — release verification:** Founder performs the named manual health checks and applies the
   predeclared stop criteria.
5. **Hold E — rollback or acceptance:** a failed stop criterion triggers the exact rollback sequence;
   success still proceeds only to separately approved restricted HTTPS/Cognito acceptance, not MVP launch.

The runbook must not use generic commands such as unqualified `docker compose up`, `docker compose pull`,
`docker restart`, `docker image prune`, `git pull`, or host-package update commands. Each action must be
fully bound to approved immutable inputs and a verified rollback target.

---

## 9. Explicit exclusions

This plan does not authorise:

- deployment, image pull/build/load/tag/save/remove, upload, or container recreation;
- Caddy change, reload, restart, certificate action, or DNS action;
- migration, seed, bootstrap, schema/data mutation, cache action, database action, or restore;
- secret, `.env`, token, private key, SSM parameter, Secrets Manager value, connection string, log, or
  customer-data access;
- payment, coupon, Razorpay, Cognito-user, private-S3, certificate, Tutor/Bedrock, FDE, Capstone, Viva,
  faculty/admin, or named-pilot action; or
- MVP launch, learner rollout, or a claim that current production equals the frozen source manifest.

---

## 10. Founder decision required

**Current decision:** retain production release and MVP launch at **NO-GO**.

The next Founder decision is not whether to deploy. It is whether to sponsor creation of a source-attested,
immutable all-service release/rollback artefact set and a reviewed executable runbook that closes RP-01
through RP-10.

Only after that evidence is reviewed may the Founder make a distinct production-release decision.

---

## 11. Founder-authorised source-attested artefact preparation

The Founder approved one preparatory path only: OpenCode may build and attest candidate `linux/arm64`
API, frontend and Tutor artefacts from the frozen canonical source manifest. This is governed by
`[[Quintuple-Academy-OpenCode-Source-Attested-Artifact-Handoff-v1.0]]`.

| Boundary | Status |
|---|---|
| Canonical source mutation | **PROHIBITED** |
| AWS, registry, EC2, ECR, S3, RDS, Cognito or provider contact | **PROHIBITED** |
| Production transfer, image upload, deployment, Caddy/Docker action or migration | **PROHIBITED** |
| Candidate local artefact build and attestation | **AUTHORISED — pending OpenCode execution** |
| Final manual image upload | **NOT AUTHORISED** |
| Production release decision | **NOT AUTHORISED** |

A successful attestation may advance RP-01 to Founder review only. It cannot close the remaining release
plan gates or make any release command executable.
