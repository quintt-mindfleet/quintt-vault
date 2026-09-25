---
title: Distributor OS Programme Charter
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-25
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[Distributor-OS-Master-KB-v1.0]]"
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
  - "[[Distributor-OS-ADR-DISPATCH-001-Dispatch-Lifecycle-Governance-Versioning-Lock-Gate-Optimistic-Concurrency-v1.0]]"
  - "[[Distributor-OS-ADR-EXEC-001-Staff-Execution-Correctness-Version-Pinned-Writes-Self-Access-Artifact-Integrity-v1.0]]"
  - "[[Distributor-OS-ADR-IDENTITY-RLS-001-Tenant-Isolation-and-Application-Identity-Mapping-v1.0]]"
  - "[[Distributor-OS-Programme-State-March-2026-v1.0]]"
  - "[[Distributor-OS-Release-Roadmap-Registry-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
vault_path: 07_Operations/Vertical-Operations/Distributor-OS/Distributor-OS-Programme-Charter-v1.0.md
tags: [distributor-os, pmo, programme-charter, execution-tracker, engineering, living]
---

# Distributor OS Programme Charter

> **This is the first PMO/execution tracker Distributor OS has had.** Two
> prior documents exist and are both explicitly non-authoritative for
> current state: [[Distributor-OS-Programme-State-March-2026-v1.0]] is
> archived (a pre-vault-era, 15-March-2026 snapshot referencing a repo
> structure — `mindfleet-frontend`/`mindfleet-api`/`mindfleet-platform`/
> `mindfleet-staff`/`mindfleet-qa`/`mindfleet-ai` — that no longer matches
> reality), and [[Distributor-OS-Release-Roadmap-Registry-v1.0]] is
> self-labeled "not a current build-state assertion" (Q1/Q2 2026 dated
> targets, migrated for completeness only). This Charter is the actual
> operating log going forward — update it, not those two.

## 1. Repository reality (corrected from the archived snapshot)

The archived March-2026 doc lists a repo structure that doesn't match what
exists. The actual 5 repos, all under `origin github.com/quintt-mindfleet/*`,
branch `build/local`:

| Repo | Role |
|---|---|
| `mindfleet-console` | Admin/manager web console (frontend) |
| `mindfleet-core-api` | Backend API + Supabase schema/migrations/RPCs |
| `mindfleet-routing` | Routing/OSRM integration service |
| `mindfleet-infra` | Infra config, Docker, CI (has an unmerged `feature/infra-base-setup` branch with docker-compose + Grafana dashboards, not yet ported) |
| `mindfleet-staff-app` | Staff mobile execution app |

`mindfleet-dairy` (referenced nowhere current) was for a different, disengaged customer (MYLK Factory) and is irrelevant to Distributor OS.

Development is local-only until demo-ready (no cloud deployment yet); no active tenant as of this Charter's creation (MYLK Factory disengaged; Aavin pilot conversation in progress, unconfirmed).

## 2. Current build state (as of 2026-09-25)

### 2.1 Schema — D82, complete

All 20 canonical tables from [[Distributor-OS-Data-Model-and-RLS-v1.0]] are live, RLS-enabled, and replay-verified against an isolated local Supabase stack (`mindfleet-core-api`, `HEAD` at time of writing: `7c27eca`, 20 migration files). 57 RLS policies, 6 RLS helper functions (`my_tenants`, `my_role`, `is_admin`, `is_admin_or_manager`, `is_staff`, `current_staff_id`). The prior drifted 34-migration set (7/20 tables matching canon, 9 missing, 4 renamed, 11+ non-canonical) was archived under `mindfleet-core-api/supabase/migrations_archive/`, not deleted.

### 2.2 RPC / write-path tier — 8 functions, all deployment- and behavior-tested

