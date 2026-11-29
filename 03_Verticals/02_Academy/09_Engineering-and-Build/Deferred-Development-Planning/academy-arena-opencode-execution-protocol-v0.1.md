---
title: "Academy — Arena → Founder → OpenCode → Arena protocol"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-development-execution-backlog-v0.1]]", "[[academy-development-evidence-and-status-protocol-v0.1]]", "[[academy-developer-design-shared-conventions-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-arena-opencode-execution-protocol-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Arena → Founder → OpenCode → Arena protocol

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

## Before issuing a prompt
1. Founder separately authorises development, identifies the target repository and grants the relevant access; confirm task scope, environment and any action-specific permissions. Do not interpret publication or this draft as authorisation.
2. Read the current task and every linked authority at its current approved version. Check later decisions, task dependencies, build-state and repository head if accessible. If a material source conflict, open technical decision or missing access prevents safe work, mark **Blocked**, ask a focused question and do not fill the gap by guessing.
3. Select one smallest dependency-ready task. Record ID, baseline commit, target repo/branch and synthetic-data constraints. Never put secrets, real learner content, proprietary closed IP or personal data in a prompt without explicit permission and applicable controls.

## Prompt contract
Give Founder one copyable prompt containing: task ID and outcome; target repo/branch and expected baseline; exact approved requirement references with relevant precise rules; in-scope paths or bounded discovery; explicit exclusions; dependencies and assumptions; expected changes and tests including negative/security cases; permitted commands and forbidden external actions; and the output/evidence format. State that OpenCode must stop and report rather than resolve material ambiguity independently. Do not invent a stack, RLS context mechanism, credential, provider, deployment or authority. A prompt may request inspection first when baseline is unknown; that inspection itself requires access authority.

## Return and verification
Founder relays the prompt and OpenCode response. Capture its claimed commit, diff, commands and results as **reported**, not independently verified. If repository access is available, inspect the actual branch/head and scoped diff, run proportionate relevant checks where authorised, examine failures and compare requirements and negative paths. Record exact evidence and limitations; a transcript alone cannot prove code or tests. If access is unavailable, ask for necessary evidence/access and mark **Awaiting verification**, not Accepted. If a mismatch is found, preserve both reports, block affected work, raise a bounded correction and retest. Update backlog and build state after each work package; select the next task only when dependencies allow. Never expose full private chats as evidence.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
