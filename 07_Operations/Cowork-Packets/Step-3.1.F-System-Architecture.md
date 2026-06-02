---
title: "Cowork Packet — Step 3.1.F: Academy Platform System Architecture"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.F-System-Architecture.md
tags: [cowork-packet, academy-platform, system-architecture, topology, 8-layer, draft]
---

# Cowork Packet — Step 3.1.F: Academy Platform System Architecture

> Authors `Academy-Platform-System-Architecture-v1.0.md` — the INTEGRATOR topology document.
> Composes the five locked subsystem docs (P-001, P-002, P-003, Corpus-Boundary, Tutor-Architecture)
> into a single platform topology; maps all components to the 8-Layer Architecture canon; places
> unspecified components as forward-referenced spec-pending items. No new inline architectural
> decisions; 8 FLAGS recorded. Status: draft — Founder gate-review required.

---

## §1 — Scope

| Action | Target |
|---|---|
| Create new file: System-Architecture | `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-System-Architecture-v1.0.md` |
| Self-save cowork packet | `07_Operations/Cowork-Packets/Step-3.1.F-System-Architecture.md` (this file) |

No files deleted. No files edited (all subsystem source docs are locked; this is a new integrator doc).

---

## §2 — VERIFY-FIRST Reads (Pre-Authoring)

All eight sources read fresh before authoring.

| Source | Key finding used in System-Architecture |
|---|---|
| P-001 (locked) | LiteLLM mandatory abstraction (D2); dual-model Bedrock Sonnet/Haiku; nomic-embed-text v1.5 via NOTE-A adoption; P-001 portability rules bind any future reranker |
| P-002 (locked) | pgvector HNSW cosine 768-dim; Supabase Postgres India region; tenant_id + RLS at vector layer; D9 "no second datastore Phase 1" |
| P-003 (locked) | Hybrid dense+sparse retrieval; RRF fusion; top-k 8; D-d abstention thresholds (placeholder values); D-d closes Tutor-Arch §4.2 deferral |
| Corpus-Boundary (locked) | agent_scope: tutor fail-closed at index-build; Two-Consumer Split mandate (assessment engine = separate non-RAG path) |
| Tutor-Architecture (living) | §3.1 Layer A persona; §3.2 LCM decomposition (Brain/Eyes/Hands) + 4-layer topology (2/4/5/8); §3.3 Governance Cycle per-turn 5-stage mapping; §4.2 abstention contract + AGF Rule 1; §6 audit log 10-field schema |
| 8-Layer-Architecture (locked canonical) | 8 layer canonical roles verbatim; Layer 6 Hands constraint ("Hands that can act without constraint is a liability, not a capability"); Layer 7 Coordination = multi-agent orchestration (FLAG-COORD for Academy v1 single-agent) |
| Blueprint | Full platform scope: Frontend (React 19/TanStack Start/CF Workers), Supabase Auth, Learning Core (modules/progress/assessments/completion), Gamification (Trophy.so D4, §6), Observability (Langfuse + Metabase §7), Certificates (§11), Escalation (D5), DPDPA §12, Phase 1/2 split (§14), 95% mastery D7 |
| Distributor-OS-System-Architecture (living) | Mirror structure: Intent / System Architecture Diagram (mermaid) / Layer Definitions / Component Documentation Standard / Relationship to 8-Layer Architecture |

---

## §3 — Document Structure (Authored)

| Section | Content summary |
|---|---|
| **Intent** | Integrator mandate; no inline decisions; relationships to governing docs |
| **Scope** | In scope (topology, diagram, component map, lifecycle, multi-tenancy, 8-Layer mapping); not in scope (per-component specs, data model, engineering governance) |
| **System Architecture Diagram** | Mermaid flowchart TB: Students → Frontend → API/Auth Gateway → [Backend Services / LiteLLM → Brain → Eyes → C3 pgvector]; Audit log write (Hands); Escalation/Gamification/Certificates; Data Layer (Supabase Postgres); Observability + Governance cross-cutting |
| **Layer Definitions** | 8 layer definitions + 2 cross-cutting (Observability, Governance); governing doc cited per layer; 5 FLAG items |
| **Component Inventory & Governance Map** | 19 components: 9 specified (locked or living), 10 forward-ref (spec pending); ✅ / ⚑ status coding |
| **Request Lifecycle** | 8-step end-to-end student-query flow; Governance Cycle 5-stage alignment table; GAP-04 "full vault" wording note |
| **Multi-Tenancy** | tenant_id + RLS Phase 1 seams; Phase 1 (single-tenant in operation) vs. Phase 2 (multi-college features) |
| **8-Layer Architecture mapping** | All 8 layers mapped verbatim; Academy instantiation per layer; FLAG-COORD (Layer 7 not yet architected); Layer 6 Hands constraint note |
| **Forward References** | 8 FLAGS: FRONTEND, GATEWAY, BACKEND, DATA-MODEL, OBS, COORD, ADMIN, Master-KB placeholder |
| **Canon Inheritance** | 28 claims traced, all VERIFIED |
| **CHANGELOG** | v1.0 initial draft row |

