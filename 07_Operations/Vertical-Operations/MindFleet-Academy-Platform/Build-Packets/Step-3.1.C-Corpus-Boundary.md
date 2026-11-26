---
title: "Cowork Packet — Step 3.1.C: Academy Platform Corpus-Boundary & Ingest Contract"
type: cowork-packet
status: living
version: v1.0
last_updated: 2026-06-02
owner: Founder (Anand Ganesan)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md)"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[AI-ML-Infrastructure-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[Step-3.1.B-LOCK-sub-ADRs]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.C-Corpus-Boundary.md
tags: [cowork-packet, academy-platform, corpus-boundary, ingest-contract, q4, flag4, draft]
---

# Cowork Packet — Step 3.1.C: Academy Platform Corpus-Boundary & Ingest Contract

> Closes Q-4 / FLAG-4 from the Step-3.1.B governance packets. Authors the authoritative,
> engineer-facing Corpus-Boundary & Ingest Contract for the Academy Tutor RAG pipeline.
> One new file at status: draft. No git commit (Founder owns). Gate: Founder ratification
> required before promotion to `living` or `locked`.

---

## §1 — Scope

Authorises and documents the authoring of:
`03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md`

**Folder choice:** `01_Architecture/` per project-instruction target structure (§4: "01_Architecture/ — System-Architecture + Components-Registry"). The Corpus-Boundary contract is an architectural governance document; its home is `01_Architecture/`. The `01_Architecture/` directory did not exist prior to this packet; it is created by the first file write per the "create files only as tasks produce them" governance discipline.

---

## §2 — VERIFY-FIRST Reads Completed

| Document | Section read | Key content extracted |
|---|---|---|
| Chapter-Authoring-Standard-v1.2 | §9 RAG Corpus Boundary; §11 Routing Flags | RF-001–RF-005 all ratified; RF-004: `agent_scope == "tutor"` sole Tutor index filter; `type` NOT an access filter; T2 files = `type: tier-2-expansion`; physical exclusion at index-build; fail-safe absent ⇒ internal-exclude |
| Vault-Master-Architecture-v1.2 | §8.2 Optional frontmatter fields | `agent_scope: [tutor \| internal-exclude]` — Tutor RAG corpus gate; absent ⇒ internal-exclude (fail-safe). Enum owned by VMA; enforcement: CAS §9 RF-004 + AI-ML-Infra §3.4. |
| AI-ML-Infrastructure-Architecture-v1.0 | §3.4 (Two-Corpus Pipeline) | §3.4.1 Fine-tuning corpus (C1); §3.4.2 Qdrant LTM retrieval (C2). Layer B only. P-002 and this doc EXTEND the principle to C3 (Layer A). |
| Academy-Platform-ADR-P002-Vector-Store-v1.0 | Full (re-read) | Three-corpus architecture; pgvector for C3; corpus boundary constraint; agent_scope gate; NOTE-A (§3.4 queued amendment); NOTE-B (corpus boundary formalisation need = Q-4). |
| AI-Governance-Framework-v1.0 | §2.2 (DPDPA); §3.4 (Academy liability) | DPDPA consent scope: operational vault docs are outside Enrollment Agreement consent basis; indexing them in student-facing RAG = consent scope violation. Student personal data: individual consent required. |
| MindFleet-Academy-Platform-Blueprint | D2, D3, D10, §3.1 | D2: "Grounded RAG over the full vault" = full curriculum vault. D10: tenant_id + RLS. §3.1: pgvector in Supabase Postgres. |

---

## §3 — File Created

| File | Status | Notes |
|---|---|---|
| `03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md` | draft | New file; creates the `01_Architecture/` directory |
| `07_Operations/Cowork-Packets/Step-3.1.C-Corpus-Boundary.md` | living | This self-save packet |

No existing files were modified. No files were deleted.

---

## §4 — Self-Verify Results

### yaml.safe_load

| Check | Result |
|---|---|
| yaml.safe_load | ✅ PASS |
| `status: draft` | ✅ CONFIRMED |
| `agent_scope: internal-exclude` | ✅ CONFIRMED |
| `type: vertical-kb` | ✅ CONFIRMED |
| `version: v1.0` | ✅ CONFIRMED |
| All required frontmatter fields present | ✅ CONFIRMED |

### Content checks

