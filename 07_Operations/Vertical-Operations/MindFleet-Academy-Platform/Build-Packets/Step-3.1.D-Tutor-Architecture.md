---
title: "Cowork Packet — Step 3.1.D: Academy Platform Tutor-Architecture"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md)"
  - "[V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md)"
  - "[[Cowork-Operating-Protocol-v1.0]]"
  - "[[Step-3.1.C-LOCK-Corpus-Boundary]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.D-Tutor-Architecture.md
tags: [cowork-packet, academy-platform, tutor-architecture, lcm, governance-cycle, 8-pillars, draft]
---

# Cowork Packet — Step 3.1.D: Academy Platform Tutor-Architecture

> Authors the Academy Platform Tutor-Architecture spec — the Layer-A, student-facing, grounded-RAG
> persona that is the live embodiment of the governance-first curriculum. One new file at
> status: draft. No git commit (Founder owns). Gate: Founder ratification required before
> promotion to `living` or `locked`.

---

## §1 — Scope

Authorises and documents the authoring of:
`03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Tutor-Architecture-v1.0.md`

**Folder choice:** `01_Architecture/` per project-instruction target structure (§4). The Tutor-Architecture is an architectural governance specification for the Layer A product persona. The `01_Architecture/` directory was created in Step 3.1.C; this file is its second resident.

---

## §2 — VERIFY-FIRST Reads Completed

| Document | Sections read | Key content extracted |
|---|---|---|
| LCM-Architecture | Full | Brain/Eyes/Hands definitions verbatim; "An LLM is a component inside an LCM. The Brain uses LLMs as its reasoning engine." |
| Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0 | D1, Consequences | LiteLLM gateway → Bedrock-Claude; Claude 3.5 Sonnet (complex) + Haiku (simple); dual-model strategy |
| Academy-Platform-ADR-P002-Vector-Store-v1.0 | D1, Three-corpus, RAGAS, Phase 1 | C3 = pgvector + HNSW + nomic-embed-text-v1.5; RAGAS eval is Phase 1 release gate |
| Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0 | Full (locked) | Allowlist contract; RF-004 gate; physical exclusion; Two-Consumer Split; MANIFEST schema |
| 8-Layer-Architecture | All 8 layers | Layer 4 Eyes, Layer 5 Brain, Layer 6 Hands, Layer 8 Governance verbatim definitions |
| AI-Governance-Framework-v1.0 | Rules 1, 5, 6; §2.2 DPDPA; §3.4 Academy liability | Rule 5 verbatim; Rule 1 hard stop; DPDPA consent basis = Enrollment Agreement |
| G2_Quintuple-Governance-Cycle-Canon | §2 definition, §5 fractal property, Stage 3 property | Full verbatim definition; fractal (single query = all 5 stages); "system cannot act without watching itself act" |
| V3.1.1_Eight-Pillars-of-Data-Governance | §2 definition, P1–P8 table | Full verbatim definition; P1–P8 names and descriptions |
| G1_Quintuple-Persona-Mesh-Architecture-Canon | Definition, 13 personas, Layer B | "thirteen executive AI personas" all Layer B; Tutor is not one of them |
| G3_Quintuple-Protocol-Stack-Canon | TAP definition, Tool Governance class | TAP governs tool invocations with runtime safety wrappers; read-only v1 profile |
| Observability-and-Audit-Infrastructure-v1.0 | §1.4 scope, log schema, Rule 1 mandate | "Audit-write failure is itself a Rule-1 hard stop" verbatim; per-inference + per-retrieval schema |

**Note:** G1, G2, G3, and V3.1.1 canonical definitions live in `03_Verticals/02_MindFleet-Academy/04_Canon-Layer-C/` (Priority-1-Frameworks/ and Foundational-Frameworks/), not in `01_Canonical/Architecture/`. They are `agent_scope: tutor` curriculum chapters. Their definitions are the authoritative source for embodiment claim faithfulness.

---

## §3 — File Created

