---
title: "Academy Voice Tutor — Audio Filename Dictionary"
type: vertical-kb
status: locked
version: v0.4
supersedes:
  - "[[academy-audio-filename-dictionary-v0.3]]"
last_updated: 2026-12-09
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-english-voice-script-blueprint-v0.1]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/13_Tutor-Scripts/academy-audio-filename-dictionary-v0.4.md"
tags: [academy, tutor, audio-naming, multilingual, locked]
---

# Academy Voice Tutor — Audio Filename Dictionary

**Founder-approved object-path and filename dictionary (multilingual, language-last).** These are planned paths, not proof that audio files or an S3 bucket exist. The Founder’s team will generate, quality-check and approve audio; the Founder will upload the approved `Audio/` folder. Audio uploaded under this approved-output process is considered approved audio. Provider identity, rights, terms, processing location, audio production and learner-release gates remain separate; no generation, upload, S3 access or deployment is performed or authorised by this dictionary.

This v0.4 reorganises the destination tree from language-high (`Audio/FDE/EN/M1/...`) to **language-last** (`Audio/FDE/M1/U01/L01/EN/...`). The lesson folder is now the stable parent and language is the leaf child, so adding a language means adding one subfolder per lesson rather than duplicating the module tree. Six languages are defined: English, Tamil, Hindi, Telugu, Malayalam and Kannada. The inventories below list the **English** initial keys; other languages use the identical structure with the language folder and filename token swapped (see Naming and object-key convention). No audio existence or upload is claimed.

The source script for AG FQP Module 4 Lesson 1 is v0.2 after the approved study-gate correction to Segment 03. For each audio asset record the actual source script version independently; do not assume that existing earlier audio, if any, came from the new script. If replacement of earlier approved audio is needed, use the next audio revision suffix without overwrite.

## Naming and object-key convention

The complete `Audio/` folder is the intended upload root; paths below are **case-sensitive relative object keys**, not a live S3 URL or a created bucket. The eventual bucket and URL are to be determined after vault authoring, when development readiness begins. `Audio/` uses the approved shortened mapping of the script folders, not a literal duplication of the `Approved-Scripts` directory names. Language is the **leaf** folder under the lesson (or stage), so the lesson parent stays stable across languages:

| Source | Audio folder (English example) | Illustrative initial file |
|---|---|---|
| AG | `Audio/AG/M1/L01/EN/` | `ag-m01-l01-en-s01.mp3` |
| AG Module 8 (stages) | `Audio/AG/M8/S01/EN/` | `ag-m08-s01-en-s01.mp3` |
| FDE | `Audio/FDE/M1/U01/L01/EN/` | `fde-m01-u01-l01-en-s01.mp3` |
| AG FQP | `Audio/FQP/AG/M1/L01/EN/` | `ag-fqp-m01-l01-en-s01.mp3` |
| FDE FQP | `Audio/FQP/FDE/M1/L01/EN/` | `fde-fqp-m01-l01-en-s01.mp3` |
| Common cues (exception) | `Audio/Common/EN/` | `cue-g01.mp3` |

- Folder module uses `M1`, `M2`, etc. (no zero pad). Unit and lesson folders use zero-padded `U01`, `L01`, etc. The filename retains the script's zero-padded module, unit, lesson or AG stage identity. AG Module 8 stage `s01` in `ag-m08-s01-en-s01.mp3` is part of the source identifier; the final `s01` is its audio segment. FDE keeps the unit level (`U01`) because lesson numbers repeat per unit (`u01-l01` and `u02-l01` are different lessons); AG and FQP have no units, so they use `L01` directly.
- **Languages.** Six languages share the identical structure; only the leaf folder and the filename token change. Folder codes are uppercase; filename tokens are lowercase. Keep the filename token even though the folder also carries the language, so each file stays self-describing if moved or listed flat.

