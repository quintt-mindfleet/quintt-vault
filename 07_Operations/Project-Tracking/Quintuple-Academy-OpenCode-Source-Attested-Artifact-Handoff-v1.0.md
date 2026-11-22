---
title: "Quintuple Academy — OpenCode Source-Attested Artefact Handoff"
type: operational-handoff
status: authorised-source-artifact-preparation
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP — restricted operational handoff
access: founder-and-authorised-release-operators
agent_scope: internal-exclude
related:
  - "[[Quintuple-Academy-Founder-Production-Release-Plan-Draft-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, opencode, artifact-attestation, production-preparation, no-deploy]
---

# Quintuple Academy — OpenCode Source-Attested Artefact Handoff

> **Founder authorisation:** OpenCode may prepare and attest candidate production artefacts from the frozen
> canonical source manifest. This authorisation is **not** a production deployment approval.
>
> **Required boundary:** Build/attestation only. No EC2, AWS, ECR, Docker registry, S3, RDS, Cognito,
> payment, provider, deployment, upload, migration, service, data, Caddy, or runtime mutation is permitted.

---

## 1. Objective

Produce a Founder-reviewable immutable artefact manifest for the frozen Academy API, frontend and Tutor
source baselines. The manifest must permit a later release-plan review to determine whether staged artefacts
are compatible with the discovered single-host Docker/Caddy production topology.

A successful handoff result is an **attested candidate artefact set**, not a release-ready system and not an
MVP launch result.

---

## 2. Fixed source authority

Use only the existing canonical repositories in the Founder’s VS Code workspace. Do not create or use a
clone, alternate checkout, Git worktree, archive checkout, or substitute source tree.

| Repository | Required branch | Required SHA |
|---|---|---|
| `academy-platform` | `main` | `739294e7fbe5dfb6a6977ee3c527ce57920c7472` |
| `academy-api` | `main` | `4bf2ebe41e67279005fe941de99d5762fb094fc4` |
| `academy-frontend` | `main` | `eb3fdd36ffca5e1416e382f087f536d4c176063e` |
| `academy-infra` | `main` | `b925e980be6bf9476eff6bcbec6b22eaad7132ce` |
| `academy-tutor` | `main` | `f0bc39458c3bf519ae0672945b8f0e03f2a01f91` |

Before and after artefact preparation, OpenCode must confirm for every repository:

- branch is `main`;
- `HEAD` equals the required SHA and `origin/main`;
- worktree is clean; and
- `git diff --check` passes.

A source discrepancy is a stop condition. Do not pull, reset, rebase, amend, commit, push, switch branch,
or alter tracked source to repair it.

---

## 3. Permitted activity

OpenCode may:

1. inspect Docker build definitions, package scripts, lockfiles and non-secret source metadata necessary to
   establish a reproducible build context;
2. determine whether API, frontend and Tutor have an authoritative container build definition;
3. prepare local candidate `linux/arm64` container images only when the build definition and required
   context are source-attested;
4. run source-defined, hermetic build/test steps that require no production environment values or provider
   contact;
5. create candidate artefact archives in a Founder-approved staging directory **outside** the canonical
   repositories;
6. compute local SHA-256 values, local image IDs, image configuration digests, file sizes and build-tool
   versions; and
7. write a redacted attestation manifest and a precise blocked/ready conclusion.

All generated artefacts must remain outside the canonical repositories and outside this Vault unless the
Founder later approves an exact storage/upload manifest. Do not commit artefacts, container archives,
node modules, caches or build outputs.

---

## 4. Prohibited activity

Do not:

- contact AWS, ECR, Docker Hub, any container registry, S3, EC2, SSM, RDS, Cognito, Razorpay, Bedrock,
  Tutor providers, or any production endpoint;
- push/pull an artefact to/from a registry, deploy, upload, copy, SSH, invoke a remote session, or alter
  the discovered production host;
- read `.env` files, environment values, SSM parameters, Secrets Manager values, private keys, tokens,
  cookies, connection strings, logs, learner data or database data;
- pass a secret to Docker BuildKit, build arguments, shell environment, or test runner;
- build against production URLs or bake configuration/secrets into an image;
- tag an image `latest`, overwrite an existing approved artefact, or infer a rollback target;
- build, pull, modify or reconcile LiteLLM, embeddings, Caddy or other supporting production services;
- run Docker Compose, Docker daemon mutation commands against the production host, or create a release
  command; or
