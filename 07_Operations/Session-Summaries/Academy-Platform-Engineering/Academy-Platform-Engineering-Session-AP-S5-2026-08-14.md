---
title: "Academy Platform Engineering — Session AP-S5 (2026-08-13/14 Critical-Path Close, Phase-1 Ratification, Frontend Queued)"
type: session-recap
status: living
version: v1.0
last_updated: 2026-08-14
owner: ctopod (Engineering)
classification: Internal
vault_path: "Quintuple-KB/07_Operations/Session-Summaries/Academy-Platform-Engineering/Academy-Platform-Engineering-Session-AP-S5-2026-08-14.md"
session_id: AP-S5
session_dates: "2026-08-13 to 2026-08-14"
tags: [session-recap, academy-platform, engineering, ctopod, critical-path, launch-gate, rag, ragas, metabase, observability, frontend]
related:
  - "[[Academy-Platform-Engineering-Session-AP-S4-2026-08-13]]"
  - "[[Academy-Platform-Tech-PMO-and-Execution-Register-v1.0]]"
  - "[[Academy-Platform-PMO-and-Master-Index-v1.0]]"
---

# Academy Platform Engineering — Session AP-S5 (2026-08-13/14 Critical-Path Close, Phase-1 Ratification, Frontend Queued)

**Session ID:** AP-S5 (continues the `07_Operations/Session-Summaries/Academy-Platform-Engineering/` series; AP-S4 recap is committed in this vault — commit `2d5e276`, 2026-08-12).
**Date:** 2026-08-13 to 2026-08-14.
**Role:** Engineering / ctopod.

> Session summary: closed Phases 3–7 of the critical path (RAGAS waiver, Metabase observability, metrics exposition, Grafana deferred, AP-049/AP-048/G5/AP-053/migrations all resolved), formally ratified Phase-1 complete, and closed the session with the frontend rebuild queued as the sole remaining pre-launch workstream.

## Scope
Opened as "Resume AP-S5" from AP-S4's close state (backend Phases 1–3 closed, Phase 4 built but not gate-clean, LiteLLM/Bedrock hosting undecided). Ran through Founder rulings on LiteLLM hosting (Fly.io permanent, no on-prem), embedding hosting (Nomic managed API, no Mac Mini Pro — confirmed never provisioned), model layer (Bedrock Mantle open-weight, Sarvam deferred), then executed Phases 4–7 to closure.

## Major findings and corrections
- The 93.75% RAGAS "pass" was never real — it was the error-share (30/32 pipeline errors) of a crashed run, misread as a pass rate across three prior sessions. Corrected; first real scored run (99006f2) showed gate FAIL with faithfulness/recall passing, precision/relevancy failing.
- contextPrecision was structurally unreachable under the raw-retrieval denominator (golden sets of 1–3 chunks vs. top_k=8 caps precision at ≤0.375 even under perfect retrieval). Founder-ruled ADR P-003 amendment to citation-based denominator (commit 7d4b6bb) moved precision 0.211→0.656 — real fix, not a metric trick.
- query_hash had two divergent implementations (relay's live raw-SHA256 vs. tutor's dead-code normalized HashService) — flagged, relay's version confirmed authoritative.
- Prod migration tracking drift: schema_migrations recorded max 0029 while 0030–0033 objects were provably live (command_lane_query, escalation_queue, metabase_ro). Backfilled with real file contents; prod now shows 31/31 consistent.
- Metabase Postgres-schema app-DB path failed — v0.49.6 hard-codes Schema: public for some tables regardless of MB_DB_SCHEMA, causing a boot-loop across ~10 cycles. Resolved by switching to the officially-supported H2+Fly-volume pattern; live in one clean deploy after that.
- RLS blocked metabase_ro on system_errors/C6 views via auth.jwt() calls requiring USAGE ON SCHEMA auth, which only supabase_admin can grant — flagged as pending a one-line Founder action; later found moot (view-ownership resolved it, confirmed by Founder screenshot showing all 4 tables live).
- AP-049 proposal was factually stale before execution — Codify caught that AI-ML-Infra §3.4 already enumerated the Academy Tutor corpus (v1.0.1, 2026-08-09) before writing anything; closed as already-done rather than duplicating existing canon.

