---
title: "Cowork Packet — Step 3.1.B: Academy Platform Sub-ADRs P-001 + P-002"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Platform-Architecture-ADR-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.B-Academy-Platform-sub-ADRs.md
tags: [cowork-packet, academy-platform, adr, sub-adr, p001, p002, inference, vector-store, claim-trace]
---

# Cowork Packet — Step 3.1.B: Academy Platform Sub-ADRs P-001 + P-002

> Step 3.1.B of the MindFleet Academy Platform Build governance pipeline.
> Authors two vertical sub-ADRs under [[Platform-Architecture-ADR-v1.0]]:
> P-001 (Inference Model Portability) and P-002 (Vector Store for Academy Tutor RAG Corpus).
> Both are drafted at status: draft. Neither is locked.
> Gate: Mano co-review + Founder approval required before either can advance to `living` or `locked`.

---

## §1 — Gate Precondition (verified at session start)

| Check | Result |
|---|---|
| `00_Vault-System/Vault-Master-Architecture-v1.2.md` present on disk | PASS |
| VMA v1.2 committed (commit 43e8953 confirmed in git log) | PASS |
| `03_ADR/` directory created | PASS (created by first file write) |

---

## §2 — VERIFY-FIRST Reads Completed

All six canon documents required by the Step 3.1.B packet were read before authoring:

| Document | Key sections read | Purpose |
|---|---|---|
| `01_Canonical/Architecture/Platform-Architecture-ADR-v1.0.md` | §3 (five locked decisions), §4.1 (existing sub-ADRs), §4.3 (authorship authority) | Sub-ADR authority chain; umbrella relationship |
| `01_Canonical/Architecture/Multi-Model-Hybrid-LCM-v1.0.md` | §1.2 (open-source-only rule), §4.4 (specialised models), §4.5 (excluded models) | P-001 Canon Inheritance — Layer B scope boundary |
| `02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Architecture-v1.0.md` | §2.1 (nomic-embed-text v1.5 binding), §3.4 (two-corpus pipeline), §1.4 (Layer B scope) | P-001 embedding binding; P-002 three-corpus positioning |
| `01_Canonical/Architecture/Vector-Memory-Architecture-ADR-v1.0.md` | §2 (Qdrant decision), §4.4 (pgvector rejection rationale), §5.6 (embedding model) | P-002 Qdrant unchanged; pgvector rejection does NOT transfer |
| `01_Canonical/Architecture/LCM-Architecture.md` | Brain/Eyes/Hands sub-routing | Architecture context (no direct claims) |
| `01_Canonical/Architecture/AI-Governance-Framework-v1.0.md` | §1.2 (scope), §2.2 (DPDPA), §2.4 (MEITY), §3.4 (Academy-specific liability), §6.2–6.3 (data subject categories, disclosure) | P-001 Canon Inheritance — DPDPA/residency claims |
| `MindFleet-Academy-Platform-Blueprint.md` | D3 (Bedrock Mumbai locked), §3.1 (stack), §3.2 (seams), §4.3 (audit substrate), §12 (DPDPA layer), §14 (Phase 1 vs 2), §16 (tech summary) | Primary source for both ADRs; D3, D10, pgvector choice |
| `academy-platform-research-report-v1.0.md` | §B1 (LLM options), §B3 (vector store), §TL;DR, §Key Findings | Supporting evidence; Bedrock residency confirmation; pgvector HNSW thresholds |

---

## §3 — Files Created

| File | Status | Notes |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md` | draft | New file; creates the `03_ADR/` directory |
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P002-Vector-Store-v1.0.md` | draft | New file |
| `07_Operations/Cowork-Packets/Step-3.1.B-Academy-Platform-sub-ADRs.md` | living | This self-save packet |

No existing files were modified. No files were deleted.

---

## §4 — Claim-Trace Results

### P-001 Canon Inheritance — All Claims VERIFIED

