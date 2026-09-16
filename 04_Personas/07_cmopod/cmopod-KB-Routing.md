---
title: cmopod KB Routing v1.0
type: persona-kb-routing
persona_id: cmopod
function_alignment: Business / Sales / GTM
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[cmopod-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/07_cmopod/cmopod-KB-Routing.md
tags: [persona-kb-routing, cmopod, qdrant, vector-memory]
---

# cmopod — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault
**Persona ID filter:** persona_routing CONTAINS "cmopod"
**STM Collection:** stm_cmopod
**STM Retention:** 30 days (per [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 — content calendar cycle)
**Embedding model:** nomic-embed-text v1.5 (768 dimensions)
**Distance metric:** Cosine similarity

---

## Primary Folders — Standing Retrieval

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full. Specifically [[Canonical-Facts-v2026-05]] (brand and positioning baseline), [[Autonomous-Enterprise]], [[I-equals-MC2]] | Always indexed; highest priority retrieval |
| `02_Functions/06_Business-Sales-GTM/` | Own function; authoritative read-write for Marketing-Discipline sub-folders | Primary function corpus |
| `03_Verticals/01_Distributor-OS/` | Product knowledge for marketing | Required for product marketing |
| `03_Verticals/02_MindFleet-Academy/` | Product knowledge for Academy marketing | Required for Academy marketing |
| `04_Personas/07_cmopod/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "cmopod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start.

---

## Secondary Folders — On-Demand Retrieval

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| `06_Research/01_Market-Intelligence/` | Domain 1 — competitive landscape; brand intelligence and category creation modes | Triggered monthly + on competitive flag |
| `06_Research/05_Edu-OS-Reconnaissance/` | Academy competitor intelligence | Triggered by Academy marketing planning |
| `04_Personas/06_salespod/` | Pipeline data, proof asset requirements, objection patterns | Triggered by salespod content requests |
| `02_Functions/05_Finance-and-Capital-Operations/` | Pricing parameters — cmopod never deviates from locked pricing in any marketing material | Triggered by any pricing-bearing content |
| `05_People/` | Team profiles for culture content (public-consent only; no salary, performance, or private information) | Triggered by culture content planning |

> **Qdrant implementation:** Secondary folder chunks are retrieved only when the active operating mode or commission matches the trigger condition. Apply filter `persona_routing CONTAINS "cmopod"` PLUS a `source_path` prefix filter for the specific folder.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by cmopod through Qdrant:

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP, Founder-only
- `05_People/*/Compensation/` — no access
- `05_People/*/Performance/` — individual performance records; not accessible for culture content
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP; no access for cmopod
- Any folder with `classification: Closed IP` without explicit access grant for cmopod

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. cmopod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `02_Functions/06_Business-Sales-GTM/Marketing-Discipline/` | All marketing sub-folders — Content-Drafts, Content-Calendar, Brand-Intelligence, Proof-Asset-Library, Messaging-Frameworks | Standing write authority across marketing function |
| `04_Personas/07_cmopod/` | Own charter amendments (Tier 2 — Founder (interim) + Founder approval) | Self-amendments only |

> **Qdrant indexing on write:** When cmopod commits a document to a folder within its write access, ctopod's indexing pipeline indexes the new document into `quintuple_kb_vault` within 48 hours of commit. The document's `persona_routing` frontmatter field determines which personas can retrieve it.

---

## Implementation Notes for ctopod

1. **Co-located deployment with salespod:** cmopod and salespod both run on the Founder (interim)'s M5/M4 MBP. The standard operating pattern is sequential (the Founder (interim) uses one persona at a time, switching modes through his day) — concurrent inference is not required for v1.0. Implement model load/unload to handle the persona switch cleanly. If concurrent inference is ever required, evaluate Llama-3.1-8B-Instruct for one of the two personas to reduce VRAM contention.

2. **Customer-consent gate at write layer:** Customer-referencing content drafts must pass a consent check before being committed to the Proof-Asset-Library. Implementation: cmopod's `commit_customer_content` tool checks for a legalpod-issued consent confirmation entry in `02_Functions/08_Legal-and-Governance/Customer-Consent-Register/` before allowing commit. Refusal triggers escalation.

3. **Pricing reference validation:** Marketing materials that include pricing must validate against cfopod's locked pricing reference. Implementation: any draft containing a numeric pricing reference triggers a cfopod-pricing-validation tool call before commit; mismatches block the commit and escalate.

4. **External publication is human-only:** cmopod has no publication tool. Drafts are produced and committed to the vault; humans (Founder (interim) or AG depending on content category) copy and publish externally. The architectural absence of a publication tool is the technical implementation of the "cmopod never publishes content" constraint.

5. **Hardware target note:** cmopod is deployed on M5/M4 MacBook Pro (the Founder (interim)'s device). Use the MBP-local Qdrant endpoint, not the Mac Mini Pro server endpoint. Qwen2.5-14B-Instruct (Q4_K_M, MLX runtime) is the target model per [[cmopod-Scope-v1.0]] §7.

6. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for cmopod that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[cmopod-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements.