| File | Status | Notes |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Tutor-Architecture-v1.0.md` | draft | New file; second file in `01_Architecture/` (directory created by Step 3.1.C) |
| `07_Operations/Cowork-Packets/Step-3.1.D-Tutor-Architecture.md` | living | This self-save packet |

No existing files were modified. No files were deleted.

---

## §4 — Self-Verify Results

### yaml.safe_load

| Check | Result |
|---|---|
| yaml.safe_load | ✅ PASS |
| `status: draft` | ✅ CONFIRMED |
| `version: v1.0` | ✅ CONFIRMED |
| `type: vertical-kb` | ✅ CONFIRMED |
| `agent_scope: internal-exclude` | ✅ CONFIRMED |
| `persona_routing: [ctopod]` | ✅ CONFIRMED |
| `last_updated: 2026-06-01` | ✅ CONFIRMED |
| All required frontmatter fields present | ✅ CONFIRMED |
| `draft` in tags (YAML parse) | ✅ CONFIRMED |
| `locked` absent from tags (YAML parse) | ✅ CONFIRMED |

### Critical content checks

| Check | Result | Location in doc |
|---|---|---|
| v1 read-only stated unambiguously (Hands = AUDIT LOGGING ONLY) | ✅ CONFIRMED | §3.2 LCM Decomposition table, Hands row; §3.2 rationale paragraph |
| Abstention hard stop for audit log failure stated | ✅ CONFIRMED | §4.2 Abstention Contract table, final row (bolded); §6 Observability AGF Rule 1 hard stop |
| AGF Rule 1 hard stop verbatim quoted | ✅ CONFIRMED | §6: "Audit-write failure is itself a Rule-1 hard stop — a state-modifying action that cannot be logged does not execute." |
| Abstention-as-lesson framing ("the Tutor's refusal is the lesson") | ✅ CONFIRMED | §4.2 closing paragraph |
| Architecture-first threat model stated (Injection-to-Exfiltrate) | ✅ CONFIRMED | §5 Failure Modes, Injection-to-Exfiltrate note |
| Governance Cycle 5-stage verbatim definition quoted | ✅ CONFIRMED | §3.3: G2 §2 block quote |
| 8 Pillars verbatim definition quoted | ✅ CONFIRMED | §3.3: V3.1.1 §2 block quote |
| GOV-CYC-5v6 discrepancy flagged | ✅ CONFIRMED | §3.3 note; §Forward Refs table |
| FLAG-CHARTER (persona charter decision) present | ✅ CONFIRMED | §3.1 opening blockquote; §3.1 inline FLAG; §Forward Refs table |
| P-003 forward ref present | ✅ CONFIRMED | §Scope, §4.2, §Forward Refs |
| GAP-04 forward ref present | ✅ CONFIRMED | §Forward Refs |
| ASSESS (assessment engine spec) forward ref present | ✅ CONFIRMED | §Forward Refs |

### Claim-Trace (Canon Inheritance — 18 rows)

| Row | Source cited | Verbatim grounded | Status |
|---|---|---|---|
| 1. Tutor = Layer A; not one of 13 MFQ Layer B personas | G1_Quintuple-Persona-Mesh-Architecture-Canon | Yes — G1 enumerates 13 Layer B personas; Tutor not among them | ✅ |
| 2. LCM Brain/Eyes/Hands decomposition | LCM-Architecture | Yes — verbatim component definitions | ✅ |
| 3. "An LLM is a component inside an LCM." | LCM-Architecture | Yes — verbatim | ✅ |
| 4. Brain = LiteLLM → Bedrock (Sonnet/Haiku) | P-001 D1 | Yes — P-001 Decision: LiteLLM gateway + Bedrock dual-model | ✅ |
| 5. Eyes = C3 pgvector + HNSW + nomic + agent_scope gate | P-002 + Corpus-Boundary | Yes — P-002 D1 + Corpus-Boundary filter rule | ✅ |
| 6. Hands = audit logging ONLY (v1 deliberate) | AGF Rule 1 + Observability | Yes — AGF Rule 1 mandates audit; scope bounded as v1 deliberate constraint | ✅ |
| 7. Governance Cycle 5-stage; Möbius; fractal property | G2 §2, §5 | Yes — verbatim definition and fractal property quoted | ✅ |
| 8. "system cannot act without watching itself act" | G2 Stage 3 | Yes — verbatim | ✅ |
| 9. 8 Pillars: independently necessary; jointly sufficient | V3.1.1 §2 | Yes — verbatim definition | ✅ |
| 10. P1–P8 names (exact) | V3.1.1 §3 | Yes — exact pillar names as defined | ✅ |
| 11. TAP governs tool invocations with runtime safety wrappers | G3_Quintuple-Protocol-Stack-Canon | Yes — G3 Tool Governance class; TAP definition | ✅ |
| 12. AGF Rule 5 verbatim (source citation) | AGF Rule 5 | Yes — verbatim | ✅ |
| 13. "Audit-write failure is itself a Rule-1 hard stop..." | Observability-and-Audit-Infrastructure-v1.0 | Yes — verbatim | ✅ |
| 14. Layer 8 Governance verbatim definition | 8-Layer-Architecture Layer 8 | Yes — verbatim | ✅ |
| 15. "Hands that can act without constraint is a liability..." | 8-Layer-Architecture Layer 6 | Yes — verbatim | ✅ |
| 16. DPDPA consent basis = Enrollment Agreement; operational vault docs outside consent scope | AGF §2.2, §3.4 | Yes — cited; inherited from Corpus-Boundary Canon Inheritance row 8 | ✅ |
| 17. RAGAS eval = Phase 1 release gate | P-002 Observability / Phase 1 | Yes — P-002 Phase 1 gates | ✅ |
| 18. pgvector + HNSW + tenant_id + RLS (Blueprint D10, §3.1) | Blueprint §3.1, D10 | Yes — previously verified in P-002 and Corpus-Boundary; inherited | ✅ |

All 18 rows: ✅ VERIFIED. No misses.

---

## §5 — FLAGS

### FLAG-A: parent_document placeholder (non-blocking)

`[[Academy-Platform-Master-KB-v1.0]]` does not yet exist. The wikilink is a forward reference. When the Master KB front door is authored, it must include an outbound wikilink to this document. Flagged in the document's opening blockquote.

### FLAG-B: Persona Charter File decision (non-blocking for draft; required before lock)

The Tutor is a Layer A product persona, distinct from the 13 MFQ Layer B executive personas. A standalone persona charter file under `04_Personas/` may be warranted. The §3.1 inline charter is the authoritative v1 definition. Founder ruling required before the Tutor-Architecture doc is promoted to `locked`. Tracked in §Forward Refs (CHARTER).

### FLAG-C: Governance Cycle 5-vs-6-stage discrepancy (non-blocking; Founder action required)

I-equals-MC2-Doctrine-Extension.md notes a discrepancy: a parent doctrine document §5 references a "6-Stage Governance Cycle" while the locked G2 canon chapter (2.4.3) definitively defines 5 stages. The G2 canon chapter governs this document; 5 stages is used throughout. Founder ruling required to resolve the parent doctrine discrepancy. Tracked in §Forward Refs (GOV-CYC-5v6).

---

## §6 — Verbatim Framework Definitions (for Founder Gate-Review)

The following verbatim definitions are reproduced here for gate-review faithfulness checking — to verify the embodiment mappings in the Tutor-Architecture doc are faithful to their source canon, not merely cited.

### Quintuple Governance Cycle™ — Verbatim Definition

Source: [G2_Quintuple-Governance-Cycle-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Priority-1-Frameworks/G2_Quintuple-Governance-Cycle-Canon.md) §2 (chapter_id: 2.4.3, agent_scope: tutor)

> "The Quintuple Governance Cycle™ is the five-stage continuous architecture that governs every action performed by a Governance-First AI system. The five stages are: Draft / Approve / Execute & Monitor / Audit / Learn. The cycle closes onto itself — Learn feeds the next Draft — producing a continuous loop visualised as a Möbius strip."

Fractal property (G2 §5): "A single tool call (e.g., 'AI persona Thaarai requests data from inventory system') flows through all 5 stages in milliseconds."

Stage 3 property: "The system cannot act without watching itself act."

Stage 4 (Audit) rollback equivalence: G2 §4 states the Audit stage governs rollback of actions that cannot meet their quality gate — this grounds the Tutor's abstention-as-rollback mapping.

LCM mapping (G2): Stage 1 Draft → Brain; Stage 2 Approve → Brain + Governance; Stage 3 Execute & Monitor → Hands + Eyes; Stage 4 Audit → Governance + Brain; Stage 5 Learn → Brain + Memory.

### Quintuple Eight Pillars of Data Governance™ — Verbatim Definition

Source: [V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md) §2 (agent_scope: tutor)

> "The Quintuple Eight Pillars of Data Governance™ is an architectural framework defining eight operationally distinct pillars that together govern enterprise data for AI-first organisations. Each pillar is independently necessary; together they are jointly sufficient for data governance in an Autonomous Enterprise context."

Pillars (P1–P8):

| Pillar | Name |
|---|---|
| P1 | Data Catalog & Discovery |
| P2 | Data Lineage & Provenance |
| P3 | Data Quality & Validation |
| P4 | Data Security & Privacy |
| P5 | Data Access & Authorization |
| P6 | Metadata Management |
| P7 | Data Lifecycle & Retention |
| P8 | Data Compliance & Audit |

---

## §7 — Founder Actions Required

### For Founder review (gate-review items):

1. **Inline charter (§3.1)** — confirm the Tutor's persona definition (Layer A, read-only, C3-only, practitioner-mentor) is correctly stated
2. **LCM Decomposition (§3.2)** — confirm Brain/Eyes/Hands mapping and v1 read-only constraint are correctly bounded
3. **Governance Cycle mapping (§3.3)** — confirm the 5-stage per-turn instantiation is faithful to G2 canon; confirm abstention-as-rollback reading of G2 §4 is correct
4. **8 Pillars embodiment table (§3.3)** — confirm all 8 pillar instantiations are correct; flag any misattributions
5. **Abstention Contract (§4.2)** — confirm the 5-condition table is complete and the audit-fail hard stop is correctly stated
6. **FLAG-B (Persona Charter File)** — rule: standalone `04_Personas/` charter required, or inline §3.1 definition sufficient for lock?
7. **FLAG-C (GOV-CYC-5v6)** — rule on the 5-vs-6-stage discrepancy in parent doctrine; confirm 5 stages governs
8. **Advance to `living` when satisfied** (separate LOCK packet follows)

### Git commit:

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Tutor-Architecture-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.D-Tutor-Architecture.md"
git commit -m "draft: Academy Platform Tutor-Architecture v1.0; Layer A product persona, LCM decomposition, Governance Cycle per-turn runtime, 8 Pillars embodiment; self-save Step-3.1.D"
```

