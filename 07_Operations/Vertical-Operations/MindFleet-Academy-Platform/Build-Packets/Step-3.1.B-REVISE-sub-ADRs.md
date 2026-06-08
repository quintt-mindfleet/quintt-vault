---
title: "Cowork Packet — Step 3.1.B-REVISE: P-001 + P-002 Gate-Review Fixes"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Step-3.1.B-Academy-Platform-sub-ADRs]]"
  - "[[Multi-Model-Hybrid-LCM-v1.0]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.B-REVISE-sub-ADRs.md
tags: [cowork-packet, academy-platform, adr, gate-review, fix, p001, p002, lcm-scope, dpa-gate]
---

# Cowork Packet — Step 3.1.B-REVISE: P-001 + P-002 Gate-Review Fixes

> Applies four gate-review fixes to the two Academy Platform sub-ADRs authored in
> Step 3.1.B. Both files remain `status: draft`. No lock. Founder owns git.
> Queues four canon follow-up amendments — does NOT execute them here.

---

## §1 — Scope

| Fix | Target | Nature |
|---|---|---|
| FIX-1 | P-001 Context + Canon Inheritance + NOTE-B | LCM §1.2 verbatim capture; remove "waypoint exception" language; PATH 1 framing |
| FIX-2 | P-001 NOTE-A | Embedding adoption framing ("adopts §2.1 standard" not "extends binding") |
| FIX-3 | P-001 Consequences | Bedrock DPA elevated to Launch Gate (Phase 1 BLOCKED) |
| FIX-4 | P-002 Canon Inheritance + NOTE-A | §3.4 "extends principle" framing replaces "scope gap noted" |

---

## §2 — FIX-1: Verbatim §1.2 Clause + PATH Determination

### Verbatim text captured from Multi-Model-Hybrid-LCM v1.0, §1.2:

> "Closed-API models (OpenAI, Anthropic, Google) are **explicitly out of scope for MFQ v1.0 persona pods**. They remain in scope for **vault authoring** (Founder's Claude / ChatGPT usage during Phase 5) — but no MFQ-operational persona pod calls a closed-weight API."

Document scope (preamble): "Per-persona open-source large-model assignment for **MindFleet for Quintuple**."

§1.2 Reason 3 (data sovereignty): "**MFQ is Quintuple's internal deployment only.** Closed-API models egress reasoning context to vendor infrastructure. This is a Closed-IP violation by definition."

### PATH determination: PATH 1

§1.2's operative clause binds **MFQ v1.0 persona pods** — Quintuple's internal AI OS. The Academy Tutor is not an MFQ persona pod; it is a student-facing B2C product. §1.2 does not bind it.

**Consequence:** Bedrock-Claude is PERMITTED — not a violation, not an exception, not a "deviation." The word "waypoint" and all exception-framing language has been removed from P-001.

The Tutor voluntarily adopts the same sovereignty intent (open-source self-hosted as the destination) as a design commitment, not a compliance obligation.

### Changes made to P-001 (FIX-1):
- Context → "Layer Distinction" subsection: replaced three-paragraph summary with verbatim §1.2 quote + scope reading + voluntary commitment framing
- Context → subsection heading changed: "Why Bedrock-Claude is the Phase 1 **Waypoint**" → "Why Bedrock-Claude is the Phase 1 **Backend**"
- Context → intro line: "approved Phase 1 inference backend" → "Phase 1 inference backend"
- Context → closing paragraph: "not a deviation… phased path toward it" → "outside §1.2's operative scope; no deviation framing is needed or appropriate"
- Canon Inheritance → §1.2 row: claim and trace rewritten to quote verbatim clause, state PERMITTED, remove waypoint language
- NOTE-B: fully rewritten; verbatim operative clause quoted; PATH 1 declaration explicit

---

## §3 — FIX-2: Embedding Adoption Framing (NOTE-A)

### Change made to P-001 NOTE-A:

Previous framing stated AI-ML-Infra §2.1 "extends binding" to Academy Tutor pgvector corpus. This was imprecise: §2.1 binds nomic-embed-text v1.5 to "all MFQ Qdrant collections" — the Academy Tutor uses pgvector, so §2.1 does not literally reach it.

Corrected framing: The Tutor **ADOPTS** the §2.1 standard model — same model, same dimensionality, same self-hosted deployment — with the scope extension to the pgvector Tutor corpus made by Founder commission at P-001 authoring. This is an adoption, not a literal application of §2.1.

