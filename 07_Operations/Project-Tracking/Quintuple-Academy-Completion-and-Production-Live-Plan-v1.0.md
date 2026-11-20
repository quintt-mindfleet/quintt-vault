---
title: "Quintuple Academy Production-Live Delivery Tracker"
type: production-delivery-tracker
status: active-delivery-baseline
version: v3.31
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod, engineer]
related:
  - "[[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]]"
  - "[[Academy-Auth-Migration-Plan-Cognito-v1.0]]"
  - "[[RESULTS-RDS-COGNITO-FOUNDER-ACCEPTANCE-2026-11-13-v1.0]]"
  - "[[Audits/Academy-API-and-Platform-As-Is-Audit-Baseline-2026-11-18]]"
  - "[[Audits/Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[Audits/Academy-Aurora-Admin-Metadata-Confirmation-2026-11-13]]"
  - "[[Audits/Academy-Platform-Entitlement-Access-Reconciliation-2026-11-13]]"
  - "[[Audits/Academy-API-Learner-Analytics-Evidence-Review-2026-11-13]]"
  - "[[Audits/Academy-API-Admin-Entitlement-Projection-Inventory-2026-11-13]]"
  - "[[Audits/Academy-Platform-Admin-Read-Compatibility-Design-2026-11-13]]"
  - "[[Audits/Academy-Admin-Entitlement-Compatibility-Approval-2026-11-13]]"
  - "[[Audits/Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]"
  - "[[Audits/Academy-Infra-Disposable-Baseline-Readiness-2026-11-13]]"
  - "[[Audits/Academy-Disposable-Baseline-Design-Authority-Approval-2026-11-13]]"
  - "[[Audits/Academy-Infra-Disposable-Baseline-Design-2026-11-13]]"
  - "[[Audits/Academy-Disposable-Baseline-Provenance-Path-B-Approval-2026-11-13]]"
  - "[[Audits/Academy-Platform-Canonical-Baseline-Provenance-Evidence-2026-11-13]]"
  - "[[Audits/Academy-Path-A-Capture-Protocol-Design-Approval-2026-11-13]]"
  - "[[Audits/Academy-Path-A-Schema-Only-Capture-Protocol-Design-2026-11-13]]"
  - "[[Audits/Academy-Path-A-Schema-Only-Capture-Execution-Approval-2026-11-13]]"
tags: [quintuple-academy, production-live, delivery-tracker, rds, ec2, cognito, ses, s3, frontend]
---

# Quintuple Academy Production-Live Delivery Tracker

> **Founder delivery directive — active operating rule.** Complete the live Platform; do not create
> documentation for intermediate branch, test, review, or discovery events. Update this tracker only
> when a whole delivery stream is complete, a material production decision is required, or a release
> result is recorded.
>
> **Tracker rebaseline.** Gate 1 is rebaselined against the verified EC2/RDS production system.
> Gates 2–7 and the Voice Tutor track remain active engineering and acceptance requirements; only
> their obsolete execution narrative and repeated historical proof detail are archived. Requirements
> may be built and diagnosed in parallel, but acceptance dependencies may not be skipped.
>
> **Production safety rule.** The existing live RDS schema is the proven production baseline. Do
> not rebuild it from an empty synthetic schema, run experimental target migrations against it, or
> change it merely to satisfy a local/CI reconstruction. Any production mutation requires explicit
> Founder approval, a named rollback path, and post-change verification.

## 1. Verified live baseline

| Plane | Verified state | Delivery implication |
|---|---|---|
| Learner product | Live learner experience exposes both AI Governance and FDE programmes. | Existing learner/content functionality is a working baseline, not a rebuild target. |
| Deployment | `academy-prod` EC2 runs Docker Compose services. | GitHub merge alone is not a production deployment. EC2 release identity controls what is live. |
| API | Running image is `local/academy-api:cognito-6c84d44-arm64`, mapping to API source `6c84d444211e07495154bc76d26aa6f3c3f73d41`; container is healthy. | API `main` at `6c84d44` is the verified live API release baseline. |
| Tutor | Running image is `local/academy-tutor:mantle-2`; container is healthy. | Tutor is live; its exact source SHA remains to be mapped before a Tutor change is released. |
| Frontend | Running image is `local/academy-frontend:b6-20261114`. | Frontend is live; its exact source SHA remains to be mapped before a Frontend change is released. |
| Database | `academy_production` runs on Amazon Aurora PostgreSQL 17.9. API/Tutor database recovery after the RDS credential convergence independently proves live Aurora/RDS use. | Aurora/RDS is the live product database and authoritative schema baseline. |
| RDS ledger | `supabase_migrations.schema_migrations` is a historical ledger namespace inside RDS. Its current head is `20261116000000 harden_fde_activity_evidence`; FDE, payments, voiceovers, access policy, and analytics-foundation versions are present. | The ledger name is not evidence of a live Supabase database dependency. Do not replace/replay it as a prerequisite to feature delivery. |
| Auth | Supabase Auth remains the active live identity service. | Cognito is a required controlled cutover, not evidence that the current learner platform is unusable. |

### 1.1 Launch-readiness decision snapshot — 2026-11-13

> **Decision use.** This is the current authority for distinguishing a source milestone, controlled
> AWS-only MVP-cutover readiness, and full production-live approval. It supersedes conflicting
> readiness language in older plans and status summaries; those documents retain their historical
> design or sequencing value only.

| Lens | Current state | What it means / does not mean |
|---|---|---|
| Verified live baseline | **Exists.** The EC2/Aurora learner product remains the protected production baseline described above. | It is neither evidence that the AWS-only replacement is complete nor permission to alter it without a named, approved release path. |
| Platform execution/safety contract | **Completed in source control only.** Platform PR #33, including the stacked PR #34 safety amendment, merged to `academy-platform/main` at `d15dcba2ff3bd477d099fea540ca5d2566600245`; the reported combined-head PostgreSQL-17, contract, build-and-test checks passed. | This establishes the Platform-owned canonical **schema-1** execution/safety contract. It is not an AWS deployment, migration run, bootstrap run, production-access result, database mutation, or runtime acceptance result. |
| AWS-only MVP cutover | **Not launch-ready.** A controlled MVP is the smallest AWS-only release that preserves paid-user payment/enrolment/progress/identity/certificates, RDS tenant isolation and transaction-local authenticated RLS, while exposing only the approved restricted HTTPS/Cognito QA paths. | It is not reached by a source merge. It remains blocked by the corrected Infra execution runner, estate-wide removal proof for active Supabase/Resend runtime/configuration/CI/secrets, AWS-path API/frontend integration, controlled Cognito and SES acceptance, private-S3 certificate/asset authorization, FDE controls, release provenance, observability/backups/restore/rollback, and restricted-QA evidence. Razorpay is the sole intended external production exception. |
| Full production-live rollout | **Not ready.** It is a later Founder decision after the MVP-cutover controls and every active G1–G7 boundary are accepted. | In addition to MVP readiness it requires integrated runtime proof, Founder browser acceptance, a named small learner pilot, monitored observation with a usable rollback path, and a separate Founder decision before wider learner rollout. |

**Immediate source blocker and next bounded handoff.** Infra PR #7 must not be merged in its
schema-2/`entries[]` form. It must be corrected to consume the merged Platform schema-1 contract and
real Platform artifacts, then independently reviewed. That is source-only follow-on work. It does not
authorize coordinated merging, deployment, cutover, migration/bootstrap execution, Local Mac execution,
AWS or production access, database target access, or secret access.

**Scope guards.** Cognito is invite/password-reset only; there is no dual-auth cutover. Certificates
regenerate on demand to private S3; there is no bulk Supabase Storage copy. FDE remains AWS-hosted,
browser-local Pyodide and separate TypeScript Workers only: no server code execution/grading. FDE
activity writes are fail-closed except for the dedicated Cognito learner, QA tenant, and exact mapped
activities. Optional frontend redesign and non-gate Analytics/Insights/Skills/certificate-summary/streak/
recommendation work remain frozen until the AWS MVP launch; required G1 repair work is not expansion work.

### 1.2 Live schema facts that constrain work

- Version `20261106120000` (analytics foundation) is present in live RDS.
- Version `20261113160000` (`fde_learner_content_pack`) is present in live RDS.
- Versions `20261114000001` through `20261114000006` are present for FDE/payment/voiceover/access work.
- Version `20261116000000` (`harden_fde_activity_evidence`) is the observed RDS ledger head.
- No live RDS ledger evidence exists for experimental target versions `20261118000001` through
  `20261118000005`.
- Platform PR #29 aligned source `main` to the verified live-RDS mainline baseline
  `cb22d0001f373a8e51ee1d801929e9d533baf68b`; its candidate tree was byte-for-byte equivalent to
  that baseline before merge. This was a source-control correction only: no EC2 deployment, RDS
  migration, or live-service change occurred.

### 1.3 Approved API and Platform As-Is development baseline

The Founder-approved, read-only source audits dated **2026-11-18** are consolidated in
`[[Audits/Academy-API-and-Platform-As-Is-Audit-Baseline-2026-11-18]]`, with the underlying API and
Platform reports retained beside it. They are the mandatory planning baseline for remaining
completion/remediation work: use them to establish repository ownership, source contract, protected
behaviour, test coverage, release implications, and required evidence before assigning a source change.