| Language | Folder | Filename token | BCP-47 (TTS voice, recorded separately) |
|---|---|---|---|
| English | `EN` | `-en-` | `en-IN` |
| Tamil | `TA` | `-ta-` | `ta-IN` |
| Hindi | `HI` | `-hi-` | `hi-IN` |
| Telugu | `TE` | `-te-` | `te-IN` |
| Malayalam | `ML` | `-ml-` | `ml-IN` |
| Kannada | `KN` | `-kn-` | `kn-IN` |

  Example (same lesson, two languages): `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s01.mp3` and `Audio/FDE/M1/U01/L01/TA/fde-m01-u01-l01-ta-s01.mp3`. BCP-47, voice identity and settings are recorded in the protected production record, never in the path or filename.
- `s01`, `s02`, etc. identify core segments; optional branches use `b01`, `b02`, etc. Preserve split heading letters, for example `s08a` and `s08b`. Common cue identifiers remain unique, for example `cue-g01.mp3`. Common cues are the one exception to language-last: they have no module/lesson level, so they stay at `Audio/Common/<LANG>/` (e.g. `Audio/Common/TA/cue-g01.mp3`). The paths below map exact source headings to initial object keys; entry/return and cue selection remain governed by the existing registers, not inferred from filenames alone.
- The first approved audio file uses the exact base name with no version suffix, including when its source script is already a later text version. Source version is recorded by each linked script heading below. An approved revised audio file uses a new sequential **audio revision** suffix, e.g. `ag-m01-l01-en-s01-v02.mp3`, then `-v03`; do not overwrite the original. Audio revision is not automatically the script version. Record source script version, QC/approval, voice/settings, change and approved key in the protected production record. Define retake and release workflow before use.
- Entries below define intended names and paths; they do not constitute generated or approved audio assets, playback implementation, or a live bucket. Each mapping uses the script's exact segment/branch identity. English written content remains authoritative; audio must preserve the approved script and be reviewed by the team. Translated scripts need their own authorised source and review; the separately authorised Founder upload and learner release are not performed here.

## FDE approved script inventory (English keys)

The Founder selected one script file per lesson, with each copyable spoken segment under a heading. The following paths map approved FDE and FDE FQP script headings to intended initial audio object keys. Script approval and path definition do not prove audio has been generated or approved; the team performs QC and approval before Founder upload. Production listening and provider checks remain separate.

### [[fde-m01-u01-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s08.mp3` |
| Segment 08A | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s08a.mp3` |
| Segment 08B | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s08b.mp3` |
| Segment 09 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s09.mp3` |
| Segment 10 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-s10.mp3` |
| Branch 01 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M1/U01/L01/EN/fde-m01-u01-l01-en-b03.mp3` |

### [[fde-m01-u01-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-s05.mp3` |
| Branch 01 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M1/U01/L02/EN/fde-m01-u01-l02-en-b03.mp3` |

### [[fde-m01-u01-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-s05.mp3` |
| Branch 01 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M1/U01/L03/EN/fde-m01-u01-l03-en-b03.mp3` |

### [[fde-m01-u02-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-s05.mp3` |
| Branch 01 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M1/U02/L01/EN/fde-m01-u02-l01-en-b03.mp3` |

### [[fde-m01-u02-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-s05.mp3` |
| Branch 01 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M1/U02/L02/EN/fde-m01-u02-l02-en-b03.mp3` |

### [[fde-m01-u02-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-s05.mp3` |
| Branch 01 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M1/U02/L03/EN/fde-m01-u02-l03-en-b03.mp3` |

### [[fde-m02-u01-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-s08.mp3` |
| Branch 01 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U01/L01/EN/fde-m02-u01-l01-en-b03.mp3` |

### [[fde-m02-u01-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-s08.mp3` |
| Branch 01 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U01/L02/EN/fde-m02-u01-l02-en-b03.mp3` |

### [[fde-m02-u01-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-s08.mp3` |
| Branch 01 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U01/L03/EN/fde-m02-u01-l03-en-b03.mp3` |

### [[fde-m02-u02-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s08.mp3` |
| Segment 09 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-s09.mp3` |
| Branch 01 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U02/L01/EN/fde-m02-u02-l01-en-b03.mp3` |

