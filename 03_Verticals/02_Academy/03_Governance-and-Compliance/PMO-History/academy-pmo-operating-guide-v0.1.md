---
title: "Academy PMO Workbook Operating Guide"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-executive-pmo-dashboard-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
  - "[[academy-authorization-architecture-v1.2]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/03_Governance-and-Compliance/PMO-History/academy-pmo-operating-guide-v0.1.md"
tags: [academy, pmo, operating-guide, draft]
---

# Academy PMO Workbook Operating Guide

> **Current direction:** The Founder now uses Markdown as the day-to-day PMO reference. See [[academy-markdown-pmo-operating-model-v0.1|Markdown PMO operating model]]. The workbook is stale; this older guide describes the original hybrid setup and does not make Excel the current status source. The guide remains historical pending controlled review.

## Purpose and authority

[[academy-pmo-control-workbook-v0.1.xlsx|Open the PMO workbook]] for the detailed registers. [[academy-executive-pmo-dashboard-v0.1|Executive dashboard]] is a separately maintained Markdown snapshot. The Founder considers the PMO setup completed. The Founder approved the enhanced [[academy-pmo-master-index-v0.1|master index]] and executive dashboard as a living Academy-specific hybrid baseline; its suitability for other verticals still needs review and use. The Founder approved the Academy structure and authorised the reorganisation recorded in the [[academy-legacy-archive-index-v0.1|archive index]]; this guide does not authorise further unrelated migrations.

Workbook entries track status; they cannot approve architecture, bypass Founder decisions or constitute legal, security or compliance verification. Existing Academy locked documents remain authoritative. Capture significant technical changes in an ADR; seek appropriate approval and amend affected locked documents through the applicable process rather than silently overriding them.

## How to use

1. Use a unique ID in column A for each record; a blank ID is not counted on the Excel dashboard. Use the exact status dropdown values.
2. Record a named owner, evidence, dates and next action when known. Do not invent dates, RAG ratings, owners or approvals. Completion means accepted against that item's criteria, not operational release.
3. Keep scope requests, decisions, risks, issues, dependencies, governance controls, gates, backlog, capacity, quality and costs in their respective registers. Use IDs to connect them to master-plan work.
4. Review the master index and update the Markdown executive snapshot manually, reconciling them with workbook records and approved evidence. Include its update date; it does not read Excel. Never duplicate learner records, payment details, credentials, tokens or secrets here.
5. In Excel, open the workbook and allow recalculation. The dashboard uses formulas over rows 2–1001 only. Before using row 1002 or later, extend formulas, filters and validations and verify them. Do not interpret an empty register as a verified absence of risk.
6. Changes to workbooks are binary in Git; coordinate edits to avoid overwriting each other. Check the workbook and the Markdown snapshot before committing a PMO update.

## Design sources and limitations

Inspected spreadsheet templates under `08_Templates/spreedsheet temlates/Agile project management`: `IC-Agile-Project-Plan-11847.xlsx`, `ic-agile-project-dashboard-template-12302.xlsx`, `ic-agile-risk-register-12302.xlsx`, and `IC-Agile-Sprint-Backlog-Burndown-Chart-11847.xlsx`. Their plan/status, risk scale and sprint concepts informed this custom workbook; no source sheets were copied. The source templates contain disclaimers and are not proof of suitability or compliance.

The workbook is an initial operational template, not a finished schedule, complete risk assessment, engineering specification, automatic Obsidian dashboard or release approval. Formula results depend on an Excel-compatible application recalculating; test the dashboard in the Founder's Excel environment before operational reliance.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created operating guidance for Academy's draft custom workbook and manual dashboard. |
| v0.1 | 2026-11-23 | Added master-index reconciliation and clarified Founder completion of PMO setup versus review of the enhanced Markdown baseline. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the living hybrid PMO baseline. |
| v0.1 | 2026-11-23 | Recorded authorised folder reorganisation and archive reference. |
| v0.1 | 2026-11-23 | Added Markdown-first direction and stale-workbook notice; retained original hybrid guidance for history. |
