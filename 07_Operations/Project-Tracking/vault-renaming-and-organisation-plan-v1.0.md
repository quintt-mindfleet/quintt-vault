---
title: "Vault Renaming and Organisation Plan"
type: plan
status: living
version: v1.3
last_updated: 2026-11-13
owner: "Anand Ganesan (Founder)"
classification: Hybrid IP
agent_scope: internal-exclude
vault_path: "Quintuple-KB/07_Operations/Project-Tracking/vault-renaming-and-organisation-plan-v1.0.md"
tags: [vault, migration, naming, organisation, academy]
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
---

# Vault Renaming and Organisation Plan

## Purpose and current state

The Founder has activated a carefully controlled Academy-first naming and organisation programme while all launch work remains paused. This plan is the record of approved Vault-only structural work; it does not authorise product implementation, production changes, deployment, database work, or external-system changes.

The first logical unit, **AI Governance Programme separation**, was Founder-approved and executed on 2026-11-13. It moved the 133-file active programme corpus from a top-level vertical into the Academy parent at `03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/`. It retired the 13-file legacy Legal corpus and the legacy GTM doctrine from active use into `09_Archive/Superseded-Versions/2026/`; they are not reused as Quintuple Academy legal or GTM doctrine.

The second logical unit, **FDE Programme separation**, was Founder-approved and executed on 2026-11-13. It moved the complete 135-file FDE programme corpus, including its tracked learner-pack tooling and supporting assets, to `03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/`. No FDE content was rewritten, promoted, or executed.

The third logical unit, **Academy parent rename**, was Founder-approved and executed on 2026-11-13. It relocated the complete 683-file Academy parent from `03_Verticals/03_MindFleet-Academy-Platform/` to `03_Verticals/02_Academy/`; the two completed programme locations moved intact with it. Current `vault_path` metadata, Tutor-script source metadata, navigation indexes, active Engineering and build references, path-aware TTS tooling, current TTS source manifests, and the generated Vault Index were repaired. Dated recaps, historical Operations evidence, retained historical PMO/build packets, completed results, and TTS environment logs retain their former path evidence.

This is not approval for a whole-vault rewrite. All other Vault work remains separately gated.

## Historical mapping before the 2026-11-13 Academy amendment

| Existing vertical folder | Proposed vertical folder | Current name | Former name |
|---|---|---|---|
| `03_Verticals/01_Distributor-OS` | `03_Verticals/01_Distribution` | Distribution | Distributor OS |
| `03_Verticals/02_MindFleet-Academy` | `03_Verticals/02_AI-Governance` | AI Governance | MindFleet Academy |
| `03_Verticals/03_MindFleet-Academy-Platform` | `03_Verticals/03_Academy` | Academy | MindFleet Academy Platform |
| `03_Verticals/08_Edu-OS` | `03_Verticals/08_Campus` | Campus | Edu OS |

The original mapping remains historical context only. The Founder has since made the following Academy-specific decision:

| Former top-level folder | Current or approved destination | Disposition |
|---|---|---|
| `03_Verticals/02_MindFleet-Academy` | `03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/` | Completed 2026-11-13; programme, not vertical. |
| `03_Verticals/09_FDE-Programme` | `03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/` | Completed 2026-11-13; programme, not vertical. |
| `03_Verticals/03_MindFleet-Academy-Platform` | `03_Verticals/02_Academy/` | Completed 2026-11-13 after both programmes were nested. |

All other Vault naming work remains deferred. Historical and archived documents retain historically accurate wording; live-path changes require individual review rather than blanket replacement.

## Required evidence and tracking

The Founder requested an evidence record before changes, to show what is affected, what has been done, and what remains. Prepare and review two linked inventories:

1. **File inventory:** enumerate the files in the selected folder; record current path, document purpose and status, proposed destination, dependencies and proposed disposition. Identify the number requiring a change, separating path-only moves from content or metadata changes.
2. **Impact inventory:** identify affected inbound and outbound links, destination paths, frontmatter, indexes, tooling or agent instructions, other references and any known external consumers. Record source and destination, reference kind, proposed action, rationale, decision, verification and remaining work.

Track each item as pending review, approved for change, changed and verified, intentionally retained, or blocked/unresolved. These are **register labels**, not vault frontmatter status values. Record the repository baseline, scope, search methods, limitations, pre-existing broken links and collisions. Do not describe an incomplete search as proof that no other dependencies exist. A later session should propose the register's placement and format for Founder review before treating it as authoritative.

