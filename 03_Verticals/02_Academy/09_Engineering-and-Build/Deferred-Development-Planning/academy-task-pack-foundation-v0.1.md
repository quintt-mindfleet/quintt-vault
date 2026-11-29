---
title: "Academy — Task pack — foundation"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-build-design-discussion-v0.1]]", "[[academy-development-execution-backlog-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-task-pack-foundation-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Task pack — foundation

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

## DEV-T001 — inspect and record a reproducible baseline
**Outcome:** know where an authorised fresh build can safely start; inspection only, no creation or rename. **Sources:** [[academy-build-design-discussion-v0.1]], [[academy-developer-design-shared-conventions-v1.0]]. **Prerequisites:** Founder identifies repository and separately authorises access; confirm scope and whether development may begin. **Prompt boundary:** report repository identity, branch, commit, relevant existing layout, toolchain/configuration and test entry points; do not read secrets, change files, install software, connect to services or infer old code is binding. **Acceptance:** independently inspect accessible target/head, document commands and limitations, flag mismatch with approved fresh-build direction; no assumed stack. **Evidence:** head, safe file inventory, observed checks and blockers.

## DEV-T002 — local skeleton and verification entry point
**Outcome:** a minimal reproducible local skeleton with a documented, runnable test command, using synthetic fixtures. **Prerequisites:** T001 accepted; Founder selects repo, stack and authorises local setup/development. **Scope:** only approved application skeleton, configuration example without secrets and a smoke test; no cloud, production data, real identity/provider calls or deployment. **Acceptance:** clean setup instructions, reproducible isolated run/test, failure surfaced by test runner, dependencies documented and diff reviewed. **Checks:** fresh local setup and smoke test where authorised, verify no credentials or live endpoints in diff; report exact versions and output. Stack and topology remain open until decided.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
