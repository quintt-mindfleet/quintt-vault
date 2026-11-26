---
title: "Step 3.1.A — VMA §8.2 agent_scope Amendment (Propose-First)"
type: cowork-packet
status: draft
version: v1.0
last_updated: 2026-06-01
owner: Anand Ganesan (Founder & MD)
generated_by: Cowork (Build-Governance Engine)
authorized_by: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
mode: read-vault + propose-diff (protected-file — no VMA write this run)
preceding_packet: Step-3.0-Platform-Recon-2026-06-01
vault_path: Quintuple-KB/07_Operations/Cowork-Packets/Step-3.1.A-VMA-agent_scope-Amendment-Propose.md
tags: [cowork-packet, step-3-1-a, vma-amendment, agent-scope, propose-only, protected-file]
---

# Step 3.1.A — VMA §8.2 `agent_scope` Amendment (Propose-First)

> **Mode:** READ-VAULT + PROPOSE-DIFF. Protected-file rule in force — VMA not edited this run.
> **Only write this run:** this packet self-save.
> **Register updates:** None — propose-only packet.
> **Gate:** Founder + Claude review of §3 before any write to VMA proceeds.

---

## §1 — SCOPE

Formalise `agent_scope` as a VMA §8.2 optional frontmatter field. The field currently exists only as a curriculum-specific convention in `Chapter-Authoring-Standard-v1.2` §9 (ratified RF-004, 2026-05-30). Extending it to VMA §8.2 makes it a **vault-wide governance field** — giving every Academy Platform Tech-KB file, PMO file, and any future non-curriculum file a canonical, machine-readable, auditable declaration of Tutor-corpus inclusion/exclusion. This closes GAP-02 from Step 3.0 Recon.

---

## §2 — READ TARGETS (verbatim captures)

### §2.1 — VMA §8 — Current Structure (Captured Verbatim)

**VMA current version:** v1.1 (locked 2026-05-27)
**VMA file:** `00_Vault-System/Vault-Master-Architecture-v1.1.md`

**VMA §8 subsection structure (H3 headings):**
- `### 8.1 The mandatory frontmatter fields` (lines 803–835)
- `### 8.2 Optional frontmatter fields` (lines 836–865)
- `### 8.3 Frontmatter for non-canonical documents` (lines 866–880)
- `### 8.4 Why YAML frontmatter matters` (lines 881–892)
- `### 8.5 Frontmatter enforcement` (lines 893–898)
- `### 8.6 Controlled-vocabulary governance` (lines 899–904)

**VMA §8.2 — exact current text:**

```markdown
### 8.2 Optional frontmatter fields

Use as relevant:

```yaml
canon_version: vMAJOR.MINOR              # When status is "locked" — reinforces lock state
mutability: [append-only]                # Content may be appended but never edited (founding narrative, audit logs)
supersedes:                              # When this version replaces previous version(s)
  - "[[Previous-Document-Name]]"
superseded_by:                           # When this document has been superseded
  - "[[Newer-Document-Name]]"
priority: [P0-foundational | P0 | P1 | P2 | P3]
related:                                 # Cross-reference wikilinks
  - "[[Related-Doc-1]]"
  - "[[Related-Doc-2]]"
persona_routing:                         # Which persona pods consume this doc
  - masterpod
  - chropod
  - cfopod
authors:                                 # Multi-author documents
  - [Person 1]
  - [Person 2]
review_cadence: [monthly | quarterly | annual | on-trigger]
next_review_date: YYYY-MM-DD
gates:                                   # For documents with operational gates
  - "P0 within 30 days of lock"
parent_document:                         # Pointer to parent in document hierarchy
  - "[[Function-Blueprint-Name]]"
```
```

**VMA §8.6 — exact current text:**

> `` `status` and `type` are closed controlled vocabularies owned by this document. Authors select from the enum; authors do not coin new values. A genuinely new document class or lifecycle state requires a VMA amendment (recorded as a dated ADR) that adds the value with a one-line definition. Inventing a value out-of-band is the drift mechanism this rule exists to close. See `[[Vault-Architecture-ADR-v1.0]]`. ``