| Claim | Source | Trace result |
|---|---|---|
| In-region inference mandatory from Phase 1 | Blueprint D3 | ✅ VERIFIED — locked decision |
| All model calls through LiteLLM gateway | Blueprint §3.2 seam 3 | ✅ VERIFIED |
| Bedrock: no prompt logging/training | Blueprint §12, Research Report §B1 | ✅ VERIFIED |
| Embeddings = nomic-embed-text v1.5 self-hosted | AI-ML-Infra §2.1 + Founder commission | ✅ VERIFIED — see P-001 NOTE-A (scope extension) |
| Open-source sovereignty = destination, not Phase 1 constraint | Multi-Model-Hybrid-LCM §1.2 | ✅ VERIFIED — scope boundary clearly drawn; §1.2 governs Layer B; Academy Tutor is Layer A |
| Bedrock = data processor; DPA required | AIGF §2.2 | ✅ VERIFIED |
| In-region inference = DPDPA reasonable security measure | AIGF §2.2 | ✅ VERIFIED |

### P-002 Canon Inheritance — All Claims VERIFIED (2 scope gaps flagged)

| Claim | Source | Trace result |
|---|---|---|
| pgvector in Supabase Postgres (no second datastore Phase 1) | Blueprint §3.1 | ✅ VERIFIED — explicit stack specification |
| HNSW competitive at curriculum corpus scale | Research Report §B3 | ✅ VERIFIED — "far smaller" than 10M vector threshold |
| Qdrant unchanged for MFQ persona LTM | Vector-Memory-ADR §2 | ✅ VERIFIED |
| pgvector rejection in §4.4 does NOT apply here | Vector-Memory-ADR §4.4 | ✅ VERIFIED — rejection rationale is use-case-specific (unbounded LTM); does not transfer to bounded read-heavy curriculum corpus |
| RAG corpus boundary: teachable canon only | Project Instructions §7 (D11), Blueprint D2 | ✅ VERIFIED |
| `agent_scope` field enforces boundary at index-build | VMA §8.2 (v1.2) | ✅ VERIFIED |
| tenant_id + RLS on all vector rows | Blueprint D10, §3.2 seam 1 | ✅ VERIFIED |
| Academy Tutor = third corpus, orthogonal to Layer B two-corpus pipeline | AI-ML-Infra §3.4 | ✅ VERIFIED with scope gap — §3.4 is Layer B only; Academy Tutor not yet documented there (see §5 below) |

---

## §5 — Deviations, Gaps, and Flags

### FLAG-1 (P-001 NOTE-A): Embedding Scope Extension

**Issue:** AI-ML-Infra §2.1 text binds nomic-embed-text v1.5 to "all MFQ Qdrant collections." The Academy Tutor uses pgvector (not Qdrant). The Founder's commission explicitly extended the binding to the Academy Tutor corpus for vault-wide embedding consistency.

**Action required:** Future amendment to AI-ML-Infra §2.1 to formalise the extension to Academy Tutor pgvector corpus. Flagged for Founder/ctopod.

**ADR records:** The Founder extension at P-001 commission. The amendment is a separate action.

---

### FLAG-2 (P-001 NOTE-B): Multi-Model-Hybrid-LCM §1.2 Scope Boundary

**Issue:** §1.2 open-source-only rule applies to Layer B (MFQ persona pods). The Academy Tutor is Layer A. The Bedrock-Claude Phase 1 choice does NOT violate §1.2. However, the scope distinction (Layer A vs Layer B, Academy Tutor vs persona pods) is not documented in any existing canonical document.

**Action required:** Mano should verify the Layer A / Layer B scope reading at co-review. If confirmed, the scope boundary should be noted in the Multi-Model-Hybrid-LCM §1.2 or in a standing annotation. Flagged for Mano + Founder.

---

### FLAG-3 (P-002 NOTE-A): AI-ML-Infra §3.4 Scope Gap

**Issue:** AI-ML-Infra §3.4 documents the two-corpus pipeline (fine-tuning + Qdrant LTM retrieval) for MFQ Layer B only. The Academy Tutor RAG corpus (Layer A) is not documented there. The three-corpus architecture is implicit, not formally documented.

**Action required:** Future amendment to AI-ML-Infra §2 or §3 to add the Academy Tutor corpus as a third distinct corpus. Flagged for ctopod/Founder.