The audits permit narrow, evidence-led work to resume; they do not authorize a rebuild, an
empty-schema reconstruction, historical migration replay, a production migration, a deployment, or
any AWS/DNS/IAM/Caddy/security-group change. Actual runtime facts remain governed by the verified
browser/EC2/RDS/AWS evidence in this tracker. When source and runtime evidence differ, resolve the
mismatch before coding rather than changing the production baseline to fit the source.

**Completion work entry rule:** every Arena 2 task must name the affected outcome, repository owner,
verified evidence, protected behaviour, expected contract and tenant/role boundary, test evidence, and
release/rollback implication. Local Mac terminals remain the only approved production/AWS/deployment
operator; Arena 2 remains the one-repository-per-instance source-development plane.

### 1.3.1 API and Platform contract-lock — Path A attempted safely, no capture evidence

The complete Admin evidence/design/approval/implementation/readiness chain is retained in:

- `[[Audits/Academy-API-and-Platform-Contract-Lock-2026-11-18]]`;
- `[[Audits/Academy-Aurora-Admin-Metadata-Confirmation-2026-11-13]]`;
- `[[Audits/Academy-Platform-Entitlement-Access-Reconciliation-2026-11-13]]`;
- `[[Audits/Academy-API-Admin-Entitlement-Projection-Inventory-2026-11-13]]`;
- `[[Audits/Academy-Platform-Admin-Read-Compatibility-Design-2026-11-13]]`;
- `[[Audits/Academy-Admin-Entitlement-Compatibility-Approval-2026-11-13]]`;
- `[[Audits/Academy-Platform-Admin-Compatibility-Implementation-2026-11-13]]`;
- `[[Audits/Academy-Infra-Disposable-Baseline-Readiness-2026-11-13]]`;
- `[[Audits/Academy-Disposable-Baseline-Design-Authority-Approval-2026-11-13]]`;
- `[[Audits/Academy-Infra-Disposable-Baseline-Design-2026-11-13]]`;
- `[[Audits/Academy-Disposable-Baseline-Provenance-Path-B-Approval-2026-11-13]]`;
- `[[Audits/Academy-Platform-Canonical-Baseline-Provenance-Evidence-2026-11-13]]`;
- `[[Audits/Academy-Path-A-Capture-Protocol-Design-Approval-2026-11-13]]`;
- `[[Audits/Academy-Path-A-Schema-Only-Capture-Protocol-Design-2026-11-13]]`;
- `[[Audits/Academy-Path-A-Schema-Only-Capture-Execution-Approval-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Release-Delegated-Authority-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Release-Validation-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]`;
- `[[Audits/Academy-Infra-Aurora-Single-Migration-Release-Implementation-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Aurora-Single-Migration-Release-Review-2026-11-13]]`;
- `[[Audits/Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Read-Only-Preflight-Execution-Authority-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Read-Only-Preflight-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Preflight-Symbolic-Diagnostic-Merge-Evidence-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Authority-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Authority-2026-11-13]]`;
- `[[Audits/Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Static-Review-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Static-Review-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Review-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Review-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Merge-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Merge-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Presentation-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Presentation-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Review-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Review-Outcome-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Merge-Authority-2026-11-13]]`;
- `[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Merge-Outcome-2026-11-13]]`; and
- `[[Audits/Academy-Infra-Fresh-Nonretry-Local-Diagnostic-Design-Authority-2026-11-13]]`.

`PLATFORM-HOTFIX-RELEASE-VALIDATION-01` passed the source gate and Platform Lane merged PR #30. The
resulting Platform `main` merge commit is `10ab396d8e4dd2aee33e94a4acd657e1c3d63b87`. Its diff remains
exactly `supabase/migrations/20261118170637_admin_entitlements_read_columns.sql`, with the recorded
immutable SHA-256 and exact 15-column scope. CI and static validation passed. The merge evidence is in
`[[Audits/Academy-Platform-Hotfix-Source-Merge-Evidence-2026-11-13]]`; it is a source result only and
has not applied a migration to Aurora.

**The production operations gate is now the sole Admin-hotfix blocker.** The completed Infra audit found
no declared safe non-production PostgreSQL-compatible disposable baseline, but that baseline is no
longer a prerequisite for the merged source fix. It remains unavailable for pre-release runtime proof.
The Platform companion revocation artifact is now merged in PR #31 at Platform `main`
`8b71c918e03402e7327b49da00bf24224e1764a9`, with its SHA pinned in
`[[Audits/Academy-Platform-Hotfix-Revocation-Artifact-Evidence-2026-11-13]]`. Infra PR #2 has now bound
that artifact, implemented its named local libpq service-profile mode and passed 15 offline tests. It is
now merged to Infra `main` at `683d193e522858d7ec43dc73b205e28d44d57928`, with evidence in
`[[Audits/Academy-Infra-Aurora-Single-Migration-Release-Merge-Evidence-2026-11-13]]`. The next production
gate was one source-exact read-only executor preflight, authorised under
`[[Audits/Academy-Platform-Hotfix-Read-Only-Preflight-Execution-Authority-2026-11-13]]`. It failed
safely with only `PREFLIGHT_QUERY_FAILED`; no migration applied and raw logs were destroyed
(`[[Audits/Academy-Platform-Hotfix-Read-Only-Preflight-Outcome-2026-11-13]]`). The symbolic diagnostic
improvement is now merged to Infra `main` at `0597da79a3505f267e6cf892df08c568e2df6937`
(`[[Audits/Academy-Infra-Preflight-Symbolic-Diagnostic-Merge-Evidence-2026-11-13]]`). The one revised
read-only preflight was then consumed and stopped safely at `offline-integrity`, before executor
preflight, with no migration applied and raw logs destroyed
(`[[Audits/Academy-Platform-Hotfix-Revised-Read-Only-Preflight-Outcome-2026-11-13]]`). No preflight
retry is authorised. That one offline-only diagnostic was then consumed at
`forward_artifact_verification`, without executor preflight or a migration
(`[[Audits/Academy-Platform-Hotfix-Offline-Integrity-Diagnostic-Outcome-2026-11-13]]`). Platform Lane
then passed the immutable Git-object attestation: the exact forward artifact path and SHA-256 match and
no worktree mutation occurred
(`[[Audits/Academy-Platform-Hotfix-Forward-Artifact-Static-Attestation-Outcome-2026-11-13]]`). Infra
then reviewed the pinned manifest/verifier/structured-output contract: all conformed, but focused
offline successful-verifier coverage was insufficient
(`[[Audits/Academy-Infra-Forward-Artifact-Verifier-Static-Review-Outcome-2026-11-13]]`). Infra then
reported the one-file test patch locally validated: successful contract test, focused offline tests and
diff check passed, with no production access
(`[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Implementation-Outcome-2026-11-13]]`).
Infra then presented candidate `6544562a5313e4545439817afbe106cb547e84e2` in PR #4, with focused
offline tests/diff check passing and no merge or production access
(`[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Presentation-Outcome-2026-11-13]]`).
The independent PR review then passed the literal boundary, test assertions, focused tests, diff check and
clean mergeability, without merge/deployment/production access
(`[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Review-Outcome-2026-11-13]]`). PR #4
then merged normally at Infra `main` `5e49084af5d5583236c8b82f42d72492bcbff143`, source-only with no
deployment or production access
(`[[Audits/Academy-Infra-Forward-Artifact-Verifier-Test-Coverage-Pr-Merge-Outcome-2026-11-13]]`). The
Infra-only design review then passed: existing verifier diagnostics are insufficient and an exact
three-file source-only implementation is authorised
(`[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Design-Outcome-2026-11-13]]`). The exact
implementation then passed local enum/regression/raw-error/focused-test/diff validation without production
access (`[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Implementation-Outcome-2026-11-13]]`).
The implementation has now been presented in PR #5 with reported local checks still passing
(`[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Presentation-Outcome-2026-11-13]]`). The
independent review then passed all boundary and protection checks with clean mergeability
(`[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Review-Outcome-2026-11-13]]`). PR #5 then
merged normally at Infra `main` `a6f41422d21694bac7f591bb2be3992d6196d108`, source-only with no
deployment or production access
(`[[Audits/Academy-Infra-Offline-Verifier-Symbolic-Diagnostic-Pr-Merge-Outcome-2026-11-13]]`). Founder
has approved source-only design of a potential fresh non-retry Local Mac diagnostic, not execution
(`[[Audits/Academy-Infra-Fresh-Nonretry-Local-Diagnostic-Design-Authority-2026-11-13]]`). Actual
role/ACL/RLS, unchanged Ledger Health `COUNT(*) FILTER`, tenant isolation, missing `42501` and API HTTP
responses remain unproven until the normal controlled release and post-release regression.

**The Infra no-code design is complete.** It rejects production data dump/clone, shared reset,
empty-schema reconstruction, full historical replay, mocks/superuser paths and unapproved live schema
capture. It finds only two possible provenance routes: (A) a separately Founder-authorized one-time,
read-only, sanitized schema-only DDL capture into a frozen Vault-reviewed data-free artifact; or (B) a
read-only Platform Lane evidence packet establishing that an existing drift-free, non-replay,
non-reconstructed canonical artifact and role/helper/RLS manifest already exist.

