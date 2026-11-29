---
title: "Academy — Persona Pause, Incident and Restart Lifecycle"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-persona-pause-restart-safety-lifecycle-draft-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-persona-workforce-coordination-detailed-specification-v1.1]]", "[[academy-support-governance-trace-safety-detailed-specification-v1.8]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-test-and-readiness-gate-plan-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-persona-pause-restart-safety-lifecycle-v1.0.md"
tags: [academy, a12, lifecycle, logical-contract, locked]
---

# Academy — Persona Pause, Incident and Restart Lifecycle

> **Founder-approved selected logical authoring (D-445), not an amendment to other locked sources, API, physical model or implementation.** Approved Academy requirements and applicable non-legacy canon govern. Tables describe source-backed responsibilities and candidate handoffs; design specifics and synthetic examples are unexecuted. Build, live use and release remain separately authorised.

## Scope and governing sources

[[academy-persona-workforce-coordination-detailed-specification-v1.1|Persona Coordination v1.1]] PW-13–17/22, [[academy-support-governance-trace-safety-detailed-specification-v1.8|Support and Safety v1.8]] SG-08–13/26/33–35/42/44, [[academy-cross-system-service-contracts-v1.2|Contracts v1.2]] SC-12/20 and [[academy-test-and-readiness-gate-plan-v1.1|Gate Plan v1.1]] set the selected boundary. This is a future control description, not a working kill switch or incident response service.

| Transition | Source-backed obligation | Candidate handoff / unresolved detail |
|---|---|---|
| Identify an issue | A user, human or persona may flag a potential incident; an AI flag is not a finding. | Minimise and independently authorise evidence, involve an accountable human and assess affected scope without blanket cross-organisation access. |
| Decide and activate pause | Founder may pause a capability, one persona or all personas; another human may pause only if separately authorised, and none is appointed here. | Nex may recommend or alert, not assume activation authority. Define safe scope, identity, propagation and independently authorised notice. |
| Handle in-flight work | Safely stop work that can be stopped; identify already completed or unstoppable effects. | Do not claim rollback of completed actions or hide uncertain effects. Communicate an appropriate limitation and human route where available. |
| Protect required checks and trace | Required permission or trace failure blocks affected protected work absent separately approved alternative; trace access and corrections are independently scoped. | No persona edits/deletes its own events; do not log full conversations merely to prove a control. Define safe queue/recovery and retention. |
| Review, correct and retest | Human reviews scoped evidence; failed required safety checks block affected capability pending fix, retest and separate approval. | Test allowed/denied, cross-organisation, protected assessment, trace and pause/recovery, preferably with synthetic data. No selected replacement P003 numeric threshold is implied. |
| Authorise restart | Founder approves restart; recheck current purpose, scope, permissions and affected controls. | No automatic execution of withdrawn/denied requests or assumption that unavailable service has recovered. Define operator handoff and evidence before use. |

## Candidate checks — not executed

1. A pause arrives after one action completed and another cannot be stopped: flag both effects honestly; stop only stoppable work and give an appropriate user status.
2. A privileged operator without Founder restart approval requests recovery: affected capability stays paused. A prior request approval does not bypass fresh checks.
3. A required cross-organisation or protected-assessment test fails: affected capability remains blocked until fixed, retested and separately approved; a test document is not a passing result.

Incident severity, notification duties, lawful retention, propagation design and human capacity need separate qualified review and practical evidence before operational use.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted selected current-source lifecycle and candidate checks; no operation or testing performed. |
| v1.0 | 2026-11-23 | Founder approved this selected logical authoring artifact at stated scope (D-445); unresolved details, unexecuted checks and separate release authority remain. |
