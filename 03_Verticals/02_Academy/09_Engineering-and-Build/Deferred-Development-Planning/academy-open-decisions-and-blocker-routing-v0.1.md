---
title: "Academy — Open decisions and blocker routing"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-development-execution-backlog-v0.1]]", "[[academy-build-design-discussion-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-open-decisions-and-blocker-routing-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Open decisions and blocker routing

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

Before a task becomes Ready, Arena checks its dependencies and identifies the exact decision, affected criteria and safe alternatives. Recommend a choice with implications, then request Founder decision where required; do not convert proposals into decisions. Record decision in the PMO master and mirror with links, preserve previous rows and update affected current navigation. Material changes to locked sources follow controlled amendment, not silent edit.

| Decision cluster | Affected example | Safe action until decided |
|---|---|---|
| Repository, stack, topology, local setup | T001–T002 | Seek scoped authority and select design; no creation, rename or install. |
| Trusted identity/context, RLS role/pool/admin and non-DB controls | T003–T004 | Design and review trust boundary; no invented security mechanism. |
| Money precision, expiry timing, payment integration | T005 | Preserve approved credit tiers; block affected edge implementation. |
| File/content, audit retention, consent and privacy | T006–T008 | Synthetic fixtures only; block disclosure or retention choice. |
| Assessment assignment and evidence authority | T007 | Protect independent human decision; do not decide pending AG amendment. |
| Persona provider, processing location, tool credentials and safe stop | T008–T009 | No live calls; separately assess privacy, location and permission. |
| Production hosting, migration, release and operations | Later gates | No production access, migration or launch until separately authorised. |

A mismatch between a reported result and repository state is a blocker: capture evidence, impact, containment, owner and next action, then correct and retest. Related tasks can proceed only if demonstrably independent. Approved programme/scripts are not reopened except for a specific material conflict under controlled decision.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