**Path B is negative.** The Platform Lane found no frozen, data-free, load-once pre-candidate artifact
with real role/helper/RLS/ACL fidelity in the candidate source tree. It also confirms that no prohibited
experimental migration versions exist in that tree and the candidate has no source dependency on them.
The disposable-baseline proof route remains unavailable, but the separately validated narrow source
candidate and its paired Platform revocation artifact are merged to Platform `main`; the repository-owned
Aurora release/rollback mechanism is also merged, and its first read-only preflight failed safely with
an opaque query error. The source-only diagnostic-status correction then merged, but its one revised
preflight stopped safely at offline integrity before executor preflight. Its separately authorised
offline-only diagnostic then stopped at forward-artifact verification. Platform Lane subsequently
attested the immutable forward artifact successfully. The Infra static review then found the source
contract conforming but its focused offline successful-verifier coverage insufficient. The one-file test
patch passed local validation, underwent independent PR review and merged in PR #4. The subsequent
source-only design found its existing failure diagnostics insufficient. The exact three-file symbolic
diagnostic implementation passed local validation, was presented in PR #5, passed its independent
literal-boundary review and merged normally. Founder has approved source-only design of a fresh
non-retry diagnostic; no future Local Mac execution authority has been granted.

**The guarded Path A execution was attempted once and failed safely.** The only returned status was
`PATH_A_STATUS=FAILED` with `RAW_CANDIDATES_DESTROYED=YES`. No raw candidate, hash, DDL, role metadata,
logs, connection values, hostnames or application data was returned, so no schema-capture evidence,
baseline provenance or runtime proof exists to accept. The one-time approval is consumed: no retry or
diagnostic production run is authorised without a separate Founder decision.

The capture depended only on the approved Local Mac `academy_prod_catalog_readonly` libpq profile and
local PostgreSQL clients. Arena 2 GitHub source work that remains unpulled on the Local Mac does not
affect or diagnose this capture attempt.

**Founder-delegated hotfix delivery is active.** Path A is closed for this incident and does not block
the narrow Platform hotfix. Platform PRs #30 and #31 and Infra PRs #2 and #3 are merged. Infra `main`
now has the bounded executor, rollback binding, symbolic preflight diagnostics and merged focused
successful-verifier test coverage. The first Local Mac preflight failed safely before any migration and
returned only `PREFLIGHT_QUERY_FAILED`.
The revised authority reconciled the profile prohibition: it used only the existing approved
`academy_prod_catalog_readonly` name without reading or exposing configuration values. That one revised
packet stopped at offline integrity before executor preflight, returned no underlying diagnostic and is
consumed. Its one offline-only corrective diagnostic is also consumed at forward-artifact verification.
No preflight/diagnostic retry, manual SQL grant, broad entitlement access or unrelated release scope is
authorised. The Platform-only immutable artifact attestation has passed; the Infra verifier static review
found only missing focused test coverage, and the focused test patch subsequently passed normal review and
merged. The latest source-only design found the existing verifier failure diagnostics insufficient, and
its exact three-file implementation passed local validation, is presented in PR #5, passed independent
literal-boundary review and merged normally. The current gate is source-only design of a potential fresh
non-retry Local Mac diagnostic; no Local Mac operation is authorised. A future apply packet remains
blocked unless a future fresh local execution authority is granted and its separately authorised executor
preflight returns PASS.

The fresh privacy-safe learner Analytics browser manifest is now captured in
`[[Audits/Academy-Learner-Analytics-Browser-Manifest-2026-11-13]]`: six absent Analytics `GET` paths and
one separate certificate frontend-path drift occur on initial page load, all with `404`. The current
learner gate is source-only API route reconciliation under
`[[Audits/Academy-API-Learner-Analytics-Browser-Manifest-Review-Authority-2026-11-13]]`; no learner
endpoint, alias or Frontend implementation is authorised.

Arena 2 remains one repository per lane. The Local Mac is not a lane and receives only executable
commands when an approved operation specifically requires it; no Local Mac executor, database or
production operation is currently authorised. The Platform-hotfix operations gate is at the authorised
source-only design of a potential fresh non-retry Local Mac diagnostic.

## 1.4 Infrastructure and non-secret connectivity register

This is the single operational map for required production connections. It records only purpose,
endpoint class, authentication model, owner, verification state, and rollback relationship. **Never
record passwords, tokens, private keys, connection strings, certificate private material, environment
values, learner data, account IDs, resource IDs, or secret values here.** Those remain only in the
approved AWS secret/configuration service and deployment controls.

### Current runtime and target-service register

| Component | Role and connection boundary | Current state | Required production control / owner |
|---|---|---|---|
| EC2 / Docker Compose | Runs the observed API, Tutor, Frontend, and embedding containers from `/opt/academy/docker`. A separate Caddy container is the reverse-proxy/gateway component. EC2 is the runtime release target, not the source of truth. | **Verified live:** API `local/academy-api:cognito-6c84d44-arm64` (healthy); Tutor `local/academy-tutor:mantle-2` (healthy); Frontend `local/academy-frontend:b6-20261114`; embedding service `ollama/ollama:0.5.7`; and Caddy `caddy:2-alpine`. Host audit observed 2 CPUs, 3.7 GiB RAM, and root disk 78% used with 4.6 GiB free. Direct host port exposure is recorded separately as a material boundary issue. | `academy-infra`: Compose/service definition, image selection, health checks, release/rollback, host hardening/capacity, and no secret logging. |
| API service | Authenticated HTTPS application boundary for learner, admin, commerce, certificate, asset, and governed analytics reads. | **Verified live** at source `6c84d44`; learner analytics/Admin entitlement repair is active G1 work. | `academy-api`: contract tests, tenant isolation, strict TLS to RDS, health/metrics, and controlled rollback image. |
| Tutor service | Authenticated Tutor boundary; may use RDS and the approved Mantle/embedding route, but no browser direct database/storage path. | **Verified live container**, source SHA not yet attested. A separate live Ollama embedding container is now verified, but the Tutor-to-Ollama/Mantle call path, model inventory, vector/index storage, corpus ingestion, and persistence remain unverified. | `academy-tutor` + `academy-infra`: map image-to-source, service route, IAM path, citations/fail-closed behavior, and recovery path. |
| Frontend service | Public learner/admin web UI. Browser calls only approved API/Tutor routes; it never connects directly to RDS, private S3, secrets, or privileged AWS services. | **Verified live container**, source SHA not yet mapped. Frontend redesign is deferred until backend readiness acceptance. | `academy-frontend`: later single frontend programme; `academy-infra`: public TLS/gateway and release routing. |
| Aurora PostgreSQL / RDS | Authoritative product database. API/Tutor connect using approved TLS and tenant/role controls. | **Verified live:** Aurora PostgreSQL 17.9, database `academy_production`, historical ledger head `20261116000000`; observed Aurora instance is private, encrypted, has 7-day backup retention and 60-second monitoring. The current cluster/instance posture reports single-AZ, no deletion protection, and no IAM database authentication. | `academy-infra` owns network/access/backup/PITR/rollback posture; application repositories own only tested query contracts. No empty-schema reconstruction or historical replay. |
| Cognito | Target identity provider and issuer/JWKS validation boundary for controlled cutover. | **Required, not yet production-accepted.** Supabase Auth remains the active live identity service until the single-Cognito cutover is accepted. | `academy-api`, `academy-frontend`, and `academy-infra`: canonical identity binding, single-issuer Cognito regression tests, user-pool/app-client/domain configuration, versioned release rollback evidence, and controlled cutover evidence. No dual-auth/token-acceptance path. |
| SES | Branded transactional email delivery boundary. | **Required, delivery acceptance not yet recorded.** | `academy-infra` owns verified sender/domain, DKIM/SPF/DMARC, IAM/send policy, bounce/complaint path, and observability; API owns idempotent send contracts and no secret logging. |
| S3 | Private objects for avatars, generated certificate artifacts, and progressive Voice Tutor assets. | **Target boundary; not accepted as a live general asset-delivery stream.** | `academy-infra` owns private bucket policy, encryption, versioning, lifecycle, IAM/KMS and audit; API owns authorization and short-lived approved delivery only. Browser never receives bucket credentials or unrestricted object paths. |
| Mantle / embedding path | Tutor text/embedding/citation capability. The compute/provider, vector/index storage, ingestion worker, and IAM route must be explicit before release. | **Partially verified:** a Compose embedding service runs `ollama/ollama:0.5.7` on EC2. The exact Tutor-to-Ollama/Mantle route, embedding model and model lifecycle, vector/index storage, corpus ingestion, worker/queue and persistence are unresolved. | `academy-tutor` + `academy-infra`: T1–T5 evidence, service/IAM path, data-store ownership, bounded ingestion, citations, refusal and fail-closed verification. |
| Public gateway, DNS, TLS and edge controls | Routes public learner/API traffic to the intended services; enforces TLS, origin/rate boundaries, and optional authorized asset edge delivery. | **Partially verified:** Caddy `caddy:2-alpine` is running on EC2. DNS ownership, TLS certificate lifecycle, upstream routing, public port exposure, WAF/rate limit/CORS posture, and rollback are not yet attested. | `academy-infra`: DNS, certificate lifecycle, reverse proxy/load balancer, WAF/rate limit/CORS posture, health routing, and rollback. |
| Build, image registry and deployment path | Produces immutable API/Tutor/Frontend artifacts and selects them for EC2 release. | **Release provenance is only partially attested**: API image maps to source; Tutor/Frontend do not yet. | `academy-infra`: registry/pipeline ownership, immutable image revision labels, promotion controls, SBOM/image scan policy, release/rollback evidence. |
| Secrets, IAM and KMS | Provides workload identity and encrypted configuration without static credentials in source/browser/logs. | **Required; detailed inventory not yet accepted.** | `academy-infra`: EC2 instance/workload roles, least privilege, secret rotation, KMS ownership, audit, and emergency revoke. |
| Observability and operations | Health, structured logs, metrics, alarms, tracing/correlation, and on-call release evidence. | API/Tutor runtime health is partially observed; complete contract not accepted. | `academy-infra` + service owners: governed logs with no learner/secret leakage, alarms, dashboards, smoke checks, and incident/rollback procedure. |
| Async/event processing | Certificate generation, asset ingestion, embedding/corpus jobs, and SES bounce/complaint handling require an explicit bounded worker/event design when enabled. | **Not yet inventoried; do not assume a worker or queue exists.** | `academy-infra` + owning service: choose and attest worker/queue/DLQ/idempotency/retry/monitoring only for an approved feature stream. |
| Payments/webhooks | Required only while commerce/FDE sales activation is in scope. | Existing commerce behavior is live-baseline protected; external provider and webhook topology are not re-attested here. | `academy-api` + `academy-infra`: signature verification, idempotency, state readback, secret boundary, audit, and rollback. |