The queued amendment to AI-ML-Infra §2.1 remains flagged: either broaden to "all retrieval corpora" (corpus-agnostic) or enumerate the Academy Tutor pgvector corpus explicitly.

---

## §4 — FIX-3: Bedrock DPA as Launch Gate (Consequences)

### Change made to P-001 Consequences:

The Bedrock DPA requirement was previously listed in "Open items (not blocking this ADR)." This framing was wrong — it IS a Phase 1 launch blocker.

Promoted to **Launch Gate** section in Consequences:
- Phase 1 launch is GATED on a DPDPA-compliant AWS DPA covering Bedrock inference (Mumbai) before student query data flows through it
- Legal action (counsel/legalpod), not engineering
- Open question retained: standard AWS DPA vs. Bedrock-specific addendum — resolve with law firm before M5 hardening milestone
- The Bedrock DPA item is removed from "Open items" (not a post-launch concern; it is a pre-launch gate)

---

## §5 — FIX-4: §3.4 "Extends Principle" Framing (P-002)

### Change made to P-002 Canon Inheritance:

Previous trace stated "VERIFIED (scope gap noted) — §3.4 documents two corpora for MFQ Layer B only. Academy Tutor RAG is a Layer A corpus not described in §3.4."

Rephrased as: "VERIFIED (queued amendment) — §3.4 establishes the principle of frontmatter-driven corpus derivation for MFQ Layer B. P-002 EXTENDS this principle to a third, orthogonal corpus (the Academy Tutor RAG corpus, Layer A, pgvector), which §3.4 does not yet enumerate."

NOTE-A also rewritten accordingly: from "scope gap" to "queued amendment" — the amendment scope is defined (add Academy Tutor corpus as named third corpus with explicit scope boundary and cross-reference to P-002).

---

## §6 — Queued Follow-Up Amendments (NOT executed in this packet)

Four canon follow-up amendments are recorded in the ADRs and here. **None are executed in this packet; each requires a separate Cowork packet.**

| # | Target | Amendment | Blocks |
|---|---|---|---|
| Q-1 | Multi-Model-Hybrid-LCM §1.2 | Add a note clarifying the operative scope is MFQ persona pods (Layer B); the Academy Tutor (Layer A) is outside this scope. Only required if PATH 1 reading is contested. | Not blocking — PATH 1 is clear from verbatim text |
| Q-2 | AI-ML-Infra §2.1 | Broaden embedding binding from "all MFQ Qdrant collections" to "all retrieval corpora" (corpus-agnostic), OR enumerate the Academy Tutor pgvector corpus explicitly | Not blocking — P-001 adoption framing is accurate |
| Q-3 | AI-ML-Infra §3.4 | Enumerate the Academy Tutor RAG corpus as a named third corpus (Layer A, curriculum-only, pgvector, `agent_scope: tutor` gate); cross-reference P-002 | Not blocking — P-002 extends-principle framing is accurate |
| Q-4 | Corpus Boundary canonical doc | Formalise the RAG Corpus Boundary (Project Instructions §7 D11) in a canonical, engineer-facing document (Chapter Authoring Standard amendment or new Academy Corpus Policy) | **Required before index-build implementation** — this one is the most urgent |

---

## §7 — Files Modified

| File | Change | Version |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md` | FIX-1 (7 edits), FIX-2 (1 edit), FIX-3 (1 edit), CHANGELOG row | v1.0 → v1.0.1 |
| `03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P002-Vector-Store-v1.0.md` | FIX-4 (2 edits), CHANGELOG row | v1.0 → v1.0.1 |
| `07_Operations/Cowork-Packets/Step-3.1.B-REVISE-sub-ADRs.md` | New — this self-save packet | v1.0 |

No files deleted. Status on both ADRs remains `draft`.

---

## §8 — Founder Actions Required

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0.md"
git add "03_Verticals/03_MindFleet-Academy-Platform/03_ADR/Academy-Platform-ADR-P002-Vector-Store-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.B-REVISE-sub-ADRs.md"
git commit -m "fix: gate-review edits to P-001 (FIX-1/2/3) + P-002 (FIX-4); both v1.0→v1.0.1 draft; REVISE self-save packet"
```

*Targeted adds only. `git add -u` NOT appropriate — other tracked files may be modified. COP A2.*

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step-3.1.B-REVISE. Documents: §2 verbatim §1.2 capture + PATH 1 determination; §3 FIX-2 embedding adoption; §4 FIX-3 DPA launch gate; §5 FIX-4 §3.4 extends-principle; §6 four queued follow-ups; §7 files modified; §8 Founder git commands. | Founder via Cowork (build-governance engine) |