### [[fde-m02-u02-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s08.mp3` |
| Segment 09 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-s09.mp3` |
| Branch 01 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U02/L02/EN/fde-m02-u02-l02-en-b03.mp3` |

### [[fde-m02-u02-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s08.mp3` |
| Segment 09 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-s09.mp3` |
| Branch 01 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U02/L03/EN/fde-m02-u02-l03-en-b03.mp3` |

### [[fde-m02-u03-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s08.mp3` |
| Segment 09 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-s09.mp3` |
| Branch 01 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U03/L01/EN/fde-m02-u03-l01-en-b03.mp3` |

### [[fde-m02-u03-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s08.mp3` |
| Segment 09 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-s09.mp3` |
| Branch 01 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U03/L02/EN/fde-m02-u03-l02-en-b03.mp3` |

### [[fde-m02-u03-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s07.mp3` |
| Segment 08 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s08.mp3` |
| Segment 09 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-s09.mp3` |
| Branch 01 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M2/U03/L03/EN/fde-m02-u03-l03-en-b03.mp3` |

### [[fde-m03-u01-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M3/U01/L01/EN/fde-m03-u01-l01-en-b03.mp3` |

### [[fde-m03-u01-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M3/U01/L02/EN/fde-m03-u01-l02-en-b03.mp3` |

### [[fde-m03-u01-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M3/U01/L03/EN/fde-m03-u01-l03-en-b03.mp3` |

### [[fde-m03-u02-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M3/U02/L01/EN/fde-m03-u02-l01-en-b03.mp3` |

### [[fde-m03-u02-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M3/U02/L02/EN/fde-m03-u02-l02-en-b03.mp3` |

### [[fde-m03-u02-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M3/U02/L03/EN/fde-m03-u02-l03-en-b03.mp3` |

### [[fde-m04-u01-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M4/U01/L01/EN/fde-m04-u01-l01-en-b03.mp3` |

### [[fde-m04-u01-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M4/U01/L02/EN/fde-m04-u01-l02-en-b03.mp3` |

### [[fde-m04-u01-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M4/U01/L03/EN/fde-m04-u01-l03-en-b03.mp3` |

### [[fde-m04-u02-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M4/U02/L01/EN/fde-m04-u02-l01-en-b03.mp3` |

### [[fde-m04-u02-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M4/U02/L02/EN/fde-m04-u02-l02-en-b03.mp3` |

### [[fde-m04-u02-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M4/U02/L03/EN/fde-m04-u02-l03-en-b03.mp3` |

### [[fde-m05-u01-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U01/L01/EN/fde-m05-u01-l01-en-b03.mp3` |

### [[fde-m05-u01-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U01/L02/EN/fde-m05-u01-l02-en-b03.mp3` |

### [[fde-m05-u01-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U01/L03/EN/fde-m05-u01-l03-en-b03.mp3` |

### [[fde-m05-u02-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U02/L01/EN/fde-m05-u02-l01-en-b03.mp3` |

### [[fde-m05-u02-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U02/L02/EN/fde-m05-u02-l02-en-b03.mp3` |

### [[fde-m05-u02-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U02/L03/EN/fde-m05-u02-l03-en-b03.mp3` |

### [[fde-m05-u03-l01-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U03/L01/EN/fde-m05-u03-l01-en-b03.mp3` |

### [[fde-m05-u03-l02-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U03/L02/EN/fde-m05-u03-l02-en-b03.mp3` |

### [[fde-m05-u03-l03-english-master-script-v0.1]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s01.mp3` |
| Segment 02 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s02.mp3` |
| Segment 03 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s03.mp3` |
| Segment 04 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s04.mp3` |
| Segment 05 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s05.mp3` |
| Segment 06 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s06.mp3` |
| Segment 07 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-s07.mp3` |
| Branch 01 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-b01.mp3` |
| Branch 02 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-b02.mp3` |
| Branch 03 | `Audio/FDE/M5/U03/L03/EN/fde-m05-u03-l03-en-b03.mp3` |

