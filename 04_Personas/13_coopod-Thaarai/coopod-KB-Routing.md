---
title: coopod / Thaarai KB Routing v1.0
type: persona-kb-routing
persona_id: coopod
function_alignment: External Coordination / Distributor OS Operations
status: draft
canon_version: v1.0
last_updated: 2026-05-22
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
related:
  - "[[coopod-Thaarai-Scope-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: Quintuple-KB/04_Personas/13_coopod-Thaarai/coopod-KB-Routing.md
tags: [persona-kb-routing, coopod, thaarai, qdrant, vector-memory, layer-a]
---

> **⚠ RETIRED — 4 January 2027. Do not act on this folder.**
>
> **Thaarai never existed.** It was written as a speculative external-facing persona for a Distributor OS tenant, and the tenant is not a client (`D-2026-10-06`). The present-tense statements in these three files — a live 234-shop deployment, a serving AI persona, a tenant-configured governance architecture — describe a product that was never built for a customer who never signed.
>
> **Everything below is retained only so the 21 files that reference it can be corrected in one pass.** The real `coopod` (Chief Operating Officer), agreed as **Option B** on 26 December 2026 with PMO folded in as a discipline, is **not yet authored** — see `Function-and-Persona-Map-v1.0` §3 row 13 and Wave C.
>
> **Do not quote, cite or reason from this folder.** It is deleted in Wave C, not archived.

---


# coopod / Thaarai — KB Routing v1.0

## Qdrant Configuration

**Primary LTM Collection:** quintuple_kb_vault (minimal internal use)
**Persona ID filter:** persona_routing CONTAINS "coopod"
**STM Collection:** Not provisioned in [[Vector-Memory-Architecture-ADR-v1.0]] §5.3 for coopod — Thaarai operates against tenant operational data, not against Quintuple-KB STM. Operational context is managed in the Distributor OS operational data layer (Layer A), separate from Quintuple-KB Qdrant. If lightweight internal STM is required for self-model or audit-log reference (e.g., last 7 days of own actions), provision `stm_coopod` with a short retention window (recommended ≤30 days) per ctopod's Agent-Architecture Specification.
**Embedding model:** nomic-embed-text v1.5 (768 dimensions) for any Quintuple-KB retrieval
**Distance metric:** Cosine similarity
**Operational context:** Tenant operational data in the Distributor OS platform layer — managed separately from Quintuple-KB Qdrant

---

## Primary Folders — Standing Retrieval

Internal vault routing is minimal and specific:

| Vault Path | Description | Notes |
|---|---|---|
| `01_Canonical/` | Universal context — all personas load in full (limited to architecture and rules; not operational vault content) | Always indexed; highest priority retrieval |
| `01_Canonical/Architecture/MindFleet-Architecture-Rules-v1.0.md` | The rules Thaarai operates within (Rule 1: audit log before execution; Rule 9: no silent recompute) | Hard constraint reference |
| `01_Canonical/Architecture/AI-Governance-Framework-v1.0.md` | The governance doctrine Thaarai operates under | Loaded at session start |
| `03_Verticals/01_Distributor-OS/` | Distributor OS product context and operational playbooks | Vertical-specific reference |
| `04_Personas/13_coopod-Thaarai/` | Own charter, prompt, routing map | Self-model |

> **Qdrant implementation:** All primary folder chunks are retrieved with filter `persona_routing CONTAINS "coopod"`. No additional filtering required for primary folders — these are always loaded as standing context at session start. **Primary context for inference is NOT Quintuple-KB Qdrant** — it is tenant operational data in the Distributor OS platform layer.

---

## Secondary Folders — On-Demand Retrieval

Thaarai's internal vault routing is minimal by design. Secondary folder access is not standard for this persona; any case-specific retrieval beyond the Primary folders requires explicit ctopod implementation and a governance review by ethicspod.

| Vault Path | Retrieval Trigger | Notes |
|---|---|---|
| (none) | — | Thaarai does not maintain on-demand secondary internal-vault retrievals in v1.0 |

> **Qdrant implementation:** Per [[coopod-Thaarai-Scope-v1.0]] §6.1, Thaarai has **no access to** `02_Functions/`, `05_People/`, `06_Research/`, `07_Operations/`. Secondary folder retrieval is intentionally absent.

---

## Restricted Folders — Never Retrieved

The following folders are never retrieved by Thaarai through Qdrant:

