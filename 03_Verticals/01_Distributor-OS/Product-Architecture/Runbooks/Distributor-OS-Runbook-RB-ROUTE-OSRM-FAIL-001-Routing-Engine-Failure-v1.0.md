---
title: Routing Engine Failure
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-ROUTE-OSRM-FAIL-001-Routing-Engine-Failure-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# Routing Engine Failure

Component: Routing Gateway & Worker Pool (../../Architecture/System%20Components/Routing%20Gateway%20&%20Worker%20Pool%2031976485bdd680a8b99ee9e7e62c7c2e.md), OSRM Service (../../Architecture/System%20Components/OSRM%20Service%2031976485bdd68096b6e9cd410398edb0.md)
Created time: March 6, 2026 12:53 AM
Detection: Signals: routing failures/high latency; worker unable to produce geometry; routing_request_failure_rate > 5%; OSRM_TIMEOUT / OSRM_CONNECTION_ERROR in logs; route generation queue backlog increasing; OSRM container unhealthy.
Escalation: L1 Backend On-Call
L2 Infrastructure Engineer
L3 Platform Architect
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-ROUTE-OSRM-FAIL-001
Severity: SEV1
Steps: 1) Confirm incident scope: which tenants/regions, routing gateway vs OSRM.
2) Check routing_request_failure_rate and p95 latency.
3) Check OSRM container health + resource usage (CPU/memory).
4) Check routing gateway logs for upstream timeouts/connection errors.
5) Check routing worker queue backlog + worker health.
6) Restart routing worker service.
7) If OSRM container unhealthy/stopped: restart OSRM container (docker restart osrm-service) / redeploy.
8) If memory exhaustion: temporarily scale down routing workers and/or increase OSRM resources; retry.
9) Retry a known route generation job.
10) Verify new rows are written to dispatch_route_cache and staff route preview renders.
11) Record Root Cause + mitigation in event_journal / postmortem tracker.
Trigger: Metric alert

## 🚨 Trigger

Routing engine (OSRM or Routing Gateway) becomes unavailable or returns error responses.

Typical signals:

- Routing request failures
- High latency in route computation
- Worker pool unable to produce route geometry

## 🔍 Detection

Indicators:

1. Routing API error rate exceeds threshold:

```
routing_request_failure_rate > 5%
```

1. Worker logs contain repeated:

```
OSRM_TIMEOUT
OSRM_CONNECTION_ERROR
```

1. Route generation queue backlog increases.
2. Monitoring shows OSRM container unhealthy.

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["Routing request"] --> B["Routing Gateway"]
	B --> C["OSRM"]
	C -->|OK| D["Route geometry"]
	C -->|Timeout / error| E["Routing worker retries"]
	E --> F["Queue backlog"]
	G["Mitigation"] --> H["Restart worker / OSRM"]
	H --> I["dispatch_route_cache inserts resume"]
```

<aside>
📌

Key check: verify fresh rows appear in `dispatch_route_cache` after mitigation—this is the fastest end-to-end confirmation.

</aside>

1. Verify OSRM container status.
2. Check routing gateway logs.
3. Restart routing worker service.
4. If OSRM container stopped:

Restart container:

```
docker restart osrm-service
```

1. If memory exhaustion occurred:

Scale routing workers down temporarily.

1. Retry route generation job.
2. Validate route polyline generation in `dispatch_route_cache`.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Infrastructure Engineer

Level 3 — Platform Architect

## ✅ Recovery Verification

<aside>
✅

Success criteria: routing requests succeed, worker queue stabilizes, `dispatch_route_cache` receives new rows, and staff route preview renders.

</aside>

1. Routing requests return success.
2. Worker queue length stabilizes.
3. New rows inserted in `dispatch_route_cache`.
4. Staff route preview renders correctly.

**Component:** OSRM Service

**Severity:** SEV1