### Required connection matrix

| From | To | Allowed purpose | Authentication and data rule | Acceptance evidence |
|---|---|---|---|---|
| Browser | Frontend public endpoint | Render learner/admin UI. | TLS only; no database, private-bucket, or privileged AWS connection. | Browser smoke and TLS/gateway evidence. |
| Browser / Frontend | API public endpoint | Authenticated product requests. | Bearer/session only; frontend uses governed API contracts and no embedded secrets. | Contract/browser tests; CORS/rate-limit evidence. |
| API | RDS | Tenant-scoped product reads/writes. | Strict TLS; least-privilege runtime access; transaction tenant context; no direct manual production query from application flow. | API integration/release smoke; access/rollback evidence. |
| Tutor | RDS | Approved Tutor state/corpus reads and writes only. | Strict TLS and approved role policy; no obsolete DB route or no-verify TLS. | T1/T2 evidence and Tutor release smoke. |
| API / Tutor | Cognito | Controlled single-issuer token/JWKS validation at cutover. | Verified issuer/audience; canonical identity binding; no token logging and no dual-auth acceptance. | A1/F1 cutover evidence and versioned release rollback exercise. |
| API | SES | Transactional email only. | IAM/workload identity; verified sender; no static credentials or recipient leakage in logs. | Send, bounce/complaint, idempotency and support-path evidence. |
| API | Private S3 / approved edge | Authorized avatar, certificate, and Voice Tutor delivery. | IAM plus learner/tenant/entitlement check; short-lived approved delivery only; no direct browser bucket access. | A6, I5 and V1–V6 acceptance. |
| Tutor | Mantle / embedding and vector path | Bounded text, retrieval, citation and approved corpus work. | IAM/workload identity; approved data boundary; no learner-code execution. | T1–T5 acceptance. |
| CI/CD | Image registry → EC2 | Build, scan, promote, deploy and rollback immutable images. | Least-privilege deployment identity; image revision/source provenance required. | Release manifest, health check and rollback evidence. |
| Infrastructure control plane | RDS/EC2/S3/Cognito/SES | Provision and change approved resources. | Version-controlled IaC/change path, review, least privilege and rollback; never manual secret capture in tracker. | Reviewed plan/apply record and post-change verification. |

### Production completion prerequisites beyond the named services

1. **Networking and edge:** a named owner for DNS, TLS certificates, gateway/load balancer or reverse
   proxy, WAF/rate limiting, CORS, security groups and egress controls.
2. **Workload identity and secrets:** IAM roles, KMS, secret/config reference ownership, rotation,
   revocation and log-redaction controls. The tracker records references and owners—not secret values.
3. **Release engineering:** immutable image provenance for API, Tutor and Frontend; registry,
   automated build/test/scan/promotion pipeline; explicit EC2 deployment and rollback runbook.
4. **Resilience:** RDS automated backups/PITR and restore test, snapshot/rollback posture, S3
   versioning/lifecycle/restore path, health checks, alarms and documented incident ownership.
5. **Tutor/embedding architecture:** explicit provider/compute, vector/index storage, corpus ingestion,
   worker/queue/DLQ policy where needed, IAM, citation, safety and fail-closed evidence.
6. **Email operations:** SES sender/domain verification, DKIM/SPF/DMARC, bounce/complaint event
   handling, support workflow and delivery observability.
7. **Asset delivery:** private S3 object lifecycle, certificate generation/storage, avatar policy, and
   Voice Tutor manifest-to-authorized-delivery path. Cloud/edge delivery is required only if selected
   as the approved authorized-delivery implementation.
8. **Operational acceptance:** defined SLO/alert ownership, audit retention, rollback exercise,
   vulnerability/image hygiene and a named production release approver.

### DNS and email-delivery register — Wix authoritative zone

Wix is the authoritative DNS owner for `quintt.co.in` through nameservers `ns4.wixdns.net` and
`ns5.wixdns.net`. This register reflects a Founder-supplied read-only zone snapshot. It is an
ownership/classification record, not permission to mutate DNS. **Do not copy DNS verification tokens,
DKIM public-key material, ACME values, or provider verification values into this tracker.**

| DNS/service group | Observed public record posture | Delivery interpretation and required control |
|---|---|---|
| Academy public ingress | `api.quintt.co.in`, `learn.quintt.co.in`, and `www.learn.quintt.co.in` are A records to the same public target `15.252.127.161`. | This is consistent with a shared EC2/Caddy ingress endpoint, but DNS alone does not prove Caddy upstream routing, TLS certificate ownership, host-header behavior, CORS, rate limits, or security-group path. Validate those read-only before any DNS change. |
| Corporate apex and `www` | Apex and `www.quintt.co.in` resolve to separate public A targets. | Treat as a distinct corporate-site routing concern; do not change while Academy delivery is being stabilized. |
| Legacy/other web aliases | `academy` points to Fly; `app`, `portfolio`, and `try` point to Vercel; `login` points to an Okta custom-domain target. | These records are not evidence of current Academy runtime ownership or Cognito cutover. Each requires an owner/retention decision before modification or removal. |
| ACME and platform-verification records | ACME/Fly/Vercel ownership records exist for multiple names. | Retain until the named certificate/platform owner confirms they are unused; premature removal can break renewal, validation, or another live property. |
| Academy email / SES indicators | Three SES DKIM CNAME selectors and SES SPF sender subdomains are published. | DNS proves intended SES-domain authentication only; it does not prove SES identity verification, production send authorization, region, IAM path, bounce/complaint handling, or successful delivery. |
| Corporate mailbox and other senders | Zoho MX/SPF records and additional ZeptoMail, Resend, and other mail-routing/DKIM records are present. | Multiple email providers exist in the zone. The Academy SES stream must use an explicitly named sender subdomain and not disturb corporate mailbox/mail-provider records. |
| DMARC | The observed root DMARC policy is monitoring-only (`p=none`). | Preserve during inventory. Any alignment/enforcement change requires a separate sender inventory, delivery evidence, rollback plan, and Founder approval. |

**DNS/email acceptance rule.** `academy-infra` is the intended owner for the infrastructure-as-code
or governed change path, but Wix remains the registrar/authoritative zone control plane. Before an
Academy DNS, TLS, Cognito-domain, SES, or asset-delivery change, record: the hostname/subdomain,
purpose, target class, owner, authentication/verification method, test, rollback record, and whether
any other product relies on it. Credentials and verification values remain outside the tracker.

### Caddy routing, TLS and public-boundary evidence

A bounded read-only EC2 audit establishes the current ingress boundary below. It does not authorize
Caddy, DNS, certificate, firewall, or application routing changes.

