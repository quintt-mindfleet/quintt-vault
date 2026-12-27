---
title: "Academy Tech PMO — Phase 3 T07 display-name onboarding reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-t07-name-onboarding-dispatch]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, t07, onboarding]
---

# T07 — display-name onboarding implementation reconciliation

## Evidence attribution

This note records the handoff supplied in chat. Arena 1 has not independently inspected Academy platform commit `bccee09637ed1387b5550c5da8f8093670b4a38e` or rerun tests. Arena 2 reports it on `arena/47675e82-quint-academy-platform`, pushed after `a882f13`.

## Reported implementation and checks

The report says `PATCH /v1/onboarding/profile` sends only `{display_name}`, validates 1–80 trimmed characters, handles loading/errors, focuses the field when `name_required` appears, and re-fetches onboarding after save. Only a fresh `complete` response enters home. It does not collect extra personal data or log the name. `notice_required`, complete and unavailable/error states retain their blocking behavior.

Reported results: typecheck pass; frontend 87 files/902 tests; T07 Playwright 5/5; Round56 consolidated suite 13/13; Round57 reflow suite 9/9. T07 browser tests mock all `/v1` responses and test the fixture React/router shell only; no live API/account-store/database path. Toolchain is Node 22/npm 10, pnpm absent versus declared Node 26/pnpm 11.5.2, so results are preliminary. No AT evidence or PMO status change.

## Remaining blocker — privacy notice

The report says Vault was searched at `de02e4f` and no operative approved learner-facing Academy privacy notice was found:

- `privacy-notice-dpdp-draft-v0.2.md` is draft, not for publication, requires Indian counsel review, website-scoped, and marks learning-platform notice pending.
- D-643 approves notice contracts at working-design scope, not customer-facing copy/templates/lawful basis.
- D-613 approves privacy lifecycle contracts but does not decide legal rights, lawful basis, or retention.
- Account/access visuals are explicitly illustrative, not actual notices or approved fields.

The missing input is an operative learner-facing Academy learning-platform privacy notice version and full approved text (processing purposes, data categories, sharing/processors, retention, rights/contact) approved by the Founder after qualified Indian privacy/legal review, plus approved `notice_id` (`direct-v0` is current API value) and acknowledgement wording/display rules. The website draft is not a substitute.

## Disposition and next action

The display-name branch is reported implemented and tested, but T07 remains **incomplete** because `notice_required` cannot be completed without approved notice material. Do not author legal copy, reuse the website draft, or bypass the gate. Arena 1 has prepared a counsel/Founder input brief at [[academy-tech-pmo-t07-privacy-notice-approval-brief]].

Phase 3 remains in progress; no task or phase accepted. Matrix remains 41 Pass / 14 N/A / 0 Not run for reviewed learner-safe content scope. No overall WCAG 2.2 AA claim.
