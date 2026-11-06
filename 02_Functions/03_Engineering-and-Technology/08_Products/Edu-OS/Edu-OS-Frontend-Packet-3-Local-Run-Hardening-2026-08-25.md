---
title: "EDU OS Frontend — Packet 3 Local-Run and Governance Hardening"
type: sop
status: living
version: v0.1
owner: ctopod / Brain
repository: quintt-mindfleet/edu-os-frontend
commit: 6ccdfce
last_updated: 2026-08-25
classification: Internal — Engineering
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/EDU-OS/Edu-OS-Frontend-Packet-3-Local-Run-Hardening-2026-08-25.md

persona_routing:
  - ctopod
  - masterpod


# EDU OS Frontend — Packet 3 Local-Run and Governance Hardening

## Decision

The next engineering packet was selected as a narrow Packet-3 hardening slice because the frontend build had a known strict-null failure and the learner hook violated the locked no-visible-timer invariant. The packet improves local/OpenCode readiness without reopening architecture, API contracts, curriculum canon, or deployment scope.

## Two-instance operating model

The Vault checkout and the EDU OS code checkouts are separate local OpenCode instances. The Vault instance owns governed reading, function-local records, proposals, and synchronization of canonical state. The EDU OS instance owns code implementation, local tests, rendered verification, and repository commits. The Vault is available directly as a repository and does not require OrbStack. OrbStack is used only for local runtime services such as Supabase/Postgres, the EDU OS API, and supporting containers.

The handoff boundary is GitHub plus explicit commit references. No OpenCode instance assumes uncommitted state from the other. A Vault change is read and synchronized before code decisions; a code packet is pushed before its status is recorded back into the function-local Vault lane. Canonical Strategy-owned files remain outside this record’s write authority.

## Shipped facts

| Item | Result |
|---|---|
| Repository | `quintt-mindfleet/edu-os-frontend` |
| Commit | `6ccdfce` — `fix(frontend): harden local runnable learner shell` |
| Remote state | `main` clean and aligned with `origin/main` |
| Frontend typecheck | PASS — zero TypeScript errors |
| Frontend build | PASS |
| Local Vite server | PASS — `127.0.0.1:5173` |
| Local `/auth` HTTP response | PASS — HTTP 200 |
| Hook visible countdown | Removed; learner-controlled reveal replaces timer |
| Admin roster missing identity | Explicit refusal state; no provisioning request |
| Hosted deployment | None |

## Scope

The hook is now a learner-controlled reflection gate. It does not use `setInterval`, elapsed seconds, a forced 30-second delay, or a visible countdown. The admin roster route uses the shared refusal-state primitive when identity context is absent, preserving the governance boundary and resolving the known typecheck failure.

The frontend README and committed `.env.example` now provide a local OpenCode runbook. The documented local substrate is Supabase CLI plus the EDU OS API on port 8000; the frontend runs on port 5173. Hosted credentials remain outside the repository contract.

## Carried gates

The full authenticated learner journey is not yet certified. The route remains mock-first in the current implementation and still requires Packet-3 integration work to consume the approved structured curriculum contract without a silent fallback. The local browser connection was unavailable during this packet; HTTP reachability, typecheck, and build passed. Playwright remains dependent on a working browser executable and local Supabase/API test variables.

This record is function-local engineering evidence. It does not amend canonical Strategy-owned files. R33/R40 maintenance reconciliation remains owed through the governed Vault process after packet evidence is synchronized.

## Next implementation decision

Continue Packet 3 by replacing the mock-first lesson path with an explicit, contract-preserving local fixture mode plus the real API path, then render the dashboard → module → lesson → assessment → mastery/re-teach learner slice locally. Do not begin institutional surface migration or hosted deployment until that slice has rendered and its governance states are verified.
