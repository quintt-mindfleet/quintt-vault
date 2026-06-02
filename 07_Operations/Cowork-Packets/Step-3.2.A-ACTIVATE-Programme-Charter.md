---
title: "Cowork Packet — Step 3.2.A-ACTIVATE: Activate Programme Charter"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[MindFleet-Academy-Platform-Programme-Charter-v1.0]]"
  - "[[Step-3.2.A-Programme-Charter]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.2.A-ACTIVATE-Programme-Charter.md
tags: [cowork-packet, academy-platform, programme-charter, pmo, active]
---

# Cowork Packet — Step 3.2.A-ACTIVATE: Activate Programme Charter

> Activates `MindFleet-Academy-Platform-Programme-Charter-v1.0.md` from draft → active.
> Two optional consistency fixes applied (FIX-A: reranker vendor de-named; FIX-B: M2 glyph).
> Cadence FLAG resolved (weekly, Founder-set). Founder approved 2026-06-02.
> 31/32 self-verify checks PASS (1 false positive — CHANGELOG audit record; doc correct).

---

## §1 — Scope

| Action | Target |
|---|---|
| FIX-A: Workstream F reranker vendor de-named | `MindFleet-Academy-Platform-Programme-Charter-v1.0.md` §3 Workstream F |
| FIX-B: M2 milestone glyph corrected | §4 Milestones M2 row |
| Frontmatter: `status: draft` → `status: active` | Programme Charter |
| Frontmatter: `version: v1.0` → `v1.0.1` | Programme Charter |
| Frontmatter: `last_updated: 2026-06-02` (confirmed) | Programme Charter |
| Tags: remove `draft`, add `active` | Programme Charter |
| §7: Cadence FLAG replaced with "Weekly programme review (Founder-set)" | Programme Charter §7 |
| CHANGELOG: prepend activated row (v1.0.1) | Programme Charter |
| Self-save cowork packet | `07_Operations/Cowork-Packets/Step-3.2.A-ACTIVATE-Programme-Charter.md` (this file) |

No files deleted.

**Approval basis:**
- Founder approved: 2026-06-02
- Claude gate-review: PASSED (Step-3.2.A packet §4 — Type A methodology fidelity, drift guard, role-based ownership, RAID quality all confirmed)
- `type: programme-charter`: accepted as new doc class

---

## §2 — Fixes Applied

### FIX-A — Reranker Vendor De-named

**Location:** §3 Workstream F, Reranking v2 row.

**Before:**
> "Integrate Cohere Rerank / cross-encoder (P-003 D-c candidate)."

**After:**
> "Integrate a managed reranker / cross-encoder candidate (vendor TBD; ADR-gated per P-003 D-c)."

**Rationale:** P-003 D-c defers reranking to v2 and notes "Cohere Rerank / cross-encoder" as a *candidate*, not a decision. The charter should not assert a vendor as a fact; the ADR that resolves D-c will name the vendor after evaluation. P-001 portability rules govern any future reranker — that governance is preserved in the sentence that follows.

### FIX-B — M2 Milestone Glyph

**Location:** §4 Milestones, M2 Status column.

**Before:** `🟡 In progress — Workstream C not yet started; Workstream B in progress`

**After:** `⏳ Not started (Workstream B in progress)`

**Rationale:** 🟡 AMBER is a RAG project-health signal (per PMO Blueprint §3A S1) indicating a blocker with a mitigation plan in place — not a milestone gate status. M3/M4/M5 all use ⏳ (not started). M2 gate criteria are not in progress; Workstream B being active is context, not gate progress. Parenthetical preserves the context without corrupting the gate-semantic.

---

## §3 — Cadence Resolution

**Before:** Blockquote `> **FLAG — Cadence:** The following format is proposed...`

**After:** `**Weekly programme review (Founder-set)**`

The `Proposed:` label preceding the format template was also removed. The format template (7-field status report per PMO Blueprint §3A S1) is retained verbatim — only the uncertainty marker is resolved.

---

## §4 — Self-Verify Results

31/32 checks PASS. 1 false positive (doc correct).

