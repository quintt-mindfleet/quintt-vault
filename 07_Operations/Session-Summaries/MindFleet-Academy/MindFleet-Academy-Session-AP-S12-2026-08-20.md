---
title: "MindFleet Academy — Production Commercialisation & Reliability Hardening"
type: session-summary
status: living
version: v1.0
session_id: AP-S12
date: 2026-08-20
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (AG) — sole approver"
classification: Internal — Authoritative
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-PMO-and-Master-Index-v1.0]]"
  - "[[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
  - "[[PMO-academy-api-v1.0]]"
  - "[[PMO-academy-infra-v1.0]]"
  - "[[INC-001-admin-students-500]]"
  - "[[Production-Release-and-Observability-Baseline-v1.0]]"
tags: [academy-platform, production, commercial-launch, reliability, ap-s12]
---

# AP-S12 — Production Commercialisation & Reliability Hardening

> This session records the transition from launch-capable product to a governed commercial production platform. It is additive to AP-S11 and does not rewrite historical session evidence.

## Executive status

MindFleet Academy is live at `https://learn.quintt.co.in` and has entered real commercial operation. The first production day generated more than ten enrolments, including four paid enrolments. The platform is therefore no longer an internal prototype or design-only system; release discipline, observability, rollback, incident ownership, and paid-learner protection are now mandatory operating controls.

The learner path was revalidated during this work: an administrator authenticated successfully, the main screens loaded, Dashboard → Module → Lesson navigation worked, and lesson S03 was completed. One administrator-only workflow remains open: `GET /v1/admin/students` returns HTTP 500 and is tracked separately in [[INC-001-admin-students-500]].

## Authentication and transactional email

The production authentication surface now includes Forgot Password, Reset Password, and Google OAuth entry points. Supabase Custom SMTP is configured with verified Zoho ZeptoMail transactional email. No secrets, API keys, OAuth client secrets, or SMTP credentials are stored in this record.

The earlier Resend/Wix/Cloudflare DNS path was deliberately abandoned. No Cloudflare nameserver migration was performed for this purpose. Wix and Zoho root mail records remain the operational DNS baseline.

## Lesson delivery

The lesson player now uses metadata-driven curriculum sequencing rather than a fixed four-phase renderer. Each lesson can define its own ordered segment sequence, including Hook, Block, Activity, and Session Closer segments. Markdown GFM tables and lesson content are rendered through themed learner-facing components rather than exposing raw Markdown formatting.

Basic content-protection deterrents are present: right-click/copy interception, tab-blur behaviour, print blocking, and traceable watermarking. These are deterrents, not a security boundary and not a claim of complete anti-piracy protection.

## Production-hardening releases

| Phase | Repository/release | Evidence | Status |
|---|---|---|---|
| Phase 1 | `academy-infra` hardening baseline | Release policy, production baseline register, rollback and approval gates | Authored on isolated branch; adopted as operating baseline pending merge |
| Phase 2 | Frontend commit `af959678c9d0899d13e6992ce1553c876a7bfb39`; API commit `6afcbb2ba0828d29e13f31382673fe4ba76418b6` | Request IDs, response correlation, duration logging, safe browser diagnostics | Deployed and correlated |
| Phase 3 | Frontend Fly release v22, commit `ea377ad5d81ee473ad56c8610eabdc4d1a472a5e` | Bounded timeouts, safe idempotent-read retries, one-time 401 refresh, cancellation, typed failures | Deployed; learner-path validation passed; admin exception remains open |

The release model is isolated branches, exact SHA verification, build/typecheck gates, coordinated deployment, canary validation, recorded rollback target, and no direct production changes without approval.

## Open incident

The only observed failure after learner-path validation is the admin student-provisioning list. The browser receives HTTP 500 from `/v1/admin/students` and the UI displays `Failed to list students`. Read-only production verification on 2026-08-20 rejected the migration-0024 hypothesis: migrations `0001` through `0037` are applied and in sync with the repository, no migrations are pending, and both `public.is_admin()` and `public.is_trainer()` are already `SECURITY DEFINER` with `SET search_path = public`. Route-specific analysis identified an Auth Admin response-shape candidate: the route assumed a bare array where the endpoint can return a wrapped `users` object. An API-only fix is prepared on `academy-api` branch `fix/admin-students-auth-response-shape`, commit `0de37b7`; it is not deployed and requires controlled canary validation. No migration deployment is required.

## Decisions recorded

1. Fly.io is the approved production deployment target for the frontend and API; Cloudflare Workers is not the active frontend deployment target.
2. ZeptoMail is the approved transactional SMTP provider for Supabase Auth; Resend is not used for this production path.
3. The learner path is the primary commercial acceptance path; admin/operator exceptions are tracked separately and cannot be hidden by weakening frontend error handling.
4. Production hardening is a standing release programme, not a one-time patch. Future work must preserve exact-SHA deployment, observability, canary, and rollback gates.
5. Locked architectural decisions are changed only through formal amendment; historical session records remain immutable except for additive cross-references.

## Standing actions

| Action | Owner | Status |
|---|---|---|
| Deploy and canary-test the approved API-only Auth Admin response-shape fix | Founder/engineering | Pending controlled release |
| Re-test `/v1/admin/students` after the API fix | Founder/engineering | Blocked on deployment |
| Complete Phase 3 failure-matrix evidence for retry/401/non-retryable/cancellation paths | Engineering | Required before Phase 4 |
| Reconcile stale Cloudflare/Fly assumptions in canonical specs and build guides | Engineering/Founder | This Vault update |
| Keep release baseline and rollback evidence current for every production deployment | Engineering | Standing |

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2 | 2026-08-20 | Added route-specific Auth Admin response-shape candidate and API-only fix branch `fix/admin-students-auth-response-shape` at commit `0de37b7`; targeted tests/build/lint passed; deployment and admin acceptance remain pending. | Manus AI / Founder-approved work record |
| v1.1 | 2026-08-20 | Added read-only production verification: migration 0024 is already applied; migrations 0001–0037 are in sync; identity helpers are correct; no database deployment is required. Reclassified the admin incident for API/RLS/query tracing. | Manus AI / Founder-approved work record |
| v1.0 | 2026-08-20 | Initial AP-S12 session close: commercial launch evidence, auth/email completion, dynamic lessons, production hardening phases 1–3, learner validation, and admin-students incident. | Manus AI / Founder-approved work record |
