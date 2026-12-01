---
title: "Academy Local Development Design — Future setup handoff and safe stop"
version: "0.1"
status: draft
---

# Future setup handoff and safe stop

**Draft authoring for BD-F03; not a setup instruction.** Sources: [[academy-tech-pmo-task-packs-index-v0.1]]; [[academy-tech-pmo-adr-handoff-process-proposal-v0.1]]; [[academy-completion-criteria-batch-approval-v1.0|D-585]] approves proposed completion criteria at working scope only. Earlier approved directions prevail.

**Purpose:** Specify the human handoff for a future authorised local setup. Founder approval of the completed Tech PMO is the green flag for development, and release is a separate decision.

**Proposed future workflow:** In a new development chat, the assistant reads the relevant approved vault sources and prepares one scoped task with prerequisites, non-destructive instructions, expected evidence and stop conditions. The Founder relays it to OpenCode/Codify and returns the report; the assistant independently validates against the vault and asks for correction or authorised change where needed. The Founder remains responsible for the decisions and local machine.

**Verification and recovery:** Before any write, install, migration or cleanup, confirm target, applicable permission, no legacy impact and an approved rollback/recovery method. Missing approval, unexpected directory/database, unsupported image, unclear external effect or secret exposure stops the affected task. Material changes to approved decisions/sequence use the agreed controlled amendment/ADR route; routine fixes do not automatically require an ADR.

**Candidate evidence:** approved task ID, source versions, explicit target, relevant command/output with secrets redacted, actual revision and reviewer; exact tool, escalation and change-authority process remain open. Nothing has been run on the Founder’s Mac.

## Approval boundary

This is a candidate design, not a selected tool/version, verified machine state or authorisation to create repositories, install packages, run commands, change databases, use real data or deploy. Complete design and Tech PMO require Founder approval before development in a separate chat; release remains separate.
