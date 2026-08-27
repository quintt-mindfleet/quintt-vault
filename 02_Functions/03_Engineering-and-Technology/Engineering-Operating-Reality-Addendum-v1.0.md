---
title: Engineering Operating Reality Addendum v1.0
type: function-addendum
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-08-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - pmopod
related:
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[ctopod-Scope-v1.0]]"
  - "[[ctopod-Prompt-v1.0]]"
  - "[[ctopod-KB-Routing]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Engineering-Operating-Reality-Addendum-v1.0.md
tags: [engineering, ctopod, operating-reality, freshness, vertical-alignment, addendum]
---

# Engineering Operating Reality Addendum v1.0

> This is an additive current-state record for the locked [[Engineering-and-Technology-Blueprint-v1.0]]. It does not rewrite the parent blueprint’s lock-date history or silently promote a vertical rule into global canon.

## §1 — Lock-date fact and current state

The parent blueprint’s statement that Engineering had “zero externalised doctrine documents” was true at its 2026-05-28 lock-date operating-reality snapshot. It is not a current-state statement. As of this addendum, the Engineering function has seven locked doctrine records:

| Locked doctrine record | Current role |
|---|---|
| `AI-ML-Infrastructure-Architecture-v1.0.md` | MFQ runtime, corpus, hardware, deployment, and audit basis |
| `Build-Discipline/Build-Discipline-Framework-v1.0.md` | CI/CD, testing, release, rollback, and debt gates |
| `Engineering-Capability-Framework-v1.0.md` | Engineering capability and progression model |
| `Engineering-and-Technology-Blueprint-v1.0.md` | Parent function doctrine |
| `MindFleet-for-Quintuple-Build-Sequencing-v1.0.md` | MFQ Phase 5→6 and persona activation sequence |
| `Observability-and-Audit-Infrastructure-v1.0.md` | MFQ audit and observability infrastructure |
| `Technical-Standards/Technical-Standards-and-Practices-v1.0.1.md` | Technical, security, API, data, and documentation standards |

The lock-date fact remains historical evidence. The current operating state is represented by this addendum and the linked vertical evidence below.

## §2 — Active-stream register

Current build state is separated from vertical existence. A vertical may exist as a strategic/product surface while its current engineering build state is inactive, unverified, or not yet evidenced.

| Stream | Vertical existence | Current engineering state | Primary evidence |
|---|---|---|---|
| Distributor OS | Existing Layer A product/vertical | Production-context architecture with component registries and several reconciliation items still TBC | `03_Verticals/01_Distributor-OS/Product-Architecture/Distributor-OS-System-Architecture-v1.0.md`; `Distributor-OS-Engineering-Governance-v1.0.md` |
| MindFleet Academy Platform | Existing Layer A product/platform | Active engineering stream with accepted ADRs, build guides, and PMO execution records | `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-System-Architecture-v1.0.md`; `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/PMO/Academy-Platform-Tech-PMO-and-Execution-Register-v1.0.md` |
| Edu OS | Existing Layer A institutional vertical | Active engineering stream with current execution register, hosted Mumbai substrate, RLS proofs, contract gates, retrieval/audit work, and carried gaps | `03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Tech-PMO-and-Execution-Register-v0.1.md`; `Edu-OS-Environment-Config-Deployment-v0.1.md` |
| MindFleet for Quintuple | Existing Layer B internal AI OS programme | Architecture/build sequence remains governed by the Phase 5→6 gate; current build state requires gate reconfirmation before deployment work | `02_Functions/03_Engineering-and-Technology/MindFleet-for-Quintuple-Build-Sequencing-v1.0.md` |

Edu OS is therefore now part of ctopod’s active build-state reporting scope. Its inclusion does not grant ctopod commercial, tenant-support, or student-operational authority.

## §3 — Layer A / Layer B runtime and hardware boundary

The MFQ target hardware plan—M5/M4 MacBook Pro, Mac Mini Pro, and enterprise servers—applies to **Layer B MindFleet for Quintuple**. It is not the current production target for Layer A Academy or Edu OS.

| Context | Current runtime/hosting posture | Boundary |
|---|---|---|
| MFQ / Layer B | MFQ’s local/runtime matrix and target hardware are governed by `AI-ML-Infrastructure-Architecture-v1.0.md` and the MFQ build sequence | Internal AI OS; closed-provider and corpus boundaries remain governed by MFQ canon |
| Academy Tutor / Layer A | LiteLLM on Fly.io Mumbai routes Phase 1 generation to AWS Bedrock Mumbai; Phase 2 self-hosted destination is explicitly unassigned | Student-facing vertical product; Academy P-001 is the current source |
| Edu OS / Layer A | Hosted Mumbai/Fly production substrate, Postgres+pgvector, LiteLLM/provider seam, and India residency controls are evidenced in the current technical PMO and deployment records | Institutional vertical; its data, persona, and government-channel rules remain vertical-local |

This is a boundary record, not a replacement of the MFQ hardware or Qdrant decisions. Academy P-001 records the formal closure of the on-prem/Mac Mini Pro Phase 1 track and leaves the Phase 2 self-hosted destination unassigned. Edu OS records the current hosted implementation and its proof state.

## §4 — Evidence links from the Engineering function layer

| Existing method or canon | Evidence link | Treatment |
|---|---|---|
| Postgres system of record, tenant context, and RLS | `[[8-Layer-Architecture]]`; `03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-Data-Architecture-v0.1.md`; `Edu-OS-RLS-Policy-Design-v0.1.md` | Evidence link only; no new doctrine authored here |
| Build→test-gate→deploy→health-check→rollback | `03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Environment-Config-Deployment-v0.1.md`; `Edu-OS-Tech-PMO-and-Execution-Register-v0.1.md` | Worked example added to Build Discipline addendum |
| Shared core / reconfigure before fork | `[[Engineering-and-Technology-Blueprint-v1.0]] §1.4`; Academy Platform ADR P-004; Edu OS substrate reuse in the current Tech PMO register | Evidence link only; no new doctrine authored here |

**Canonical path audit:** The Stage 2 brief named `01_Canonical/Architecture/Reconfigure-Not-Rebuild.md`, but that file is not present in the current synchronized `01_Canonical/` tree. The principle is evidenced in the Engineering blueprint §1.4, Academy Platform ADR P-004, and Edu OS substrate-reuse records. No canonical file was created or modified from Engineering.

## §5 — Change boundary

This addendum updates the Engineering read model without rewriting the locked parent body. Any global wording change—such as making a gateway, embedding model, observability rule, or architecture principle universal—must be handled by a separate PROPOSAL packet to Strategy and relevant co-reviewers.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-27 | Added current Engineering operating reality, Edu OS active-stream coverage, Layer A/Layer B runtime and hardware boundary, evidence links, and missing-canonical-path audit. | Engineering / ctopod |