**VMA APPENDIX A CHANGELOG — house style:**

```
| Version | Date | Change | Author |
|---|---|---|---|
| **v1.1** | **2026-05-27** | Per [[Vault-Architecture-ADR-v1.0]]: status enum → 5 states + mutability modifier; type enum → curated controlled vocabulary; controlled-vocabulary governance rule (§8.6); two-corpus rule (§8.4); retrieval tiers (§12.4); Vertical × Function → Persona model (Principle 7). v1.0 superseded to archive. | Founder (Anand Ganesan) |
```

**VMA §18.1 pre-existing defect noted:** The text says "**Quintuple Vault Master Architecture v1.0** — LOCKED — May 20, 2026" but the current version is v1.1. This was not updated when v1.1 was authored. Out of scope for this amendment; flagged in §DEVIATIONS.

**VMA §18.3 — amendment authority for this change:**
Adding `agent_scope` to §8.2 is a "Material change to YAML frontmatter standard" → **Structural** → requires **Founder + Director — Education & People (joint)** approval.

**VMA §18.4 — version increment:**
Structural amendment → **v1.x increment** → proposed version: **v1.2**.

---

### §2.2 — Chapter-Authoring-Standard v1.2 §9 RF-001–RF-005 (Captured Verbatim)

**Section heading:** `## 9. RAG CORPUS BOUNDARY (Blueprint D11)`
**CAS status:** locked (ratified by Founder 2026-05-30)

**Verbatim §9 text (authoritative physical-enforcement spec):**

> The Tutor RAG agent grounds ONLY on:
> - Curriculum chapters with `agent_scope: tutor` (T1 files: `type: canon-chapter`; T2 files: `type: tier-2-expansion`)
> - Named canonical frameworks referenced in the curriculum (AI Risk Periodic Table, 8 Pillars, Governance Cycle, Persona Mesh, Protocol Stack)
> - NIST/EU/DPDPA/RBI/IRDAI layer source frameworks as taught in the curriculum
>
> The Tutor MUST NEVER ground on:
> - Operational vault documents (`type: system-document`, `type: function-blueprint`, `type: policy`, etc.)
> - HR, Finance, Legal, People, Personas (`05_People/`, `04_Personas/`)
> - Platform-governance documentation (`03_Verticals/03_MindFleet-Academy-Platform/`)
> - Internal-exclude tags: `[internal-exclude]`
>
> The `agent_scope: tutor` key on curriculum chapters, combined with `classification: internal`, is the machine-readable enforcement mechanism. The Tutor pipeline MUST filter on `agent_scope == "tutor"` to build its index.
>
> **Physical enforcement (v1.1):** The Tutor RAG pipeline enforces this boundary by filtering on `agent_scope`. Only files with `agent_scope: tutor` are included in the Tutor index. Delivery files carry `agent_scope: internal-exclude` and are physically unreachable by the Tutor agent — they are excluded at index-build time, not at query time. No delivery file can be accidentally retrieved regardless of query content.
>
> **Tutor index filter (canonical — ratified RF-004, 2026-05-30):** `agent_scope == "tutor"` is the sole access control filter. `type` is a content descriptor only — not an access filter. T1 canon files: `type: canon-chapter`; T2 canon files: `type: tier-2-expansion`; delivery files: `type: delivery-guide`. The Tutor pipeline MUST filter on `agent_scope == "tutor"` exclusively. Filtering on `type` would silently exclude T2 canon files.

**RF-004 verbatim (the directly relevant routing flag):**

> **`agent_scope` is the sole Tutor index filter. `type` is a content descriptor only.** T2 canon files retain `type: tier-2-expansion`. T1 canon files: `type: canon-chapter`. Delivery files: `type: delivery-guide`. The Tutor pipeline MUST NOT filter on `type`. Filtering on `type: canon-chapter` would silently exclude all T2 files from the Tutor index. — *Ratified 2026-05-30*