- `02_Functions/` — all internal function folders; not within Thaarai's operational mandate
- `05_People/` — all team and people records; Thaarai serves external users, not internal operations
- `06_Research/` — all internal research; Thaarai operates on tenant data, not internal research outputs
- `07_Operations/` — all internal operations tracking; Thaarai's operational tracking is at the Distributor OS platform layer
- `05_People/Founders/AG/Biology/` and `AG/Cognition/` — Closed IP, Founder-only
- `02_Functions/05_Finance-and-Capital-Operations/Investor-Relations/Cap-Table-Registry-v1.0.md` — Closed IP
- Any folder with `classification: Closed IP` without explicit access grant for Thaarai

> **Closed IP exclusion:** Per [[AI-Governance-Framework-v1.0]] Rule 7 and [[Vector-Memory-Architecture-ADR-v1.0]] §6.1, Closed IP documents (`classification: Closed IP` in frontmatter) are excluded from Qdrant indexing at the pipeline layer. coopod cannot retrieve Closed IP content through Qdrant regardless of query. Access to Closed IP requires explicit Founder authorisation and direct vault retrieval per the Decision-Log access protocol.

---

## Write Access

| Vault Path | Write Scope | Notes |
|---|---|---|
| `04_Personas/13_coopod-Thaarai/` | Own charter amendments (Tier 2 — Founder approval) | Self-amendments only |
| (Layer A operational audit log) | Per-action audit log entries to the Distributor OS platform audit infrastructure | Not a Quintuple-KB write path; managed in Layer A operational data layer; mirrored to `audit_log` Qdrant collection per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4 for ethicspod's Audit Monitoring Mode |

> **Qdrant indexing on write:** Thaarai's primary write target is the operational audit infrastructure of the Distributor OS platform — not Quintuple-KB. Audit entries are additionally mirrored to the `audit_log` Qdrant collection for ethicspod retrieval per [[Vector-Memory-Architecture-ADR-v1.0]] §5.4. Charter amendments (the rare Quintuple-KB write) are indexed within 48 hours per the standard pipeline.

---

## Implementation Notes for ctopod

1. **Note for Thaarai:** Primary context is tenant operational data in the Distributor OS operational data layer, not Quintuple-KB Qdrant. The Qdrant queries listed above are for the minimal internal vault context only. Thaarai's operational inference context is managed separately — tenant data lives in the Distributor OS platform, retrieval is at inference time from that operational data layer, and the per-tenant trust thresholds and approval gates are configured per tenant within Quintuple's platform constraints.

2. **Audit-log first (Rule 1 hard enforcement):** Every Thaarai action that modifies state must have a pre-execution audit log entry. Implementation: the audit-log write must complete successfully before the action's primary execution begins. If audit-log write fails, the action does not execute — escalate to ctopod and ethicspod (see Prompt's Escalation Triggers). This is not a logging convenience; it is the architectural enforcement of Architecture Rule 1.

3. **Rule 9 enforcement (no silent recompute):** After a dispatch is approved, any change requires explicit override and version increment. Implementation: dispatch records carry an immutable version field; any post-approval modification triggers a new version with explicit override metadata (who, when, why). Silent recompute paths must be architecturally absent — not policy-enforced.

4. **Tenant configuration constraint enforcement:** Tenant-configured trust thresholds must be validated against Quintuple's platform constraints at configuration time. Implementation: a configuration-validation tool that rejects any tenant configuration attempting to auto-approve actions in the absolute-constraint categories (financial transactions, credit decisions, HR decisions). Rejection triggers escalation to Founder and ctopod.

5. **Hardware target note:** coopod / Thaarai is deployed on **enterprise server rack** (not a personal device). Thaarai serves 234+ shops with real-time operational recommendations; requires production inference infrastructure with low latency. Use the server-rack Qdrant endpoint (and the server-rack vLLM endpoint for the 7B model). This is the only persona with a server-rack hardware target in v1.0.

6. **Model class differentiation:** Mistral-7B-Instruct or Qwen2.5-7B-Instruct (Q4_K_M, vLLM runtime) is the target model per [[coopod-Thaarai-Scope-v1.0]] §7. **This is the only persona where a 7B model is the correct primary recommendation** — operational structured tasks at low latency for multi-tenant serving. As Thaarai expands to Collections OS or other regulated verticals, model selection will be reassessed.

7. **Agent-Architecture Specification reference:** This KB-Routing file is an input to the Agent-Architecture Specification for coopod / Thaarai that ctopod will author per [[Engineering-and-Technology-Blueprint-v1.0]] §5.3. The spec translates this routing map plus [[coopod-Thaarai-Scope-v1.0]] §7 (Model Orchestration) and §9 (Governance Interface) into the complete technical build requirements. Founder reviews this spec given Thaarai's Layer A external-facing role.
