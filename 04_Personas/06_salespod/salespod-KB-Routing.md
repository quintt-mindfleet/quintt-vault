---
title: salespod KB Routing v2.0
type: persona-kb-routing
persona_id: salespod
function_alignment: Business / Sales / GTM
status: living
canon_version: v2.0
version: v2.0
last_updated: 2026-12-24
review_cycle: 90d
review_owner: salespod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [doc-set-change, price-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[salespod-Scope-v1.0]]"
  - "[[salespod-Prompt-v1.0]]"
  - "[[pipeline-and-forecast-standard-v1.0]]"
vault_path: Quintuple-KB/04_Personas/06_salespod/salespod-KB-Routing.md
tags: [persona-kb-routing, salespod, qdrant]
---

# salespod — KB Routing v2.0

Rewritten 24 December 2026. v1.0 routed this persona to `03_Verticals/02_MindFleet-Academy/College-Partnerships/`, a path that does not exist, and to a `Marketing-Discipline` corpus that was dissolved in Wave 3.

## Qdrant configuration

**Primary LTM collection:** `quintuple_kb_vault`
**Persona filter:** `persona_routing CONTAINS "salespod"`
**STM collection:** `stm_salespod`, 30-day retention (a pipeline cycle)
**Embedding:** nomic-embed-text v1.5 (768d), cosine

## Standing retrieval — always loaded

| Vault path | Why |
|---|---|
| `02_Functions/06_Business-Sales-and-GTM/04_Sales/` | The playbooks, pipeline standard, CRM discipline, QBR pack, enablement kit, MoU outline |
| `02_Functions/06_Business-Sales-and-GTM/03_GTM/pricing-and-packaging-register-v1.0.md` | The only source of a price |
| `02_Functions/06_Business-Sales-and-GTM/00_Function-Overview/` | Charter, lanes, authority tiers, stages |
| `02_Functions/06_Business-Sales-and-GTM/06_Assets-and-Copy/` | One-pagers, outreach copy, enrolment flow |
| `00_Vault-System/Review-Register-v1.0.md` | Check before quoting a price or a date: is the source overdue? |
| `04_Personas/06_salespod/` | Own scope, prompt, routing |

## On-demand retrieval

| Vault path | Trigger |
|---|---|
| `02_Functions/05_Finance-and-Capital-Operations/` | Unit economics or payback during a negotiation |
| `02_Functions/07_Operations-and-PMO/` | Handover mechanics at signature (secondary to the CRM discipline §7) |
| `03_Verticals/02_Academy/` | Programme structure, module counts, delivery hours |
| `03_Verticals/01_Distributor-OS/` | Only if a Distributor OS conversation actually occurs — the lane is parked |
| `04_Personas/07_cmopod/` | Messaging and proof assets when drafting outreach |
| `01_Canonical/` | Universal context |

## Restricted — never retrieved

| Vault path | Why |
|---|---|
| `08_Legal-and-Governance/` | Does not exist yet; instruments route through legalpod and the Founder |
| `09_Archive/` | Superseded material. The College MoU template archived 2026-11-13 must not be reused |
| Any register containing student or personal data | Never in the sales corpus |
| `05_Finance*/` ledgers and bank data | cfopod owns recognition; the register carries only what a deal needs |

## Write access

Authoritative write within `04_Sales/` for: activity records, deal fields, stage events, forecast packs. **No write** to the pricing register, the charter, or any ratified document — propose changes at merge.

## With Lumi

lumipod reads this routing to decide what to teach. If a path in this table stops existing, that is a defect reportable at the next weekly merge, not something to work around.

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
