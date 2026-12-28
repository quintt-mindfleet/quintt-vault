---
title: "Academy Tech PMO — T07 processing facts inventory reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-t07-processing-facts-counsel-inventory-dispatch]]"
  - "[[academy-tech-pmo-t07-privacy-notice-approval-brief]]"
  - "[[academy-tech-pmo-t07-drive-source-triage-reconciliation]]"
tags: [academy, t07, privacy, processing-inventory, legal-review]
---

# T07 processing-facts inventory reconciliation

## Attribution and limits

Arena 2 supplied a read-only, chat-based source inventory for Academy HEAD `c7a97cc358d41f51c826e2341356e8b303e8b5a0` on `arena/47675e82-quint-academy-platform`. It reports no code/doc/schema/fixture changes, tests, DB/API/account/network probes, or `google_drive/` inspection. Arena 1 has not independently inspected the Academy repository or validated every source citation. In the report, “implemented & exercised” means a repository test path exists; no test was rerun and it is not independent runtime confirmation. Node22/npm/pnpm mismatch is retained; this inventory is not a toolchain or deployment verification.

## Reported source facts relevant to T07

- Identity schema reportedly uses email as primary key; account profile/display name and hashed session/password/verification records are defined in migrations. Local verification delivery is simulated in process memory; no email/SMS provider was found in app/module/tooling source search.
- `account_privacy_notice` stores `notice_id` and timestamp; API accepts only hardcoded `direct-v0`. No operative notice text/version is in the repo. Learner UI keeps `notice_required` non-completing; only the dev harness calls the acknowledgement route per the inventory.
- Optional-memory state has a separate API/schema path. Learner practice answers, lesson reflections, scenario selection and lesson position are reported browser-local storage only; no API endpoint for answers/notes/selection was found in the cited route inventory.
- Progress and support-request records are reported server-backed in schema/routes. Support request is free-text; no data retention policy/purge/export/delete endpoint is reported. Assessment submission/review/certificate records and AI/model service are reported absent; tutor responses are illustrative. Audio is described as local-filesystem-backed in API only when configured; production deployment/hosting facts remain unknown.
- Source inventory identifies unknown production host/region, backups, log collection/proxy logs, external processor/vendor configuration, who can access staff roles, and device/browser speech-synthesis network behavior. It explicitly distinguishes repo facts/intention from deployed facts and makes no legal conclusions.

## Disposition and next owners

This is a factual input for qualified Indian privacy/legal counsel and Founder review, not legal advice or a notice. The May 2026 Google Drive enrolment form remains only a candidate source, not approved or established as digital-platform-applicable; no copy was reused. Counsel/Founder must determine applicable purposes, notice/acknowledgement, legal basis, roles, rights/contact, retention/deletion, processors and any optional choices from verified current processing facts. System owners must confirm actual deployment, regions, backups, logs, vendor settings and access assignments.

T07 remains blocked pending approved, versioned platform notice and acknowledgement rules. No task/phase acceptance, WCAG claim, or status change follows. Phase 3 remains in progress.