---

## §4 — Self-Verify Results

### yaml.safe_load

| Check | Result |
|---|---|
| yaml.safe_load | ✅ PASS |
| `type: vertical-kb` | ✅ CONFIRMED |
| `status: draft` | ✅ CONFIRMED |
| `version: v1.0` | ✅ CONFIRMED |
| `last_updated: 2026-06-02` | ✅ CONFIRMED |
| `agent_scope: internal-exclude` | ✅ CONFIRMED |
| `parent_document: [[Academy-Platform-Master-KB-v1.0]]` (placeholder flagged) | ✅ CONFIRMED |
| `draft` in tags | ✅ CONFIRMED |
| `8-layer` in tags | ✅ CONFIRMED |
| `mermaid` in tags | ✅ CONFIRMED |
| All 13 required frontmatter fields present | ✅ CONFIRMED |

### Content structure checks

| Check | Result |
|---|---|
| Intent, Scope, Diagram, Layer Definitions, Component Inventory, Request Lifecycle, Multi-Tenancy, 8-Layer, Forward Refs, Canon Inheritance, CHANGELOG — all sections present | ✅ CONFIRMED |
| Mermaid flowchart TB block present | ✅ CONFIRMED |
| CHANGELOG v1.0 row present | ✅ CONFIRMED |
| parent_document placeholder FLAG recorded | ✅ CONFIRMED |

### Forward-ref checks (no undeclared spec-pending components)

| Check | Result |
|---|---|
| FLAG-FRONTEND: Frontend spec pending | ✅ CONFIRMED |
| FLAG-GATEWAY: API/Auth Gateway spec pending | ✅ CONFIRMED |
| FLAG-BACKEND: Backend Services spec pending (includes assessment engine, escalation queue, certificate engine) | ✅ CONFIRMED |
| FLAG-DATA-MODEL: Application Data Model + RLS spec pending | ✅ CONFIRMED |
| FLAG-OBS: Observability spec pending (includes RAGAS golden Q&A hard dependency) | ✅ CONFIRMED |
| FLAG-COORD: Layer 7 not yet architected (Academy v1 is single-agent) | ✅ CONFIRMED |
| FLAG-ADMIN: Trainer/Admin portal Phase 2 | ✅ CONFIRMED |
| Master-KB placeholder flagged | ✅ CONFIRMED |

### No-new-inline-decision check

| Check | Result |
|---|---|
| All architectural decisions trace to a locked/living governing doc | ✅ CONFIRMED |
| No decision made inline that is not already in P-001/P-002/P-003/Corpus-Boundary/Tutor-Architecture/Blueprint | ✅ CONFIRMED |
| All genuinely unspecified items are FLAGGED, not decided | ✅ CONFIRMED |

### Consistency checks

| Check | Result |
|---|---|
| 8-Layer mapping verbatim-consistent with [[8-Layer-Architecture]] canonical definitions | ✅ CONFIRMED |
| Tutor subsystem placed correctly: Layer A, NOT one of 13 MFQ Layer B persona pods | ✅ CONFIRMED |
| Hands v1 constraint (audit log ONLY) consistent with Tutor-Architecture §3.2 | ✅ CONFIRMED |
| Governance Cycle 5 stages matches G2 canon (not 6); GOV-CYC-5v6 not triggered | ✅ CONFIRMED |
| Two-Consumer Split cite consistent with Corpus-Boundary §Two-Consumer Split | ✅ CONFIRMED |
| GAP-04 "full vault" note referenced in Request Lifecycle | ✅ CONFIRMED |
| RAGAS golden Q&A dependency flagged in FLAG-OBS and referenced in Request Lifecycle [8] | ✅ CONFIRMED |

### Canon Inheritance

| Check | Result |
|---|---|
| 28 claims in Canon Inheritance table | ✅ CONFIRMED |
| All 8-Layer layer roles cited verbatim with source | ✅ CONFIRMED |
| All component-governance claims traced to locked or living source | ✅ CONFIRMED |
| Layer 7 FLAG-COORD trace recorded (multi-agent not yet architected) | ✅ CONFIRMED |

---

## §5 — Claim-Trace Summary (Return per Packet §4)

28 claims, all VERIFIED. Key clusters:

**Technology decisions (9 claims):** Frontend stack, Supabase Auth + RLS gateway, LiteLLM mandatory abstraction, Brain Bedrock dual-model, Eyes hybrid pgvector+BM25+RRF+nomic, Hands audit-log-only, corpus gate fail-closed, data layer single-instance, multi-tenancy tenant_id+RLS — all trace to locked ADRs (P-001, P-002, P-003) and Blueprint.

