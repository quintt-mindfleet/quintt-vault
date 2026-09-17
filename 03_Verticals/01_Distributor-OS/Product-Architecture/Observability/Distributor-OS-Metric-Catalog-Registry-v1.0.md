---
title: Distributor OS Metric Catalog Registry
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
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Observability/Distributor-OS-Metric-Catalog-Registry-v1.0.md
tags: [distributor-os, metric, registry, migrated-from-notion]
---

# Distributor OS Metric Catalog Registry

Migrated from the architecture-team Notion export on 2026-09-17 (ENG-CTOPOD-20260917-08-B).

| Metric Name | Subsystem | Metric Type | Unit | Labels | Cardinality Risk | Status |
| --- | --- | --- | --- | --- | --- | --- |
| api_requests_total | API | Counter | count | service_name, endpoint, status_code | Low | Active |
| api_request_latency_ms | API | Histogram | ms | service_name, endpoint | Low | Active |
| api_error_rate_ratio | API | Gauge | ratio | service_name | Low | Active |
| auth_failures_total | API | Counter | count | service_name | Low | Active |
| rate_limit_hits_total | API | Counter | count | endpoint | Low | Active |
| plan_limit_violations_total | API | Counter | count | tenant_id | Medium | Active |
| dispatch_runs_generated_total | Dispatch | Counter | count | tenant_id | Medium | Active |
| dispatch_compute_latency_ms | Dispatch | Histogram | ms | tenant_id | Medium | Active |
| dispatch_compute_failures_total | Dispatch | Counter | count | tenant_id | Medium | Active |
| dispatch_version_mismatch_count | Dispatch | Counter | count | tenant_id | Medium | Active |
| dispatch_generation_queue_depth | Dispatch | Gauge | count |  | Low | Active |
| routing_jobs_created_total | Routing | Counter | count | tenant_id | Medium | Active |
| routing_jobs_completed_total | Routing | Counter | count | tenant_id | Medium | Active |
| routing_jobs_failed_total | Routing | Counter | count | tenant_id | Medium | Active |
| routing_queue_depth_count | Routing | Gauge | count |  | Low | Active |
| routing_job_latency_ms | Routing | Histogram | ms | tenant_id | Medium | Active |
| osrm_requests_total | Routing | Counter | count | endpoint | Low | Active |
| osrm_memory_usage_bytes | Routing | Gauge | bytes |  | Low | Active |
| osrm_errors_total | Routing | Counter | count | endpoint | Low | Active |
| dispatch_route_cache_hits_total | Routing | Counter | count |  | Low | Active |
| osrm_request_latency_ms | Routing | Histogram | ms | endpoint | Low | Active |
| dispatch_route_cache_misses_total | Routing | Counter | count |  | Low | Active |
| dispatch_route_cache_hit_ratio | Routing | Gauge | ratio |  | Low | Active |
| dispatch_route_cache_write_latency_ms | Routing | Histogram | ms |  | Low | Active |
| job_queue_depth_count | Queue | Gauge | count | job_type | Low | Active |
| job_execution_latency_ms | Queue | Histogram | ms | job_type | Low | Active |
| job_retry_total | Queue | Counter | count | job_type | Low | Active |
| job_dlq_count | Queue | Counter | count | job_type | Low | Active |
| worker_cpu_usage_ratio | Queue | Gauge | ratio | worker_id | Medium | Active |
| worker_memory_usage_bytes | Queue | Gauge | bytes | worker_id | Medium | Active |
| db_connection_pool_usage_ratio | Database | Gauge | ratio | service_name | Low | Active |
| db_active_connections_count | Database | Gauge | count | service_name | Low | Active |
| db_query_latency_ms | Database | Histogram | ms | query_class | Low | Active |
| db_lock_wait_latency_ms | Database | Histogram | ms | table_name | Low | Active |
| db_serialization_failures_total | Database | Counter | count | table_name | Low | Active |
| db_deadlocks_total | Database | Counter | count | table_name | Low | Active |
| db_long_running_queries_count | Database | Gauge | count |  | Low | Active |
| event_journal_appends_total |  | Counter | count | event_type | Low | Active |
| event_journal_append_latency_ms |  | Histogram | ms | event_type | Low | Active |
| event_journal_append_failures_total |  | Counter | count | event_type | Low | Active |
| event_journal_backlog_count |  | Gauge | count | worker_id | Low | Active |
| event_journal_sequence_gap_count |  | Counter | count |  | Low | Active |
| invoice_creation_total | Finance | Counter | count | tenant_id | Medium | Active |
| payment_record_total | Finance | Counter | count | tenant_id | Medium | Active |
| payment_correction_total | Finance | Counter | count | tenant_id | Medium | Active |
| payment_reconciliation_mismatch_count | Finance | Counter | count | tenant_id | Medium | Active |
| ai_requests_total | AI | Counter | count | model | Low | Active |
| ai_tokens_in_total | AI | Counter | tokens | model | Low | Active |
| ai_budget_rejections_total | AI | Counter | count | tenant_id | Low | Active |
| ai_provider_failures_total | AI | Counter | count | provider | Low | Active |
| ai_budget_utilization_ratio | AI | Gauge | ratio | tenant_id | Low | Active |
| ai_tokens_out_total | AI | Counter | tokens | model | Low | Active |
| ai_cost_estimate_total | AI | Counter | currency | model | Low | Active |
| ai_provider_fallback_total | AI | Counter | count | provider | Low | Active |
| frontend_screen_load_latency_ms | Frontend | Histogram | ms | screen_id | Low | Active |
| frontend_api_request_latency_ms | Frontend | Histogram | ms | endpoint | Low | Active |
| frontend_long_tasks_total | Frontend | Counter | count | screen_id | Low | Active |
| frontend_workflow_completion_ratio | Frontend | Gauge | ratio | workflow_id | Medium | Active |
| frontend_error_rate_ratio | Frontend | Gauge | ratio | screen_id | Low | Active |
| frontend_render_duration_ms | Frontend | Histogram | ms | component | Medium | Active |
| frontend_telemetry_ingestion_health_ratio | Frontend | Gauge | ratio |  | Low | Active |
| rls_denied_queries_total | Security | Counter | count | table_name | Low | Active |
| tenant_isolation_incidents_total | Security | Counter | count | tenant_id | Medium | Active |
| unauthorized_access_attempts_total | Security | Counter | count | endpoint | Low | Active |
| tenant_context_mismatch_total | Security | Counter | count | service_name | Low | Active |

> **Migration notes**: Metric docs carry Alert Linked / Runbook Link references as plain-text labels (parenthetical Notion paths). These are intentionally NOT wikilinks — cross-linking is reconciled after Group 6 (Runbooks) if warranted.