### [[fde-fqp-m01-l01-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M1/L01/EN/fde-fqp-m01-l01-en-b03.mp3` |

### [[fde-fqp-m01-l02-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M1/L02/EN/fde-fqp-m01-l02-en-b03.mp3` |

### [[fde-fqp-m02-l01-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M2/L01/EN/fde-fqp-m02-l01-en-b03.mp3` |

### [[fde-fqp-m02-l02-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M2/L02/EN/fde-fqp-m02-l02-en-b03.mp3` |

### [[fde-fqp-m03-l01-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M3/L01/EN/fde-fqp-m03-l01-en-b03.mp3` |

### [[fde-fqp-m03-l02-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M3/L02/EN/fde-fqp-m03-l02-en-b03.mp3` |

### [[fde-fqp-m04-l01-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M4/L01/EN/fde-fqp-m04-l01-en-b03.mp3` |

### [[fde-fqp-m04-l02-english-master-script-v0.2]]

| Script heading | Initial audio object path |
|---|---|
| Segment 01 — Entry | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-s01.mp3` |
| Segment 02 — Explanation | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-s02.mp3` |
| Segment 02A — Context and boundaries | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-s02a.mp3` |
| Segment 03 — Worked example | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-s03.mp3` |
| Segment 04 — Reflection and return | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-s04.mp3` |
| Branch 01 — Alternative explanation | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-b01.mp3` |
| Branch 02 — Different analogy | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-b02.mp3` |
| Branch 03 — Extra example | `Audio/FQP/FDE/M4/L02/EN/fde-fqp-m04-l02-en-b03.mp3` |

## Common cue inventory — approved script (English keys)

[[academy-common-cues-english-master-script-v0.1|Common cue master script]] contains one spoken paragraph per heading; [[academy-common-cues-register-v0.1|trigger register]] defines the alternative groups and safety conditions. Each path below is an intended initial object key, not evidence of an existing audio file. The linked source identifies the cue script and version; names do not include voice or settings. Never treat an inventory entry as proof an event or production capability exists.

| Script heading | Initial audio object path |
|---|---|
| Cue G01 | `Audio/Common/EN/cue-g01.mp3` |
| Cue G02 | `Audio/Common/EN/cue-g02.mp3` |
| Cue G03 | `Audio/Common/EN/cue-g03.mp3` |
| Cue G04 | `Audio/Common/EN/cue-g04.mp3` |
| Cue G05 | `Audio/Common/EN/cue-g05.mp3` |
| Cue G06 | `Audio/Common/EN/cue-g06.mp3` |
| Cue G07 | `Audio/Common/EN/cue-g07.mp3` |
| Cue G08 | `Audio/Common/EN/cue-g08.mp3` |
| Cue G09 | `Audio/Common/EN/cue-g09.mp3` |
| Cue G10 | `Audio/Common/EN/cue-g10.mp3` |
| Cue G11 | `Audio/Common/EN/cue-g11.mp3` |
| Cue G12 | `Audio/Common/EN/cue-g12.mp3` |
| Cue G13 | `Audio/Common/EN/cue-g13.mp3` |
| Cue R01 | `Audio/Common/EN/cue-r01.mp3` |
| Cue R02 | `Audio/Common/EN/cue-r02.mp3` |
| Cue R03 | `Audio/Common/EN/cue-r03.mp3` |
| Cue L01 | `Audio/Common/EN/cue-l01.mp3` |
| Cue L02 | `Audio/Common/EN/cue-l02.mp3` |
| Cue L03 | `Audio/Common/EN/cue-l03.mp3` |
| Cue L04 | `Audio/Common/EN/cue-l04.mp3` |
| Cue L05 | `Audio/Common/EN/cue-l05.mp3` |
| Cue L06 | `Audio/Common/EN/cue-l06.mp3` |
| Cue L07 | `Audio/Common/EN/cue-l07.mp3` |
| Cue L08 | `Audio/Common/EN/cue-l08.mp3` |
| Cue B01 | `Audio/Common/EN/cue-b01.mp3` |
| Cue B02 | `Audio/Common/EN/cue-b02.mp3` |
| Cue B03 | `Audio/Common/EN/cue-b03.mp3` |
| Cue B04 | `Audio/Common/EN/cue-b04.mp3` |
| Cue B05 | `Audio/Common/EN/cue-b05.mp3` |
| Cue B06 | `Audio/Common/EN/cue-b06.mp3` |
| Cue B07 | `Audio/Common/EN/cue-b07.mp3` |
| Cue B08 | `Audio/Common/EN/cue-b08.mp3` |
| Cue A01 | `Audio/Common/EN/cue-a01.mp3` |
| Cue A02 | `Audio/Common/EN/cue-a02.mp3` |
| Cue A03 | `Audio/Common/EN/cue-a03.mp3` |
| Cue A04 | `Audio/Common/EN/cue-a04.mp3` |
| Cue A05 | `Audio/Common/EN/cue-a05.mp3` |
| Cue A06 | `Audio/Common/EN/cue-a06.mp3` |
| Cue A07 | `Audio/Common/EN/cue-a07.mp3` |
| Cue A08 | `Audio/Common/EN/cue-a08.mp3` |
| Cue H01 | `Audio/Common/EN/cue-h01.mp3` |
| Cue H02 | `Audio/Common/EN/cue-h02.mp3` |
| Cue X01 | `Audio/Common/EN/cue-x01.mp3` |
| Cue X02 | `Audio/Common/EN/cue-x02.mp3` |
| Cue C01 | `Audio/Common/EN/cue-c01.mp3` |
| Cue C02 | `Audio/Common/EN/cue-c02.mp3` |
| Cue E01 | `Audio/Common/EN/cue-e01.mp3` |
| Cue E02 | `Audio/Common/EN/cue-e02.mp3` |

## AG and FQP master inventory (English keys)

`Locked script` means Founder-approved written voice script only; it is **not** approval of audio. The list maps actual core and branch headings, including split segments, to the approved initial naming pattern. Keys shown are the English (`EN`) instances; other languages follow the same structure with the language folder/token swapped. Script names link to each source and version; script locations are in [[academy-tutor-scripts-index-v0.1]].

### [[ag-m01-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M1/L01/EN/ag-m01-l01-en-b03.mp3` |

