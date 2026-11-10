---
title: "Vault Renaming and Organisation — Deferred Plan"
type: plan
status: draft
version: v1.0
last_updated: 2026-11-07
owner: "Anand Ganesan (Founder)"
classification: Hybrid IP
agent_scope: internal-exclude
vault_path: "Quintuple-KB/07_Operations/Project-Tracking/vault-renaming-and-organisation-plan-v1.0.md"
tags: [vault, migration, naming, organisation, deferred]
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
---

# Vault Renaming and Organisation — Deferred Plan

## Purpose and current state

The Founder wants a carefully controlled, vault-wide naming and organisation activity. It is **on hold** while the website launch takes priority. This document is a handoff for a fresh session, not authorisation to start migration, archive files, or change production systems.

No folder moves, document renames, archival changes, or migration-related reference updates have been made under this plan. The findings below are preliminary, read-only observations; repeat and validate them against the actual repository state when work resumes.

## Founder-confirmed name mapping

| Existing vertical folder | Proposed vertical folder | Current name | Former name |
|---|---|---|---|
| `03_Verticals/01_Distributor-OS` | `03_Verticals/01_Distribution` | Distribution | Distributor OS |
| `03_Verticals/02_MindFleet-Academy` | `03_Verticals/02_AI-Governance` | AI Governance | MindFleet Academy |
| `03_Verticals/03_MindFleet-Academy-Platform` | `03_Verticals/03_Academy` | Academy | MindFleet Academy Platform |
| `03_Verticals/08_Edu-OS` | `03_Verticals/08_Campus` | Campus | Edu OS |

The eventual scope is the **whole vault**, including non-vertical folder names, document names, current wording and references. Start with the verticals, and start with the Academy platform folder. Review other names and references in context: an old product name may be a historical fact or technical identifier rather than current wording to replace. Use clear “formerly known as” references where useful.

Historical and archived documents should retain historically accurate wording; do not silently rewrite history. Necessary live links and structural metadata still require individual review, especially where a historical record refers to an old location.

## Required evidence and tracking

The Founder requested an evidence record before changes, to show what is affected, what has been done, and what remains. Prepare and review two linked inventories:

1. **File inventory:** enumerate the files in the selected folder; record current path, document purpose and status, proposed destination, dependencies and proposed disposition. Identify the number requiring a change, separating path-only moves from content or metadata changes.
2. **Impact inventory:** identify affected inbound and outbound links, destination paths, frontmatter, indexes, tooling or agent instructions, other references and any known external consumers. Record source and destination, reference kind, proposed action, rationale, decision, verification and remaining work.

Track each item as pending review, approved for change, changed and verified, intentionally retained, or blocked/unresolved. These are **register labels**, not vault frontmatter status values. Record the repository baseline, scope, search methods, limitations, pre-existing broken links and collisions. Do not describe an incomplete search as proof that no other dependencies exist. A later session should propose the register's placement and format for Founder review before treating it as authoritative.

## Academy first: preliminary observations

A read-only survey of the current checkout found:

- `03_Verticals/03_MindFleet-Academy-Platform` contains **42 tracked Markdown files**; `03_Verticals/03_Academy` was absent at the time of the survey.
- The exact string `03_Verticals/03_MindFleet-Academy-Platform` appeared in **69 tracked text files**: 19 inside that folder and 50 outside. This is not a count of files that must be edited: matches include historical records and other contexts, and the search does not cover every possible link form or external dependency.
- The 42 files include locked documents and legacy or missing frontmatter values. The preliminary scan found 23 files without a `vault_path` field. This is not approval to normalise unrelated legacy metadata.
- `AGENTS.md` currently marks the Academy platform folder as reference-only, with limited exceptions. The Founder is comfortable **in principle** with a narrowly scoped structural-only exception for the folder move and necessary link/path corrections while keeping substantive content frozen. The exact exception, its authority and file-level scope must be proposed and approved before implementation; follow the applicable amendment procedure in [[Vault-Master-Architecture-v1.2]]. Do not treat the principle as an already enacted rule change.

## Organisation and archival review

The Founder wants to use this activity to improve organisation and identify stale or unused material. Age alone is not evidence that a file is obsolete. Review document authority, actual usage, links, currentness, historical value, any successor and retrieval consequences before proposing a disposition. Locked or otherwise authoritative content needs the appropriate governance review; do not silently rewrite, delete, archive or supersede it.

For each archive candidate, propose the rationale, status and destination under the applicable vault rules, link and metadata handling, and a verification/rollback approach. Obtain explicit review before moving it. Keep archival and substantive reorganisation decisions separately reviewable from the naming move.

The Founder identified `00_Vault-System/Session-Recaps` as a possible misplacement. A preliminary listing found **69 tracked files**; filenames suggest a mixture, including Academy and website-related recaps. Do not assume that every file belongs to Campus or that every file should be archived. Inventory and assess that folder as a separate unit after the Academy inventory, with destinations and dependencies reviewed before any move.

## Suggested gated sequence on resumption

1. Check the current branch, repository state, governing vault rules and baseline. Revalidate the preliminary counts.
2. Perform the Academy file and impact inventories without modifying existing content. Classify references and identify unresolved external dependencies.
3. Present the proposed destinations, retained historical references, organisation and archive candidates, plus the exact structural-rule exception, for Founder review.
4. After explicit approval, implement one logical reviewable unit at a time. Preserve frozen substance and the historical record; do not perform blanket replacements.
5. Verify file counts, proposed destinations, changed metadata, inbound/outbound links and collisions against the baseline. Record intentional historical exceptions, unresolved issues and verification results; agree rollback before execution.
6. Only after review of the Academy unit, plan the other verticals and then the rest of the vault. Treat the session recaps and archive candidates as separately approved units.

Do not infer approval for deployment, website changes, database changes or external-system changes from this vault plan.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-07 | Draft handoff records the Founder's naming decisions, deferred status, evidence requirements, preliminary survey and approval gates. |
