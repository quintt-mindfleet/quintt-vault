---
title: "Cowork Packet — Stage O.1: cfopod Triad Lock"
type: cowork-packet
status: active
version: v1.0
last_updated: 2026-06-08
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-only
related:
  - "[[Finance-and-Capital-Operations-Blueprint-v1.0]]"
  - "[[cfopod-Scope-v1.0]]"
  - "[[cfopod-Prompt-v1.0]]"
  - "[[cfopod-KB-Routing]]"
  - "[[Master-P0-P1-P2-Action-Register-v1.0]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Stage-O.1-cfopod-Triad-Lock.md
tags: [cowork-packet, cfopod, persona-charter, lock, finance, p0, stage-o]
---
# Cowork Packet — Stage O.1: cfopod Triad Lock
> **Purpose:** Lock the cfopod persona triad (Scope + Prompt + KB-Routing) from `status: draft`
> to `status: locked`. All three files were authored 2026-05-22. Content is complete and
> architecturally sound. This packet applies minimal surgical changes: frontmatter field additions
> and status promotion only. No content changes to any section body.
>
> **Stage reference:** O.1 (Finance & Capital Operations P0 sequence opens at Stage O)
> **Register impact:** cfopod-Scope-v1.0 row → ✅ Complete · Register v1.0.16 → v1.0.17
> **Packet saves itself first** per Cowork-Operating-Protocol-v1.0 §A1.
---
## §0 — STEP 0: STATE CHECK (Mandatory Pre-Flight)
Before executing any write, Cowork must confirm the following. If any check fails, HALT and
surface to Chat.
```
READ-ONLY RECON — confirm each before proceeding:
[ ] 1. File exists at exact path:
        Quintuple-KB/04_Personas/05_cfopod/cfopod-Scope-v1.0.md
        Confirm: file present, status field reads "draft", no version: field present
[ ] 2. File exists at exact path:
        Quintuple-KB/04_Personas/05_cfopod/cfopod-Prompt-v1.0.md
        Confirm: file present, status field reads "draft", no version: field present
[ ] 3. File exists at exact path:
        Quintuple-KB/04_Personas/05_cfopod/cfopod-KB-Routing.md
        Confirm: file present, status field reads "draft", no version: field present
[ ] 4. Register exists at:
        Quintuple-KB/07_Operations/Project-Tracking/Master-P0-P1-P2-Action-Register-v1.0.md
        Confirm: file present
[ ] 5. This packet does NOT already exist at:
        Quintuple-KB/07_Operations/Cowork-Packets/Stage-O.1-cfopod-Triad-Lock.md
        (If it does exist, HALT — packet already executed)
```
If all five checks pass: proceed to §1.
---
## §1 — SELF-SAVE (Execute First)
Save this packet to the vault before any other write.
**Target path:**
`Quintuple-KB/07_Operations/Cowork-Packets/Stage-O.1-cfopod-Triad-Lock.md`
This is the file you are currently reading. Write it verbatim to the above path.
Confirm write success before proceeding to §2.
---
## §2 — PATCH: cfopod-Scope-v1.0.md
**File:** `Quintuple-KB/04_Personas/05_cfopod/cfopod-Scope-v1.0.md`
**Operation:** str_replace on frontmatter block only. Two surgical changes.
### Change 2A — Add `version:` field and promote `status:`
Locate this exact block in the frontmatter:
```
status: draft
canon_version: v1.0
```
Replace with:
```
status: locked
version: v1.0
canon_version: v1.0
```
### Change 2B — Update `last_updated:`
Locate:
```
last_updated: 2026-05-22
```
Replace with:
```
last_updated: 2026-06-08
```
**Validation after §2:**
- `status: locked` ✓
- `version: v1.0` present ✓
- `last_updated: 2026-06-08` ✓
- All section bodies (`§1` through `§13` and `CHANGELOG`) unchanged ✓
- No other lines modified ✓
---
## §3 — PATCH: cfopod-Prompt-v1.0.md
**File:** `Quintuple-KB/04_Personas/05_cfopod/cfopod-Prompt-v1.0.md`
**Operation:** str_replace on frontmatter block only. Two surgical changes.
### Change 3A — Add `version:` field and promote `status:`
Locate:
```
status: draft
canon_version: v1.0
```
Replace with:
```
status: locked
version: v1.0
canon_version: v1.0
```
### Change 3B — Update `last_updated:`
Locate:
```
last_updated: 2026-05-22
```
Replace with:
```
last_updated: 2026-06-08
```
**Validation after §3:**
- `status: locked` ✓
- `version: v1.0` present ✓
- `last_updated: 2026-06-08` ✓
- Prompt body content unchanged ✓
---
## §4 — PATCH: cfopod-KB-Routing.md
**File:** `Quintuple-KB/04_Personas/05_cfopod/cfopod-KB-Routing.md`
**Operation:** str_replace on frontmatter block only. Two surgical changes.
### Change 4A — Add `version:` field and promote `status:`
Locate:
```
status: draft
canon_version: v1.0
```
Replace with:
```
status: locked
version: v1.0
canon_version: v1.0
```
### Change 4B — Update `last_updated:`
Locate:
```
last_updated: 2026-05-22
```
Replace with:
```
last_updated: 2026-06-08
```
**Validation after §4:**
- `status: locked` ✓
- `version: v1.0` present ✓
- `last_updated: 2026-06-08` ✓
- KB routing body content unchanged ✓
---
## §5 — REGISTER UPDATE (A10 Rule)
**File:** `Quintuple-KB/07_Operations/Project-Tracking/Master-P0-P1-P2-Action-Register-v1.0.md`
**Operation:** Locate the cfopod-Scope-v1.0 row and update status + notes.
Locate the row containing `cfopod-Scope-v1.0` (Finance P0, first row in the Finance P0 block).
Update the following fields in that row:
| Field | Old value | New value |
|---|---|---|
| Status | 🟡 Not Started | ✅ Complete |
| Notes | (empty or prior note) | Locked 2026-06-08 · Stage O.1 · Triad complete (Scope + Prompt + KB-Routing all locked simultaneously) · version: v1.0 added to all three files |
**Register version bump:** Update the register document's frontmatter:
Locate:
```
version: v1.0.16
```
Replace with:
```
version: v1.0.17
```
Also update `last_updated:` in register frontmatter:
```
last_updated: 2026-06-08
```
**Count update:**
Per Prec 3.3.1 — cfopod-Scope was 🟡 Not Started → ✅ Complete.
This is a genuine status transition. Counts update:
- ✅ Complete: 43 → 44
- 🟡 Not Started: 116 → 115
Update the Summary block in the register to reflect:
`✅ 44 · 🟠 8 · 🟡 115 · Total 167`
---
## §6 — PAVD: Pre-Authoring Validation Discipline
Cowork must confirm before marking this packet complete:
| Check | Required state |
|---|---|
| cfopod-Scope-v1.0.md `status` | `locked` |
| cfopod-Scope-v1.0.md `version` | `v1.0` |
| cfopod-Prompt-v1.0.md `status` | `locked` |
| cfopod-Prompt-v1.0.md `version` | `v1.0` |
| cfopod-KB-Routing.md `status` | `locked` |
| cfopod-KB-Routing.md `version` | `v1.0` |
| All three `last_updated` | `2026-06-08` |
| Register version | `v1.0.17` |
| Register cfopod-Scope row status | `✅ Complete` |
| Register ✅ count | `44` |
| Register 🟡 count | `115` |
| Section body of all three files | Unchanged from pre-patch state |
| Packet saved at Stage-O.1 path | Confirmed |
---
## §7 — PEVL: Post-Execution Validation Loop
After completing all writes, Cowork reads back the frontmatter of each modified file and
confirms each field against §6 table above. Reports discrepancies verbatim.
Produce a Run Report in the following format and return it to Chat:
```
STAGE O.1 RUN REPORT — cfopod Triad Lock
Executed: [timestamp]
FILE WRITES:
[ ] 07_Operations/Cowork-Packets/Stage-O.1-cfopod-Triad-Lock.md — SAVED (self)
[ ] 04_Personas/05_cfopod/cfopod-Scope-v1.0.md — PATCHED
[ ] 04_Personas/05_cfopod/cfopod-Prompt-v1.0.md — PATCHED
[ ] 04_Personas/05_cfopod/cfopod-KB-Routing.md — PATCHED
[ ] 07_Operations/Project-Tracking/Master-P0-P1-P2-Action-Register-v1.0.md — UPDATED
FRONTMATTER READBACK:
cfopod-Scope: status=[?] version=[?] last_updated=[?]
cfopod-Prompt: status=[?] version=[?] last_updated=[?]
cfopod-KB-Routing: status=[?] version=[?] last_updated=[?]
REGISTER STATE:
version=[?] · ✅=[?] · 🟠=[?] · 🟡=[?] · Total=[?]
DISCREPANCIES: [none / list any]
HALT CONDITIONS TRIGGERED: [none / describe]
STATUS: [COMPLETE / HALT — reason]
```
---
## §8 — GIT COMMIT BLOCK
AG executes in Terminal after Cowork Run Report confirms STATUS: COMPLETE.
```bash
cd "/Users/ag/AG Folder/Quintuple/Quintuple KB"
rm -f .git/index.lock 2>/dev/null
git add "04_Personas/05_cfopod/cfopod-Scope-v1.0.md"
git add "04_Personas/05_cfopod/cfopod-Prompt-v1.0.md"
git add "04_Personas/05_cfopod/cfopod-KB-Routing.md"
git add "07_Operations/Project-Tracking/Master-P0-P1-P2-Action-Register-v1.0.md"
git add "07_Operations/Cowork-Packets/Stage-O.1-cfopod-Triad-Lock.md"
git commit -m "feat(finance): lock cfopod triad · Stage O.1 · Scope+Prompt+KB-Routing status→locked, version:v1.0 added · register v1.0.17 · ✅44/167"
```
---
## §9 — WHAT COMES NEXT
After this commit, Stage O.1 is complete. Finance P0 has 4 remaining documents:
| Next | Document | Stage |
|---|---|---|
| O.2 | CA-Appointment-Brief-v1.0 | Author from scratch |
| O.3 | GST-Registration-Checklist-v1.0 | Author from scratch (was 🟠 In Progress at register extraction) |
| O.4 | Statutory-Compliance-Audit-v1.0 | Author from scratch (was 🟠 In Progress at register extraction) |
| O.5 | Burn-Model-v1.0 | Author from scratch |
Chat will issue Stage O.2 packet after Run Report is received and validated.
---
*End of Stage O.1 Cowork Packet.*
