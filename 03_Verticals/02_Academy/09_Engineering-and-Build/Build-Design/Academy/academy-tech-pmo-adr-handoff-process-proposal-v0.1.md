---
title: "Academy Build Design — ADR, change and future development handoff proposal"
version: "0.1"
status: draft
---

# ADR, change and future development handoff proposal

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Scope and proposed process

This is a **draft Tech PMO process**, not the final approved delivery sequence. The Founder wants the full platform designed and planned before development, with a controlled route when an approved decision or sequence needs refinement. Routine defect correction within an approved design does not automatically create an architectural change. No process here authorises development or bypasses current decision authority.

| Step | Record and owner | Gate |
|---|---|---|
| 1. Identify | Implementer reports failed test or proposed change, evidence, affected requirement/version, task and severity to Founder. | Stop affected work where safety or approval requires; do not claim success. |
| 2. Analyse | Assistant examines root cause, alternatives, security/privacy, data migration, cost, dependencies, test and sequencing effects. | Distinguish correction within design from change to an approved requirement/design/sequence. |
| 3. Decide | If an approved item changes, prepare ADR/change proposal with status, authority, affected docs and tests. | Founder or other specifically authorised human decides; never assume approval from a proposal. |
| 4. Reconcile | Update controlled successors, implementation/test sequence, dashboard and detailed register; preserve trace and original evidence. | Recheck dependent permissions and gates before resuming. |
| 5. Verify and hand off | Later development chat: assistant reads vault, instructs Founder; Founder relays to OpenCode; OpenCode implements/reports; assistant independently validates reported evidence. | Only after completed Tech PMO and Founder approval; no production use or release follows automatically. |

## Open decisions

ADR template, numbering, decision-authority matrix, emergency handling, release exception handling, evidence store, approval checkpoints and exact task-level sequence require agreement. Separate optional external assurance timing under D-550 from mandatory duties and independent human assessment. Use [[academy-tech-pmo-authoring-and-delivery-register-v0.1|the canonical planning register]] and [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]]; this proposal does not create a competing task sequence.
