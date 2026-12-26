---
title: "Academy Tech PMO — Current content, activity and screen/API coverage audit request"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-26
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
  - "[[academy-content-seed-manifest-v0.3]]"
tags: [academy, tech-pmo, content, seed, audit, read-only]
---

# Current content, activity and screen/API coverage audit request

## Purpose and authority

This is a read-only content-coverage audit request for Arena 2. The immediate question is whether the Academy programme content and its supporting activity/screen data are present in the development repository and usable by the frontend through the repository-backed API/data layer. Arena 2 development is intentionally DB-independent: repository-held content and fixtures are the development data source so Phase 3 screens and lesson journeys can be reviewed without a database connection. The same controlled content corpus can later inform database migrations/seeds on the Founder’s Mac.

This audit does not authorize edits, installs, tests that write state, database connection, migrations, seed execution, publication, deployment, or Vault changes. It does not ask Arena 2 to decide learner enrolment, entitlement, preview policy, or release approval. For Phase 3 development review, all lesson content needed to inspect the journeys should be available through the development repository-backed path; production/learner policy remains a separate concern and must not be used to label development content as missing. Keep `internal-exclude`, faculty-only, protected, or otherwise non-learner material classified separately and do not expose it in learner-facing payloads.

Arena 2 is to inspect its current Academy development repository and read-only Vault sources, then return an evidence-backed content-to-frontend coverage report to Arena 1. Arena 1 will reconcile it into the Vault PMO.

The controlling sequence remains [[academy-tech-pmo-restart-phase-plan]]. The companion [[academy-tech-pmo-restart-status-and-log]] remains the sole task/phase status ledger. This audit is a prerequisite to resuming the specific content-coverage implementation/review work; it does not itself satisfy a phase gate or authorize a database operation, publication, or release.

## Audit boundaries

1. Record repository name, branch, exact HEAD, worktree state, audit timestamp, and whether the inspected tree is current. Do not change branches or files.
2. Use the Vault's authoritative approved technical and content sources. Identify source path, version/date, and relevant decision/approval state for every content scope used. Do not treat an old dispatch, manifest selection, seed fixture, or historical row count as current approval by itself.
3. Inspect manifest v0.3 and any later controlling manifest/version if one exists. The known v0.3 inventory is 516 records. The 117-row subset (52 `seed`, 16 `seed-fqp-lesson`, 49 `seed-practice`) is a historical code-selection path, not the complete accepted Phase 1 scope. The mainline Restart Status and Log records Founder acceptance of 129 rows, including 12 `seed-scenario` rows (D-23, D-25); D-31 records Phase 1 acceptance and the 129-row composition. D-46 records conditional publication approval for those 129 rows subject to its learner-text gate. Verify these records, manifest counts, and current code paths against the Vault; distinguish historical approval from current-tree database state, gate completion, and publication execution. Report additional dispositions separately (held, reference-only, review, excluded, unresolved, etc.).
4. Inspect repository seed inputs, curriculum structures, content adapters, migrations/schema, read APIs, route/screen code, and tests as source only. Do not connect to any database or infer loaded/published state from source code.
5. Keep distinctions explicit: Vault approval; manifest disposition; repository representation; structural completeness; learner-text/content readiness; seed-command capability; database-loaded evidence; read/API exposure; screen consumption; publication authorization; learner-release status. Never collapse these into a single “complete” flag.
6. Do not expose secrets, learner data, credentials, or personal data in the report. If repository files or fixture data appear to contain such material, report only path/category and stop inspection of that material.

## Required audit method

### A. Source and programme inventory

- Enumerate in-scope Academy programmes, tracks, modules, lessons, activities, assessments, practices, and other learner-visible units from the current authoritative Vault content sources.
- For each item, record its stable identifier, programme/module placement, content kind, approved source reference/version, and manifest disposition. Flag missing or ambiguous identifiers and placement.
- Reconcile the inventory to manifest v0.3 (and any controlling successor); show totals by programme, content kind, and disposition. Explain exclusions and unresolved rows; do not silently omit them.

### B. Repository representation and seed-path coverage

- Map each Vault item to repository source/fixture/seed representation, or mark it missing, partial, duplicate, stale, placeholder-only, or untraceable.
- For each mapped item, identify the content fields available (metadata, body, activity prompt/instructions, choices/rubric, answer/feedback, media/audio references, source lineage/version, access/publish metadata as applicable). Do not reproduce protected lesson text in the report.
- Identify migration/schema constraints and seed selection/guard behavior relevant to the item, including how the repository prevents unintended content, duplicates, stale versions, or publication. This is static inspection only; do not run the seed command.
- Report coverage by programme/module/content kind and disposition, with counts plus a row-level exception list. Distinguish metadata-only fixtures from usable learner content.