| Boundary | Verified evidence | Remaining requirement |
|---|---|---|
| Listener and network mode | Caddy runs in host-network mode; the EC2 host listens on TCP 80 and 443. Caddy therefore has no Docker published-port map of its own. | Record host firewall/security-group ownership and verify that only intended public paths are exposed. |
| Caddy to application network | API, Frontend, Tutor, and Ollama containers are on `docker_default`. Exact Caddy loopback mappings are now verified: `127.0.0.1:3000` → Frontend container port 3000; `127.0.0.1:8000` → API container port 3000; `127.0.0.1:8001` → Tutor container port 3001. Caddy does not proxy the Ollama port. | Preserve this mapping as the release baseline; route changes require named smoke and rollback evidence. |
| Direct container-port exposure | API is published on host TCP 8000, Frontend on 3000, Tutor on 8001, and Ollama on 11434; all bind `0.0.0.0` and IPv6 rather than loopback only. This means Caddy is **not** the sole host-level ingress boundary. | **Material security gate:** read-only verify AWS security-group ingress and legitimate operator/deployment dependencies. Before production acceptance, approve a rollback-safe restriction that leaves only intended public ingress exposed and binds internal Caddy upstreams to loopback/private access. Do not change ports or security groups ad hoc. |
| Persistence and capacity | Caddy persists `/data` and `/config` in named local volumes; Ollama persists `/root/.ollama` in the named embedding-cache volume. Docker reports 53 images using about 10 GiB, with roughly half image storage reclaimable; root disk has 4.6 GiB free. | Identify backup/restore expectation for Caddy certificate state and Ollama model cache; set capacity/cleanup policy. No Docker image/volume cleanup without a rollback/redeploy plan. |
| Configured Academy hostnames | Caddyfile contains `api.quintt.co.in`, `learn.quintt.co.in`, `www.learn.quintt.co.in`, and `quintt.co.in`. | Classify the apex route separately because its current public DNS target differs from the Academy API/learner target. |
| TLS | Caddy has no explicit `tls` directive, consistent with automatic HTTPS. Read-only public checks observed valid Let's Encrypt certificates for API, learner, and canonical learner `www` names, each with matching single-name SAN; all observed certificates expire `2027-01-31` UTC. | Record certificate renewal ownership/alerting and validate renewal/rollback without changing current ACME records. |
| Public route behavior | `https://api.quintt.co.in/` reaches the ingress and returns unauthenticated root `404`; `https://learn.quintt.co.in/` redirects to `/auth`; `https://www.learn.quintt.co.in/` permanently redirects to canonical learner host. | Run named authenticated API/learner smoke paths only after the relevant release; keep current route behavior as baseline. |
| Caddyfile controls | Compression (`encode`) is configured. No Caddyfile `header` or `rate_limit` directive was observed; public root-header check did not return HSTS. | Determine whether security headers, rate limiting, WAF, and CORS are enforced by Caddy, application code, or an external layer before adding/replacing any control. |

### AWS control-plane register — non-secret operational metadata

The tracker must hold the internal, non-secret connection and ownership detail needed for development,
operations, IaC, incident response, and rollback: AWS account ID, region, resource names/IDs/ARNs,
endpoint addresses, bucket names, image digests, IAM role/policy names, network identifiers/rules,
and configuration references are operational metadata, not credentials. Store them here or in a linked
internal register once read-only evidence is obtained. **Never store secret values, passwords, tokens,
private keys, IAM access keys, database connection strings, full environment values, learner data, or
raw secret/parameter contents.**

| Area | Read-only AWS control-plane evidence | Required disposition |
|---|---|---|
| Scope of inventory | AWS Resource Explorer reports a complete current result set for the configured inventory view. It includes Academy-relevant EC2, Aurora/RDS, S3, Cognito, SES, KMS, logs, Lambda and X-Ray resources alongside potentially legacy/unrelated App Runner, Athena, ElastiCache, MemoryDB and other resources. | Every resource must be classified as Academy active, Academy retained/legacy, another product, or retire candidate before modification. Resource existence alone is not product ownership. |
| EC2 | Two running ARM instances are present: the Academy web instance is `t4g.medium` with an attached instance profile and the `academy-web` security group; a separate `t4g.small` uses `launch-wizard-1` and remains unclassified. | Map the second instance to owner/purpose before changing shared VPC or security controls. Record instance IDs, role/profile, EIP and subnet in the internal register. |
| Public ingress security group | `academy-web` permits public IPv4 TCP only on 80, 443 and 22; it has unrestricted outbound. The Academy web instance has this group attached. | This confirms current AWS IPv4 ingress blocks direct API/Frontend/Tutor/Ollama host ports despite their Docker host bindings. Keep Caddy as the intended external application ingress; separately review public SSH necessity, egress least privilege, IPv6 posture and host firewall. |
| VPC observability | One VPC, three subnets, one internet gateway, no NAT gateway, and no VPC Flow Logs were reported. | Establish whether the Academy host is intentionally public-subnet only; decide NAT/private-subnet strategy and add flow-log/observability coverage through approved IaC. |
| Aurora/RDS resilience | The observed private encrypted Aurora PostgreSQL instance is not publicly accessible, has 7-day backup retention, 60-second monitoring, one attached security group, and reports no deletion protection or IAM database authentication. | Confirm writer/reader topology, restore test, retention/RPO/RTO, deletion-protection decision and least-privilege database access plan. Do not mutate the live schema for this audit. |
| S3 | Four buckets are present in `ap-south-1`; all report account-level/bucket public-access blocks. Two have versioning enabled; one uses KMS default encryption and the others report SSE-S3. Public-policy status is unresolved by the current identity. | Map each bucket name/ARN to avatar, certificate, voice, logs or other owner; verify bucket policy, ownership controls, lifecycle/restore, KMS key and authorized-delivery path before feature use. |
| Cognito | One user pool exists. | Record pool ID/ARN, domain, app-client IDs, token issuer/JWKS, callback/logout URLs, groups, identity-link relationship and rollback posture in the internal register; never record client secrets. |
| SES | Production access and sending are enabled; two email identities and one configuration set are present. | Record identity/configuration-set names, region, sender subdomain, DKIM status, event destinations, bounce/complaint path, IAM sender role and support owner. |
| Image supply chain | No ECR repositories were found in this inventory. | Current EC2 images are locally tagged; establish the non-ECR build/source/provenance/promotion path before accepting any API/Tutor/Frontend release. |
| Observability and audit | Two log groups and X-Ray resources exist, but no CloudWatch alarms, CloudTrail trails, AWS Backup vaults, Config recorders, or load balancers were reported. | Establish alarms, audit trail, configuration tracking, backup governance and release observability through the infrastructure stream. |
| Configuration and encryption | Three KMS keys are present. No Secrets Manager or SSM Parameter Store entries were returned by the current inventory. | Record key aliases/ARNs and actual configuration/secret ownership references; determine where runtime configuration is managed without extracting secret values. |

### AWS non-secret detailed register — archive review 2026-11-18

**Evidence source and handling.** This register is a read-only extraction of the Founder-provided Drive
folder `quintt-aws-nonsecret-inventory-20261118T132851Z`, captured `2026-11-18T13:28:51Z` for
`ap-south-1`. It records non-secret operational metadata only. It does **not** reproduce Cognito
message templates, any learner attributes, raw parameters, secret values, database usernames, or
connection strings. Classification is evidence-based: an Academy name, `Project=Quintuple Academy`
tag, or a verified runtime link supports an Academy classification; inventory presence alone does not.
No resource, deployment, DNS, security group, IAM policy, or application configuration was modified.