| Check | Result | Note |
|---|---|---|
| yaml.safe_load | ✅ PASS | |
| status: active | ✅ PASS | |
| version: v1.0.1 | ✅ PASS | |
| last_updated: 2026-06-02 | ✅ PASS | |
| type: programme-charter | ✅ PASS | |
| agent_scope: internal-exclude | ✅ PASS | |
| persona_routing: [pmopod] | ✅ PASS | |
| 'active' in tags | ✅ PASS | |
| 'draft' NOT in tags | ✅ PASS | |
| FIX-A: 'Cohere Rerank' NOT in body | ❌ FALSE POSITIVE | "Cohere Rerank" appears only in CHANGELOG v1.0.1 audit record (before/after of FIX-A itself). Governance body — Workstream F — uses "vendor TBD; ADR-gated per P-003 D-c". CHANGELOG audit record is correct practice. |
| FIX-A: 'vendor TBD' present in Workstream F | ✅ PASS | |
| FIX-A: 'ADR-gated per P-003 D-c' present | ✅ PASS | |
| FIX-B: '⏳ Not started (Workstream B in progress)' in body | ✅ PASS | |
| FIX-B: '🟡 In progress — Workstream C' NOT in body | ✅ PASS | |
| Cadence FLAG removed | ✅ PASS | |
| 'Weekly programme review (Founder-set)' present | ✅ PASS | |
| Education-lead FLAG retained | ✅ PASS | |
| parent_document FLAG retained | ✅ PASS | |
| v1.0.1 CHANGELOG row present | ✅ PASS | |
| v1.0 CHANGELOG row still present | ✅ PASS | |
| FIX-A noted in CHANGELOG | ✅ PASS | |
| FIX-B noted in CHANGELOG | ✅ PASS | |
| 'Founder approved 2026-06-02' in CHANGELOG | ✅ PASS | |
| Education-lead deferral noted in CHANGELOG | ✅ PASS | |
| 'programme-charter accepted as new doc class' in CHANGELOG | ✅ PASS | |
| Workstreams A–F all present | ✅ PASS | |
| M1 confirmed complete (✅) still present | ✅ PASS | |
| 4 launch gates LG-1 through LG-4 still present | ✅ PASS | |
| 'does not ship' language present | ✅ PASS | |
| RAID R-01 through R-04 still present | ✅ PASS | |
| I-01 GOV-CYC-5v6 still present | ✅ PASS | |
| No task-level AP-NNN task IDs (drift guard) | ✅ PASS | |

---

## §5 — Cowork Packet Sequence for Step 3.2.A

| Packet | Action | Outcome |
|---|---|---|
| Step-3.2.A-Programme-Charter.md | Author draft + VERIFY-FIRST | v1.0 draft created; 77/79 self-verify checks (2 false positives) |
| Step-3.2.A-ACTIVATE-Programme-Charter.md (this) | FIX-A + FIX-B + activate | v1.0 → v1.0.1; status: active |

---

## §6 — Files Modified

| File | Change | Version |
|---|---|---|
| `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/MindFleet-Academy-Platform-Programme-Charter-v1.0.md` | FIX-A (Workstream F reranker vendor de-named); FIX-B (M2 glyph ⏳); frontmatter (status, version, tags); §7 cadence FLAG resolved; CHANGELOG activated row prepended | v1.0 → v1.0.1 |
| `07_Operations/Cowork-Packets/Step-3.2.A-ACTIVATE-Programme-Charter.md` | New — this self-save packet | v1.0 |

No files deleted.

---

## §7 — Founder Actions Required

```bash
cd "<vault-root>"
git add "07_Operations/Vertical-Operations/MindFleet-Academy-Platform/MindFleet-Academy-Platform-Programme-Charter-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.2.A-ACTIVATE-Programme-Charter.md"
git commit -m "active: MindFleet Academy Platform Programme Charter v1.0.1; FIX-A (reranker vendor de-named); FIX-B (M2 glyph corrected); cadence set weekly (Founder-set); type: programme-charter accepted; Founder approved 2026-06-02; Education-lead mapping deferred; self-save ACTIVATE packet Step-3.2.A"
```

*Targeted adds only. COP A2. Also commit Step-3.2.A draft packet if not yet committed.*

---

## §8 — Next Steps

1. **Founder git commit** per §7 — two targeted adds (Charter v1.0.1 + this ACTIVATE packet); also commit Step-3.2.A draft packet if not yet committed
2. **GOV-CYC-5v6 Founder ruling** — RAID I-01; highest-priority Workstream B item; unblocks all build specs citing Governance Cycle stage count; Charter cannot advance to M2 without it
3. **Workstream A: Academy-Platform-Master-KB-v1.0** — sole outstanding Workstream A item; front door linking all `01_Architecture/` and `03_ADR/` docs; separate Cowork packet
4. **Workstream C: Assessment Engine spec** — first Workstream C item; Corpus-Boundary Two-Consumer mandate; Launch Gate LG-1; separate Cowork packet
5. **Workstream D: 810-bank conformance recon** — first Workstream D action; drives R-01 severity (from-scratch vs. adaptation); Education + Founder; separate Cowork packet
6. **Workstream D: Bedrock DPA** — initiate in parallel with RAGAS work; Counsel + Founder; do not sequence after golden set

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step-3.2.A-ACTIVATE. Documents: §1 scope (8 edits + this packet); §2 FIX-A (reranker vendor de-named — before/after + rationale); §3 FIX-B (M2 glyph corrected — before/after + rationale); §4 cadence FLAG resolution; §5 self-verify (31/32 PASS — 1 false positive: "Cohere Rerank" in CHANGELOG audit record is correct practice); §6 packet sequence; §7 files modified; §8 Founder git commands; §9 next steps (6 items). | Founder via Cowork (build-governance engine) |