| Domain | Function | Status |
|---|---|---|
| Dispatch lifecycle | `approve_dispatch_run` | ✅ Tested (9/9 assertions) |
| Dispatch lifecycle | `override_dispatch_run` | ✅ Tested (9/9 assertions) |
| Dispatch lifecycle | `update_dispatch_stop_status` | ✅ Tested (14/14 assertions; one real bug found and fixed — SET-clause column ambiguity from `RETURNS TABLE` OUT-param collision) |
| Dispatch lifecycle | `start_dispatch_run` | ✅ Tested (16/16 assertions, shared suite with `complete`) |
| Dispatch lifecycle | `complete_dispatch_run` | ✅ Tested (16/16 assertions, shared suite with `start`) |
| Payments | `record_payment` | ✅ Tested (12/12 assertions) |
| Payments | `correct_payment` | ✅ Tested (10/10 assertions) |
| Invoicing | `issue_invoice` | ✅ Tested (14/14 assertions + a live smoke test as a hard deployment gate, given its complexity) |

Every function follows a consistent pattern: `SECURITY DEFINER`, tenant-safe-404 collapse (not-found / wrong-tenant / wrong-role all produce one identical error, never distinguishable), optimistic concurrency via `expected_version` where applicable, idempotency where meaningful, guaranteed `event_journal` emission on every state change, `EXECUTE` granted to `authenticated` only.

### 2.3 What is NOT built yet

- **Dispatch Planning Engine** (plan generation itself — clustering, capacity constraints, demand calculation). This is the single largest remaining gap. Everything built so far operates on dispatch runs that already exist; nothing generates one from scratch.
- **Inventory allocation (FIFO)** — schema only (`inventory_batches`, `inventory_ledger`), no allocator RPC, no `SELECT...FOR UPDATE` locking logic. Notably, `issue_invoice()` does not touch inventory at all — line items are priced but not reconciled against stock.
- **Routing worker** (OSRM integration, `dispatch_route_cache` writes) — schema only.
- **Invoice cancellation** — `status` supports `CANCELLED` in the schema but no RPC transitions there.
- **Console ↔ API wiring** — no API base URL configured in the console at all.
- **Async dispatch compute queue** (pg-boss, per D41) — not started.
- **Onboarding state machine** — exists only on an unmerged tip branch, 4 known defects, never ported.
- **Financial invoice DRAFT-immutability enforcement** — `FIN-SPEC-001`'s "DRAFT may be edited, ISSUED becomes immutable" rule is not enforced anywhere; `issue_invoice()` creates directly at `ISSUED`, collapsing canon's two-endpoint create/issue model.
- **Tax calculation** — canon has no tax-rate/rule logic anywhere in the registry; `issue_invoice()` accepts `tax_amount` as a caller-supplied parameter rather than computing it.
- **Phase 2 (Intelligence Layer)** — AI control plane, demand forecasting, dispatch auto-rebalancing. Built in a prior cycle, never exercised against a real model, untouched in this build cycle. Out of scope for this Charter's current tracking until a dedicated audit reconciles it.

### 2.4 Directional completion estimate (Phase 1 backend only)

A weighted estimate across 10 subsystems (schema, planning engine, dispatch lifecycle RPCs, staff execution, inventory allocation, invoicing, payments, routing, direct-CRUD admin tables, console/queue wiring) puts Phase 1's backend at **~46%** complete as of this Charter's creation. This explicitly excludes all frontend/console work and Phase 2. The estimate is directional, not measured — the single largest lever on it is the Dispatch Planning Engine (weighted heaviest, currently 0%), which nothing else in Phase 1 can be meaningfully exercised end-to-end without.

## 3. Decision register

Decisions D1–D81 predate this Charter and were tracked only in chat-session continuity across prior engineering sessions, not in a persisted vault document — this is itself a Context Compounding gap this Charter is meant to close going forward. D37–D81 are known to exist (referenced in session recaps) but are not reproduced here pending a dedicated backfill pass; **do not treat their absence from this table as "resolved" or "unimportant," only as "not yet migrated."**

D82 onward are captured in full below, as they were made in a session with direct vault access.