**Governance & compliance (6 claims):** AGF Rule 1 hard stop, audit log 10-field schema, Governance Cycle 5-stage alignment, RAGAS CI gate, Two-Consumer Split, DPDPA consent basis — all trace to Tutor-Architecture §4.2/§6, Corpus-Boundary, AGF, Blueprint §12.

**8-Layer mapping (8 claims):** All 8 layer roles quoted verbatim from locked [[8-Layer-Architecture]]; Academy instantiation per layer derived from locked subsystem docs; FLAG-COORD records Layer 7 as not yet architected.

**Platform topology (5 claims):** D7 mastery gate, D5 escalation, Trophy.so pseudonymous, Langfuse/Metabase observability, LCM Brain/Eyes/Hands layer positions — all trace to Blueprint or Tutor-Architecture.

**No misses.** No claim was left without a source. No forward-ref component was silently assigned an architectural decision.

---

## §6 — Files Created

| File | Change | Version |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-System-Architecture-v1.0.md` | New — System Architecture (integrator/topology doc; 5,300 words; mermaid diagram; 8-layer mapping; 19-component inventory; 28-claim Canon Inheritance; 8 FLAGS) | v1.0 draft |
| `07_Operations/Cowork-Packets/Step-3.1.F-System-Architecture.md` | New — this self-save packet | v1.0 |

No files deleted. No files edited.

---

## §7 — Founder Gate-Review Points

1. **Mermaid diagram** — confirm the flowchart TB accurately represents the platform topology; in particular, confirm the separation of Backend Services (deterministic) from LiteLLM Gateway (AI path) as two routes from the API Gateway
2. **Component Inventory** — confirm 9 specified / 10 forward-ref split is correct; confirm the assessment engine is captured as FLAG-BACKEND (highest-priority forward-ref within that cluster)
3. **Layer 7 (FLAG-COORD)** — confirm Academy v1 single-agent architecture is correctly understood; confirm human escalation queue is the appropriate v1 coordination mechanism
4. **Layer 6 (Hands)** — confirm that at the platform level (not just the Tutor), the Execution layer description (response delivery, escalation, Trophy event emit, certificate generation) accurately represents the Phase 1 build scope
5. **Observability** — confirm Langfuse + Metabase OSS are the Phase 1 choices; confirm that FLAG-OBS is the correct handling (no spec yet authored)
6. **GAP-04 note** — confirm that the "full vault = full curriculum vault" note in Request Lifecycle §[8] is the appropriate location for this architectural note while the Blueprint wording remediation is pending
7. **Advance to living** when satisfied — separate LOCK packet follows

### Git commit (Founder-owned):

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-System-Architecture-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.F-System-Architecture.md"
git commit -m "draft: Academy Platform System Architecture v1.0; integrator topology (P-001/P-002/P-003/Corpus-Boundary/Tutor-Arch composed); mermaid diagram; 8-layer mapping verbatim; 19-component inventory (9 specified, 10 forward-ref); 28 Canon Inheritance claims; 8 FLAGS (FRONTEND/GATEWAY/BACKEND/DATA-MODEL/OBS/COORD/ADMIN/Master-KB); no new inline decisions; self-save Step-3.1.F"
```

*Targeted adds only. COP A2.*

---

## §8 — Next Steps

1. **Founder git commit** per §7 — two targeted adds
2. **Founder gate-review on System-Architecture** — 7 review points in §7; LOCK packet follows on approval
3. **Assessment engine spec** — highest-priority forward-ref within FLAG-BACKEND; Corpus-Boundary §Two-Consumer Split mandates the non-RAG delivery path; separate Cowork packet
4. **RAGAS golden Q&A set** — Phase 1 launch-gate dependency (P-003 §Forward References; also flagged in FLAG-OBS); Founder to determine whether 810-question bank is the source
5. **Academy-Platform-Master-KB-v1.0** — front door; must link to all `01_Architecture/` docs including this System-Architecture; separate packet
6. **GOV-CYC-5v6** — Founder ruling required on 5-vs-6-stage Governance Cycle discrepancy in parent doctrine
7. **GAP-04** — Blueprint D2 wording remediation; separate amendment
8. **Q-3 (AI-ML-Infra §3.4)** — enumerate C3 explicitly

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step 3.1.F. Documents: §1 scope (2 files created); §2 VERIFY-FIRST reads (8 sources + key findings); §3 document structure (11 sections); §4 self-verify (57/57 checks confirmed: yaml PASS, content structure, 8 FLAG confirmations, no-new-decision check, consistency checks, 28-claim Canon Inheritance); §5 claim-trace summary (5 clusters, 28 claims, no misses); §6 files created; §7 Founder gate-review (7 points + git command); §8 next steps (8 items). | Founder via Cowork (build-governance engine) |
