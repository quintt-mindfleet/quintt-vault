---
title: "Vertical Build Methodology"
type: canonical-architecture-document
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-08-09
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
persona_routing: [masterpod, ctopod]
related:
  - "[[Edu-OS-Build-Sequencing-v0.1]]"
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Quintuple-Moat-v1.0]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/Vertical-Build-Methodology-v1.0.md
tags: [canonical, build-methodology, vertical-activation, idea-to-live-platform]
---

# Vertical Build Methodology
> The "idea-to-live-platform" method, extracted and generalized from Edu-OS's
> build (R28/R29/R31/R01). Status: draft, single-instance evidence. Distributor-OS
> is NOT a confirmed second validation — see §5.

## §1 — Provenance & Evidence Status
- Source: Edu-OS's Stage-3 build, documented across Edu-OS-Refactor-Plan-v0.1
  (R28), Edu-OS-Build-Sequencing-v0.1 (R31), Edu-OS-Fresh-Build-Guide-v0.1
  (R29), Edu-OS-PMO-and-Master-Index-v0.1 (R01).
- This is currently a ONE-VERTICAL methodology. Quintuple-Moat-v1.0 §8 cites
  Distributor-OS (234 live shops) as a second instantiation, but
  Distributor-OS-Master-KB-v1.0's build-status table is stamped
  "TBC — to be reconciled by Mano" (2026-05-21, unreconciled as of this
  writing), and Distributor-OS-Programme-State-March-2026-v1.0 is an
  archived, pre-PMO snapshot with unresolved blockers (Staff App 0/20,
  QA/E2E placeholder-only). Distributor-OS does NOT currently constitute
  verified confirmation this method generalizes.
- This document remains `draft`, not `locked`, until either (a) Distributor-OS
  is independently reconciled and shown to have followed this pattern, or
  (b) Vertical-2 runs against this method and confirms portability.

## §2 — The Phase Sequence
(Generalized from Edu-OS-Build-Sequencing-v0.1 §2-§3)

Phase 0 — Baseline & Freeze: drift detection against live schema (snapshot,
  replay, diff, resolve every delta to zero); dev/staging parity stood up;
  config/secrets in place. No build proceeds on an unverified baseline.

Phase 1 — Security Spine: authz + tenant isolation, before any persona
  touches tenant data. Sensitive/moat-bearing channels (e.g. government-
  facing) built only after consent, audit, and aggregation exist.

Phase 2 — Core Domain: built in dependency order, not calendar order.
  Contracts frozen before consumers — a layer builds against a frozen
  contract; contract drift after freeze = build fail, not a negotiation.

Phase 3 — Personas / Consumer Surfaces: built against the frozen contracts
  from Phase 2, in vertical capability slices (each milestone lights up
  parts of several repos, not whole-repo-at-a-time).

Phase 4 — Holistic Reconciliation: a full-system regen/consistency pass
  (Edu-OS: "M9-last" RLS regen) — closes structural gaps that only become
  visible once all personas exist simultaneously.

Phase 5 — Surfacing & Cleanup: external/sensitive-channel exposure,
  register/index cleanup.

Phase 6 — Frontend: last, built only against contracts already frozen and
  proven by Phases 2-5.

Cross-cutting, all phases:
- QA gates run in parallel to every phase; no milestone closes red.
- KEEP/WIRE/EXTEND/REBUILD disposition (per Edu-OS-Refactor-Plan-v0.1):
  before building fresh, existing substrate is triaged into one of these
  four dispositions — this determines what Phase 2 actually has to build
  vs. reuse.
- Lessons-Learned discipline (per R36 pattern): append-only, two-tier —
  Tier 1 task-bound provenance (what broke, root cause, fix, pattern),
  Tier 2 cross-cutting method lessons — captured DURING build, not
  reconstructed after.

## §3 — Definition of Development-Ready
(Per Edu-OS-PMO-and-Master-Index-v0.1 §2 — 7 criteria per domain, generalized)
A vertical is build-complete when every MVP item is `living`/`locked`,
the Drift Register is closed, a Refactor Plan and Fresh-Build Guide(s)
exist and are reconciled against the live schema.

## §4 — Open Gaps (masterpod pressure-test, not yet resolved)
This methodology has NOT yet been tested against the following. Each is a
named open question, not a silent assumption:

1. **No abort/rollback protocol.** STOP-on-abort exists for vault writes;
   no equivalent exists for a build phase failing partway. Owner: ctopod.
2. **No confirmed second-vertical validation.** See §1. Distributor-OS
   reconciliation is the fastest path to real evidence — cheaper than
   waiting for Vertical-2. Owner: ctopod/Mano, escalation: masterpod.
3. **No model-substitution resilience test.** The Edu-OS build used a
   frontier model exclusively (Quintuple-Moat-v1.0 §9 non-claims). Cost
   portability across 5-8 verticals is unproven. Owner: ctopod.
4. **No standing commercial-readiness gate.** Narrative/commercial scope
   was added to Edu-OS's PMO charter late (2026-07-09), not designed in
   from Phase 0. Should become Phase 5 or a parallel track from the start.
   Owner: masterpod.
5. **No time/cost telemetry standard.** The "15-20 day" figure is informal
   citation, not logged per-phase data. Future timeline claims to clients
   need evidence per vertical, not repeated citation of one run.
   Owner: masterpod/cfopod.

## §5 — Next Validation Step
Recommend: reconcile Distributor-OS's actual build history against this
phase sequence (Mano) BEFORE Vertical-2 activation, rather than carrying
an unverified "two proofs" claim into the next vertical's planning or into
any further investor/client narrative.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-09 | Initial extraction from Edu-OS build guides (R28/R29/R31/R01).
  Status: draft — single-instance evidence. §4 Open Gaps identified via
  masterpod pressure-test, not yet resolved. Distributor-OS citation in
  Quintuple-Moat-v1.0 §8 flagged as unreconciled, not confirmed. | masterpod |
