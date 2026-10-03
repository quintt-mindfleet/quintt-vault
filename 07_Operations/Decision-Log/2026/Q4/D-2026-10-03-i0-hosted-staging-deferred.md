---
title: Defer I0 Hosted Staging Until a Four-Part Trigger Fires
type: decision-log
status: living
version: v1.0.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[D-2026-10-03-C73-service-role-runtime-posture]]"
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-i0-hosted-staging-deferred.md
tags: [distributor-os, decision-log, hosted-staging, i0, deferred]
---

# D-2026-10-03 — Defer I0 (Hosted Staging) Until a Four-Part Trigger Fires

## Decision

I0 (hosted staging project on a cloud provider) stays **unprovisioned** for now. It is not an immediate
step. It is gated behind a four-part trigger that must ALL be true before anyone provisions it:

1. **W0-B5 and E12 are green** on the live suite. Until then there is nothing meaningful to mirror onto a
   hosted environment — the local stack is the ground truth and the conformance gate is report-only.
2. **F6 is complete**: full-history secret scan is done, exposed values rotated, and the repository is
   clean afterwards. A hosted environment cannot enter service with known exposed secrets in history.
3. **C81 is implemented** — OR the Founder deliberately relaxes the hosted gate for a restricted,
   no-signup staging environment. That relaxation is AG's call, not ctopod's; it does not count as a
   policy change in this entry.
4. **Synthetic data only** until C73 (runtime posture, target 2026-12-15) lands. No registered-school
   operational data in staging; see [[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]].

**Trigger owner:** AG (Founder & MD). **Review deadline:** 2026-12-15 (latest; same horizon as C73).
If the trigger has not fired by then, this entry is re-reviewed and either re-affirmed or amended.

## Context

- C81 is listed as a **HARD GATE** before any hosted environment in the backlog (see
  [[Distributor-OS-Build-Backlog-v0.1]]).
- F6 treats `signup_payload.json` and `new_shops_verification.json` in git history from `e578518` as
  exposed; provisioning a hosted environment while those remain is not acceptable.
- C73 (ADR-ENG-001, Option C, accepted as a working decision and not yet ratified) targets 2026-12-15 for
  bounding the permanent `service_role` session; a hosted staging fleet on the current runtime posture would
  carry that exposure onto hosted infrastructure.
- The local stack is the current ground truth (see the Build State Register GT section at `4113b2f`),
  and a hosted environment that mirrors a non-green build adds operational cost without verification
  value.

## Alternatives considered

- **Provision I0 now** on a cloud provider, mirroring the local stack. Rejected: violates the C81 hard
  gate and the F6 exposure bound, and verifies nothing while W0-B5 and E12 are unbuilt.
- **Wait for pilot demand.** Rejected: hosted-green is the true gate, and untested hosted assumptions
  (Fly, environment, migrations) accumulate while waiting.

## Consequences

- Downside: hosted verification (the eventual true gate) is deferred; no-one can point at a running
  hosted environment yet. Cost of change: low until the trigger fires.
- Upside: no premature cloud spend, no exposure surface expansion, no entrenching of the pre-C73 runtime
  posture, and the gate stays honest (local-first until the local suite is green).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | I0 (hosted staging) formally deferred behind a four-part trigger; review deadline 2026-12-15 tied to C73. | ctopod (Engineering) |
| v1.0.1 | 2026-10-03 | Corrected the cost rationale, the pilot-demand rationale and the C73 status wording. | ctopod (Engineering) |