### [[ag-m01-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M1/L02/EN/ag-m01-l02-en-b03.mp3` |

### [[ag-m01-l03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M1/L03/EN/ag-m01-l03-en-b03.mp3` |

### [[ag-m02-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M2/L01/EN/ag-m02-l01-en-b03.mp3` |

### [[ag-m02-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 04 | `Audio/AG/M2/L02/EN/ag-m02-l02-en-b03.mp3` |

### [[ag-m02-l03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 07 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M2/L03/EN/ag-m02-l03-en-b03.mp3` |

### [[ag-m03-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M3/L01/EN/ag-m03-l01-en-b03.mp3` |

### [[ag-m03-l02-english-master-script-v0.2]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s03.mp3` |
| Segment 04A | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04a.mp3` |
| Segment 04B | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04b.mp3` |
| Segment 04C | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04c.mp3` |
| Segment 04D | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04d.mp3` |
| Segment 04E | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04e.mp3` |
| Segment 04F | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04f.mp3` |
| Segment 04G | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04g.mp3` |
| Segment 04H | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s04h.mp3` |
| Segment 05 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M3/L02/EN/ag-m03-l02-en-b03.mp3` |

### [[ag-m03-l03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M3/L03/EN/ag-m03-l03-en-b03.mp3` |

### [[ag-m04-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 05 | `Audio/AG/M4/L01/EN/ag-m04-l01-en-b03.mp3` |

### [[ag-m04-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 04 | `Audio/AG/M4/L02/EN/ag-m04-l02-en-b03.mp3` |

