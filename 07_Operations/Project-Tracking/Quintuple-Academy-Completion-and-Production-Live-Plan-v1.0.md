---
title: "Quintuple Academy Production-Live Delivery Tracker"
type: production-delivery-tracker
status: active-delivery-baseline
version: v1.2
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
| Database | `academy_production` on RDS PostgreSQL 17.9. API/Tutor database recovery after the RDS credential convergence independently proves live RDS use. | RDS is the live product database and authoritative schema baseline. |
| RDS ledger | `supabase_migrations.schema_migrations` is a historical ledger namespace inside RDS. Its current head is `20261116000000 harden_fde_activity_evidence`; FDE, payments, voiceovers, access policy, and analytics-foundation versions are present. | The ledger name is not evidence of a live Supabase database dependency. Do not replace/replay it as a prerequisite to feature delivery. |
| Auth | Supabase Auth remains the active live identity service. | Cognito is a required controlled cutover, not evidence that the current learner platform is unusable. |

### 1.1 Live schema facts that constrain work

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
| A1 | Auth regression contract | Tests prove Supabase rollback-token acceptance, Cognito plus identity-link acceptance, unlinked Cognito denial, and disabled lazy provisioning. |
| A2 | FDE lesson/activity API contract | API returns FDE runtime/activity metadata, accepts only explicit bounded artefact submissions, and never executes learner code. |
| A3 | Governed analytics API | Admin-gated, tenant-safe analytics endpoints consume Platform read models; responses contain no raw credentials, answer keys, or cross-tenant data. |
| A4 | Commerce proof | Controlled test order plus authoritative persisted-state readback prove the FDE enrollment/payment transition before legacy FDE enrollment/payment work is marked complete. |
| A5 | Operational boundary | Health, metrics, gateway scope, Tutor routing, error handling, and rollback contracts are documented and tested. |
| A6 | Voice Tutor delivery API | Tenant/entitlement-aware API returns a versioned lesson/block availability manifest. Only `READY` assets receive a short-lived authorized delivery path; unavailable assets return status only and never expose S3 keys, credentials, or unrestricted paths. |

The deployed strict-TLS/dual-issuer API baseline must not be weakened. Cognito source presence is not
Cognito cutover acceptance.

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

## 11. Frozen and non-active work

| Item | State | Rule |
|---|---|---|
| Empty-schema AWS/RDS reconstruction | Frozen | Do not use API CI failures from a synthetic database to redesign the already working live RDS schema. |
| Experimental Platform target migrations `20261118000001`–`20261118000005` | Reverted from Platform `main` by PR #29; absent from live RDS ledger | Retained only in Git history/branches. Do not deploy, apply, or treat as a replacement for the live RDS schema. |
| Platform-owned migration runner and manifest | Reverted from Platform `main`; source history retained | Do not connect it to production RDS or use it to replay historical migrations without an explicit replacement decision. |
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
new source work. No source commit, push, PR, EC2 deployment, RDS schema change, data mutation, or
role/grant change has occurred.

**Founder decision gates before any release or source commit:**

1. Establish an approved, production-compatible disposable test baseline that permits the Platform
   runner and full API suite to pass together, without empty-schema reconstruction, copied learner
   data, or the quarantined CI fixture.
2. Separately scope the AWS-native entitlement-read access model and governed delivery/rollback
   method. The observed legacy-style `authenticated` role grant is diagnostic evidence only and is
   not authorized as the target solution.
3. Map the deployed frontend image to a source revision before changing or releasing the frontend
   request integration.

Until these gates are resolved, source work may remain uncommitted for static/focused correction
only; no workaround may convert unavailable evidence into fabricated learner analytics or bypass
entitlement authorization.

## 14. Archived material

The previous 681-line tracker remains intact at:

`[[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]]`

It retains historic P1–P5 narratives, old execution sequence, source/CI receipts, and detailed proof.
It is provenance only; this tracker is the active requirements and delivery authority.
