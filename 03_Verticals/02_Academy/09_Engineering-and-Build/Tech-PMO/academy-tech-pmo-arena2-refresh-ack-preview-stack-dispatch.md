---
title: "Academy Tech PMO — Arena 2 refresh isolated dev acknowledgement preview stack"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-dev-shell-ack-simulation-reconciliation]]"
tags: [academy, t07, development-preview, preview-stack]
---

# Arena 2 — make the updated synthetic acknowledgement flow viewable

Founder authorized proceeding to the next development step. The source shell simulation is reported in Academy `9e055a8`, but existing `:3003`/`:3011` shells and `:5173`→`:3000` remain stale. Refresh only the preview stack needed to demonstrate the authorized development flow.

## Plan and execute

1. Inspect current processes, ports and exact Vite proxy wiring. Preserve all unrelated preview services and existing sessions. Do not stop/restart `:3000`, `:3003`, `:3011`, `:5173` or any other existing port unless the exact process/role is confirmed and no isolated alternative is viable.
2. Prefer an isolated fresh source shell and Vite UI on unused ports, with Vite `/v1` proxy targeting that shell. Bind UI to `0.0.0.0` and ensure the Arena preview host works; browser code must use relative API paths, never localhost. Use the maintained source in Academy HEAD, not `node_modules/.preview/mock-api.mjs`.
3. Show a minimal browser walkthrough: synthetic preview login → `notice_required` and approved draft → acknowledge → onboarding re-report `complete`; reload behavior; invalid/non-synthetic requests do not succeed. Explicitly label simulated acknowledgment as development-only, ephemeral and not real learner consent.
4. Run the narrow source-shell tests and relevant browser journey against the isolated stack. Do not install tools, bypass engines, claim AT/WCAG or promote phase status. If browser preview cannot be safely exposed, report the precise blocker and leave every current server untouched.
5. Leave isolated preview services running only if they are healthy and clearly identified; report ports and how they route. Do not clean up unrelated processes. Make no source edits unless a concrete defect prevents the preview; then report/dispatch separately.

## Scope guardrails

No real API/DB or personal data, no production changes/deploy/release, no notice text changes, no account/fixture persistence, no matrix/status/acceptance, and no AT/WCAG claim. The preview is synthetic dev simulation only. Report exact commands, checks, existing services preserved, toolchain mismatch, and the user-facing preview entry point.