| Area | Exact registered metadata | Classification / verified state | Connection boundary, owner, and outstanding evidence |
|---|---|---|---|
| Account / region | AWS account `486208158119`; region `ap-south-1`. | Internal production inventory scope. | Use solely for approved operational references; no credentials are stored in this tracker. |
| Academy production EC2 | `academy-prod`: instance `i-0579175ec2a89dfcf`; `t4g.medium`; AMI `ami-0ad4556e30d575c12`; launched `2026-11-12T15:39:41Z`; VPC `vpc-0253b48cf072eeb6a`; subnet `subnet-01282b69b7e9dc178` (`ap-south-1c`); private IP `172.31.20.115`; EIP `15.252.127.16` / allocation `eipalloc-0ccf955e13f3d4e29` / association `eipassoc-0285567442dc23648`; ENI `eni-017e612d9bcc2058d`; public DNS `ec2-15-252-127-16.ap-south-1.compute.amazonaws.com`; SG `academy-web` / `sg-072aa0f61e066bfc9`; root EBS `vol-01c0fa6baf6d3438d` (gp3, 20 GiB, unencrypted, source snapshot `snap-07074a8aab80a50b8`, delete-on-termination **false**). | **Academy active.** Instance/EIP/SG are the verified live EC2/Caddy runtime boundary. | `academy-infra` owns release, rollback, host hardening and volume strategy. EIP `15.252.127.16` is not the Academy DNS A-record target recorded in the Wix snapshot (`15.252.127.161`); reconcile DNS-to-instance routing before any endpoint or EIP change. Confirm EBS backup/restore and encryption posture through an approved change plan—do not mutate from inventory evidence. |
| Other EC2 / website runtime | `website-prod`: instance `i-0314d4a233bfe89d7`; `t4g.small`; AMI `ami-060452f4629e2e17d`; launched `2026-11-10T16:21:07Z`; same VPC/subnet; private/public IPs `172.31.29.247` / `65.0.128.242`; ENI `eni-03be1a7ff16f77cce`; public DNS `ec2-65-0-128-242.ap-south-1.compute.amazonaws.com`; SG `launch-wizard-1` / `sg-05dd275ac7f9ad4d1`; encrypted gp3 root EBS `vol-01de447b7326da7bf` (20 GiB, KMS key `arn:aws:kms:ap-south-1:486208158119:key/0e7f83f3-dbd3-4a88-80d6-6d8cceafb259`, delete-on-termination true). | **Another product / unclassified.** No Academy runtime evidence links this instance to Academy. | Identify product owner/purpose before modifying shared VPC, routing, IAM, or common controls. |
| VPC and public-subnet topology | Default VPC `vpc-0253b48cf072eeb6a`, CIDR `172.31.0.0/16`, DHCP options `dopt-0bc7de0b0ee35a66a`; main route table `rtb-0b11c1469524f0f82` with `0.0.0.0/0` to IGW `igw-0ec45d492b5f7bf93`; default NACL `acl-0a52db05ab64f694e` permits all IPv4 ingress/egress under rule 100. Subnets: `subnet-0d348bb0f21b9d5e3` / `172.31.32.0/20` / `ap-south-1a`; `subnet-053ca575c24a4ee9e` / `172.31.0.0/20` / `ap-south-1b`; `subnet-01282b69b7e9dc178` / `172.31.16.0/20` / `ap-south-1c`; each maps public IPv4 on launch. | **Shared production substrate; Academy active use verified only for `subnet-01282b69b7e9dc178`.** No NAT gateway or VPC Flow Logs in inventory. | `academy-infra` must treat topology controls as shared until the website instance is classified. Establish owner/rollback plan before subnet/NACL/route/IGW changes; consider approved flow-log and public/private topology review. |
| Security groups and database path | `academy-web` / `sg-072aa0f61e066bfc9` / `arn:aws:ec2:ap-south-1:486208158119:security-group/sg-072aa0f61e066bfc9`: public IPv4 TCP 22, 80, 443; all-protocol IPv4 egress. `default` / `sg-0226d0313ce945f4c`: TCP 5432 from `academy-web`, plus self-referenced all protocols; all IPv4 egress. `launch-wizard-1` / `sg-05dd275ac7f9ad4d1`: public IPv4 80/443. `academy-tts-gpu-sg` / `sg-0664922bd8f4d925c`: TCP 22 and 8000 only from IPv6 `2401:4900::/32`. | `academy-web` and `default` are **Academy active** because the production EC2 and Aurora attach to them. `launch-wizard-1` is **another product / unclassified**. `academy-tts-gpu-sg` is **Academy retained/legacy candidate** only by name; no instance attachment or runtime link was evidenced. | Caddy/EC2 evidence plus `academy-web` confirms the intended public path is TCP 80/443. Public SSH, unrestricted egress, default-SG reuse, IPv6 posture, and the TTS SG need a rollback-safe, owner-approved review; no security-group change is authorized here. |
| Aurora PostgreSQL | Cluster `academy-prod` / ARN `arn:aws:rds:ap-south-1:486208158119:cluster:academy-prod` / resource ID `cluster-A5UP73DQP7FESMDENDDK6EB7R4`; writer `academy-prod-instance-1` / ARN `arn:aws:rds:ap-south-1:486208158119:db:academy-prod-instance-1` / resource ID `db-EAZI4F5IYHRQELB5PY7KEN3O3M`; engine `aurora-postgresql` 17.9, provisioned, port 5432. Writer endpoint `academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com`; reader endpoint `academy-prod.cluster-ro-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com`; instance endpoint `academy-prod-instance-1.cv0uuouw4aqm.ap-south-1.rds.amazonaws.com`; hosted zone `Z2VFMSZA74J7XZ`. VPC SG `sg-0226d0313ce945f4c`; DB subnet group `default` / ARN `arn:aws:rds:ap-south-1:486208158119:subgrp:default` across all three listed subnets. KMS key `arn:aws:kms:ap-south-1:486208158119:key/fe544e13-4196-4df1-a592-f9910202fdb7` (`alias/aws/rds`). | **Academy active.** `Project=Quintuple Academy` and `Environment=Production` tags, verified live database use, and network linkage establish purpose. Private, encrypted, writer-only topology; backups 7 days; enhanced monitoring 60 seconds / role `arn:aws:iam::486208158119:role/rds-monitoring-role`; Performance Insights enabled (465-day retention); no public access, IAM DB auth, deletion protection, HTTP endpoint, or local write forwarding. | API/Tutor only through the approved private TLS route; `academy-infra` owns backup/PITR, SG, monitoring, restore and rollback posture. Validate restore exercise, delete-protection decision, endpoint use (writer vs reader), and least-privilege runtime database role without recording credentials. |
| S3 — Academy assets | `quintt-academy-avatars-prod-486208158119-ap-south-1-an` / `arn:aws:s3:::quintt-academy-avatars-prod-486208158119-ap-south-1-an`; `quintt-academy-certificates-prod-486208158119-ap-south-1-an` / `arn:aws:s3:::quintt-academy-certificates-prod-486208158119-ap-south-1-an`; `quintt-academy-voiceovers` / `arn:aws:s3:::quintt-academy-voiceovers`. All report block-public-access protections and bucket-owner-enforced ownership controls. Avatar and voiceovers default to AES256; certificates default to SSE-KMS with `arn:aws:kms:ap-south-1:486208158119:alias/aws/s3`. Avatar and certificates versioning are enabled; voiceovers versioning output is empty (do not infer state). Archive inventory returned policy/lifecycle/replication as `NOT_AVAILABLE_OR_ACCESS_DENIED`; logging output was empty. | **Academy active** by exact purpose names. Existence does not yet prove application wiring or authorized delivery use. | `academy-infra` owns policy, lifecycle, restore, KMS and audit; API owns authorization/short-lived delivery. Obtain read-only policy/lifecycle/replication and application-reference evidence before relying on any bucket in a release. |
| S3 — website transfer | `quintt-website-transfer-10nov2026` / `arn:aws:s3:::quintt-website-transfer-10nov2026`; AES256 default encryption; block-public-access and bucket-owner-enforced ownership controls; versioning output empty; policy/lifecycle/replication unavailable in archive; logging output empty. | **Another product / retire candidate pending owner confirmation.** Name indicates website-transfer work, not an Academy runtime link. | Determine purpose, retention, legal/rollback need, and product owner before deletion or policy change. |
| Cognito / custom messaging | User pool `User pool - qbsbuz`, ID `ap-south-1_EnA8V10rK`, ARN `arn:aws:cognito-idp:ap-south-1:486208158119:userpool/ap-south-1_EnA8V10rK`; issuer/JWKS base is `https://cognito-idp.ap-south-1.amazonaws.com/ap-south-1_EnA8V10rK`; deletion protection active; email is required and auto-verified; email sign-in; groups file empty. App client `academy-web`, ID `2ij10slqa3pmmbuaqds375ste6`, OAuth authorization-code flow, callback/logout `https://learn.quintt.co.in`, scopes `openid`, `email`, `phone`, Cognito provider, token revocation enabled. Custom-message Lambda `academy-cognito-custom-message-v1` / ARN `arn:aws:lambda:ap-south-1:486208158119:function:academy-cognito-custom-message-v1`, Node.js 22.x, handler `index.handler`, 128 MiB/10 sec, non-VPC, role `arn:aws:iam::486208158119:role/academy-cognito-custom-message-v1-role`; log group `/aws/lambda/academy-cognito-custom-message-v1` / ARN `arn:aws:logs:ap-south-1:486208158119:log-group:/aws/lambda/academy-cognito-custom-message-v1` (no retention value reported). | **Academy retained / cutover candidate; not active live identity.** It is configured for Academy, but Supabase Auth remains active production identity until A1/F1 controlled cutover acceptance. No Cognito hosted UI domain or resource-server evidence was present in this archive. | `academy-api`, `academy-frontend`, `academy-infra` own canonical identity binding, single-issuer audience/JWKS validation, client-secret boundary, browser canary and versioned release rollback evidence. No dual-auth/token-acceptance path. Do not infer a domain or record a client secret. Set Lambda/log retention, message-content/privacy and operational ownership only through approved review. |
| SES transactional sending | SES production access/sending enabled; transactional mail; region `ap-south-1`; account status `HEALTHY`; identities `quintt.co.in` (domain) and `admin@quintt.co.in` (address), both verified and sending-enabled. Domain DKIM successful/signing enabled; configuration set `my-first-configuration-set`; feedback forwarding enabled. Custom MAIL FROM `mail.quintt.co.in` is configured but reports `FAILED`, with default-value fallback on MX failure. Account suppression covers bounce and complaint; VDM engagement metrics and optimized shared delivery enabled. | **Academy retained / delivery candidate.** Academy branding and learner URL provide intended purpose, but current live API send path, event destinations and operational handling remain unverified. The failed MAIL FROM state is a material delivery prerequisite. | `academy-infra` owns sender/DNS/DKIM/DMARC, configuration-set event destinations, bounce/complaint runbook and support owner; API owns idempotent sending and recipient-data-safe logs. Reconcile `mail.quintt.co.in` with Wix records and correct only through an approved DNS/SES rollback plan. |
| IAM workload identities | `academy-prod` has instance profile `academy-tutor` / ID `AIPAXCNCDXGTUJFEPFHSE` / ARN `arn:aws:iam::486208158119:instance-profile/academy-tutor`, using role `academy-tutor` / ID `AROAXCNCDXGTRH2GYR3XC` / ARN `arn:aws:iam::486208158119:role/academy-tutor`; managed policy `AcademyVoiceoversPresignRead` / `arn:aws:iam::486208158119:policy/AcademyVoiceoversPresignRead`; inline policy name `academy-tutor`. `website-prod` uses profile/role `website-ec2-ssm-role` / profile ID `AIPAXCNCDXGT7BLUMBUYJ` / role ID `AROAXCNCDXGTTUYTSNDIK`, with `AmazonSSMManagedInstanceCore`. | `academy-tutor` profile/role and named voiceover policy are **Academy active** (attached to verified Academy EC2), although policy documents were not extracted. The website SSM role is **another product / unclassified**. | `academy-infra` must review effective least privilege and inline/managed policy documents through an approved non-secret policy audit. Preserve no-static-credential boundary; do not infer permissions from names alone. |
| KMS | Customer-resource links evidence `alias/aws/rds` target key `fe544e13-4196-4df1-a592-f9910202fdb7` for Aurora and `alias/aws/ebs` target key `0e7f83f3-dbd3-4a88-80d6-6d8cceafb259` for the website volume. AWS-managed aliases also include `alias/aws/s3`, `alias/aws/ssm`, and service aliases for DynamoDB, EFS, ES, Glue, Kinesis Video, Redshift and X-Ray. | RDS key is **Academy active** by Aurora linkage; website EBS key is **another product / unclassified**. Remaining aliases are service defaults, not application-ownership evidence. | Record key policy/rotation and actual workload use only from a permitted metadata audit; never extract key material or secret data. |
| Observability / audit / event control | `RDSOSMetrics` / ARN `arn:aws:logs:ap-south-1:486208158119:log-group:RDSOSMetrics`, retention 30 days, supports enhanced RDS monitoring. Lambda group is above. EventBridge default bus ARN `arn:aws:events:ap-south-1:486208158119:event-bus/default`. Inventory reports zero CloudWatch alarms, CloudTrail trails, Config recorders, AWS Backup vaults, load balancers and ECR repositories; no EventBridge rules. | `RDSOSMetrics` is **Academy active** through Aurora monitoring. Lambda log group is **Academy retained/cutover candidate**. Default EventBridge bus and zero-count controls are **unclassified or absent in this capture**, not evidence of account-wide non-use. | `academy-infra` must establish alarm/audit/configuration/backup strategy and retention without treating inventory omission as a guarantee. Current EC2 release artifacts remain locally tagged; image registry/provenance/promotion stays an open release-control requirement. |
| Other discovered control-plane resources | App Runner autoscaling configuration (details unavailable), Athena `AwsDataCatalog` and `primary` workgroup, MemoryDB/ElastiCache identities, X-Ray group/sampling rule, and Resource Explorer results were not linked to a verified Academy deployment by this archive. | **Another product / unclassified** pending evidence. | Do not modify or retire. Identify owning product and retention need first. |

