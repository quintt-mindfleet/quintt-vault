---
title: "Quintuple Academy Production-Live Delivery Tracker"
type: production-delivery-tracker
status: active-delivery-baseline
version: v1.1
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
tags: [quintuple-academy, production-live, delivery-tracker, rds, ec2, cognito, ses, s3]
---

# Quintuple Academy Production-Live Delivery Tracker

> **Founder delivery directive — active operating rule.** Complete the live Platform; do not create
> documentation for intermediate branch, test, review, or discovery events. A tracker update occurs
> only when an entire delivery stream is complete, a material production decision is required, or a
> production release result is recorded. Historic gate detail is preserved at
> `[[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]]`
> and is not the active delivery queue.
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
| RDS ledger | `supabase_migrations.schema_migrations` is a historical ledger namespace inside RDS. Its current head is `20261116000000 harden_fde_activity_evidence`; FDE, payments, voiceovers, access policy, and analytics-foundation versions are present. | The ledger name is not evidence of a live Supabase database dependency. Do not replace/replay the ledger as a prerequisite to feature delivery. |
| Auth | Supabase Auth remains the active live identity service. | Cognito is a required controlled cutover, not evidence that the current learner platform is unusable. |

### 1.1 Live schema facts that constrain work

- Version `20261106120000` (analytics foundation) is present in live RDS.
- Version `20261113160000` (`fde_learner_content_pack`) is present in live RDS.
- Versions `20261114000001` through `20261114000006` are present for FDE/payment/voiceover/access work.
- Version `20261116000000` (`harden_fde_activity_evidence`) is the observed RDS ledger head.
- No live RDS ledger evidence exists for experimental target versions `20261118000001` through
  `20261118000005`.

## 2. Active production-live delivery queue

Only these streams are active. Each must be diagnosed against the **deployed EC2/RDS baseline**,
implemented as a coherent source change, tested against the affected flow, and released through a
Founder-controlled EC2 deployment step.

| Priority | Stream | Current production position | Definition of done |
|---:|---|---|---|
| 1 | Analytics | RDS analytics-foundation version is live; learner Analytics is not working as intended. | Exact live frontend request, deployed API route, query/read model, response, and learner display are validated end-to-end without exposing unnecessary learner data. |
| 2 | Admin modules | Learner platform works; identified admin registration and related admin modules/screens are not working as intended. | Named admin flows, authorization, API route, response, and UI behavior pass focused release checks. |
| 3 | Cognito cutover | Supabase Auth remains active. Cognito-related source exists but is not proven active in the live configuration. | Cognito is the active identity boundary with safe user/session migration, API/Tutor/frontend validation, rollback, and no learner lockout. |
| 4 | SES | No verified live SES delivery evidence. | Required transactional email flows send through SES with verified sender/domain, correct templates, failure handling, and focused live validation. |
| 5 | S3 | Certificate object-store source is open; no verified live S3 application binding. | Private avatar/certificate object flows use S3 through server-side authorization; no public objects or browser AWS credentials. |
| 6 | Release evidence | EC2 API is mapped; Tutor/Frontend source revisions and the release procedure need final mapping. | Each released component has a recorded image/source revision, health check, rollback target, and focused production smoke result. |

## 3. Frozen and non-active work

The following work is **not** an active production delivery path. It may not be deployed or expanded
unless the Founder explicitly reopens it after a separate architecture decision.

| Item | State | Rule |
|---|---|---|
| Empty-schema AWS/RDS reconstruction | Frozen | Do not use API CI failures from a synthetic database to redesign the already working live RDS schema. |
| Experimental Platform target migrations `20261118000001`–`20261118000005` | Source merged; absent from live RDS ledger | Do not deploy, apply, or treat as a replacement for the live RDS schema. |
| Platform-owned migration runner and manifest | Source-only foundation | Do not connect it to production RDS or use it to replay historical migrations without an explicit replacement decision. |
| API P3 runner-bootstrap branch/PR #21 | Open; not API `main` | Do not merge or deploy while its synthetic-schema CI path is red. |
| API certificate object-store PR #23 | Open; not API `main` | Do not merge/deploy until the live S3 delivery stream is implemented and focused checks pass. |
| Historic G1–G7 packet detail | Archived | Retained for provenance only; it is not the day-to-day build queue. |

## 4. Delivery controls

1. **Live first.** Start from the deployed EC2 image and live RDS behavior; do not infer a production
   defect from an incomplete local/CI reconstruction.
2. **Cross-repository by flow.** Analytics, Admin, Cognito, SES, and S3 work spans Frontend, API,
   Tutor, Platform, and Infra where applicable. Plan and test the whole affected flow together.
3. **Focused testing.** Use targeted tests for the changed live flow. A broad suite is a confirmation
   signal, not a reason to rebuild unrelated working product capabilities.
4. **Merge is not deploy.** A GitHub merge is source control only. EC2 deployment requires a named
   release target, health check, rollback target, and Founder approval.
5. **No intermediate paperwork.** Source branches, static tests, PR checks, and review notes remain
   in their repositories. Update this tracker only at the outcome boundary defined above.
6. **No secret exposure.** Credentials, environment values, private keys, database URLs, and learner
   data must never enter chat, the Vault, source control, or release records.

## 5. Immediate next action

Begin the **Analytics live-flow diagnosis**:

1. name the exact learner Analytics screen/action that fails;
2. capture its browser request/response status and safe error shape;
3. map it to the deployed API `6c84d44` route and existing live RDS analytics foundation;
4. make one coherent cross-repository fix only if the actual failure is established.

The Admin stream begins after Analytics has a named failure and repair scope, unless the Founder
explicitly reprioritizes a named admin screen.

## 6. Archived material

The superseded 681-line gate plan, its historical P1–P5 narratives, earlier source/CI receipts,
and detailed former sequencing are preserved without deletion at:

`[[Archive/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0-pre-live-rebaseline-archive]]`

They provide historical provenance but must not be used to infer live deployment state or to expand
current delivery scope.
