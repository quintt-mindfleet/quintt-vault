---
title: "Session Recap — 2026-06-20 — Edu OS Architecture Spine (tier closed)"
type: session-recap
status: locked
version: v1.0
last_updated: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
persona_routing: [masterpod]
related:
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-Governance-Architecture-v0.1]]"
  - "[[Edu-OS-8-Layer-Mapping-v0.1]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-06-20-architecture-spine.md
tags: [session-recap, edu-os, continuity, architecture]
---

# Session Recap — 2026-06-20 — Edu OS Architecture Spine (tier closed)

> Holds only what the PMO cannot. Plan/register/status live in the PMO & Master Index.
> Continues from Session-Recap-2026-06-20-scope-reset-pmo (which resumed at R03).

## 1. RESUME HERE
- Next action: inspect the **R21–R23** register rows + the BUILT Academy data-model spec (SPEC-DM-001 — 27 tables, 8 RLS classes), then frame **R21** (data-model, tier 4). → PMO register R21.
- In flight / paused: **R12** (P1 Tutor/Retrieval/Corpus) still `planned`, resumes tier 6 — decision spine (audit topology, section-scoped retrieval, synthetic-vs-real demo data, drift gate) framed but unruled, parked. **Deep Research Vault** (12-file external reference) untracked in Edu-OS root — evidence-not-authority; absorption deferred.
- HEAD commit: **4ee4d1f** (R06; architecture tier closed) — pushed to origin/main.

## 2. Decisions & Ratifications (this session)
- **D1 — Institutional personas P2–P5 = domain modules in the 5 inherited layer-repos** (frontend·api·tutor·platform·infra), not service-per-persona. Reuses BUILT topology; avoids microservice sprawl; reversible to thin read-services Phase-2. Government aggregate channel is the exception — isolated module in `platform` with its own `govt-aggregator` CapBAC token. (R05.)
- **D2 — Master Orchestrator = Layer-7 instantiation with its own CapBAC token**, distinct from the Tutor's retrieval-read-only scope. Deterministic-routing invariant (no open-ended agent loops; handoffs explicit/bounded/logged). Per-persona spec-contract TEMPLATE in ADR-P003, instantiated by R16–R20; evaluator seam for P3/P4 (mandatory, MVP-stub). MVP co-located in `tutor` (hard boundary), Phase-2 split. Satisfies inherited FLAG-COORD gate; GATES R16–R20. Reasoning: coordination is the one greenfield layer — needed an ADR before any persona build. (ADR-P003 / R32.)
- **DP-seam (ADR-P001 → v1.0.1).** Differential-privacy seam (ε-budget, min-cell suppression, release-budget tracker) on top of k-anonymity; designed-in now / Phase-2 impl. Reason: k-anon weak on high-dim education data vs composition attacks (LAK 2025). Additive; R1/R2/R3 untouched; resolved Q-EduOS-1 (logically-isolated read-lane + own CapBAC; physical separation Phase-2). (R09.)
- **Under-18 child-data pipeline + guardian-consent ledger = MVP-required** (Academy was 18+only/deferred). Detail → R26. (R09.)
- **Rollback activation.** Dormant in the read-only Tutor; becomes live once P2–P5 carry bounded execution — every state-modifying persona action must be reversible. (R10/R08.)
- **AGF enforcement re-homes to product-side.** The 7 rules are BUILT canon, but Academy enforces via COMPANY personas (ctopod/ethicspod/legalpod) which don't govern the Edu OS product. R10 restates with product-side enforcement (governance module, Orchestrator gate, CI/RAGAS/SafeRAG, RLS/CapBAC, audit). Reason: correctness + single-source. (R10.)
- **Comprehension-only enforced by construction.** No CapBAC token grants behavioural/predictive inference — unreachable, not merely prohibited. Locked #2 hardened from policy to architectural invariant. (R10/ADR-P002.)
- **Framework alignment = documentation, not certification.** DPDP binding (Fiduciary, 13 May 2027) + India AI Act design-to-accommodate primary; NIST AI RMF / ISO 42001 / EU AI Act Annex III voluntary (DD/export-readiness; EU Act binds only on EU-used outputs). Per-persona risk-classification artifact → R27. Reason: certification is commercial/out-of-scope; the crosswalk is in-scope DD evidence. (R10.)
- **Design positions delegated (not escalated):** reranker seam (RRF-only Phase-1 kept — defensible for tenant-scoped corpus — optional cross-encoder Phase-1.5 A/B on RAGAS); gateway guardrails (PII redaction + jailbreak) for minors; SafeRAG adversarial + component-level eval in CI; similarity_floor as calibration hypothesis per nomic-prefix. (R08.)
- **Deep Research Vault = evidence, not authority.** Locked decisions govern; flag (not absorb) anything pushing on locked WHAT. Finding: stack is mainstream-correct/de-risked; comprehension-only is moat + compliance shield. Five action items routed (consent→R26; DP→done; Bedrock pinning→R09; ISO42001+per-persona risk→R10/R27; threshold calibration→R08/R11). Absorption deferred.

## 3. Patterns & Operating Lessons
- **Commit ≠ push (two-phase durability).** OpenCode commits LOCALLY only; push is the founder's terminal (no SSH credential in OpenCode). "Trust the commit" = local correctness; remote backup + PK-sync need a terminal push. Keep packets push-free; prompt a push at tier boundaries. (Surfaced after 10 commits accumulated unpushed.)
- **Atomic register transitions.** Every authoring commit carries the PMO Stage transition (planned→draft) in the same commit — register never drifts from disk.
- **STEP-0 prints volatile register lines** to lock an exact `old_str` rather than guessing it.
- **Less ceremony (founder directive):** trust the commit (no post-commit PK round-trips); STEP-0 only where it prevents concrete failure; architecture docs straight-to-packet (frame approved), ADRs draft-in-chat first.
- **Inspect canon before restating.** Pulled BUILT tutor/governance canon (5-stage cycle, AGF 7 rules, LCM, retrieval params) via PK before R08/R10 — never from memory.

## 4. Anomalies & Drifts Surfaced
- **OpenCode has no push credential** — push is terminal-only. Model corrected; packets remain push-free. (New.)
- **PK lags disk by everything-since-last-push** (project-sync pulls from GitHub) — inspect same-session work against disk/known-authored content, not PK.
- **Three pre-schema legacy root strays** dispositioned in PMO §4.1 (reference-only; two out-of-scope website/commercial). No relocation.
- **Deep Research Vault** untracked stray — leave untracked or gitignore; absorption deferred.
- **D4 — frontmatter `type` enum** lacks pmo/spec/architecture tokens → Authoring-Protocol v0.2.

## 5. Open Threads
- **Memory snapshot stale** (R05-open / D1–D2-pending) — non-authoritative; PMO+recap carry current state. Refresh memory only if/when founder calls it.
- **Tier-4 needs BUILT-schema precision** — R21–R23 instantiate ADR-P002 authz + R09 data plane into concrete tables/RLS against BUILT SPEC-DM-001; a wrong column propagates.
- **Housekeeping (low):** naming kebab-vs-Title-Case + company-canon commit-scope → Protocol v0.2; the type-enum amendment (D4).
- **R12 decision spine unruled** (parked to tier 6).
- **Deep Research Vault absorption** — dedicated later pass.
