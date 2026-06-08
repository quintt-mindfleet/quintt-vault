---
title: "Cowork Packet — Step 3.1.A-WRITE: Apply VMA v1.1 → v1.2 (agent_scope)"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-01
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Step-3.1.A-VMA-agent_scope-Amendment-Propose]]"
  - "[[Step-3.0-Platform-Recon-2026-06-01]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.A-WRITE-VMA-v1.2.md
tags: [cowork-packet, vma, agent-scope, vault-amendment, academy-platform]
---

# Cowork Packet — Step 3.1.A-WRITE: Apply VMA v1.1 → v1.2 (agent_scope)

> Self-save packet for the write run that amended [[Vault-Master-Architecture-v1.2]] from v1.1 to v1.2,
> adding `agent_scope` as a closed optional frontmatter field (§8.2), extending §8.6 controlled-vocabulary
> governance, and de-hardcoding the §18.1 version reference. Closes GAP-02 from Step-3.0 recon.

---

## §1 — Context

**Prior packet:** [[Step-3.1.A-VMA-agent_scope-Amendment-Propose]] proposed the `agent_scope` field and
was gate-reviewed by Founder with three refinements: (1) single-line comment in §8.2, (2) §18.1 durable
fix replacing hardcoded version/date, (3) supersede-chain hygiene (archive snapshot before live edit).

**Authority:** Founder SOLO-APPROVED this protected-file change. §18.3 joint-authority deviation (Sharmila
co-sign) deferred to Director—Education & People role formalisation; deviation logged in CHANGELOG row.

**Closes:** GAP-02 (Step-3.0 recon — agent_scope not in VMA, defined only in CAS §9 and Platform Blueprint D11).

---

## §2 — Write Scope (exactly 3 files touched)

| Action | File | Change |
|---|---|---|
| CREATE | `09_Archive/Superseded-Versions/Vault-Master-Architecture-v1.1-superseded-2026-06-01.md` | Verbatim copy of v1.1 with frontmatter: `status: superseded`, `superseded_by: [[Vault-Master-Architecture-v1.2]]` |
| AMEND | `00_Vault-System/Vault-Master-Architecture-v1.1.md` *(Founder renames to v1.2 in Obsidian — COP A6)* | 5 edits: frontmatter (version/canon_version/last_updated/supersedes/vault_path) + §8.2 + §8.6 + §18.1 + APPENDIX A |
| CREATE | `07_Operations/Cowork-Packets/Step-3.1.A-WRITE-VMA-v1.2.md` | This self-save packet |

---

## §3 — Changes Applied (verbatim record)

### 3.1 Archive snapshot frontmatter changes only

```yaml
status: superseded          # was: locked
superseded_by:
  - "[[Vault-Master-Architecture-v1.2]]"   # added
vault_path: Quintuple-KB/00_Vault-System/Vault-Master-Architecture-v1.1.md   # RETAINED (not changed)
```

### 3.2 Live VMA frontmatter

```yaml
version: v1.2               # was: v1.1
canon_version: v1.2         # was: v1.1
last_updated: 2026-06-01    # was: 2026-05-27
supersedes:
  - "[[Vault-Master-Architecture-v1.0-superseded-2026-05-27]]"   # retained
  - "[[Vault-Master-Architecture-v1.1-superseded-2026-06-01]]"   # added
vault_path: Quintuple-KB/00_Vault-System/Vault-Master-Architecture-v1.2.md   # was: v1.1
```

### 3.3 §8.2 — `agent_scope` optional field (inserted after `cfopod` in persona_routing block)

```yaml
agent_scope: [tutor | internal-exclude]   # Tutor RAG corpus gate; absent ⇒ internal-exclude (fail-safe). Enum owned here; enforcement: CAS §9 RF-004 + AI-ML-Infra §3.4.
```

### 3.4 §8.6 — Controlled-vocabulary governance sentence

Before: `` `status` and `type` are closed controlled vocabularies owned by this document. ``

After: `` `status`, `type`, and `agent_scope` are closed controlled vocabularies owned by this document. ``

### 3.5 §18.1 — De-hardcoded version reference

Before: `**Quintuple Vault Master Architecture v1.0** — LOCKED — May 20, 2026.`

After: `Authoritative version, status, and lock date are declared in the YAML frontmatter (`version:`, `status:`, `last_updated:`) and Appendix A (Changelog). Prose hardcoding of version numbers in this section is prohibited — it creates drift each time the document is amended. Consult frontmatter as the single version source of truth.`

### 3.6 APPENDIX A — v1.2 CHANGELOG row (prepended)

```
| **v1.2** | **2026-06-01** | §8.2: added `agent_scope` optional field, closed enum `tutor | internal-exclude`. Semantics: `tutor` = included in Academy Tutor RAG index at index-build time; `internal-exclude` = physically excluded at index-build (not query-time); absent = `internal-exclude` (fail-safe default). §8.6: `agent_scope` added to controlled-vocabulary list. Ownership layering: VMA owns the value enum; CAS §9 RF-004 + AI-ML-Infra §3.4 own pipeline enforcement. §18.1: de-hardcoded version reference (drift fix). Authority: Founder (Anand Ganesan) — SOLO-APPROVED; §18.3 joint-authority deviation logged (Director Education & People co-sign deferred to role formalisation). Closes GAP-02 (Step-3.0 recon). | Founder (Anand Ganesan) |
```

---

## §4 — Self-Verification Record

| Check | Result |
|---|---|
| Archive yaml.safe_load | PASS — `status: superseded`, `superseded_by` present, `vault_path` retained as v1.1 |
| Live VMA yaml.safe_load | PASS — `version: v1.2`, `canon_version: v1.2`, `last_updated: 2026-06-01` |
| grep `agent_scope` field in §8.2 | PASS |
| grep `agent_scope` in §8.6 sentence | PASS |
| grep §18.1 durable text | PASS |
| grep v1.2 CHANGELOG row | PASS |

---

## §5 — Founder Actions Required (COP A6 + A3)

1. **Obsidian rename** (COP A6 — Founder-only): In Obsidian, rename
   `00_Vault-System/Vault-Master-Architecture-v1.1.md`
   → `00_Vault-System/Vault-Master-Architecture-v1.2.md`
   Obsidian auto-updates all inbound wikilinks on rename.

2. **Git commit** (COP A3 — Founder-executed): From Mac Terminal inside vault root:
   ```
   cd "<vault-root>"
   git add "00_Vault-System/Vault-Master-Architecture-v1.2.md"
   git add "09_Archive/Superseded-Versions/Vault-Master-Architecture-v1.1-superseded-2026-06-01.md"
   git add "07_Operations/Cowork-Packets/Step-3.1.A-WRITE-VMA-v1.2.md"
   git commit -m "amend: VMA v1.1 → v1.2 — add agent_scope field §8.2, extend §8.6 vocab governance, fix §18.1 drift — closes GAP-02"
   ```
   Note: After the Obsidian rename, git will see the v1.1 file as deleted and v1.2 as new. Both need staging.

---

## §6 — Deviations from Propose Packet

| Item | Deviation | Reason |
|---|---|---|
| §18.1 exact wording | Not specified in propose packet; wording authored by Cowork in this run | Packet said "exact wording to be proposed and reported" — wording is recorded in §3.5 above for Founder ratification |
| vault_path update | Updated to v1.2 in frontmatter pre-rename | Pre-emptive; consistent with all other v1.2 indicators. Founder rename makes filesystem match. |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-01 | Initial self-save packet for Step 3.1.A-WRITE run | Founder via Cowork |
