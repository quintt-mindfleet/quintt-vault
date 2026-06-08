---
title: "Cowork Packet — Step 3.1.C-LOCK: Lock Corpus-Boundary & Ingest Contract"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Step-3.1.C-Corpus-Boundary]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.C-LOCK-Corpus-Boundary.md
tags: [cowork-packet, academy-platform, corpus-boundary, lock, gate-review]
---

# Cowork Packet — Step 3.1.C-LOCK: Lock Corpus-Boundary & Ingest Contract

> Locks the Academy Platform Corpus-Boundary & Ingest Contract authored in Step 3.1.C.
> Founder solo-approved 2026-06-01; Claude gate-review passed (4 load-bearing sections +
> 3 author-added hardenings verified). Mano engineering co-review deferred — solo-approval
> operating reality; logged in CHANGELOG. status: draft → locked. No git commit (Founder owns).

---

## §1 — Scope

| Action | Target |
|---|---|
| Frontmatter: `status: draft` → `status: locked` | Corpus-Boundary doc |
| Frontmatter: `version: v1.0` → `v1.0.1` | Corpus-Boundary doc |
| Frontmatter: add `canon_version: v1.0` | Corpus-Boundary doc |
| Frontmatter: add `locked_date: 2026-06-01` | Corpus-Boundary doc |
| Frontmatter: `last_updated` confirmed `2026-06-01` | Corpus-Boundary doc |
| Tags: remove `draft`, add `locked` | Corpus-Boundary doc |
| CHANGELOG: prepend lock row (v1.0.1, 2026-06-01) | Corpus-Boundary doc |

**Approval basis:**
- Founder solo-approval: 2026-06-01
- Claude gate-review: PASSED — allowlist (fail-closed), RF-004 filter-on-agent_scope-not-type, physical-not-query exclusion, two-consumer split all verified; author-added hardenings (YAML-parse fail-closed, path-guard-as-warning, pairing-integrity) approved and retained
- Mano engineering co-review: DEFERRED — solo-approval operating reality; logged in CHANGELOG per COP

**Field-set:** matches P-001/P-002 locked ADRs — `canon_version` and `locked_date` added; `content_revisions`, `access`, `persona_routing` (canonical-layer fields) not added to this vertical-kb doc.

---

## §2 — Self-Verify Results

### yaml.safe_load

| Check | Result |
|---|---|
| yaml.safe_load | ✅ PASS |
| `status: locked` | ✅ CONFIRMED |
| `version: v1.0.1` | ✅ CONFIRMED |
| `canon_version: v1.0` | ✅ CONFIRMED |
| `locked_date: 2026-06-01` | ✅ CONFIRMED |
| `last_updated: 2026-06-01` | ✅ CONFIRMED |
| `agent_scope: internal-exclude` | ✅ CONFIRMED |
| Tags: `locked` present, `draft` absent | ✅ CONFIRMED |
| Field-set matches P-001/P-002 | ✅ CONFIRMED |

### Three author-added hardenings present

| Hardening | Location in doc | Status |
|---|---|---|
| Fail-closed YAML-parse rejection (step 2) | Index-Build pipeline spec, step 2: "Files that fail YAML parse are **rejected**" | ✅ PRESENT |
| Path-guard-as-warning (step 4) | Index-Build pipeline spec, step 4: path guard logs warning (not error); file still indexed; anomaly flagged in MANIFEST | ✅ PRESENT |
| Pairing-integrity check | §Verification: "Pairing Integrity" section — orphaned T1-only pairs flagged as warning in MANIFEST | ✅ PRESENT |

### CHANGELOG lock row

| Check | Result |
|---|---|
| v1.0.1 lock row prepended | ✅ CONFIRMED |
| Mano co-review deferral logged | ✅ CONFIRMED |
| P-003 forward ref present | ✅ CONFIRMED |
| GAP-04 forward ref present | ✅ CONFIRMED |

---

## §3 — Files Modified

| File | Change | Version |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md` | Frontmatter locked (status, version, canon_version, locked_date); tags updated (draft→locked); CHANGELOG lock row prepended | v1.0 → v1.0.1 |
| `07_Operations/Cowork-Packets/Step-3.1.C-LOCK-Corpus-Boundary.md` | New — this self-save packet | v1.0 |

No files deleted.

---

## §4 — Forward Refs Recorded in Lock Row

Two items surfaced during gate-review are now recorded in the locked doc's CHANGELOG for traceability:

| Ref | Nature | Status |
|---|---|---|
| **P-003 (RAG Pipeline ADR)** | Committed deliverable — governs chunking parameters, overlap ratios, hybrid retrieval mechanics, reranking; explicitly deferred from Corpus-Boundary doc scope | Queued; separate Cowork packet |
| **GAP-04 / Blueprint D2 wording** | D2 reads "Grounded RAG over the full vault" — "full vault" is imprecise (means full curriculum vault, not the operational vault). A wording remediation to D2 clarifies this. | Tracked; separate amendment |

---

## §5 — Founder Actions Required

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.C-LOCK-Corpus-Boundary.md"
git commit -m "lock: Academy Platform Corpus-Boundary & Ingest Contract v1.0.1; Founder solo-approved 2026-06-01; Mano co-review deferred; self-save LOCK packet Step-3.1.C"
```

*Targeted adds only. COP A2.*

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step-3.1.C-LOCK. Documents: §1 lock scope; §2 self-verify (yaml PASS, all fields confirmed, 3 hardenings confirmed, CHANGELOG row confirmed); §3 files modified; §4 forward refs (P-003, GAP-04); §5 Founder git commands. | Founder via Cowork (build-governance engine) |
