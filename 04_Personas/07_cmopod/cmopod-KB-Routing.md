---
title: cmopod KB Routing v2.0
type: persona-kb-routing
persona_id: cmopod
function_alignment: Business / Marketing / Brand
status: living
canon_version: v2.0
version: v2.0
last_updated: 2026-12-24
review_cycle: 90d
review_owner: cmopod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [doc-set-change, platform-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[cmopod-Scope-v1.0]]"
  - "[[cmopod-Prompt-v1.0]]"
  - "[[content-operations-v1.0]]"
vault_path: Quintuple-KB/04_Personas/07_cmopod/cmopod-KB-Routing.md
tags: [persona-kb-routing, cmopod, qdrant]
---

# cmopod — KB Routing v2.0

Rewritten 24 December 2026. v1.0 pointed this persona at `Marketing-Discipline/Content-Drafts/` and `Brand-Intelligence/`, both dissolved in Wave 3, and at `06_Business-Sales-GTM`, a folder name that never existed.

## Qdrant configuration

**Primary LTM collection:** `quintuple_kb_vault`
**Persona filter:** `persona_routing CONTAINS "cmopod"`
**STM collection:** `stm_cmopod`, 30-day retention (a content cycle)
**Embedding:** nomic-embed-text v1.5 (768d), cosine

## Standing retrieval — always loaded

| Vault path | Why |
|---|---|
| `02_Functions/06_Business-Sales-and-GTM/01_Brand/` | Strategy, message house, narrative lineage |
| `02_Functions/06_Business-Sales-and-GTM/02_Marketing/` | Channel strategy, content operations, platform register, GEO, content standards |
| `02_Functions/06_Business-Sales-and-GTM/06_Assets-and-Copy/` | Copy packs, one-pagers, the six citable pages |
| `00_Vault-System/Review-Register-v1.0.md` | Never publish from a document that is overdue |
| `04_Personas/07_cmopod/` | Own scope, prompt, routing |

## On-demand retrieval

| Vault path | Trigger |
|---|---|
| `02_Functions/06_Business-Sales-and-GTM/03_GTM/` | Any price appearing in copy |
| `02_Functions/03_Engineering-and-Technology/11_Website-Program/` | Website programme state and build handoffs — read only; strategy lives in `06` |
| `01_Canonical/` | Universal context and canonical facts |
| `04_Personas/12_ethicspod/` | Claim clearance before a customer-referencing sentence is drafted |
| `04_Personas/11_designpod/` | Layout execution of an approved specification |

## Restricted — never retrieved

| Vault path | Why |
|---|---|
| `09_Archive/Superseded-Versions/` | Including the June GEO guide and the superseded LinkedIn copy packs |
| Platform credentials or settings | cmopod records state; it never touches an account |
| Any student or customer personal data | Publishing needs none of it |
| `05_Finance*` ledgers | Not a content source |

## Write access

Draft authority across `01_Brand/`, `02_Marketing/`, and `06_Assets-and-Copy/`. **No write** to the pricing register, and **no publication path at all** — an agent may draft, an agent may not publish.

## With Lumi

lumipod reads this table to build the walkthrough order for an incharge. If a document listed here is missing or overdue, she reports it rather than teaching around it.

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