---

### §2.3 — AI-ML-Infrastructure §3.4 (Two-Corpus Pipeline — Infrastructure-Level Enforcement)

**Verbatim opening:**

> Per [[Vault-Architecture-ADR-v1.0]] §8.1, two distinct corpora are derived from the vault. This is the first build document with authority to specify both extraction pipelines (prior canon specified only the Qdrant retrieval side).
>
> **§3.4.1 — Fine-Tuning Corpus (→ model weights; the durable C).** Membership: `status ∈ {locked, living}` AND `type ∈` doctrine classes AND `classification ≠ Closed IP`. Per-persona subsets are filtered by `persona_routing`.
>
> **§3.4.2 — Qdrant LTM Retrieval Corpus.** Membership: `status ∈ {locked, living}` AND `classification ≠ Closed IP` AND `type ∉ {generated manifests, patches}`. Embedded via nomic-embed-text v1.5 into Qdrant per §3.3.

**Citation note:** §3.4 defines two corpora derived from the Quintuple persona-pod vault. The Academy Tutor RAG corpus is a **third, orthogonal corpus** not defined in §3.4 (its scope is curriculum-only; its extraction rule is `agent_scope == "tutor"`). §3.4 provides the architectural precedent that corpora are derived from frontmatter metadata at extraction time — the `agent_scope` field generalises this pattern to a new corpus type.

---

## §3 — PROPOSED DIFF (NO WRITE — GATE-REVIEW REQUIRED)

### §3(a) — Insertion Context

The new `agent_scope` field inserts into VMA §8.2 yaml block immediately **after `persona_routing`** and **before `authors`**. Rationale for position: `agent_scope` and `persona_routing` are semantically coupled — both govern access/routing; grouping them makes the frontmatter spec easier to scan. No structural change to the yaml block format; the new field matches house style (single-line inline comment).

Three body changes total:
1. **§8.2 yaml block** — add `agent_scope` field entry
2. **§8.6 controlled-vocabulary sentence** — add `agent_scope` to the list of closed enums
3. **APPENDIX A CHANGELOG** — prepend v1.2 row

Plus four frontmatter changes:
4. `version: v1.1` → `v1.2`
5. `canon_version: v1.1` → `v1.2`
6. `last_updated: 2026-05-27` → `2026-06-01`
7. Add `supersedes: ["[[Vault-Master-Architecture-v1.1-superseded-2026-06-01]]"]` (or extend existing `supersedes` list)

Plus one Founder-only file action (COP A6):
8. Rename `Vault-Master-Architecture-v1.1.md` → `Vault-Master-Architecture-v1.2.md`; archive v1.1 to `09_Archive/Superseded-Versions/Vault-Master-Architecture-v1.1-superseded-2026-06-01.md`.

---

### §3(b) — Proposed Diff

**CHANGE 1 of 3 — §8.2 yaml block: add `agent_scope` after `persona_routing`**

```diff
 persona_routing:                         # Which persona pods consume this doc
   - masterpod
   - chropod
   - cfopod
+agent_scope: [tutor | internal-exclude]  # Academy Tutor RAG corpus gate. tutor = file IS
+                                         # included in Tutor index at index-build time.
+                                         # internal-exclude = physically excluded at index-
+                                         # build time (not query-time filtered). Absent =
+                                         # treated as internal-exclude (fail-safe default).
+                                         # Non-curriculum files SHOULD carry internal-exclude
+                                         # for auditability. Spec: CAS §9 RF-004.
+                                         # Infra: [[AI-ML-Infrastructure-Architecture-v1.0]] §3.4.
 authors:                                 # Multi-author documents
```

> **Note on YAML comment multi-line format:** The `+` lines above render as multiple lines in the code block for readability. In the actual VMA file, the entry is one YAML key (`agent_scope`) followed by multi-line `#` comment lines. This is valid YAML — comment lines are not associated with any key. The yaml block is a markdown code fence for documentation purposes; it is not parsed by Obsidian as live YAML.

---