| ID | Decision | Status |
|---|---|---|
| D82 | core-api's 34 drifted migrations superseded by a fresh canonical set targeting the vault's 20-table registry. Old set archived (`migrations_archive/`), not deleted. | Implemented, complete |
| D83 | Role set resolved: DB matches canon exactly (`ADMIN\|MANAGER\|STAFF`, no `OWNER`). Prior session's D74 had kept an app-level `OWNER` role without canon visibility at decision time; confirmed by Founder 2026-09-25 that `OWNER = ADMIN` with no distinct capability — this is no longer an open assumption. | Confirmed, closed |
| D84 | `current_staff_id()` resolves via `staff_profiles.user_id = auth.uid()`, not the ADR's literal (nonexistent) `tenant_memberships.staff_profile_id` column. Corrected in both code and the ADR itself (vault commit `817d671`). | Implemented, vault-synced |
| D85 | `dispatch_line_items` and `inventory_batches` RLS write-policy conflicts (frontmatter vs. body contradiction in their vault pages) both resolved conservatively to RPC-only writes. Vault pages corrected to match (commit `817d671`). | Implemented, vault-synced |
| D86 | Versioned/RPC-only tables get SELECT-only RLS policies for `authenticated`; no direct INSERT/UPDATE/DELETE grant. Applies to `dispatch_runs`, `dispatch_assignments`, `dispatch_stops`, `dispatch_line_items`, `inventory_batches`. | Implemented |
| D87 | `payments` and `invoice_lines`/`invoices` keep canon's direct ADMIN/MANAGER CRUD RLS grants (no RPC-only conflict existed for these) — RPCs built on top are additive, not exclusive. Verified in `record_payment()`'s test suite (direct INSERT still succeeds). | Implemented |
| D88 | Dispatch lifecycle RPCs use error-message-prefix convention (`NOT_FOUND_OR_FORBIDDEN`, `VERSION_MISMATCH`, `INVALID_TRANSITION`) at default `P0001` errcode, not custom SQLSTATEs — avoids colliding with plpgsql's own reserved condition names (`P0002`–`P0004`). | Implemented |
| D89 | Stop-status RPC (`update_dispatch_stop_status`) uses `VERSION_CONFLICT` specifically (not `VERSION_MISMATCH`), matching its own governing ADR/runbook's terminology rather than forcing uniformity across docs that already use different terms. | Implemented |
| D90 | `start_dispatch_run` authorization: ADMIN/MANAGER-only. Canon is silent on this specific assignment; matches the pattern of `approve`/`override`. **Confirmed by Founder 2026-09-25.** | Confirmed, closed |
| D91 | `complete_dispatch_run` blocks completion while any stop is `PENDING`/`ARRIVED` (`INCOMPLETE_STOPS` guard) — **not a documented canon requirement**, an engineering addition to prevent marking a dispatch "done" with outstanding deliveries. Not yet explicitly confirmed by Founder; flagged as easy to remove if a different behavior is wanted. | Implemented, **open for confirmation** |
| D92 | `payments.corrects_payment_id` (uuid, nullable, FK to `payments.id`) added to schema — not in canon's documented `payments` columns. Added because canon's `POST /payments/correct` interface implies a link to the original should exist, but no column was ever specified. **A follow-up vault-doc packet to formally document this column in `Distributor-OS-Table-payments-v1.0.md` is still owed.** | Implemented, **vault doc pending** |
| D93 | `correct_payment()` disallows correction chains (cannot correct an already-correcting payment) — keeps the audit trail one level deep. Engineering addition, not canon-stated. | Implemented |
| D94 | `issue_invoice()` accepts `tax_amount` as a caller-supplied parameter; does not compute tax. Canon has no tax-calculation logic anywhere in the registry. **Flagged as a real gap, not a resolved design** — revisit when/if tax requirements are defined. | Implemented as a stopgap, **gap remains open** |
| D95 | `issue_invoice()` generates `invoice_no` server-side from `tenant_settings.invoice_prefix`/`invoice_sequence_start` (both already existed in canon since D-era schema work, not invented) via a retry-on-unique-violation loop rather than an explicit lock — the `(tenant_id, invoice_no)` UNIQUE constraint is the actual concurrency safety net. | Implemented |
| D96 | `issue_invoice()` collapses canon's two-endpoint create/issue model into one call, creating directly at `status=ISSUED`. `DRAFT` remains a valid schema value but no flow exercises it. FIN-SPEC-001's DRAFT-immutability rule is consequently unenforced. | Implemented as a stopgap, **enforcement gap remains open** |

