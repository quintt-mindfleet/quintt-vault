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

This is a read-only audit request for Arena 2. It does not authorize code changes, test execution that writes state, dependency installation, database connection, migrations, seed execution, publication, deployment, learner access, or changes to the Vault. Arena 2 is to inspect its current Academy development repository and the read-only Vault sources available to it, then return an evidence-backed report to Arena 1. Arena 1 will reconcile the findings into the Vault PMO after review.

The controlling sequence remains [[academy-tech-pmo-restart-phase-plan]]. The companion [[academy-tech-pmo-restart-status-and-log]] remains the sole task/phase status ledger. This audit is a prerequisite to resuming Phase 0 verification or Phase 1 migration/seed implementation; it does not itself satisfy a phase gate or authorize implementation.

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

For every approved learner activity/content type, trace the intended chain:

`Vault source + stable ID → manifest disposition → repository seed/source mapping → schema/model → read API/service → route/screen/component → required supporting API/state/media`

- Identify screens and API endpoints that consume each content kind, required fields and state transitions, and any dependencies such as entitlement, progress, attempt/submission, scoring or feedback, tutor behavior, audio/media, authentication, and role/policy checks.
- Include programmes and activities not represented by the current fixture/demo route. Explicitly report if a screen has only placeholders, fixture-only data, or no API/source mapping.
- Flag mismatched identifiers, unsupported content types, dead/unwired routes, missing dependencies, and tests that prove only mocks/fixtures rather than actual repository integration. Do not claim runtime behavior without runtime evidence.

### D. Decision and hold reconciliation

- Surface all holds, exclusions, review requirements, publish gates, and unresolved Founder decisions that affect which content may be represented, seeded, served, or released.
- Keep the FDE access-policy discrepancy visible and quote the conflicting source references/decision identifiers precisely; do not resolve or normalize it on Arena 2's authority.
- Distinguish approved content from readiness to publish or serve to learners. Do not infer that a seed disposition grants publication or learner entitlement.

## Required report format

Return one report with these sections:

1. **Scope and evidence identity:** repo/branch/HEAD/worktree state, Vault source versions, tools used (read-only inspection only), and audit limits.
2. **Executive result:** whether the current repository can be said to cover all approved programme content and all corresponding screen/API dependencies; answer “yes,” “no,” or “not established,” with a short evidence-based reason.
3. **Coverage summary:** counts by programme × content kind × manifest disposition, and counts mapped/partial/missing/stale/placeholder-only/untraceable.
4. **Row-level exceptions:** stable ID, programme/module, disposition, missing or conflicting evidence, relevant repository paths and Vault source references.
5. **Screen/API trace matrix:** content kind/activity → source/seed/schema → API → UI route/screen → required dependencies → evidence level/gap.
6. **Decision/hold register:** source, decision/hold, impacted items and what remains unresolved; include the FDE discrepancy explicitly.
7. **Non-mutating next steps:** ordered recommendations, distinguishing PMO/Founder decision needs from later implementation work.
8. **Explicit non-actions:** affirm no files changed, no tests/builds/install, no DB access, no migrations/seeds/publication, and no deployment occurred.

Cite exact file paths and line ranges or stable IDs wherever possible. If any requested source is inaccessible, stale, or contradictory, state that and its effect on the conclusion. Do not mark a PMO task/phase Verified or Accepted: Arena 1 performs that reconciliation after reviewing the report.

## PMO reconciliation proposal (Arena 1)

The prior restart plan records Phase 6 as void under D-52 and places clean-state migration/seed reproducibility at Phase 7 entry. The user's intended delivery model separately requires Arena 2 to complete code, migrations, seed commands, and tests without a DB connection, followed by pull to the Founder’s Mac for configured-DB migration, seeding, and verification; deployment remains Mac-only under D-146.

Recommended treatment: retain Phase 6 as void unless the Founder explicitly decides to reinstate it. Represent the Mac activity, if confirmed, as a **named local integration/reproducibility gate** attached to the applicable existing phase exit/entry criteria, not as a new numbered phase. Keep Arena 2 source/test status separate from Mac database migration/seed verification and from publish/learner-release status. This is a recommendation only; it does not amend the controlling plan, alter D-52, grant a new permission, or authorize database writes. The exact gate name, placement, and acceptance evidence should be incorporated into the plan only after the Founder confirms the proposed reconciliation.

No next-phase work should resume until Arena 2 returns the requested audit and Arena 1 reconciles its evidence with the Vault PMO. The 117 historically selected v0.3 rows are not proof of full current programme, activity, or screen/API coverage.