**Archive-review conclusions and open controls.** The detailed archive confirms a concrete Academy EC2 →
`academy-web` SG → private Aurora SG boundary, the Cognito/Lambda configuration intended for cutover,
three named Academy asset buckets, SES sender posture, and the Academy EC2 workload identity. It does
not establish whether Cognito/SES/S3 are wired into the deployed API, whether any browser is using
Cognito, the source/deployment provenance for Tutor and Frontend, or a complete account-wide control
inventory. The DNS target-versus-EIP discrepancy, public SSH, unencrypted Academy root volume,
Aurora deletion protection being off, failed SES custom MAIL FROM, missing/unknown S3 policy and
lifecycle data, absent alarm/audit/backup controls, and unverified resource ownership are recorded as
**read-only decision gates**, not remediation authorization.

## 2. Gate status and delivery crosswalk

| Gate | Status | Active purpose |
|---|---|---|
| G1 — Platform/live-service remediation | **REBASELINED / IN PROGRESS** | Repair named Analytics and Admin failures against deployed EC2 API and live RDS; preserve working learner, FDE, payment, and content behavior. |
| G2 — API contracts | **VALID REQUIREMENTS / NOT YET ACCEPTED** | Auth, FDE activity, analytics, commerce, operational, and Voice Tutor API contracts. |
| G3 — Tutor and FDE corpus | **VALID REQUIREMENTS / NOT YET RE-ATTESTED** | Verify the deployed Tutor route and complete required corpus/safety acceptance. |
| G4 — Infrastructure and operations | **VALID REQUIREMENTS / NOT YET ACCEPTED** | Gateway/IAM/security/observability controls plus private Voice Tutor delivery foundation. |
| G5 — Backend production acceptance | **NOT YET ACCEPTED** | Integrated API/Tutor/RDS/analytics/commerce/rollback release evidence. |
| G6 — Frontend final phase | **VALID REQUIREMENTS / NOT YET ACCEPTED** | Cognito browser canary, FDE sandbox, Analytics/Admin UI, Founder browser acceptance, and Voice Tutor UI. |
| G7 — Learner pilot and production-live completion | **NOT STARTED** | Named pilot, observation, rollback readiness, and Founder broader-rollout decision. |

### Current delivery streams

| Priority | Stream | Gates primarily satisfied |
|---:|---|---|
| 1 | Analytics live-flow repair | G1, A3, G5, F3, F4 |
| 2 | Admin module live-flow repair | G1, A5, G5, F4 |
| 3 | Cognito cutover | A1, G3/G4 controls, F1, F4, L7 |
| 4 | SES email delivery | A5, G4, G5, F4, G7 support outcome |
| 5 | Private S3 avatar/certificate and Voice Tutor delivery | A6, I5, F5, V1–V6, L4 |
| 6 | EC2 release provenance, focused smoke tests, rollback evidence | A5, G5, G7 |

## 3. Gate 1 — Platform and live-service remediation

**Objective:** repair only named production failures against the deployed EC2/RDS baseline. Do not
rebuild already working RDS learner/content/FDE capabilities from synthetic CI failures.

| Work item | Requirement | Completion evidence |
|---|---|---|
| G1.1 | Analytics | Map the exact learner Analytics screen/action to its deployed frontend request, API route, RDS read model, response, and rendered state; repair only the established failure. |
| G1.2 | Admin | Name each non-working admin registration/management flow; validate authorization, API route, response, and screen behavior before changing source. |
| G1.3 | Regression protection | Focused changed-flow tests and EC2 release smoke checks preserve AI Governance, FDE, progress, payment, and existing learner behavior. |
| G1.4 | RDS boundary | Production changes use the proven RDS schema and ledger. No empty-schema reconstruction or historical migration replay is used as a production acceptance condition. |

## 4. Gate 2 — API contracts

These remain required even where source exists. They are not archived or implied complete.

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| A1 | Auth regression contract | Tests prove single-issuer Cognito acceptance with canonical identity binding, unlinked Cognito denial, disabled lazy provisioning, database-authoritative roles, transaction-local authenticated RLS, and a versioned release rollback exercise—not dual-auth/token acceptance. |
| A2 | FDE lesson/activity API contract | API returns FDE runtime/activity metadata, accepts only explicit bounded artefact submissions, and never executes learner code. |
| A3 | Governed analytics API | Admin-gated, tenant-safe analytics endpoints consume Platform read models; responses contain no raw credentials, answer keys, or cross-tenant data. |
| A4 | Commerce proof | Controlled test order plus authoritative persisted-state readback prove the FDE enrollment/payment transition before legacy FDE enrollment/payment work is marked complete. |
| A5 | Operational boundary | Health, metrics, gateway scope, Tutor routing, error handling, and rollback contracts are documented and tested. |
| A6 | Voice Tutor delivery API | Tenant/entitlement-aware API returns a versioned lesson/block availability manifest. Only `READY` assets receive a short-lived authorized delivery path; unavailable assets return status only and never expose S3 keys, credentials, or unrestricted paths. |

The deployed strict-TLS API boundary must not be weakened. Cognito source presence is not Cognito
cutover acceptance, and no dual-auth/token-acceptance path is permitted.

## 5. Gate 3 — Tutor and FDE corpus

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| T1 | Read-only Tutor topology audit | Actual DB host/role, CA/TLS status, service URL, Mantle/IAM configuration, and deployed image are measured without mutation. |
| T2 | Strict Aurora Tutor cutover | Tutor uses the approved Aurora writer/reader policy, validates regional CA and hostname, and does not use Supabase, obsolete internal DB routing, or no-verify TLS. |
| T3 | Mantle text canary | One bounded real text turn succeeds through the established IAM/Mantle route with citations and fail-closed behavior. |
| T4 | FDE corpus ingestion | FDE lesson material is chunked/embedded and citable; answer keys, assessment banks, trainer-only content, and forbidden attack detail are excluded. |
| T5 | FDE Tutor safety | Code is read but not executed; FDE refusal classes are tested for exploit, escape, and bypass requests. |

## 6. Gate 4 — infrastructure and operational controls

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| I1 | Tutor route and gateway scope | Canonical public/internal Tutor route, exposed services, rate limits, and failure boundaries are explicit and tested. |
| I2 | IAM and secret posture | Mantle uses instance-role access; no static AWS credential is introduced; RDS/Tutor/API secrets are never logged or committed. |
| I3 | Security-group tightening | Least-privilege rules are applied only after required support/deployment access and rollback paths are proven. |
| I4 | Observability contract | API/Tutor metrics and governed analytics source data are available without dependency on the retired Metabase host. |
| I5 | Private progressive Voice Tutor delivery foundation | Approved pre-generated assets are stored privately with encryption/versioning. Ingestion validates manifest identity/integrity before `READY`; delivery uses approved API/edge authorization only. No public objects, browser credentials, direct frontend bucket access, or unrestricted listing. |

## 7. Gate 5 — backend production acceptance

Before frontend final acceptance, Founder-controlled production evidence must show:

1. API and Tutor use approved strict-TLS RDS connectivity.
2. Mantle-only text Tutor passes citation and fail-closed checks.
3. FDE lesson metadata/activity and safe corpus boundaries are live.
4. Governed analytics APIs are available and admin-gated.
5. Commerce proof is complete if FDE sales activation is in scope.
6. The declared Voice Tutor launch cohort has manifest-validated `READY` availability, private delivery, authorized API playback, and correct unavailable-state dependencies.
7. Rollback image/configuration, snapshot posture, and runtime health are recorded.
8. No learner/bulk Cognito message has been sent before the named pilot decision.

