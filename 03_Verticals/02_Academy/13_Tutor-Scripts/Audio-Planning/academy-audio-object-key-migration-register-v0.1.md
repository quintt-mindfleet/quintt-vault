---
title: "Academy — Audio Object-Key Migration Register (Dictionary v0.3 → v0.4)"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-12-09
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-audio-filename-dictionary-v0.4]]", "[[academy-audio-filename-dictionary-v0.3-superseded-2026-12-09]]", "[[academy-tutor-scripts-index-v0.1]]", "[[academy-audio-source-lineage-checklist-v1.0]]", "[[academy-pmo-relocation-path-register-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/Audio-Planning/academy-audio-object-key-migration-register-v0.1.md"
tags: [academy, audio, migration, path-register, draft]
---

# Academy — Audio Object-Key Migration Register (Dictionary v0.3 → v0.4)

> **Draft migration record, not approval.** This records a change of *planned* object keys and folder notation. It does not create audio, authorise generation, amend locked teaching content, or establish that any file exists. The Founder directed the language-last reorganisation on 2026-12-09; dictionary v0.4 is `status: locked` and supersedes v0.3.

## Why the structure changed

Dictionary v0.3 placed language high in the tree (`Audio/FDE/EN/M1/`), so every added language would have duplicated the whole programme/module tree. Academy will deliver six languages — English, Tamil, Hindi, Telugu, Malayalam and Kannada. v0.4 moves language to the **leaf**, directly under the lesson or stage, so the lesson folder is the stable parent and adding a language adds one subfolder per lesson.

## Key grammar

| Track | v0.3 planned folder | v0.4 planned folder |
|---|---|---|
| FDE | `Audio/FDE/EN/M1/` | `Audio/FDE/M1/U01/L01/EN/` |
| AG | `Audio/AG/EN/M1/` | `Audio/AG/M1/L01/EN/` |
| AG Module 8 (stages) | `Audio/AG/EN/M8/` | `Audio/AG/M8/S01/EN/` |
| AG FQP | `Audio/FQP/AG/EN/M1/` | `Audio/FQP/AG/M1/L01/EN/` |
| FDE FQP | `Audio/FQP/FDE/EN/M1/` | `Audio/FQP/FDE/M1/L01/EN/` |
| Common cues | `Audio/Common/EN/` | `Audio/Common/EN/` (unchanged — documented exception) |

Language codes: `EN/en`, `TA/ta`, `HI/hi`, `TE/te`, `ML/ml`, `KN/kn`. Folders are uppercase, filename tokens lowercase. Filenames keep the language token even though the folder also carries it, so a file stays self-describing when listed flat or moved. FDE keeps the unit level because lesson numbers repeat per unit (`u01-l01` and `u02-l01` are different lessons).

## What did not change

- **No filename changes.** Every segment, branch and cue basename is identical between v0.3 and v0.4. Only the folder portion of the path moves.
- **No count changes.** 918 planned keys (639 segments, 231 branches, 48 common cues) and 77 script headings, as recorded in [[academy-audio-source-lineage-checklist-v1.0]].
- **No revision-rule changes.** First approved audio is unsuffixed; replacements take `-v02`, `-v03`, without overwriting. Audio revision remains distinct from source-script version.
- **No audio.** No file, bucket, provider or learner environment was created or accessed for this migration.

## Reconciliation performed

| Artifact | Treatment |
|---|---|
| Dictionary v0.3 | Moved to `09_Archive/Superseded-Versions/2026/academy-audio-filename-dictionary-v0.3-superseded-2026-12-09.md`; frontmatter set to `superseded` with `superseded_by` v0.4; body unaltered. |
| Dictionary v0.4 | New locked document; `supersedes` v0.3; language-last grammar and six-language table. |
| Five source manifests + batch review + lineage checklist | Folder notation and dictionary links re-pointed to v0.4; changelog row `v1.0.1` added. Counts and structural findings unchanged. |
| FDE script registers (36) and other locked documents | `related:` metadata re-pointed to v0.4 and a migration pointer added below the H1. **Bodies unaltered**, including any reference to v0.3. |
| Living/draft navigation documents (PMO master index, decision register, executive dashboard, START-HERE) | Fully updated to v0.4. |
| AG FQP study-gate amendment proposal (archived) | Original key preserved; a migration note gives the v0.4 equivalent. |

## Known limitations

- 62 locked documents still *mention* `academy-audio-filename-dictionary-v0.3` in their bodies. Each carries a migration pointer; the mentions are intentional historical record and should be resolved only through the controlled amendment process, not silent rewriting.
- Embedded `vault_path` values in locked and relocated documents may still name a former location. Use the path on disk or the unique Obsidian basename.
- No external consumer, bucket or integration was checked. This register makes no guarantee about untracked files or systems outside the vault.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-09 | Recorded the Founder-directed v0.3 → v0.4 language-last object-key migration, reconciliation performed and limitations; no audio created. |