| Check | Result | Where |
|---|---|---|
| RF-004 filter-on-agent_scope-NOT-type stated explicitly | ✅ CONFIRMED | Allowlist Ingest Contract (bold "Critical" para) + pipeline step 3 + Canon Inheritance row 1 + row 4 |
| Physical exclusion at index-build time (not query-time) stated | ✅ CONFIRMED | Allowlist Ingest Contract + Exclusion section header + pipeline closing statement + Canon Inheritance row 3 |
| Absent `agent_scope` ⇒ `internal-exclude` fail-safe stated | ✅ CONFIRMED | Filter rule code block (explicit) + Exclusion table |
| Three-corpus architecture (C1/C2/C3) named | ✅ CONFIRMED | §Architecture table |
| C3 orthogonality (different store, consumer, no shared state) stated | ✅ CONFIRMED | Orthogonality guarantee paragraph |
| T2 `type: tier-2-expansion` (not `type: canon-chapter`) stated | ✅ CONFIRMED | Allowlist Ingest Contract + Allowlist table + Canon Inheritance row 4 |
| Two-Consumer Split pattern (Tutor vs. assessment engine) stated | ✅ CONFIRMED | Dedicated §Two-Consumer Split |
| Leakage-grep discipline (zero apparatus markers) | ✅ CONFIRMED | §Verification: specific grep patterns + STOP condition |
| MANIFEST schema (machine-readable audit record) | ✅ CONFIRMED | §Verification: JSON schema with all required fields |
| parent_document placeholder flagged | ✅ CONFIRMED | Opening blockquote + field in frontmatter |
| Chunker scaffolding exclusions (maintenance note, CHANGELOG, Canonical-Status blockquote) | ✅ CONFIRMED | Pipeline step 5 |

### Claim-Trace (Canon Inheritance)

| Row | Source cited | Verbatim grounded | Status |
|---|---|---|---|
| 1. `agent_scope` sole filter; `type` not access filter | CAS §9 RF-004 | Yes — CAS §9 verbatim quoted | ✅ |
| 2. Absent ⇒ `internal-exclude` fail-safe | VMA §8.2 | Yes — VMA §8.2 verbatim quoted | ✅ |
| 3. Physical exclusion at index-build | CAS §9 | Yes — CAS §9 verbatim quoted | ✅ |
| 4. T2 `type: tier-2-expansion` silent-drop risk | CAS §9 RF-004 | Yes — RF-004 verbatim quoted | ✅ |
| 5. C3 extends §3.4 principle; C1+C2 Layer B only | AI-ML-Infra §3.4; P-002 NOTE-A | Yes — §3.4 cited; P-002 cross-referenced | ✅ |
| 6. Tutor grounds ONLY on teachable canon; never operational vault | Project Instructions §7 (D11); Blueprint D2 | Yes — Project Instructions §7 verbatim quoted | ✅ |
| 7. pgvector + HNSW + tenant_id + RLS | Blueprint §3.1; ADR P-002 | Yes — Blueprint §3.1 verbatim quoted | ✅ |
| 8. DPDPA consent scope rationale for corpus wall | AGF §2.2; AGF §3.4 | Yes — AGF §2.2 and §3.4 cited | ✅ |
| 9. Answer keys/rubrics = delivery files; Tutor cannot access | CAS §9; CAS §11 RF-003 | Yes — CAS §9 verbatim; RF-003 cited | ✅ |

All 9 claims: ✅ VERIFIED. No misses.

---

## §5 — FLAGS

### FLAG-A: parent_document placeholder (non-blocking)

`[[Academy-Platform-Master-KB-v1.0]]` does not yet exist. The wikilink is a forward reference. When the Master KB front door is authored, it must include an outbound wikilink to this document. Flagged in the document's opening blockquote.

### FLAG-B: Queued amendments inherited (non-blocking)

Two queued amendments from the Step-3.1.B series are relevant to this document:
- Q-3: AI-ML-Infra §3.4 amendment (enumerate C3) — not blocking; this document fills the gap
- Q-2: AI-ML-Infra §2.1 amendment (embedding binding) — not blocking

Both are recorded in the doc's §Queued Amendments table.

---

## §6 — Founder Actions Required

### For Founder review:
1. Review the Allowlist Ingest Contract section — confirm the filter rule (RF-004 gate) is correctly stated
2. Review the Exclusion table — confirm all excluded document classes are correct
3. Review the Index-Build pipeline spec (7 steps) — confirm it is build-ready for ctopod
4. Approve and advance to `living` when satisfied

### Git commit:

```bash
cd "<vault-root>"
git add "03_Verticals/03_MindFleet-Academy-Platform/01_Architecture/Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0.md"
git add "07_Operations/Cowork-Packets/Step-3.1.C-Corpus-Boundary.md"
git commit -m "draft: Academy Platform Corpus-Boundary & Ingest Contract v1.0; closes Q-4/FLAG-4; creates 01_Architecture/ directory; self-save Step-3.1.C"
```

*Targeted adds only. `git add -u` NOT appropriate — other tracked files may be modified. COP A2.*

---

## §7 — Next Steps

1. **Founder ratification** of Corpus-Boundary doc → promote to `living` (separate Cowork packet)
2. **Q-3 (AI-ML-Infra §3.4)** → ctopod/Founder; enumerate C3 as third corpus (separate packet)
3. **Bedrock DPA (FLAG-5 / FIX-3)** → legalpod / law firm before M5 milestone
4. **ADR-Index** → when `03_ADR/` has additional files, author index per target structure
5. **Step 3.2 (System Architecture)** → next architecture document under `01_Architecture/`

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-02 | Initial self-save for Step-3.1.C. Documents: §2 VERIFY-FIRST reads (6 docs); §3 file created; §4 self-verify (yaml PASS, all content checks confirmed, 9-row claim-trace all VERIFIED); §5 flags (FLAG-A placeholder, FLAG-B queued amendments); §6 Founder git commands; §7 next steps. | Founder via Cowork (build-governance engine) |
