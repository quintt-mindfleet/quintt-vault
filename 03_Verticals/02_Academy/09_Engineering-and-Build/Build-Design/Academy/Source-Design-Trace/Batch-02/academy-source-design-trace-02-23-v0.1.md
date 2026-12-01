---
title: "Academy Source-to-Design Trace T02-23 — Persona pause and restart"
version: "0.1"
status: draft
---

# T02-23 — Persona pause and restart

**Controlled source:** [[academy-persona-foundation-architecture-v1.0|Persona foundation §6 kill-switch direction]]. **Existing design evidence:** [[academy-integration-denial-oversight-v0.1|Governance oversight integration]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`PausePersonaScope` records the requesting authorised actor and selected capability, persona or all-personas scope; stop safely stoppable work and record completed or unstoppable effects. `RequestRestart` checks required controls and records Founder approval before reopening the affected scope.

## Permission and data boundary
Founder may pause; other named actors only if separately authorised. Restart requires Founder approval after review. Permission, source and trace checks apply again on restored work.

## Failure and recovery design
Unknown pause status or required trace failure blocks affected protected interaction; do not imply already completed work was undone, or replay a withdrawn/denied request on restart.

## Verification example — unexecuted
Pause is requested after an external action has already completed: report the completed effect honestly and prevent new affected work; no automatic replay after restart.

## Remaining dependencies
Pause mechanics, operational capacity, notification and independently evidenced restart checks remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