### [[ag-m04-l03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M4/L03/EN/ag-m04-l03-en-b03.mp3` |

### [[ag-m05-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 07 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M5/L01/EN/ag-m05-l01-en-b03.mp3` |

### [[ag-m05-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 05 | `Audio/AG/M5/L02/EN/ag-m05-l02-en-b03.mp3` |

### [[ag-m05-l03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M5/L03/EN/ag-m05-l03-en-b03.mp3` |

### [[ag-m05-l04-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s01.mp3` |
| Segment 02 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s02.mp3` |
| Segment 03 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s03.mp3` |
| Segment 04 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s04.mp3` |
| Segment 05 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s05.mp3` |
| Segment 06 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s06.mp3` |
| Segment 07 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s07.mp3` |
| Segment 08 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s08.mp3` |
| Segment 09 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s09.mp3` |
| Segment 10 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M5/L04/EN/ag-m05-l04-en-b03.mp3` |

### [[ag-m06-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M6/L01/EN/ag-m06-l01-en-b03.mp3` |

### [[ag-m06-l02-english-master-script-v0.2]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M6/L02/EN/ag-m06-l02-en-b03.mp3` |

### [[ag-m06-l03-english-master-script-v0.2]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M6/L03/EN/ag-m06-l03-en-b03.mp3` |

### [[ag-m07-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/AG/M7/L01/EN/ag-m07-l01-en-b03.mp3` |

### [[ag-m07-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M7/L02/EN/ag-m07-l02-en-b03.mp3` |

### [[ag-m07-l03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M7/L03/EN/ag-m07-l03-en-b03.mp3` |

### [[ag-m08-s01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s01.mp3` |
| Segment 02 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s02.mp3` |
| Segment 03 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s03.mp3` |
| Segment 04 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s04.mp3` |
| Segment 05 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s05.mp3` |
| Segment 06 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s06.mp3` |
| Segment 07 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s07.mp3` |
| Segment 08 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s08.mp3` |
| Segment 09 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s09.mp3` |
| Segment 10 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 05 | `Audio/AG/M8/S01/EN/ag-m08-s01-en-b03.mp3` |

### [[ag-m08-s02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s01.mp3` |
| Segment 02 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s02.mp3` |
| Segment 03 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s03.mp3` |
| Segment 04 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s04.mp3` |
| Segment 05 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s05.mp3` |
| Segment 06 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s06.mp3` |
| Segment 07 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s07.mp3` |
| Segment 08 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s08.mp3` |
| Segment 09 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s09.mp3` |
| Segment 10 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M8/S02/EN/ag-m08-s02-en-b03.mp3` |

### [[ag-m08-s03-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s01.mp3` |
| Segment 02 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s02.mp3` |
| Segment 03 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s03.mp3` |
| Segment 04 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s04.mp3` |
| Segment 05 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s05.mp3` |
| Segment 06 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s06.mp3` |
| Segment 07 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s07.mp3` |
| Segment 08 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s08.mp3` |
| Segment 09 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s09.mp3` |
| Segment 10 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/AG/M8/S03/EN/ag-m08-s03-en-b03.mp3` |

### [[ag-fqp-m01-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/FQP/AG/M1/L01/EN/ag-fqp-m01-l01-en-b03.mp3` |

### [[ag-fqp-m01-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/FQP/AG/M1/L02/EN/ag-fqp-m01-l02-en-b03.mp3` |

### [[ag-fqp-m02-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/FQP/AG/M2/L01/EN/ag-fqp-m02-l01-en-b03.mp3` |

### [[ag-fqp-m02-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/FQP/AG/M2/L02/EN/ag-fqp-m02-l02-en-b03.mp3` |

### [[ag-fqp-m03-l01-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 06 | `Audio/FQP/AG/M3/L01/EN/ag-fqp-m03-l01-en-b03.mp3` |

### [[ag-fqp-m03-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 04 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 05 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 07 | `Audio/FQP/AG/M3/L02/EN/ag-fqp-m03-l02-en-b03.mp3` |

