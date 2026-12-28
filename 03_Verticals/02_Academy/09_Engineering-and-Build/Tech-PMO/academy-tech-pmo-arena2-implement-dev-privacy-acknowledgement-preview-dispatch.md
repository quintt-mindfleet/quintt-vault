---
title: "Academy Tech PMO — Arena 2 implement development privacy acknowledgement preview"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-t07-learning-platform-privacy-notice-founder-draft-v0.1]]"
  - "[[academy-t07-founder-decision-checklist-v0.1]]"
  - "[[academy-tech-pmo-t07-founder-draft-approval-reconciliation]]"
tags: [academy, t07, onboarding, development-preview]
---

# Arena 2 — implement approved development-stage notice acknowledgement preview

## Founder authorization

Founder approved the fresh working notice draft and explicitly authorized publishing it in the learner acknowledgement experience. Academy is still development-only, with no real learners; this work is a development preview, not a public/live notice or real-user consent flow. Founder alone approves pre-go-live Academy documents/processes; no counsel involvement before go-live.

Canonical copy source: Vault `academy-t07-learning-platform-privacy-notice-founder-draft-v0.1.md` (Founder-approved working baseline). Do not use any external or legacy notice/terms text. Do not change or omit material claims in the source without reporting to Arena 1; internal checklists/`Founder confirmation required` editorial annotations are not learner-facing copy.

## Implementation scope

Build the T07 `notice_required` learner-facing development preview using the approved notice content and existing gate. Display a clear development-only banner: no real learners have joined; do not enter real personal information; any acknowledgement in this preview is test-only and is not a real learner's legal acknowledgement or consent. Keep the flow visibly distinct from live/production and make no legal-compliance claim.

Implement the accessible notice-reading/acknowledgement interaction in the current development UI. Use an explicit version identifier tied to the copy and the existing notice acknowledgement contract. Use the existing API only for synthetic/development test accounts; never interpret synthetic fixture `complete` as a real acknowledgement. If the current preview fixture bypasses `notice_required`, test the real gate via the existing supported dev/test route/harness rather than changing the fixture to imply completion. Refusal/unacknowledged state must remain blocked. Do not claim the notice is ready for go-live while Founder checklist items remain unanswered.

If wiring the current draft into the app would expose internal editorial questions or require inventing the missing items (hosting/retention/contact/processors/acknowledgement choices), stop before publication and report exactly which approved copy is blocked. Do not silently publish placeholders or fill unknown facts.

## Tests and scope controls

Add/update focused component/API-contract/browser tests as appropriate for:
- notice-required renders the approved development copy and development-only warning;
- no acknowledgement leaves the gate blocked;
- affirmative test acknowledgement uses the matching notice version and updates only the synthetic development account;
- wrong/stale version is rejected or keeps gate blocked;
- acknowledgement state never comes from a preview fixture's synthetic `complete` marker.

Use existing dependencies only; preserve all preview servers; report commands/results and Node22 vs declared Node26/pnpm mismatch. No installs/engine bypass, DB migration/schema changes, production deployment, publication, or release. No AT/WCAG claim and no PMO/matrix/task/phase acceptance changes. Commit/push only necessary UI/test/source changes to the current Academy branch and report the exact changed files and how dev-only isolation is enforced.