## 4. Open items requiring Founder input

Distinct from the "not built yet" list in §2.3 — these are specifically decisions or confirmations needed, not just unstarted work:

1. **D91's `INCOMPLETE_STOPS` guard** — confirm this is the wanted behavior, or specify unconditional admin closeout instead.
2. **D94's tax gap** — no tax logic exists anywhere; needs a real design decision whenever invoicing needs to handle tax correctly, not just accept a caller-supplied number.
3. **D96's DRAFT/immutability gap** — decide whether the collapsed create-at-ISSUED flow is acceptable long-term, or whether a real DRAFT-staging + immutability-enforcement flow is needed before this ships to a real tenant.
4. **Sequencing: RPC-by-RPC continuation vs. Dispatch Planning Engine scoping.** Raised explicitly and not yet resolved — the Planning Engine is unavoidable eventually and is the largest single gap, but has not been scoped as its own effort.
5. **ADR terminology drift** (two instances: `ADR-DISPATCH-001`'s `draft/locked/archived` vocabulary vs. the live `PLANNED/APPROVED/IN_PROGRESS/COMPLETED/CANCELLED` enum; `ADR-EXEC-001`'s `pending/in_progress/delivered/partial/failed` vs. the live `PENDING/ARRIVED/DELIVERED/FAILED/SKIPPED` enum). Low urgency, but both ADRs should eventually be corrected to match what's actually implemented, same treatment as the two RLS-conflict fixes already applied.
6. **Phase 1 vs. Phase 2 sequencing assumption.** The roadmap's implicit "finish Phase 1 fully, then start Phase 2" ordering has never been explicitly re-confirmed against the commercial reality that 18+ pipeline clients are reportedly gated on Phase 2 completion. This is a product/GTM question, not an engineering one — flagged here so it doesn't get silently inherited from a stale roadmap snapshot.

## 5. RAID log

| Type | Item | Impact if unaddressed |
|---|---|---|
| Risk | No RPC/API layer exists to actually call any of the 8 built RPCs from the console or staff app — they are correct and tested but unreachable by any real user today. | Work sits unused until wiring exists |
| Risk | `INCOMPLETE_STOPS` and other engineering-added guards are load-bearing behavior that hasn't had explicit Founder sign-off (see §4.1) | A confirmed-wrong assumption becomes expensive to unwind once other code depends on it |
| Assumption | `OWNER = ADMIN`, no distinct capability (D83) | **Resolved** — no longer a live assumption |
| Assumption | Tax handling deferred to caller (D94) | Live, open |
| Dependency | Dispatch Planning Engine must exist before dispatch runs can be created from scratch — all 5 lifecycle RPCs operate only on pre-existing runs | Blocks true end-to-end exercise of Phase 1 |
| Issue | Decision register D37–D81 not yet migrated into this Charter (only known to exist via chat-session continuity) | Historical decisions could be lost if that continuity chain breaks |

## 6. Maintenance note for whoever next updates this Charter

This Charter should be updated at the end of any session that changes build state materially — new RPCs, schema changes, resolved open items, new flagged gaps. It is not a session-by-session log (that's `07_Operations/Session-Summaries/`); it's the current-state summary. When updating, prefer editing §2 (current state) and §4 (open items) in place over appending — this document should always answer "where are we right now," not read as a diary.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-25 | Initial creation. First PMO/execution tracker for Distributor OS. Captures D82 schema completion, 8 tested RPCs across dispatch lifecycle and payments/financial domains, corrected repo structure, decision register D82–D96, open items requiring Founder input, RAID log. | ctopod (Engineering) |