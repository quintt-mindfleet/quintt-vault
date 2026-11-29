---
title: "Academy — Task pack — persona coordination and safety"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-development-execution-backlog-v0.1]]", "[[academy-contract-design-persona-safety-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-task-pack-persona-operations-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Task pack — persona coordination and safety

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

## DEV-T008 — authorised persona request and denial
**Outcome:** one synthetic request path distinguishes actor, model, credential and tenant and checks permission at every handoff. **Sources:** [[academy-component-spec-persona-coordination-v1.0]], [[academy-data-design-persona-safety-v1.0]], [[academy-contract-design-persona-safety-v1.0]]. **Prerequisites:** T004; approved request routing, trace and model/tool choices. **Acceptance/checks:** authorised routine action succeeds only within its independently granted scope; denial remains denied, routes via Nex/Masterpod to Founder, related retries group without losing events, unrelated requests remain distinct. Request-specific approval triggers fresh consent/privacy/organisation/context checks, not automatic execution. Test no self-grant, disclosure/handoff and unavailable trace; minimise trace content and do not connect to a live model or tool without separate authority.

## DEV-T009 — pause, safe stop and recovery
**Outcome:** prove a bounded capability/persona/all pause and Founder-approved restart path in synthetic tests. **Sources:** [[academy-component-spec-support-safety-v1.0]], persona safety data/contract above. **Prerequisites:** T008 plus approved control, execution and recovery design. **Acceptance/checks:** pause prevents new affected work; safely stop work in flight, flag completed or unstoppable actions, explain and route support; restart requires Founder approval and rechecks. Verify scoped vs global pause, race with active work, failure and recovery, and that no other pauser is invented. If required permission/trace fails, block affected interaction absent approved alternative. No live kill-switch or outage test is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