### [[ag-fqp-m04-l01-english-master-script-v0.2]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 04 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-b02.mp3` |
| Branch 03 — Additional example after Segment 05 | `Audio/FQP/AG/M4/L01/EN/ag-fqp-m04-l01-en-b03.mp3` |

### [[ag-fqp-m04-l02-english-master-script-v0.1]]

**Status:** Locked script; audio generation and release remain separate.

| Script heading | Initial audio object path |
|---|---|
| Segment 01 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s01.mp3` |
| Segment 02 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s02.mp3` |
| Segment 03 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s03.mp3` |
| Segment 04 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s04.mp3` |
| Segment 05 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s05.mp3` |
| Segment 06 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s06.mp3` |
| Segment 07 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s07.mp3` |
| Segment 08 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s08.mp3` |
| Segment 09 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s09.mp3` |
| Segment 10 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-s10.mp3` |
| Branch 01 — Alternative explanation after Segment 03 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-b01.mp3` |
| Branch 02 — Different analogy after Segment 06 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-b02.mp3` |
| Branch 03 — Additional example after Segment 08 | `Audio/FQP/AG/M4/L02/EN/ag-fqp-m04-l02-en-b03.mp3` |

## Scope and languages

The entries above include the approved English AG, FDE, AG FQP, FDE FQP and common-cue script inventory, expressed in the language-last structure. The same keys apply to Tamil (`TA`/`ta`), Hindi (`HI`/`hi`), Telugu (`TE`/`te`), Malayalam (`ML`/`ml`) and Kannada (`KN`/`kn`) by swapping the leaf folder and filename token. Any additional scripts need their own authorised source, naming and review; the paths above do not create audio or approve playback. Translated written scripts require separate authoring and review — English remains authoritative until a translation is separately approved.


## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial draft mapping for existing AG and first FQP English script payloads; future FQP slugs reserved, FDE and common cues deferred. |
| v0.1 | 2026-11-23 | Added the seven newly drafted FQP scripts and recorded script approvals; FDE and common cues remain deferred. |
| v0.1 | 2026-11-23 | Founder approved the AG and FQP scripts and this index or dictionary; production and release remain separate. |
| v0.1 | 2026-11-23 | Added clearly provisional FDE and FDE FQP draft segment names; remaining FDE scripts are not yet inventoried. |
| v0.1 | 2026-11-23 | Recorded FDE FQP approval for the existing proposed filename inventory; audio and pronunciation validation remain separate. |
| v0.1 | 2026-11-23 | Added proposed segment names for the remaining five Module 1 draft FDE scripts; no audio files exist. |
| v0.1 | 2026-11-23 | Inventoried all remaining FDE draft lesson segments and branches; names are proposed and no audio has been generated. |
| v0.1 | 2026-11-23 | Recorded approved FDE text and revised v0.2 filenames for quality-corrected scripts; no audio created or approved. |
| v0.1 | 2026-11-23 | Added proposed filenames for all common English cue payloads; no audio is created or authorised. |
| v0.1 | 2026-11-23 | Recorded Founder approval of common cue wording; all proposed audio filenames remain names only. |
| v0.2 | 2026-11-23 | Founder approved Audio folder paths, segment/branch/cue naming and non-overwriting revision suffixes; mapped existing English script headings to initial object keys. No audio or S3 action. |
| v0.3 | 2026-11-23 | Founder approved the scoped AG FQP full-completion study-gate reconciliation; preserved prior version and applicable operational/release gates. |
| v0.4 | 2026-12-09 | Reorganised destination tree to language-last (lesson parent, language leaf): FDE `M1/U01/L01/EN`, AG/FQP `M1/L01/EN`, AG M8 `M8/S01/EN`; Common stays `Audio/Common/EN/` exception. Defined six languages (EN, TA, HI, TE, ML, KN) with filename tokens and BCP-47; English keys re-mapped, other languages by token swap. No audio created or approved. |
