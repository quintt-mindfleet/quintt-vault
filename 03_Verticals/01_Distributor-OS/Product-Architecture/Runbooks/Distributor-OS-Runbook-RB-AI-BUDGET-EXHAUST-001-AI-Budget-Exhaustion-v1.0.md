---
title: AI Budget Exhaustion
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Runbooks/Distributor-OS-Runbook-RB-AI-BUDGET-EXHAUST-001-AI-Budget-Exhaustion-v1.0.md
tags: [distributor-os, runbook, migrated-from-notion]
---
# AI Budget Exhaustion

Component: AI Budgeting & Token Metering (../../Architecture/System%20Components/AI%20Budgeting%20&%20Token%20Metering%2031976485bdd680e5ad24e668c6529284.md), AI Orchestration Control Plane (../../Architecture/System%20Components/AI%20Orchestration%20Control%20Plane%2031c76485bdd680c28d95d5ce169020cb.md), API Gateway & Plan Enforcement (../../Architecture/System%20Components/API%20Gateway%20&%20Plan%20Enforcement%2031976485bdd681f98374fb9a79face3e.md)
Created time: March 6, 2026 1:03 AM
Detection: Signals: ai_tokens_used / ai_tokens_limit > 0.8; AI_BUDGET_EXCEEDED responses; spike in ai_requests.status=BLOCKED; sudden burst in tokens_out; anomaly in feature_tag usage; tenant approaching hard_cap_tokens in ai_usage_limits.
Escalation: L1 Backend On-Call
L2 Platform Architect
Last Updated: March 6, 2026
Owner: Quintuple Technology
Runbook ID: RB-AI-BUDGET-EXHAUST-001
Severity: SEV2
Steps: 1) Identify affected tenant_id and time window.
2) Check ai_usage_limits (monthly_token_limit, hard_cap_tokens, soft_threshold_ratio, fallback_mode, overage_allowed).
3) Query ai_requests for last 1h/24h: top feature_tag, model, user_id, status distribution (OK/ERROR/BLOCKED).
4) Validate whether burst usage is legitimate (expected workload vs suspicious automation).
5) If misuse/suspicious: temporarily disable AI features for tenant (set fallback_mode=DISABLE_AI) and/or block abusive feature_tags at API gateway.
6) Notify tenant admin with summary (top features + timeframe) and remediation.
7) If legitimate: optionally raise budget (admin-controlled) and document approval.
8) Ensure deterministic core remains unaffected; degrade gracefully (EXPLAIN_ONLY / SUMMARIZE_ONLY) when near soft threshold.
9) Monitor: blocked requests drop, tokens_used ratio falls below threshold, ai_requests resumes OK.
10) Record event_journal entries for budget change / enforcement decision.
Trigger: Metric alert

## 🚨 Trigger

Tenant exceeds AI token budget or approaches hard cap.

## 🔍 Detection

Indicators:

```
ai_tokens_used / ai_tokens_limit > 0.8
```

AI request rejected with:

```
AI_BUDGET_EXCEEDED
```

## 🛠️ Resolution Steps

```mermaid
flowchart TD
	A["AI request"] --> B{"Budget check"}
	B -->|< soft threshold| C["Allow"]
	B -->|>= soft threshold| D["Fallback mode\nEXPLAIN_ONLY / SUMMARIZE_ONLY"]
	B -->|>= hard cap| E["Block\nAI_BUDGET_EXCEEDED"]
	F["Telemetry"] --> G["ai_requests (append-only)"]
	G --> H["Anomaly detection + reporting"]
	I["Config"] --> J["ai_usage_limits"]
	J --> B
```

<aside>
📌

Fastest triage: check `ai_requests` for what feature/model/user caused the spike, then confirm current `ai_usage_limits` for the tenant.

</aside>

1. Verify tenant token usage.
2. Confirm if burst usage legitimate.
3. If misuse detected:
- temporarily disable AI features.
1. Notify tenant admin.
2. Optionally increase budget.

## 📣 Escalation

Level 1 — Backend On-Call

Level 2 — Platform Architect

## ✅ Recovery Verification

<aside>
✅

Success criteria: usage ratio falls below soft threshold and `ai_requests` no longer records BLOCKED due to budget.

</aside>

1. AI usage returns below threshold.
2. No blocked requests due to budget.

**Component:** AI Budgeting & Token Metering

**Severity:** SEV2