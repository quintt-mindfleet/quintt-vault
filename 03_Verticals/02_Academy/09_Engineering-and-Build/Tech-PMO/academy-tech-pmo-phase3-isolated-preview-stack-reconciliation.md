---
title: "Academy Tech PMO — isolated development acknowledgement preview stack reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-refresh-ack-preview-stack-dispatch]]"
  - "[[academy-tech-pmo-phase3-dev-shell-ack-simulation-reconciliation]]"
tags: [academy, t07, development-preview, preview-stack]
---

# Isolated development preview stack reconciliation

## Attribution

Arena 2 reports an isolated preview stack is running and verified, with no source changes. Arena 1 has not independently run the browser journey or inspected the Academy runtime.

## Reported stack and behavior

- UI: `0.0.0.0:5189`, user-facing entry `https://5189-i4ef23d7x8tylgayfxofq.e2b.app/academy.html#/sign-in`.
- Maintained source shell: `127.0.0.1:3013`, based on Academy `9e055a8`.
- UI relative `/v1/*` routes through Vite proxy to shell `:3013`; content `/v1/content/*` routes to `:3002`.
- Reported browser preview verified at Arena preview host, with no localhost URLs in application source.
- Reported flow: synthetic preview login → `notice_required` with exact fixture marker and development-only notice → in-memory simulated acknowledgement → onboarding `complete`; reload retains completion, a new preview login resets it. Invalid ID returns 400, invalid/missing token does not succeed. No API/DB/persistent storage writes.
- Reported verification: shell tests 21/21; opt-in desktop/mobile E2E 2/2; separate browser walkthrough 1/1; health/UI 200.

## Preservation and limits

Arena 2 reports all prior servers untouched, including `:3000`, `:3002`, `:3003`, `:3011`, `:5173`, `:5184` and other listed ports. The `:5184` preview still targets stale shell `:3003`; updated flow is only on `:5189`→`:3013`. The isolated preview should remain available while healthy; no old process was stopped/restarted. Node22/npm rather than declared Node26/pnpm; no installs/engine bypass. This remains a synthetic development simulation—not live acknowledgement, consent, notice approval, production release, T07/phase acceptance, compliance, or AT/WCAG evidence. Live T07 remains blocked.
