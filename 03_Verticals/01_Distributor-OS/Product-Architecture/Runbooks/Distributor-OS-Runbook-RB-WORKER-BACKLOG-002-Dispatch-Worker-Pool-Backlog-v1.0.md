---
title: Dispatch Worker Pool Backlog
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-WORKER-BACKLOG-002-Dispatch-Worker-Pool-Backlog-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Dispatch Worker Pool Backlog

Component: Dispatch Planning Engine (../../Architecture/System%20Components/Dispatch%20Planning%20Engine%2031976485bdd6809c950fda798cb2ffa1.md), Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md)
Created time: March 6, 2026 12:55 AM
Detection: Signals: dispatch_worker_queue_depth > threshold; dispatch computation latency > 10s; route cache generation delayed; worker CPU saturation; OSRM latency spikes; increased failed jobs/retries.
Escalation: L1 Backend On-Call
L2 Infrastructure Engineer
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-WORKER-BACKLOG-002
Severity: SEV2
Steps: 1) Confirm scope: dispatch worker backlog vs routing backlog.
2) Check queue depth metrics (dispatch_worker_queue_depth) and dispatch computation latency (p95).
3) Identify slow job types (route generation, dispatch compute, cache writes).
4) Check worker CPU/memory saturation and error rate.
5) Check OSRM latency + routing gateway health (upstream may be bottleneck).
6) Temporarily scale worker pool (e.g., increase 4 → 8) and verify throughput.
7) Restart unhealthy worker nodes/containers.
8) Clear or quarantine failed jobs; re-run pending dispatch jobs.
9) Verify dispatch_route_cache inserts resume and latency returns < 10s.
10) Record mitigation + root cause notes for postmortem.
Trigger: Metric alert

## 🚨 Trigger

Dispatch or routing worker queue accumulates jobs faster than they are processed.

## 🔍 Detection

Indicators:

1. Worker queue length metric:

```
dispatch_worker_queue_depth > threshold
```

1. Dispatch computation latency > 10 seconds.
2. Route cache generation delayed.
3. Worker CPU saturation.

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["Job influx"] --> B["Worker queue depth grows"]
	B --> C["Latency > 10s"]
	C --> D["Check bottleneck"]
	D --> E["Worker saturation"]
	D --> F["OSRM / routing latency"]
	D --> G["DB / cache writes slow"]
	H["Mitigation"] --> I["Scale workers"]
	H --> J["Restart unhealthy nodes"]
	H --> K["Clear failed jobs"]
	I --> L["Queue drains"]
	L --> M["dispatch_route_cache inserts resume"]
```

<aside>
📌

Key check: queue depth should trend down after scaling, and `dispatch_route_cache` should start receiving fresh rows again.

</aside>

1. Inspect worker queue depth.
2. Identify slow tasks.
3. Temporarly scale worker pool.

Example:

```
increase workers from 4 → 8
```

1. Check for OSRM latency.
2. Restart unhealthy worker nodes.
3. Clear failed jobs from queue.
4. Re-run pending dispatch jobs.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Infrastructure Engineer

## ✅ Recovery Verification

<aside>
✅

Success criteria: worker queue depth normalizes, dispatch generation time < 10 seconds, and worker CPU stabilizes.

</aside>

1. Worker queue depth returns to normal.
2. Dispatch generation time < 10 seconds.
3. Worker CPU utilization stabilizes.

**Component:** Routing Gateway & Worker Pool

**Severity:** SEV2