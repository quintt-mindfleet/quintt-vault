---
title: "Academy Exception Handling — Operational and release exceptions"
version: "0.1"
status: draft
---

# Operational and release exceptions

**Selected operational design, not a live process.** Sources: [[academy-lifecycle-release-recovery-v0.1]]; [[academy-technical-options-test-evidence-v0.1]]; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves selected handoff details at working scope only. Existing controlled policies prevail.

| Trigger | Safe immediate treatment | Information to affected people | Ownership and evidence / open work |
|---|---|---|---|
| Required security or privacy check fails | Block affected release until the control is corrected, retested and reviewed by appropriate humans. | Authorised operators receive a clear failed-gate status; avoid disclosing secrets or sensitive traces broadly. | Record revision, environment, expected/actual outcome, reviewer and disposition; exact evidence store remains open. |
| Backup restore or recovery cannot be demonstrated | Do not claim operational readiness from backup creation alone; hold affected release pending required evidence. | Founder and authorised operators see the scope and risk, without a fabricated recovery commitment. | Operations retains actual restore evidence, permissions and issues; backup/service decisions remain open. |
| Implementation result differs from approved design or sequence | Stop affected work and raise the material change through agreed controlled amendment/ADR authority. | Founder receives the difference, consequence and proposed decision; routine fixes do not automatically require ADR. | In the future chat Founder relays OpenCode/Codify reports; assistant independently checks vault sources and results. |
| Release evidence is incomplete | Do not treat the development green flag or task completion as release approval. | Founder receives a clear list of applicable unresolved gates for a separate decision. | Mandatory legal duties and independent human assessment remain; optional external assurance is deferred under D-550. |

## Boundaries

These are draft logical treatments, not a promise of response time, a complete incident catalogue, notification templates or permission to access personal data. Role names describe functional ownership, not pre-approved individuals or blanket rights. Final human authority, escalation, retention and user experience require approval; examples remain unexecuted. No development or deployment is authorised.