## 8. Gate 6 — frontend final phase

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| F1 | Cognito frontend canary | Founder signs in through the browser Cognito path and lands on the canonical account, not a newly provisioned identity. |
| F2 | FDE client sandbox | Pyodide/browser-TypeScript components run client-side in Web Workers with pinned assets, bounded output, and explicit submission only. |
| F3 | Analytics and Ops UI | UI consumes governed API analytics contracts only; no direct database access. |
| F4 | Founder UI acceptance | Admin/profile/org/B2B/progress surfaces, FDE lesson path, sandbox behavior, Tutor path, and rollback path pass in a real browser. |
| F5 | Voice Tutor playback and unavailable state | Learner text remains canonical while UI always displays Voice Tutor and consumes only the authorized API availability/playback manifest. `READY` block/segment controls, captions/transcript access, clear text-first unavailable state, any common-cue non-substitute fallback, and no-direct-S3 boundary are Founder-browser verified. |

## 9. Gate 7 — learner pilot and production-live completion

| Step | Rule |
|---|---|
| L1 | Founder explicitly approves a small named learner pilot after Gate 6 passes. |
| L2 | Send one branded reset at a time; never bulk-reset first. |
| L3 | Verify each pilot learner’s canonical link, frontend login, progress, FDE access, and support outcome. |
| L4 | Verify authorized Voice Tutor playback for `READY` assets and a clear text-first unavailable state for missing assets, correct language/segment binding, any common-cue boundary, and no direct S3 exposure for each named pilot learner where voice is in scope. |
| L5 | Observe API/Tutor/analytics/voice-delivery failures and rollback readiness before expanding the cohort. |
| L6 | Authorize broader learner rollout only from pilot evidence. |
| L7 | Consider Supabase Auth retirement only after full migration, an observation period, and separate Founder approval. |

## 10. Progressive Voice Tutor delivery track

Voice Tutor is progressive pre-generated narration, not live/learner-specific interaction. Text/course
completion and AI Governance/FDE progression never depend on audio availability. A global asset count
is not a launch prerequisite: each declared launch cohort must pass V1–V6; unavailable segments remain
text-first and explicitly unavailable.

| ID | State | Required result |
|---|---|---|
| V0 | **PASS**; external batch generation continues outside Arena | The authoritative manifest is at `quintuple_academy_tts_batch/`. External engineering maintains expected/generated counts, durable IDs, format, duration, script/audio version, and integrity hash. The declared initial cohort is English AI Governance Tier 1 segment narration. Generation alone is not learner-delivery acceptance. |
| V1 | **NOT STARTED** | Every ingestion batch validates assets against V0 before availability becomes `READY`; mismatched, corrupt, duplicate, or unmanifested objects remain unavailable. A common availability cue, if used, is separately manifested and validated. |
| V2 | **NOT STARTED** | RDS stores versioned audio references, metadata, and `READY`/unavailable state only—never audio blobs. Durable lesson/chapter/block or segment identity maps to approved availability without affecting text/course completion. |
| V3 | **NOT STARTED** | The authorized API enforces learner/tenant/entitlement access and returns Voice Tutor state plus versioned metadata and approved short-lived delivery only for `READY` assets. Unavailable responses expose no key, credential, or unrestricted path. |
| V4 | **NOT STARTED** | Private encrypted/versioned S3 ingestion validates objects before publishing availability metadata. Delivery uses approved API/edge authorization; public objects, browser credentials, direct bucket access, and unrestricted listing are excluded. |
| V5 | **NOT STARTED** | Frontend always displays Voice Tutor. It renders accessible text-first segment playback for `READY` assets; otherwise a clear unavailable state and, only if separately validated, a learner-initiated non-substitute common cue. |
| V6 | **NOT STARTED** | Founder and pilot evidence proves the declared cohort plays only validated authorized assets; unavailable segments remain text-first with correct language/segment binding and no direct S3 exposure. Later assets may become visible without a frontend release only after their own validation. |

## 11. Frozen, superseded and source-only work

| Item | State | Rule |
|---|---|---|
| Empty-schema AWS/RDS reconstruction | Frozen | Do not use API CI failures from a synthetic database to redesign the already working live RDS schema. |
| Experimental Platform target migrations `20261118000001`–`20261118000005` | Reverted from Platform `main` by PR #29; absent from live RDS ledger | Retained only in Git history/branches. Do not deploy, apply, or treat as a replacement for the live RDS schema. |
| Platform-owned execution/safety contract | **Source foundation merged** to Platform `main` at `d15dcba2ff3bd477d099fea540ca5d2566600245` (PR #33 with PR #34 safety amendment); canonical schema-1 contract. | Source-only completion. Do not connect it to production RDS, run bootstrap/migrations, or replay historical migrations. Correct Infra PR #7 to consume this contract before any separately authorised execution consideration. |
| API P3 runner-bootstrap branch/PR #21 | Closed; not API `main` | Quarantined in retained branch/history. Do not merge or deploy its synthetic-schema CI path. |
| API certificate object-store PR #23 | Closed; not API `main` | Quarantined in retained branch/history. Reimplement S3 only through the active live S3 delivery stream. |

## 12. Delivery controls

1. **Live first.** Start from the deployed EC2 image and live RDS behavior; do not infer a production defect from an incomplete local/CI reconstruction.
2. **Cross-repository by flow.** Analytics, Admin, Cognito, SES, S3, Tutor, and Frontend work spans repositories where applicable. Plan and test the complete affected flow together.
3. **Focused testing.** Use targeted tests for the changed live flow. A broad suite is a confirmation signal, not a reason to rebuild unrelated working product capabilities.
4. **Merge is not deploy.** A GitHub merge is source control only. EC2 deployment requires a named release target, health check, rollback target, and Founder approval.
5. **No intermediate paperwork.** Source branches, static tests, PR checks, and review notes remain in their repositories. Update this tracker only at the outcome boundary defined above.
6. **No secret exposure.** Credentials, environment values, private keys, database URLs, and learner data must never enter chat, the Vault, source control, or release records.

## 13. Integrated learner/admin recovery — material release blocker

The live-flow diagnosis is complete. Authenticated learner calls to six absent `/v1/me/*`
analytics routes return `404`; `/v1/me/certificates` is frontend-path drift because the existing
canonical API route is `/v1/certificates`. Admin Students and Admin Ledger Health both return `500`
because the request transaction role lacks `SELECT` on `public.entitlements` (PostgreSQL `42501`).
These are a route-contract failure and one shared entitlement-access failure, not an RDS outage or
schema-reconstruction problem.

Local workspace consolidation intentionally discarded all uncommitted recovery/experimental drafts
and removed redundant worktrees. The only active local repositories are the canonical API, Platform,
Tutor, Infrastructure, and Frontend repositories: API `main` is restored to deployed release
`6c84d44`, while Platform `main` is restored to `d59ba90`, whose tree is equivalent to verified
baseline `cb22d000`. The earlier learner-summary draft is not retained or releasable. The previously
observed full-suite schema mismatch and the unresolved frontend image provenance remain blockers to
new source work. A subsequent EC2 audit also established that API, Frontend, Tutor, and Ollama ports
are directly host-published in addition to Caddy's public listener; Caddy is therefore not the sole
host-level ingress boundary. No source commit, push, PR, EC2 deployment, RDS schema change, data
mutation, or role/grant change has occurred.

**Founder decision gates before any release or source commit:**

1. Establish an approved, production-compatible disposable test baseline that permits the Platform
   runner and full API suite to pass together, without empty-schema reconstruction, copied learner
   data, or the quarantined CI fixture.
2. Separately scope the AWS-native entitlement-read access model and governed delivery/rollback
   method. The observed legacy-style `authenticated` role grant is diagnostic evidence only and is
   not authorized as the target solution.
3. Map the deployed frontend image to a source revision before changing or releasing the frontend
   request integration.
4. Complete the AWS ingress boundary record: the current `academy-web` IPv4 security group admits
   public traffic only on 80, 443 and 22, blocking direct external access to host ports 3000, 8000,
   8001 and 11434. Confirm IPv6/other attachment posture, public-SSH necessity and operational
   dependencies; then decide whether loopback-only application port bindings are required as a
   defense-in-depth release change with rollback.

Until these gates are resolved, source work may remain uncommitted for static/focused correction
only; no workaround may convert unavailable evidence into fabricated learner analytics or bypass
entitlement authorization.

## 14. Archived material

The previous 681-line tracker remains intact at:

`[[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]]`

It retains historic P1–P5 narratives, old execution sequence, source/CI receipts, and detailed proof.
It is provenance only; this tracker is the active requirements and delivery authority.

## 15. Revision record

| Version | Date | Outcome-level update |
|---|---|---|
| v3.31 | 2026-11-13 | Recorded the completed Platform source-contract foundation at `d15dcba2ff3bd477d099fea540ca5d2566600245`, the required Infra schema-1 handoff, and the explicit separation between source completion, AWS-only MVP-cutover readiness, and full production-live rollout. Reconciled the current Cognito boundary to single-issuer invite/password-reset only, with no dual-auth/token acceptance. No deployment, production access, migration/bootstrap execution, database mutation, or secrets/AWS access is recorded or authorised by this update. |
