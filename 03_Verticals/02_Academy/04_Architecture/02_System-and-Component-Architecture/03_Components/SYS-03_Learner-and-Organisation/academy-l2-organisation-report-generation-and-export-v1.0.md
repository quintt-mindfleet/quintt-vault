---
title: "Academy Level 2 — Organisation reporting and export handoff"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-organisation-report-generation-and-export-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-l2-current-context-and-revocation-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-03_Learner-and-Organisation/academy-l2-organisation-report-generation-and-export-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Organisation reporting and export handoff

> **Founder-approved at stated scope (D-484).** Logical boundaries only; no operational controls, execution or release are authorised.

## Source and identified gap

[[academy-authorization-architecture-v1.2|Authorization]] §§4.3–4.4 distinguishes viewing approved reports, separately authorised export, approved learner statuses and protected material. [[academy-l2-organisation-authority-and-reporting-v1.0|Organisation action architecture]] identifies the relevant roles and data boundaries, but does not trace an individual report request through field selection, preparation, delivery and a changed delegation. This draft joins those existing responsibilities without defining report fields, a reporting store or new sponsor rights.

## Logical report path

| Stage | Responsibility and output | Protection |
|---|---|---|
| Receive request | CMP-03 checks the exact view or export action, requesting role, organisation and any cohort delegation; CMP-04/05 establish relevant sponsored relationships. | View does not grant export. Owner, admin and coordinator have different source cells and conditions; a platform role is independently evaluated, not inherited from sponsorship. |
| Select authorised information | Producing components return only approved fields for the actor's present scope: invitation/enrolment, progress, assessment status and certificate/completion status each use their own source row and conditions. | Sponsor has no default access to raw assessment answers, private Tutor chats, faculty notes or detailed Tutor inferences. Status/metadata does not grant underlying content. No other organisation or B2C learning is returned through an organisation role. |
| Prepare and release | CMP-04/26 presents the authorised view. For an export, recheck the separate export action and current field/scope conditions; CMP-20 records the export. | Exact report fields, format, retention, contractual/legal basis and recipients remain open. Treat report and export as distinct actions; do not imply an export is approved because the same user viewed a report. |
| Changed scope or delayed delivery | Before a protected later retrieval or delivery, independently re-evaluate the current actor, role, organisation, cohort and purpose. Stop the affected operation if its delegation was revoked. | Do not assume retrospective deletion of copies already lawfully delivered or an automatic technical revocation mechanism. Handling prior exports and access rights needs legal/contractual policy. |
| Failure or disputed contents | Give an honest status and route an authorised correction or support request without exposing protected evidence. Required permission or trace failure blocks the affected protected action absent an approved safe alternative. | A support request does not itself grant a private-content read or permit the sponsor to correct progress. |

## Candidate checks

Not executed: view allowed/export denied; coordinator limited to delegated cohorts; revoked delegation before release; status without raw answers; cross-organisation/B2C request denied; faculty and assessor assignment checked under their distinct roles; recorded export; permission/trace failure. No real report, export, model or implementation is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 architecture for Founder review; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-484); open decisions and unexecuted checks remain. |