**CHANGE 2 of 3 — §8.6 controlled-vocabulary sentence: add `agent_scope`**

Current:
```
`status` and `type` are closed controlled vocabularies owned by this document.
```

Proposed:
```
`status`, `type`, and `agent_scope` are closed controlled vocabularies owned by this document.
```

Full proposed §8.6 replacement paragraph:

> `` `status`, `type`, and `agent_scope` are closed controlled vocabularies owned by this document. Authors select from the enum; authors do not coin new values. A genuinely new document class or lifecycle state requires a VMA amendment (recorded as a dated ADR) that adds the value with a one-line definition. Inventing a value out-of-band is the drift mechanism this rule exists to close. See `[[Vault-Architecture-ADR-v1.0]]`. ``

---

**CHANGE 3 of 3 — APPENDIX A CHANGELOG: prepend v1.2 row**

```diff
 | Version | Date | Change | Author |
 |---|---|---|---|
+| **v1.2** | **2026-06-01** | §8.2 amendment: added `agent_scope` as optional frontmatter field with closed enum `tutor` \| `internal-exclude`. Semantics: `tutor` = file included in Academy Tutor RAG index at index-build time; `internal-exclude` = physically excluded at index-build time (not query-time filtered); absent = treated as `internal-exclude` (fail-safe default). §8.6 amended: `agent_scope` added to controlled-vocabulary list alongside `status` and `type`. Authority: [Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md) §9 RF-004 (physical-enforcement spec); [[AI-ML-Infrastructure-Architecture-v1.0]] §3.4 (two-corpus pipeline precedent); Platform Blueprint D11 (RAG corpus boundary). Vault-wide rule: non-curriculum vault files SHOULD carry `agent_scope: internal-exclude` for auditability. | Founder (Anand Ganesan) + Sharmila — proposed via Cowork |
 | **v1.1** | **2026-05-27** | Per [[Vault-Architecture-ADR-v1.0]]: status enum → 5 states + mutability modifier; type enum → curated controlled vocabulary; controlled-vocabulary governance rule (§8.6); two-corpus rule (§8.4); retrieval tiers (§12.4); Vertical × Function → Persona model (Principle 7). v1.0 superseded to archive. | Founder (Anand Ganesan) |
```

---

### §3(c) — Version + CHANGELOG Proposal

| Field | Current | Proposed |
|---|---|---|
| `version` (frontmatter) | `v1.1` | `v1.2` |
| `canon_version` (frontmatter) | `v1.1` | `v1.2` |
| `last_updated` (frontmatter) | `2026-05-27` | `2026-06-01` |
| File name | `Vault-Master-Architecture-v1.1.md` | `Vault-Master-Architecture-v1.2.md` |
| Archive destination | — | `09_Archive/Superseded-Versions/Vault-Master-Architecture-v1.1-superseded-2026-06-01.md` |
| Amendment authority required | — | Founder + Sharmila (Structural per §18.3) |

**Proposed CHANGELOG row (standalone for copy-paste):**

```
| **v1.2** | **2026-06-01** | §8.2 amendment: added `agent_scope` as optional frontmatter field with closed enum `tutor` \| `internal-exclude`. Semantics: `tutor` = file included in Academy Tutor RAG index at index-build time; `internal-exclude` = physically excluded at index-build time (not query-time filtered); absent = treated as `internal-exclude` (fail-safe default). §8.6 amended: `agent_scope` added to controlled-vocabulary list alongside `status` and `type`. Authority: [Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md) §9 RF-004 (physical-enforcement spec); [[AI-ML-Infrastructure-Architecture-v1.0]] §3.4 (two-corpus pipeline precedent); Platform Blueprint D11 (RAG corpus boundary). Vault-wide rule: non-curriculum vault files SHOULD carry `agent_scope: internal-exclude` for auditability. | Founder (Anand Ganesan) + Sharmila — proposed via Cowork |
```

---

### §3(d) — Rationale (3 lines)

