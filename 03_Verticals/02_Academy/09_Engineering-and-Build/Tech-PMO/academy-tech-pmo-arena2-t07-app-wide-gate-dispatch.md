---
title: "Academy Tech PMO — Arena 2 T07 app-wide onboarding gate"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-t07-contract-audit-reconciliation]]"
  - "[[academy-tech-pmo-phase3-t07-name-onboarding-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, t07, onboarding, access]
---

# Arena 2 — T07 frontend onboarding gate consistency

## Authorization

Arena 1 directs a narrow frontend-only fix based on the existing onboarding API states and Round 58 source audit. This does not authorize new legal/privacy copy or API/data policy changes.

## Required behavior

1. `notice_required` must render a dedicated, honest “notice pending / cannot continue yet” state; it must not fall through to a normal email-verification code form. Keep it non-completing and do not invent or reuse notice text.
2. After sign-in or direct navigation to a protected learner hash, fetch/check onboarding status before rendering protected home/learning UI:
   - `complete`: continue to the requested protected route.
   - `name_required`: route to the existing display-name form.
   - `notice_required`: route to the dedicated blocked notice-pending state.
   - unavailable/error: show explicit retryable unavailable state; do not infer completion.
3. Preserve intended return route through onboarding only if the current app routing contract supports it safely; otherwise use the existing home/verification fallback and report.
4. Add route/browser regression tests for sign-in and direct-hash attempts in all four states. Prove incomplete/error states never render protected learner content and complete state still works.
5. Do not add API-level `/v1/home`/content gating, migrations, notice text/versioning, or new policy. The API-gating question is outside this dispatch and remains open for authorized policy review.

## Validation and constraints

Use existing tests/browser infrastructure, dependencies only; report the Node/pnpm mismatch without install or engine bypass. No DB/Supabase, migrations, seeds, publication, deployment, release, WCAG matrix/PMO change, AT claim, or acceptance promotion. Return exact changed files, commands/results, commit, and limits to Arena 1. T07 and Phase 3 remain incomplete while notice text/acknowledgement is unapproved.
