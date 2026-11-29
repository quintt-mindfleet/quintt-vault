---
title: "Academy — Development-to-production gates"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-test-and-readiness-gate-plan-v1.1]]", "[[academy-development-execution-backlog-v0.1]]", "[[academy-development-evidence-and-status-protocol-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-development-to-production-gates-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Development-to-production gates

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

This is a proposed planning checklist, not a gate pass or substitute for [[academy-test-and-readiness-gate-plan-v1.1]]. Every gate needs an identified authorised decision-maker, scope, dated evidence, unresolved risks and explicit decision. Passing one does not authorise the next.

| Gate | Minimum evidence to prepare | Separate decision |
|---|---|---|
| Authoring → development | Approved relevant source requirements and task criteria; material conflicts and decisions identified; chosen repo/stack/trust design; synthetic local test plan; named authority and access. | Founder authorises bounded development and environment separately. |
| Local slices → integrated candidate | Accepted task evidence, dependency and contract checks; repeatable tests; security/denial/tenant tests; no unapproved live data or integrations. | Authorised reviewer accepts integration scope. |
| Candidate → production readiness | Coverage of actual release journeys and personas; independent human assessment safeguards; accessibility and support; privacy/legal/security review appropriate to risk; location/provider/consent; observability, trace, incident response, backup/restore, recovery and kill-switch evidence; actual costs and ownership. | Founder and applicable accountable reviewers decide readiness; no automatic launch. |
| Migration/cutover | Separate inventory and authorised plan for existing users/enrolments, data minimisation, reconciliation, backup, rehearsal, rollback and communications; preserve independent certificates. | Explicit migration/cutover authority. |
| Go live / ongoing | Approved infrastructure, audio QC and Founder upload, terms, payment and support readiness, release evidence, monitoring and recovery owners. | Explicit production deployment and release approval; monitor and stop affected capability on failure. |

Do not infer production topology, provider or legal compliance. Current planned backlog is only a starting slice; production also needs detailed operations, integrations, UX, accessibility, migration, security, privacy and release tasks. A gate cannot be closed on document counts or self-reported results.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