1. **Closes a governance gap.** `agent_scope` is currently enforced only within the Academy curriculum corpus (CAS §9). Without VMA-level definition, any Tech-KB or PMO file omitting the field is technically VMA-compliant — yet the omission silently relies on pipeline default-exclusion, which is fragile against future pipeline reconfiguration.
2. **Fail-safe semantics eliminate risk.** Treating absent = `internal-exclude` means a misfiled document cannot accidentally land in the Tutor corpus. The field makes the exclusion intention explicit and auditable without requiring a breaking change to existing files that predate it.
3. **Minimum-viable amendment.** Adding one optional field to §8.2 and extending the §8.6 vocabulary sentence is the smallest possible change that closes the gap — no structural change to §8.1 mandatory fields, no new section, no cascading doc updates required.

---

## §4 — PACKET SELF-SAVE

This packet saved to: `07_Operations/Cowork-Packets/Step-3.1.A-VMA-agent_scope-Amendment-Propose.md`

---

## §5 — DEVIATIONS

**DEV-01 — §3(b) multi-line YAML comment format.**
The YAML comment for `agent_scope` spans multiple lines (one `#` comment line per visual line) for readability. Some existing §8.2 fields use single long-line inline comments. Both are valid in a markdown YAML code fence. The multi-line form is recommended here because `agent_scope` has more complex semantics than other optional fields. Founder may prefer to consolidate to a single long line — propose the multi-line form as default; either is acceptable.

**DEV-02 — VMA §18.1 pre-existing defect (out of scope, flagged only).**
VMA §18.1 reads "Quintuple Vault Master Architecture **v1.0** — LOCKED — May 20, 2026" but the current version is v1.1. This was not corrected when v1.1 was authored. The proposed diff does NOT correct this — it is out of scope and requires a separate decision on whether to update §18.1 to track the "current version" dynamically. Flagged for Founder's awareness; recommend including the fix in the v1.2 write packet if the amendment is approved.

**DEV-03 — Amendment authority requires Sharmila co-approval.**
VMA §18.3: "Material change to YAML frontmatter standard" = Structural = "Founder + Director — Education & People (joint)." The proposed diff therefore requires Sharmila's explicit sign-off before Cowork may write it. The CHANGELOG row includes "Founder (Anand Ganesan) + Sharmila" as joint authors. Cowork will await Founder confirmation that Sharmila has reviewed and approved before proceeding to the write packet.

**DEV-04 — `agent_scope` is NOT being added to §8.1 mandatory fields.**
The packet instruction specifies §8.2 (optional/recommended). This is correct — making `agent_scope` mandatory in §8.1 would require retroactive remediation of ~150+ existing vault files that predate it. Optional is the right call. However, Cowork notes that the Project Instruction for the Academy Platform Build specifies that ALL files authored under `03_MindFleet-Academy-Platform/` MUST carry `agent_scope: internal-exclude`. This is an Academy-Platform-project-level requirement, not a vault-wide mandatory field requirement. No conflict, no change needed.

---

## §6 — A10 REGISTER UPDATE

None — propose-only packet. No deliverables completed this run.

---

## §7 — COMMIT MESSAGE (for write packet, not this run)

```
amend(vma): v1.1 → v1.2 · §8.2 agent_scope field + §8.6 controlled-vocab update · closes GAP-02 (Step-3.0 recon) · authority: CAS §9 RF-004 + AI-ML-Infra §3.4 + Platform Blueprint D11
```

---

## §8 — POST-EXECUTION

1. Founder reviews §3 diff → pressure-tests semantics (especially fail-safe default for absent field)
2. Sharmila reviews (joint structural authority per VMA §18.3)
3. On joint approval: Founder issues Step-3.1.A-WRITE instruction → Cowork applies the three body changes to VMA
4. Founder performs Obsidian rename (COP A6): `Vault-Master-Architecture-v1.1.md` → `Vault-Master-Architecture-v1.2.md`, archives v1.1
5. Founder runs git commit with message from §7

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-01 | Initial packet. Propose-only. Three body changes proposed to VMA; no writes executed. | Cowork per AG direction |
