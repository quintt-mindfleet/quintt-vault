---
title: "Academy — Development evidence and status protocol"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-development-execution-backlog-v0.1]]", "[[academy-development-to-production-gates-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-development-evidence-and-status-protocol-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Development evidence and status protocol

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

## Status transitions
| Status | Meaning / exit condition |
|---|---|
| Proposed | Authored but not accepted for execution. |
| Blocked | Named missing decision, dependency, permission, failure or conflict; record owner and next action. |
| Ready | Approved task and acceptance criteria, required decisions, authority, access and dependencies are present. |
| In progress | Prompt relayed and work commenced within authority. |
| Awaiting verification | Results reported but adequate independent inspection/checks not yet possible. |
| In review | Evidence available and being checked against requirements. |
| Accepted | Applicable checks passed, independent verification recorded and authorised human acceptance where required. |
| Rework / Cancelled | Failure or changed scope with reason and evidence; cancellation is not completion. |

Only PMO's living backlog records status. Do not treat draft task packs as independent status registers. A blocked task can return to Ready only after its blockers resolve and its criteria are still valid. A safety failure blocks affected capability, not necessarily all unrelated work; release requires its separate approval.

## Evidence record per task
Record task ID and version, target repo/branch and baseline plus result commit, scoped files/diff, requirement links and acceptance criteria, exact commands and environment, expected vs actual results, test fixtures, dates/actor, report origin, reviewer and review outcome, limitations, links to logs/artifacts and follow-up IDs. Distinguish OpenCode-reported from Arena independently inspected/run and from human-approved. If any item is unavailable say so, not “passed”. Do not paste secrets, personal data or full chat transcripts; store sensitive evidence only in an authorised location with scoped access and retention controls. Evidence references must remain retrievable by an authorised reviewer.

## Proportional verification
Documentation-only changes: links, diff and consistency. Ordinary code: targeted automated tests, relevant regression and diff. Identity, cross-organisation access, money, assessment, persona actions, trace or kill switch: include positive and negative boundary tests, transaction/replay or failure tests where applicable, isolation checks at every relevant enforcement layer, and independent human review where mandated. For live release add operational, privacy/security and recovery evidence from [[academy-development-to-production-gates-v0.1]]. No automated result substitutes for independent assessment or authorisation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
