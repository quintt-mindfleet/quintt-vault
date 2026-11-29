---
title: "Academy — Task pack — identity and policy"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-postgresql-enforcement-policy-design-v1.2]]", "[[academy-development-execution-backlog-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-task-pack-identity-policy-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Task pack — identity and policy

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

## DEV-T003 — actor and request context
**Outcome:** represent human, persona, service credential, model and tenant as distinct concepts, without inventing authentication. **Sources:** [[academy-component-spec-identity-context-v1.0]], [[academy-data-design-identity-organisation-v1.0]], [[academy-contract-design-identity-policy-v1.0]]. **Prerequisites:** T002 accepted; identity and trusted context mechanism approved. **Scope:** synthetic identities and contexts only; no live provider. **Acceptance/checks:** distinct actor types and account/organisation relationships; reject missing, forged or inconsistent trusted context; identity is not permission; same person’s B2C/B2B records are not automatically joined. Inspect actual tests/diff and record expected vs actual.

## DEV-T004 — enforce isolation and deny by default
**Outcome:** enforce a selected protected-data path and its independent non-database boundary. **Sources:** [[academy-postgresql-enforcement-policy-design-v1.2]], identity component and contract above. **Prerequisites:** T003; approved RLS/trusted-context, role and pool design. **Acceptance/checks:** authorised scoped access succeeds; cross-org, wrong-purpose, missing context and unauthorised admin/job paths fail; no UI or user-controlled variable alone grants access. Exercise runtime role separately from owner/BYPASSRLS, context reuse/pooling and rollback; file/API/tool checks remain independent. Trace permission outcomes without exposing protected content. Report actual test roles and limitations; no production safety claim.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
