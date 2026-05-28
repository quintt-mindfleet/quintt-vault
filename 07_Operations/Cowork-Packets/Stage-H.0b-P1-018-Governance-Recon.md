---
packet_id: Stage-H.0b-P1-018-Governance-Recon
type: cowork-packet
stage: H.0b
mode: read-only
authored_by: Chief Architect (Chat)
authorised_by: Anand Ganesan (Founder & MD)
date: 2026-05-28
window_context: Final pre-structure recon for P1-018. Captures embedding rationale + governance + vault-ADR so P1-018 is authored against complete verified upstream.
preceding_packet: Stage-H.0-P1-018-Upstream-Recon
related:
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[Multi-Model-Hybrid-LCM-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Stage-H.0b-P1-018-Governance-Recon.md
tags: [cowork-packet, stage-h-0b, read-only, recon, p1-018-preparation, governance, embedding-decision]
---

# Stage H.0b — Read-Only Recon — P1-018 Governance + Embedding Inputs

## §1 — SCOPE

READ-ONLY. Final pre-structure recon for P1-018. Surface: (a) VMA's embedding rationale (to lock Finding 1), (b) AI-Governance-Framework full content (P1-018 compliance), (c) Vault-Architecture-ADR structure. No mutation of existing files. Recon report + packet self-save only. Register Updates: none — read-only run.

## §2 — FILES READ AND PAVD SUMMARY

| Document | Status | Version | PAVD result |
|---|---|---|---|
| Vector-Memory-Architecture-ADR-v1.0.md — §5.6 embedding rationale | `locked` | v1.0.1 | ✅ PASS — nomic-embed-text v1.5 documented with explicit rationale |
| AI-Governance-Framework-v1.0.md — full file | `living` | v1.0.3 | ✅ PASS — 7 Rules in §5, DPDPA framework in §6, per-persona HITL in §7 |
| Vault-Architecture-ADR-v1.0.md — full file | `locked` | v1.0.1 | ✅ PASS — two-corpus rule in §8.1, five-state lifecycle, vertical model |
| Incremental patch sweep — `01_Canonical/` | — | — | ✅ CLEAN — no new files modified since H.0 |

No blockers. All reads clean.

## §3 — KEY FINDINGS

### 3.1 Embedding Decision RESOLVED

nomic-embed-text v1.5 (768 dimensions, Cosine) is confirmed as the deliberate VMA selection with documented rationale. BGE-M3 in Multi-Model-Hybrid is an unreasoned assertion that contradicts the VMA. P1-018 states nomic-embed-text v1.5 as binding; Multi-Model-Hybrid requires a hygiene patch (v1.0.1) post-P1-018.

### 3.2 New P1-018 Scope Additions from AGF

**AGF Rule 6 (Confidence Level Declaration)** — not in MAR Rules 1-7. Requires a structured confidence field in persona output schema. P1-018 must specify this at the infrastructure level.

**Observability dependency:** AGF Rule 1 enforcement states ctopod implements per [[Observability-and-Audit-Infrastructure-v1.0]] (P1-020). P1-018 must spec the hardware/infrastructure basis; P1-020 implements the application-layer detail. The sequencing dependency is confirmed: P1-018 → P1-020.

**Charter lock gate:** ctopod absolute constraint — "no build without locked charter." P1-018's persona pod deployment runbook must include an explicit Founder approval gate before any persona pod goes to production.

**v1.0 manual → v2.0 automated monitoring:** P1-018's observability sub-section enables the v2.0 automated Rule-violation detection. This is a first-class deliverable.

### 3.3 New P1-018 Scope Additions from Vault-Architecture-ADR

**Two distinct corpus pipelines (ADR §8.1):**
- Fine-tuning corpus: `status ∈ {locked, living}` + doctrine types only + no Closed IP. Excludes decision-logs, project-tracking, meeting-notes.
- Qdrant LTM indexing: `status ∈ {locked, living}` (+ draft where charter permits) + no Closed IP + no generated/patch types. Includes decision-logs.

P1-018 must specify **both pipelines**. Prior docs specified only the Qdrant LTM pipeline. The fine-tuning corpus extraction pipeline is new P1-018 scope confirmed here.

**Retrieval tier ordering:** `(locked, living) > draft > excluded (superseded, archived)`. The Python retrieval function must implement this. VMA's old `locked > draft` is superseded by Vault-Architecture-ADR §8.2.

## §4 — FILES WRITTEN

| File | Type | Lines | Description |
|---|---|---|---|
| `07_Operations/Recon-Reports/Stage-H.0b-P1-018-Governance-Recon-2026-05-28.md` | audit / recon-report | TBC | Embedding decision resolution; AGF §5 seven rules full verbatim + P1-018 implications; DPDPA erasure protocol; HITL matrix; two-corpus rule; retrieval tier model; consolidated P1-018 scope |
| `07_Operations/Cowork-Packets/Stage-H.0b-P1-018-Governance-Recon.md` | cowork-packet | TBC | This packet (self-save) |

## §5 — COMMIT MESSAGE

```
stage-h.0b: governance-recon P1-018 · AGF + Vault-ADR full read · embedding decision locked (nomic-embed-text v1.5) · two-corpus pipeline identified · AGF Rule 6 confidence-level output schema added · P1-020 observability dependency confirmed · packet + recon-report written
```

## §6 — A10 / REGISTER UPDATES

None — read-only recon. No deliverable row status changed. Register v1.0.7 untouched.

## §7 — PEVL HANDOFF

1. AG shares Run Report → 2. Chat validates + ingests → 3. Chat confirms embedding decision (nomic-embed-text v1.5, VMA §5.6 as authoritative) → 4. Chat proposes consolidated hygiene patch plan (Multi-Model-Hybrid §5 embedding correction + Engineering Blueprint §6.2 VMA-status fix) → 5. Chat proposes P1-018 structure against complete verified canon → 6. AG pressure-tests → 7. P1-018 authoring (Stage H).

---
**End of Stage H.0b Packet.**