## Founder rulings this session
- LiteLLM hosting: Fly.io Mumbai, permanent (ADR P-001 v1.0.2).
- Embedding hosting: Nomic managed API, permanent (ADR P-002 v1.0.2); Mac Mini Pro confirmed never provisioned (conceptual only).
- Model layer: Bedrock Mantle open-weight permanent for launch; Sarvam AI deferred post-launch (ADR P-001 v1.0.3).
- contextPrecision metric: citation-based denominator, permanent (ADR P-003 v1.0.1).
- TU-E8/IN-E7 RAGAS quality gate: WAIVED for soft launch, conditional — faithfulness/recall pass, precision/relevancy fail but are quality-not-safety gaps; 3–5 day enrollment-to-completion window is the mitigant. Four conditions attached (IN-E7 stays unwired; precision/relevancy = first post-launch patch; user-facing "tutor in active tuning" flag required at launch; waiver stays visible everywhere).
- Observability (IN-D8): Grafana + Metabase for launch; Langfuse deferred (v1.0.2); Grafana later also deferred to post-launch as internal-ops, non-critical (v1.0.3). Metrics-exposition groundwork (prom-client, /metrics on tutor + api) built and banked regardless.
- Metabase RLS access model: explicit scoped SELECT policies (Option B), never BYPASSRLS.
- Metabase app-DB: H2 + Fly volume (official default pattern), not Postgres-schema isolation.
- G5 command-lane: formal Founder sign-off granted.
- AP-053 (Bedrock DPA): reframed as a scoped feature-gate, not a whole-launch blocker. Gates only the tutor's live-generation surface; enrollment/payment/onboarding proceed independently. Legal track (AWS DPA via AWS Artifact + DPDPA compliance read) runs in parallel with the frontend rebuild. Engineering requirement: a DPA-status flag on the tutor surface, alongside the TU-E8 tuning flag.
- AP-048 (index-build runbook): ratified and locked.
- Phase-1 formally ratified complete (2026-08-13) on the basis of the compiled six-item launch checklist.

## State at close
Register: 25 Green / 10 Amber / 5 Red / 40 (62.5%), up from 55% at session start — real, verified progress. Phase 7 (launch gate) fully closed. All backend/infra work either closed or correctly scoped as a parallel non-blocking track. academy-frontend is the only epic cluster still fully Amber (7/8) — the deliberate last-priority target, per standing sequencing rule.

## Open items, priority order
1. Frontend rebuild — from scratch. Not yet scoped in this session; explicitly deferred to a new session per AG's request. Two locked inputs it must carry: the TU-E8 "tutor in active tuning" flag and the AP-053 DPA-status gate, same surface, two conditions.
2. Canonical-checkout decision — two diverged existing frontend checkouts (31 vs. 32 routes); needs resolving first (salvage vs. true greenfield) before any rebuild design work is real.
3. AP-053 legal track (AWS DPA + DPDPA read) — running independently, check status periodically; could become the real launch-date driver if it runs long.
4. Post-launch patch cycle (already scheduled, not urgent now): TU-E8 precision/relevancy work, Langfuse, Grafana Cloud wiring, IN-E7 CI gate.
5. Housekeeping backlog (low priority, bundle together when convenient): RAG-dashboard historical reconciliation note, ADR-P001 draft-header/locked-frontmatter inconsistency, leftover inert metabase_app Postgres role, sibling docs still carrying stale "Mac Mini Pro" references (flagged, not actioned, per prior ruling).

## Next session should open with
The frontend rebuild conversation — starting with the canonical-checkout decision, then pressure-testing actual product requirements (including the two locked flags above) before any stack or design decisions.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-14 | Session recap authored covering AP-S5 (2026-08-13/14): Phases 4–7 closed; RAGAS/93.75% correction and citation-metric fix; Metabase live (H2+volume) after diagnosing a Postgres-schema-isolation failure; metrics exposition banked; Grafana/Langfuse deferred; G5 sign-off granted; AP-053 reframed as scoped feature-gate with parallel legal track; AP-048 ratified; Phase-1 formally ratified complete. Register 55%→62.5%. Frontend rebuild identified as sole remaining pre-launch workstream, explicitly deferred to next session. | ctopod (Engineering) |