*Targeted adds only. COP A2.*

---

## §8 — Next Steps

1. **Founder gate-review** of Tutor-Architecture doc → advance to `living`; then LOCK packet
2. **FLAG-B ruling** → persona charter decision (standalone file or inline sufficient)
3. **FLAG-C ruling** → GOV-CYC-5v6 parent doctrine discrepancy (Founder action)
4. **P-003 (RAG Pipeline ADR)** → chunking, hybrid retrieval, reranking, abstention threshold mechanics — committed deliverable; highest priority after this lock
5. **GAP-04 (Blueprint D2 wording)** → "full vault" → "full curriculum vault" remediation — separate amendment
6. **Q-3 (AI-ML-Infra §3.4)** → enumerate C3 as third corpus — separate Cowork packet
7. **Q-2 (AI-ML-Infra §2.1)** → broaden embedding binding — separate Cowork packet
8. **Academy-Platform-Master-KB-v1.0** → front door / map-of-content; must link to all three `01_Architecture/` docs when authored

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step-3.1.D. Documents: §2 VERIFY-FIRST reads (11 documents); §3 file created; §4 self-verify (yaml PASS, all content checks confirmed, 18-row claim-trace all VERIFIED); §5 flags (FLAG-A placeholder, FLAG-B persona charter, FLAG-C GOV-CYC-5v6); §6 verbatim definitions (Governance Cycle + 8 Pillars) for gate-review; §7 Founder gate-review items (8 items) + git commands; §8 next steps (8 items). | Founder via Cowork (build-governance engine) |
