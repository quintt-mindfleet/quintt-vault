---
title: Routing Worker Failure Recovery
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-ROUTING-WORKER-001-Routing-Worker-Failure-Recovery-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Routing Worker Failure Recovery

Component: Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md)
Created time: March 7, 2026 2:50 AM
Detection: Indicators: routing job queue backlog; worker crash logs; OSRM request failures; dispatch jobs failing due to routing errors. Monitoring: routing service logs, worker process monitoring, OSRM health checks.
Escalation: L1: Infrastructure EngineernL2: Platform ArchitectnL3: Operations Lead
Last Updated: March 7, 2026
Owner: Quintuple Technology
Runbook ID: RB-ROUTING-WORKER-001
Severity: SEV1
Steps: 1) Confirm worker pool status: active workers, crash loops, CPU utilization. 2) Validate OSRM service: server availability, routing API response time. 3) Restart routing workers to recover crashed processes. 4) Clear failed jobs: remove corrupted jobs from queue. 5) Scale worker pool if backlog detected. 6) Deploy patch if required: fix routing logic regression.
Trigger: Metric alert

<aside>
🧭

**SEV1 Runbook — Routing Worker Failure Recovery**

Goal: restore route computation (OSRM + worker pool) and unblock dispatch planning.

</aside>

---

## 🆔 Runbook ID

`RB-ROUTING-WORKER-001`

---

## ⚡ Trigger

Routing engine or worker pool fails to compute routes.

Signals:

- ❌ routing API returning errors
- 🧩 dispatch planning failing during route optimization
- 🔁 routing worker crash loops
- ⏱️ route computation latency spikes

Severity: **SEV1**

---

## 🔎 Detection

Indicators:

- 📈 routing job queue backlog
- 🧾 worker crash logs
- 🛣️ OSRM request failures
- 🚨 dispatch jobs failing due to routing errors

Monitoring sources:

- routing service logs
- worker process monitoring
- OSRM health checks

```mermaid
flowchart TB
	API["Routing API"] --> Q["Routing Job Queue"]
	Q --> W["Routing Workers"]
	W --> OSRM["OSRM"]
	OSRM --> W
	W --> OUT["Route Results"]
	Q -. backlog .-> DET["Detection"]
	W -. crash loop .-> DET
	OSRM -. health check fail .-> DET
```

---

## 🛠️ Resolution Steps

### 1) Confirm Worker Pool Status

Check:

- number of active workers
- crash loops
- worker CPU utilization

### 2) Validate OSRM Service

Verify:

- OSRM server availability
- routing API response time

<aside>
🧪

If OSRM is unhealthy, restarting workers alone won’t help—restore OSRM first.

</aside>

### 3) Restart Routing Workers

Restart worker pool to recover crashed processes.

### 4) Clear Failed Jobs

Remove corrupted jobs from queue.

### 5) Scale Worker Pool

Increase worker count if backlog detected.

### 6) Deploy Patch if Required

Fix routing logic regression if identified.

```mermaid
sequenceDiagram
	participant OnCall as On-Call (Infra)
	participant Mon as Monitoring
	participant Q as Job Queue
	participant W as Workers
	participant OSRM as OSRM
	OnCall->>Mon: Confirm error rate + latency spike
	OnCall->>Q: Check backlog + failed jobs
	OnCall->>W: Check crash loops + CPU
	OnCall->>OSRM: Verify health + response time
	alt OSRM unhealthy
		OnCall->>OSRM: Restart/restore OSRM
	end
	OnCall->>W: Restart/scale workers
	OnCall->>Q: Clear corrupted jobs + retry
	OnCall->>Mon: Verify backlog clears + latency normal
```

---

## 📣 Escalation

- L1: Infrastructure Engineer
- L2: Platform Architect
- L3: Operations Lead

---

## ✅ Recovery Verification

- routing jobs processed successfully
- queue backlog cleared
- routing latency within acceptable limits

<aside>
📌

After recovery, run a small canary dispatch plan to confirm end-to-end route optimization works (API → routing → dispatch).

</aside>