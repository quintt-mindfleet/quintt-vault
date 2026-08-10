---
title: "Academy Platform Engineering — Session AP-S1 (2026-08-09 Reactivation)"
type: session-recap
status: living
version: v1.0
last_updated: 2026-08-09
owner: ctopod (Engineering)
classification: Internal
vault_path: "Quintuple-KB/07_Operations/Session-Summaries/Academy-Platform-Engineering/Academy-Platform-Engineering-Session-AP-S1-2026-08-09.md"
session_id: AP-S1
session_dates: "2026-08-09"
tags: [session-recap, academy-platform, engineering, ctopod, reactivation, supabase, rls, tutor]
related:
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
---

# Academy Platform Engineering — Session AP-S1 (2026-08-09 Reactivation)

**Session ID:** AP-S1 (proposed — first tracked session under the 2026-08-09
reactivation). **Convention flag:** the vault's existing session-series is the
monotonic `S-{n}` (S-01…S-67) under `00_Vault-System/Session-Recaps/`. `AP-S1`
opens a new series under `07_Operations/Session-Summaries/Academy-Platform-Engineering/`
per the authorizing packet; flag raised so the Founder/Brain can rule whether this
series should instead follow the `S-{n}` numbering.

**Date:** 2026-08-09
**Role:** Engineering / ctopod

> Session summary: 13 commits shipped across 3 repos — academy-platform (7),
> academy-tutor (6), vault (1). All commits LOCAL; push status to re-verify next
> session. Cross-tenant RLS isolation and the keyword retrieval path are PROVEN
> (adversarial proof, real rows). Several academy-api and vector-search items remain
> OPEN, and a route-reversal decision (route Academy traffic through the live
> Edu-OS tutor) is IN PROGRESS — read §4 before acting next session.

---

## 1. SHIPPED (13 commits, 3 repos — all local; push status to re-verify next session)

### 1.1 academy-platform (7 commits)

- Local Supabase stood up on isolated port block.
- Orphan migration removed (empirically confirmed via db reset).
- `types/database.ts` regenerated twice, now current.
- `chunks.search_vector` + GIN index added.
- `chunks_select_policy` fixed (was blocking all student access — confirmed defect,
  not a design choice).
- Base SELECT grants added for `authenticated` schema-wide (RLS was structurally
  unreachable without them).
- `seed.sql` added (2-tenant fixture).

### 1.2 academy-tutor (6 commits)

- Retrieval services fixed to match actual schema.
- Query-time embedding client added (mirrors ingestion side, nomic-embed-text-v1.5).
- `withTenantContext` rebuilt to the claims shape RLS actually reads (empirically
  derived, not guessed).
- `top_k=8` added (4th ADR-locked param, was missing entirely).
- Controller wired end-to-end; mock chunks removed.
- Full suite run before/after; 12 pre-existing failures confirmed unrelated via
  stash-diff.

### 1.3 vault (1 commit)

- `SPEC-DM-001` → v1.2.1; table names reconciled to implemented code
  ([[Academy-Platform-Data-Model-and-RLS-v1.0]]).

---

## 2. PROVEN (not assumed)

- Cross-tenant RLS isolation — adversarial proof, real rows, both tenants.
- Keyword retrieval path end-to-end.

---

## 3. STILL OPEN / NOT DONE

- **academy-api:** tenant-context GUC mismatch CONFIRMED DEAD — `rlsMiddleware`
  sets `app.tenant_id`, `current_tenant_id()` never reads it; every RLS read through
  this repo likely returns empty, fail-closed. Pool connection role (possible
  superuser bypass) flagged as plausible, not confirmed — needs a `.env` check.
- **Semantic (vector) search:** unproven end-to-end — `chunks` table has 0 real
  rows; blocked on Nomic API key or local Ollama, AG's choice pending.
- **Original build-sequence items 3–10:** audit consolidation, role enforcement,
  assessment engine, fiduciary code, minors ruling, frontend wiring, infra, RAGAS
  set — not started.

---

## 4. DECISION IN PROGRESS — NOT YET RESOLVED (read next session first)

- AG is proposing routing Academy tutor traffic through the already-live Edu-OS
  tutor (confirmed live: OrbStack local + Fly.io Mumbai, 4 apps healthy) instead of
  finishing academy-tutor as its own service — using Academy's curriculum
  (02_MindFleet-Academy, appears complete per AG) as the content to load. This is a
  REAL REVERSAL of the "edu-os is separate, don't reference" instruction that
  governed all of tonight's work — flagged as such, not yet agreed or acted on.
- **Open blocker on evaluating it:** Edu-OS's tenancy model is institutional
  (`memberships`/`org_units`/`curriculum_allocations`, BUILT+LOCKED per their own
  docs). Academy is flat B2C. Whether Edu-OS's tutor can represent an Academy
  student at all is UNVERIFIED — needs a read-only look at edu-os-tutor's tenant
  model before this is a real option, not just an appealing one. NOT yet authorized
  to look — needs AG go-ahead since it's inside the edu-os-* scope guard.
- **Also open:** AG's "curriculum benefits a wider audience" — clarify whether this
  means adult-professional audience (no compliance impact) or under-18 (reopens the
  ADR-P001 18+-only scoping and the deferred Founder+Counsel minors decision). Not
  yet answered.

---

## 5. FOR NEXT SESSION

- Re-run STEP-0 discovery against `02_MindFleet-Academy` and
  `03_MindFleet-Academy-Platform` DIRECTLY (now synced) — tonight's read of
  Academy's own governing status was entirely secondhand via Edu-OS's
  characterization of it, since only `08_Edu-OS` was synced into project knowledge
  during this session. Re-verify directly before trusting any prior "Academy is
  absorbed / reference-only" framing.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-09 | Session summary authored from the 2026-08-09 reactivation packet (Engineering / ctopod). Records 13 commits shipped across academy-platform / academy-tutor / vault (all local); RLS isolation + keyword retrieval proven; open items (academy-api tenant-context GUC, vector search blocked on embedding key, build items 3–10); in-progress Edu-OS tutor-routing decision with its tenancy-model blocker and the pending "wider audience" clarification. session_id AP-S1 proposed as the first Academy-Platform-Engineering series ID; numbering-convention flag raised. | ctopod (Engineering) |