## Academy first: verified state

The current Academy parent is `03_Verticals/02_Academy/` and contains 683 tracked files (645 Markdown), including 372 Tutor scripts. The completed migration units established the following verified state:

- 133 active programme files now reside in `07_Programmes/01_AI-Governance-Programme/`, preserving their relative internal structure.
- 13 legacy Legal documents and one legacy GTM doctrine were retired to `09_Archive/Superseded-Versions/2026/`; no active programme Legal or GTM directory remains.
- The active curriculum source map retains 25 lesson rows, contains no retired Legal/GTM entries, and resolves programme source paths to the new current location.
- Tutor-script source metadata was updated to the current programme location; no Tutor script retains the retired top-level programme path.
- The separate 135-file FDE Programme corpus now resides in `07_Programmes/02_Forward-Deployed-Engineer-Programme/`, preserving its internal structure and tracked learner-pack assets. Its 36 canonical chapters, 36 learner packs, 8 assessment YAML files, and 216 Tutor-script source references resolve to the current programme location.
- `AGENTS.md` records the three completed Founder-approved structural exceptions. The parent-rename exception does not authorise new Academy Legal/GTM doctrine, SQL execution, content promotion, renaming the retained Operations folder, other vertical changes, or unrelated metadata repair.
- The former Academy parent was relocated intact to `03_Verticals/02_Academy/`; its 148 `vault_path` records, Tutor-script source metadata, corpus-internal navigation, active function/build navigation, TTS path-aware tooling, and current source manifests were repaired. TTS spoken-text pins remain verified; path-only metadata changes were reflected in raw-source and package checksum ledgers.
- Historical documents and dated evidence records retain their original paths; live navigation, source metadata, and path-aware tooling were repaired without broad historical rewriting.

## Organisation and archival review

The Founder wants to use this activity to improve organisation and identify stale or unused material. Age alone is not evidence that a file is obsolete. Review document authority, actual usage, links, currentness, historical value, any successor and retrieval consequences before proposing a disposition. Locked or otherwise authoritative content needs the appropriate governance review; do not silently rewrite, delete, archive or supersede it.

For each archive candidate, propose the rationale, status and destination under the applicable vault rules, link and metadata handling, and a verification/rollback approach. Obtain explicit review before moving it. Keep archival and substantive reorganisation decisions separately reviewable from the naming move.

The Founder identified `00_Vault-System/Session-Recaps` as a possible misplacement. A preliminary listing found **69 tracked files**; filenames suggest a mixture, including Academy and website-related recaps. Do not assume that every file belongs to Campus or that every file should be archived. Inventory and assess that folder as a separate unit after the Academy inventory, with destinations and dependencies reviewed before any move.

## Gated sequence

1. **Completed — AI Governance Programme separation.** Baseline, impact review, Founder approval, controlled move, archival retirement, reference repair, and verification completed as one unit.
2. **Completed — FDE Programme separation.** Founder approval, file/asset inventory, controlled move, active-path repair, and verification completed as a separate unit.
3. **Completed — Academy parent rename.** The complete parent was renamed to `03_Verticals/02_Academy/`; current-surface references were repaired, generated material was regenerated, and historical records were retained as historical evidence.
4. **Later — Quintuple Academy governance.** Define and author new Academy-first Legal/Institutional and Brand/GTM doctrine as separate product/PMO work. Do not reuse retired MindFleet Academy legal or GTM material.
5. **Deferred — all other verticals and Vault organisation.** Treat them as separately approved units; do not infer them from the Academy decision.

Do not infer approval for deployment, website changes, database changes or external-system changes from this vault plan.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-13 | Records Founder-approved completion of the Academy parent rename to `03_Verticals/02_Academy/`, current-path and tooling repair, TTS source-manifest/integrity regeneration, and historical-reference retention. |
| v1.2 | 2026-11-13 | Records Founder-approved completion of the FDE Programme separation, its active-path repairs, preserved historical evidence, and the newly eligible parent-rename gate. |
| v1.1 | 2026-11-13 | Founder activated the Academy-first programme. Records the completed AI Governance Programme separation, retirement of the legacy Legal/GTM corpus, verified evidence, and the remaining gated sequence. |
| v1.0 | 2026-11-07 | Draft handoff records the Founder's naming decisions, deferred status, evidence requirements, preliminary survey and approval gates. |