- claim deployment, rollback, health, runtime, private-delivery or MVP readiness.

If a permitted build cannot complete without any prohibited action, stop and report the exact dependency.

---

## 5. Artefact build requirements

### 5.1 Components in scope

| Component | Required outcome |
|---|---|
| API | Candidate `linux/arm64` image built only from the frozen API source and an authoritative source build definition. |
| Frontend | Candidate `linux/arm64` image built only from the frozen frontend source and an authoritative source build definition. |
| Tutor | Candidate `linux/arm64` image built only from the frozen Tutor source and an authoritative source build definition. |
| Platform / Infra | Record compatibility evidence and relevant source-defined release/build contract only. Do not invent a runtime image if none is authoritative. |
| LiteLLM / embeddings / Caddy | Mark as **reconciliation required**. Do not build or select an artefact without a separately approved source/immutable-input record. |

### 5.2 Architecture and reproducibility

The discovered production host is ARM64. Each candidate application image must state `linux/arm64` explicitly.

For each successful candidate build, record:

- source repository and full frozen SHA;
- exact Dockerfile path and SHA-256;
- exact build-context path and source-tree cleanliness result;
- platform (`linux/arm64`);
- local candidate image reference, image ID and configuration digest;
- build-tool and builder versions;
- base-image references and immutable digests if available without registry/provider contact;
- test/build commands invoked, with all secret values excluded;
- resulting image archive path, byte size and SHA-256; and
- post-build source cleanliness and `git diff --check` result.

If a local ARM64 build needs emulation or a builder not present, record the limitation. Do not substitute a
non-ARM64 artefact or claim compatibility.

### 5.3 Candidate naming

Use a local non-production candidate name that embeds only the component and frozen short SHA, for example:

`local/quintuple-academy-candidate/<component>:<frozen-short-sha>-linux-arm64`

This is a local attestation label only. It is not a production image tag, registry reference, rollback tag or
deployment input.

---

## 6. Required output: immutable artefact manifest

Return a redacted manifest with this structure for every in-scope component:

| Field | Required value |
|---|---|
| Component | API, frontend or Tutor |
| Source repository / full SHA | Exact frozen authority |
| Build definition | Dockerfile and build-context paths plus Dockerfile SHA-256 |
| Target platform | `linux/arm64` only |
| Candidate local image reference | Local candidate name only |
| Local image ID / config digest | Immutable local evidence |
| Archive name / byte size / SHA-256 | Founder review and future manual-transfer input |
| Build and test outcome | Pass/fail, command names only, no secret output |
| Base-image provenance | Digests where locally available; otherwise explicit limitation |
| Source post-check | Clean/unaltered and diff-check result |
| Known release compatibility limitations | Explicit statement |

The output must also include:

1. a compatibility statement for Platform and Infra source contracts;
2. a reconciliation status for LiteLLM, embeddings and Caddy;
3. an explicit statement that no production rollback target has been proven;
4. an explicit statement that no final manual-upload manifest is approved yet; and
5. one final conclusion in exactly one form:

```text
ARTEFACT ATTESTATION: READY FOR FOUNDER RELEASE-PLAN REVIEW
```

```text
ARTEFACT ATTESTATION: BLOCKED — <precise missing build/provenance prerequisite>
```

`READY FOR FOUNDER RELEASE-PLAN REVIEW` does not authorise transfer, deploy, release, restart, migration or
MVP launch.

---

## 7. Mandatory confirmations

OpenCode must explicitly confirm:

- no canonical source was modified, committed, pushed, reset, rebased, or moved;
- no alternate checkout/worktree/clone was used;
- no secret/environment value, private key, token, connection string, customer data, log or database data
  was accessed;
- no AWS, registry, EC2, ECR, S3, RDS, Cognito, payment, provider or production contact occurred;
- no artefact was uploaded, pushed, deployed, or transferred to the production host;
- no Caddy, Docker Compose, Docker daemon, service, container, configuration, migration or runtime action
  occurred on production; and
- no production release, rollback, QA acceptance or MVP launch occurred.