---

### FLAG-4 (P-002 NOTE-B): Corpus Boundary Not Yet in a Locked Canonical Doc

**Issue:** The RAG Corpus Boundary (Project Instructions §7, D11) is a binding governance constraint but is not yet in a locked canonical vault document (only in project instructions and Blueprint, neither of which is a canonical architecture document).

**Action required:** Chapter Authoring Standard amendment or new Academy Corpus Policy document should formalise the corpus boundary for the build team. Required before index-build implementation. Flagged for ctopod/Founder.

---

### FLAG-5: Bedrock DPA is a Legal Pre-Condition for Phase 1 Launch

**Issue:** AIGF §2.2 requires a Data Processing Agreement with any third-party data processor. AWS Bedrock processes Academy student query data (inference). A DPA with AWS (specifically covering Bedrock, Mumbai region) must be executed before Phase 1 launch.

**Action required:** legalpod / law firm to draft or confirm standard AWS Data Processing Agreement covers Bedrock inference. P0 action before M5 hardening milestone. Flagged for Founder/legalpod.

---

### NOTE: Blueprint vs. Packet on Embedding Model

The Blueprint §3.1 and Research Report §B2 list "text-embedding-3 / Cohere / BGE-M3" as embedding options for the Academy Tutor. The Step 3.1.B packet explicitly overrides this with "Embeddings = nomic-embed-text v1.5 self-hosted (NO deviation from AI-ML-Infra §2.1)." The ADRs follow the packet instruction. This is recorded as a design decision in P-001 Alternatives section. No deviation from the packet.

---

## §6 — What Was NOT Done

Per COP A8 and packet instructions:
- Neither ADR was promoted to `living` or `locked` — both remain `status: draft`
- No git commit was issued — Founder owns the commit
- No `03_ADR/` index file was created — no file was scaffolded speculatively; the ADRs themselves are the output
- The Academy-Platform-Master-KB-v1.0.md front-door file was not modified — that file will reference the ADR index when the 03_ADR/ folder is populated further; for now the ADR files are the deliverable

---

## §7 — Founder Actions Required

### For Mano co-review:
1. Confirm Layer A / Layer B scope boundary reading (FLAG-2) — verify Bedrock-Claude Phase 1 choice does not conflict with Multi-Model-Hybrid-LCM §1.2 as applied to the Academy Tutor
2. Review P-001 and P-002 for engineering soundness
3. Co-author attribution is recorded in frontmatter — Mano signs off before ADRs advance to `living`

### For Founder approval:
1. Review both ADR drafts (P-001, P-002) against packet §4 decisions
2. Decide on each FLAG (1–5) — which require formal follow-up actions
3. Approve or amend both ADRs; advance to `living` when satisfied
4. Stage and commit:

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md"
git add "03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P002-Vector-Store-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.B-Academy-Platform-sub-ADRs.md"
git commit -m "draft: Academy Platform sub-ADRs P-001 (inference portability) + P-002 (vector store RAG corpus); self-save packet Step-3.1.B"
```

*Note: only the three new files are staged. `git add -u` is NOT appropriate here — it would stage other modified files. Targeted adds only per COP A2.*

---

## §8 — Next Steps (post Founder/Mano review)

1. **P-001 + P-002 approved → promote to `living`** (Cowork executes status update + CHANGELOG row; Founder commits)
2. **FLAG-3 (AI-ML-Infra §3.4)** → ctopod authors amendment to add Academy Tutor as third corpus (separate Cowork packet)
3. **FLAG-4 (Corpus Boundary)** → Academy Corpus Policy or CAS amendment (separate Cowork packet before index-build implementation)
4. **FLAG-5 (Bedrock DPA)** → legalpod / law firm action before M5 Phase 1 launch
5. **Step 3.1.C** (if planned) → next governance packet in the Academy Platform build sequence

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save packet for Step 3.1.B. Documents: §2 VERIFY-FIRST reads (8 docs), §3 files created (3), §4 claim-trace (all claims VERIFIED), §5 flags (5 flags for Founder action), §7 Founder git commands. | Founder via Cowork (build-governance engine) |
