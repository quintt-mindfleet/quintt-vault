---
title: Dispatch Engine Failure Recovery
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Master-KB-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-DISPATCH-ENGINE-001-Dispatch-Engine-Failure-Recovery-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Dispatch Engine Failure Recovery

Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md)
Created time: March 7, 2026 2:49 AM
Detection: Indicators: API errors from dispatch endpoint; dispatch worker errors in logs; elevated queue backlog; dispatch run creation failure. Monitoring: backend service logs, worker queue monitoring, dispatch compute telemetry.
Escalation: L1: Backend EngineernL2: Platform ArchitectnL3: Operations Lead
Last Updated: March 7, 2026
Owner: Quintuple Technology
Runbook ID: RB-DISPATCH-ENGINE-001
Severity: SEV1
Steps: 1) Confirm scope: affected tenants, dispatch frequency impacted, worker queue status. 2) Inspect worker queue: job backlog, worker availability, failed retries. 3) Validate dispatch inputs: shop registry, inventory state, staff assignments. 4) Restart dispatch workers if failure detected. 5) Re-run failed dispatch jobs (retry generation). 6) Patch logic error: if regression, deploy hotfix.
Trigger: Metric alert

<aside>
🚚

**SEV1 Runbook — Dispatch Engine Failure Recovery**

Goal: restore dispatch run generation and clear worker queue backlog without corrupting outputs.

</aside>

---

## 🆔 Runbook ID

`RB-DISPATCH-ENGINE-001`

---

## ⚡ Trigger

Dispatch planning engine fails to generate dispatch runs.

Signals:

- ⏱️ dispatch creation requests timing out
- ❌ dispatch generation errors
- 🧵 dispatch jobs stuck in queue
- ⚠️ dispatch outputs inconsistent or incomplete

Severity: **SEV1**

---

## 🔎 Detection

Indicators:

- 🚨 API errors from dispatch endpoint
- 🧰 dispatch worker errors in logs
- 📈 elevated queue backlog
- 🧾 dispatch run creation failure

Monitoring sources:

- backend service logs
- worker queue monitoring
- dispatch compute telemetry

```mermaid
flowchart TB
	API["Dispatch API"] -->|enqueue| Q["Worker Queue"]
	Q --> W["Dispatch Workers"]
	W --> OUT["Dispatch Runs Output"]
	API -. errors .-> DET["Detection"]
	W -. errors .-> DET
	Q -. backlog .-> DET
```

---

## 🛠️ Resolution Steps

### 1) Confirm Scope

Determine:

- affected tenants
- dispatch frequency impacted
- worker queue status

### 2) Inspect Worker Queue

Check:

- job backlog
- worker availability
- failed job retries

### 3) Validate Dispatch Inputs

Check data sources:

- shop registry
- inventory state
- staff assignments

<aside>
🧪

If inputs are corrupt/incomplete, restarting workers will not help—fix input validity first.

</aside>

### 4) Restart Dispatch Workers

Restart worker services if failure detected.

### 5) Re-run Failed Dispatch Jobs

Retry dispatch generation tasks.

### 6) Patch Logic Error

If failure caused by code regression, deploy hotfix.

```mermaid
sequenceDiagram
	participant OnCall as On-Call (Backend)
	participant API as Dispatch API
	participant Q as Queue
	participant W as Workers
	participant Tel as Telemetry
	OnCall->>Tel: Confirm errors + backlog
	OnCall->>Q: Inspect backlog + retries
	OnCall->>API: Validate request payloads / inputs
	OnCall->>W: Restart workers (if needed)
	OnCall->>Q: Re-run failed jobs
	OnCall->>Tel: Verify run generation + error rate normal
```

---

## 📣 Escalation

- L1: Backend Engineer
- L2: Platform Architect
- L3: Operations Lead

---

## ✅ Recovery Verification

- dispatch runs successfully generated
- queue backlog cleared
- no errors in dispatch compute logs

<aside>
📌

After recovery, validate a sample of generated runs for consistency (counts, assignment distribution, and constraint violations) before closing the incident.

</aside>