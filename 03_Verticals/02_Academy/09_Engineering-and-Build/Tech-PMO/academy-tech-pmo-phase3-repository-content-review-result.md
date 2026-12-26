---
title: "Academy Tech PMO — Phase 3 repository-backed content review result"
type: vertical-kb
status: review
version: v0.2
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-phase3-repository-content-review-dispatch]]"
  - "[[academy-tech-pmo-current-content-coverage-audit-request]]"
  - "[[academy-tech-pmo-arena2-content-audit-reconciliation-correction-v0.3]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, content, repository-api, audit-result]
---

# Phase 3 repository-backed content review — Arena 1 reconciliation

## 1. Scope and evidence identity

This note reconciles Arena 2's report titled **“Phase 3 repository-backed content review — evidence returned.”** Arena 1 has not independently cloned the Academy platform repo, run the reported tests/HTTP probes, or inspected the build artifact. Results below are attributed to Arena 2's report and are not a Phase 3 acceptance.

Arena 2's initial content-review report identifies commits `e94a02a` and `b2ebb7c`, HEAD `b2ebb7cbb1a30aab1ee6e674d37fae8dd254f531`. Its follow-up reports preview routing fix `71ae38307874384b6f448b08ad99dae1cbf7f194`, with a DB-free preview-origin verification. The follow-up again uses 2026-12-26 timestamps although the controlling session date is 2026-12-20; snapshot chronology remains a limitation. Arena 1 did not independently clone the platform repo or rerun these checks.

## 2. User's intended development model

For Phase 3, repository-held content and the repository-backed API are the development data source. Arena 2 must be able to build and verify lesson/activity journeys without a DB; the same controlled content corpus should inform later Mac migration/seed work. The Founder must be able to inspect all required learner-safe lessons and activities without learner enrolment/payment/entitlement gates.

This development-review reachability is separate from production learner access, publication, and release approval. DB state is not required to pass this particular repository-content check. Internal-only/faculty/protected content must remain out of learner-facing payloads.

## 3. Reported result

Arena 2 reports a **qualified yes for Phase 3 lesson/activity content**:

- 77/77 lesson bodies and 82/82 practice/activity IDs are present and reachable through the repository-backed API and learner routes without a DB or enrolment/entitlement gate.
- 12/12 FDE scenarios are present and reachable.
- 13 adopted learner-safe module overviews are present and reachable after adding the FDE M1 overview.
- Four programme payloads are present and reachable.
- The FDE M1 overview was the only confirmed Phase 3 learner-safe content gap in the scoped review; Arena 2 reports it closed in `e94a02a`, with provenance hash checking added in `b2ebb7c`.
- The eight other module overviews (FDE M2–M5 drafts and FDE-FQP internal/non-adopted material) are reported as deliberate non-adoptions, not missing Phase 3 learner-safe content.

Arena 2 reports successful frontend typecheck, 844 frontend tests, build, targeted route/mapping tests, API/content-seed tests, and a DB-free API sweep (77 lessons, 82 practices, 12 scenarios; overviews AG 8/FDE 1/AG-FQP 4/FDE-FQP 0). In the follow-up, Arena 2 reports the actual preview-origin proxy returning the updated FDE M1 overview and a jsdom harness against that preview origin rendering all 77 lesson routes and 82 activity routes. It reports a 183-payload scan with zero internal-material pattern hits. These remain Arena 2-reported results; Arena 1 did not rerun them or inspect screenshots.

## 4. What is not complete or not proven

1. **Visual/browser review:** no browser automation binaries or screenshot evidence. Tests and HTTP probes establish reported route/API behavior but not visual acceptance by the Founder.
2. **Preview proxy mismatch — reported fixed:** commit `71ae383` adds an environment-scoped Vite proxy for `/v1/content/*` to the current DB-free content API on port 3002 while other `/v1` routes remain on the preview shell. Arena 2 reports preview-origin HTTP and jsdom route checks pass. No screenshot/browser-automation evidence is available, so visual acceptance remains pending.
3. **Audio:** no audio media exists. Mock segments/unmapped states and an admin-only timing skip do not establish audio readiness. Track this as an explicit Phase 3 review limitation; do not conflate with lesson-body availability.
4. **Assessments:** the report says assessment screens are preview-only placeholders without an authored assessment payload or content API; implementation belongs to the applicable later assessment scope. Do not count assessment route presence as assessment content completion.
5. **Content provenance:** 26 practice source records are reported stale, `verify-report.tsv` has 41 stale rows, and 9 AG lessons have no local mirror though the bodies are present in repository fixtures. This does not negate Phase 3 development reachability, but it remains relevant to migration/seed lineage and should be reconciled before a later content load.
6. **FDE policy:** access policy remains unresolved in the source record, but is not a blocker to Founder-only Phase 3 repository review. The report did not decide learner entitlement.
7. **Internal content:** Arena 2's initial API scan reported 186 payloads and the preview-origin follow-up reported 183 payloads, both with zero internal-material pattern hits. The counts cover different reported sweeps; neither is a full production bundle/release audit.
8. **Date discrepancy:** the report's 2026-12-26 timestamp/HEAD chronology conflicts with the controlling session date. Resolve snapshot chronology before recording it as a date-verified current repository baseline.

## 5. Reconciliation against earlier audit claims

- “77/77 lessons and 82/82 practices resolve” is now reported as route/API-reachable, not merely source-present.
- Overview count is 13 adopted learner-safe rows. FDE M1 is now present; four FDE M2–M5 drafts and four FDE-FQP internal/non-adopted overviews remain intentionally absent from learner routes.
- Three unmapped programme-definition/selection documents are reported as internal provenance/selection material, not learner-facing Phase 3 payloads.
- Historical Phase 1 seed acceptance remains 129 rows under D-23/D-25/D-31. This report does not rerun or supersede that database evidence.
- D-46 remains conditional publication approval. No publication operation occurred in this Phase 3 review, and no release decision is made here.

## 6. PMO disposition and immediate next step

Record the repository-backed Phase 3 content-reachability objective as **Arena 2 reports implemented and preview-proxy verified; Founder visual review pending**. Do not mark Phase 3, T14/T15/T16, or another PMO item Verified/Accepted from this report alone; any status update belongs in the sole status ledger after review of evidence and current snapshot chronology.

The previously reported stale preview/API routing issue is addressed by Arena 2 commit `71ae383`. Arena 2 supplies the preview URL and route checklist in its report. The immediate next step is Founder visual review of the live preview, especially FDE M1 overview, representative AG/FDE/FQP lessons, and practice activities. Audio pacing remains constrained by absent media and an admin-only development skip; assessment pages remain preview-only. This review does not require a database and does not reopen enrolment, entitlement, publication, or production policy.

Keep the 26 stale practice source paths, 41 old verification rows, and 9 AG lessons without local mirrors as a separate migration/seed provenance worklist. They do not negate the reported current repository-backed route reachability, but must be reconciled before relying on those paths for a future Mac database migration/seed.

## 7. Non-actions and authority

Arena 1 did not alter the Academy platform repo, run the reported tests or API probes, connect to a DB, migrate, seed, publish, deploy, alter Vault decisions, or accept a phase. This note does not authorize any such operation. Phase 6 remains void under D-52 and deployment remains Mac-only under D-146.