### C. Screen, API and dependency trace

For every approved learner activity/content type intended for Phase 3 review, trace the development chain:

`Vault source + stable ID → repository content/fixture → repository-backed service/API → route/screen/component → required supporting state/media`

Record manifest disposition and future migration/seed mapping as separate metadata; database presence is not required for this development-content audit.

- Identify screens and API endpoints that consume each content kind, required fields and state transitions, and dependencies such as lesson body, activity instructions, choices/rubric, feedback, progress/attempt state, tutor behavior, and audio/media. Focus on whether the frontend can inspect and exercise content through the repository-backed development path without a database.
- During Phase 3 development review, content must not be hidden behind learner enrolment/payment/entitlement rules. Report development-review reachability separately from production learner policy; do not treat an entitlement denial as a content-coverage gap if the content remains inspectable through the authorized development path.
- Include programmes and activities not represented by the current fixture/demo route. Explicitly report placeholders, fixture-only data, missing source/API mappings, and content bodies not present in the repository.
- Flag mismatched identifiers, unsupported content types, dead/unwired routes, and tests limited to mocks/fixtures. Do not claim runtime behavior without runtime evidence.

### D. Content disposition and safety classification

- Record manifest holds/exclusions and distinguish content suitable for Phase 3 development review from content approved for learner publication/release. A hold on production seeding or release does not by itself mean the development repository must omit approved lesson content needed for Founder review.
- Keep `internal-exclude`, faculty-only, protected, and other non-learner material out of learner-facing payloads. Classify it separately and report repository paths/handling without reproducing the text.
- Do not adjudicate enrolment, entitlement, preview, or release policy. Report any conflicting policy source separately, not as a blocker to checking the repository-backed Phase 3 content path.

## Required report format

Return one report with these sections:

1. **Scope and evidence identity:** repo/branch/HEAD/worktree state, Vault source versions, tools used (read-only inspection only), and audit limits.
2. **Executive result:** whether all programme lesson/activity content needed for Phase 3 Founder review is present and reachable through the repository-backed development API/frontend without a database; answer “yes,” “no,” or “not established.” Separately list content kinds or sources absent from the repo/screens. Do not make database-loaded, enrolment, publication, or learner-release readiness the headline answer.
3. **Coverage summary:** counts by programme × content kind × manifest disposition, and counts mapped/partial/missing/stale/placeholder-only/untraceable.
4. **Row-level exceptions:** stable ID, programme/module, disposition, missing or conflicting evidence, relevant repository paths and Vault source references.
5. **Screen/API trace matrix:** content kind/activity → source/seed/schema → API → UI route/screen → required dependencies → evidence level/gap.
6. **Decision/hold register:** source, decision/hold, impacted items and what remains unresolved; include the FDE discrepancy explicitly.
7. **Non-mutating next steps:** ordered recommendations, distinguishing PMO/Founder decision needs from later implementation work.
8. **Explicit non-actions:** affirm no files changed, no tests/builds/install, no DB access, no migrations/seeds/publication, and no deployment occurred.

Cite exact file paths and line ranges or stable IDs wherever possible. If any requested source is inaccessible, stale, or contradictory, state that and its effect on the conclusion. Do not mark a PMO task/phase Verified or Accepted: Arena 1 performs that reconciliation after reviewing the report.

## PMO reconciliation proposal (Arena 1)

The prior restart plan records Phase 6 as void under D-52 and places clean-state migration/seed reproducibility at Phase 7 entry. The user's intended delivery model separately requires Arena 2 to complete code, migrations, seed commands, and tests without a DB connection, followed by pull to the Founder’s Mac for configured-DB migration, seeding, and verification; deployment remains Mac-only under D-146.

The user's delivery model is: Arena 2 develops and verifies the code, migrations, repository-backed API/data path, and frontend without a database; the repository content is the development data source for Phase 3 Founder review. Later, the controlled content corpus and migration/seed tooling are pulled to the Founder’s Mac for database verification. Deployment remains Mac-only under D-146. Keep repository-backed Phase 3 content reachability distinct from later database-loaded state and from publication/learner-release status. This audit request does not amend the phase plan or authorize database writes.

The Arena 2 audit has been returned and Arena 1 has reconciled it, including the historical 129-row Phase 1 approval in D-23/D-25/D-31 and conditional publication approval in D-46. The next development step is a repository-only Phase 3 content coverage/reachability task: verify and, where needed, implement every required programme lesson/activity and supporting screen/API data path so the Founder can review the journeys without a DB or learner-entitlement gate. Arena 2 owns all development-repository edits and verification. Do not hold that development task for enrolment or production-release decisions. Keep internal-exclude/faculty-only/protected material out of learner-facing payloads, and keep publication/deployment controls separate.
