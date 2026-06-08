---
packet_id: Stage-K.1-Structural-Housekeeping
type: cowork-packet
stage: K.1
mode: read-then-write (structural file moves — content unchanged)
authored_by: Chief Architect (Chat)
authorised_by: Anand Ganesan (Founder & MD)
date: 2026-06-08
window_context: Post-Academy-pause structural cleanup. Three VMA
  violations identified in K.0 recon: (1) 02_Functions/09_Marketing/
  conflicts with locked 09_Customer-and-Product-Experience numbering,
  (2) 02_Functions/10_Marketing/ is an unauthorised 10th function
  folder, (3) Chats/ at vault root is not in VMA architecture. Also
  handling Step-3.x Academy packets in Cowork-Packets/ and VMA v1.2
  uncommitted changes. Content of files is NOT modified — location
  only.
preceding_packet: Stage-J.3-P1-021-Lock
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Stage-K.1-Structural-Housekeeping.md
tags: [cowork-packet, stage-k-1, housekeeping, structural, vma-compliance,
  file-moves]
---

# Stage K.1 — Structural Housekeeping

**Authorised by:** Anand Ganesan (Founder & MD)
**Mode:** Read-then-write (structural file moves — content unchanged)
**Date:** 2026-06-08
**Preceding Stage:** J.3 (P1-021 locked)

---

## Scope

Structural cleanup of three VMA violations and related housekeeping items identified in K.0 recon:

1. `02_Functions/09_Marketing/` — conflicts with locked `09_Customer-and-Product-Experience` numbering
2. `02_Functions/10_Marketing/` — unauthorised 10th function folder (outside VMA 9-function architecture)
3. `Chats/` at vault root — not in VMA 11-folder architecture
4. Step-3.x Academy packets in `07_Operations/Cowork-Packets/` — Layer A/B pollution
5. VMA v1.2 uncommitted changes — requires git commit

**Critical constraint:** Cowork cannot delete files. All file deletions and git operations are executed by AG in Terminal after Cowork writes.

---

## Phase Structure

- **Phase 1** — Recon A–E (read-only). HALT and report to AG.
- **Phase 2** — Execute moves (issued by Chat after AG routing confirmation).

---

*Content of no file is modified in this packet — location corrections only.*
