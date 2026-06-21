---
title: Edu OS Vault Authoring Protocol
type: protocol
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [masterpod, ctopod]
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[Cowork-Operating-Protocol-v1.0]]"
vault_path: Quintuple-KB/00_Vault-System/Edu-OS-Vault-Authoring-Protocol-v0.1.md
tags: [protocol, vault-authoring, edu-os, opencode, governance]
---

# Edu OS Vault Authoring Protocol

> The operating ruleset for authoring Edu OS content into the Quintuple-KB. It extends
> the structural law ([[Vault-Master-Architecture-v1.2]]) and the controlled vocabularies
> ([[Vault-Architecture-ADR-v1.0]]); it does not replace them. Where this protocol is
> silent, the VMA governs. Where they conflict, the VMA wins and this protocol is amended.

## §1 — Purpose & Authority

Governs how Edu OS content is authored into the vault. **Extends**
[[Vault-Master-Architecture-v1.2]] (structural law) and [[Vault-Architecture-ADR-v1.0]]
(status/type vocabulary); does not replace them. Where this protocol is silent, the VMA
governs. Where they conflict, the VMA wins and this protocol is amended — never the reverse.

## §2 — Authoring Division (Brain / Hands)

- **Brain** (Strategic Advisor, in chat): authors the substantive content and the precise
  instruction — text, placement, frontmatter, links, commit message. Verifies every diff.
- **Hands** (OpenCode): executes file operations, enforces structural and referential
  integrity, commits, and pushes. **Never autonomously authors doctrine.** If content is
  missing or ambiguous, the Hands STOP and request it; they do not generate substance to
  fill a gap.
- **Authority** (Founder): approves; resolves open design decisions; holds amendment authority.

## §3 — The Gated Loop

One logical unit of work per cycle: **instruction → execute → commit → STOP → verify the
diff → next.** Never batch unverified changes. Project-knowledge sync is eventual-consistency
and is not the verification channel — verify against the committed diff, not a re-search.

## §4 — Frontmatter Contract

Every new Edu OS document carries complete frontmatter per VMA §8.1.

- `status` ∈ the five-state canonical vocabulary only:
  `draft | living | locked | superseded | archived` (+ `mutability: append-only` where applicable).
- `type` ∈ the sanctioned enum ([[Vault-Architecture-ADR-v1.0]] §6.2) only. Authors select;
  authors never coin. If the needed type is absent, **STOP and flag a VMA amendment** — do
  not invent a value.
- `version` present for `living | locked | superseded | archived`; optional for `draft`.

## §5 — Placement

Per the Vertical × Function → Persona model:

- Cross-cutting canonical decisions (data governance, fiduciary, platform architecture) →
  `01_Canonical/Architecture/` as canonical ADRs.
- Edu OS vertical design (the five-persona architecture, Edu OS specs) →
  `03_Verticals/08_Edu-OS/`, with internal substructure as needed.
- Phase-1 platform specs (the existing Academy-Platform build) →
  `03_Verticals/03_MindFleet-Academy-Platform/`.
- Function-level decisions → `02_Functions/{function}/`.

The top-level 11-folder hierarchy is invariant. New substructure exists only *within* a vertical.

The PMO register's **folder column records physical placement** — the folder the file actually lives in — not a topical grouping. A cross-cutting ADR therefore shows its physical `03_ADR/` location even when it concerns another domain; the topical relationship lives in the document's own content and `related:` links.

## §6 — Naming

Per VMA §7: kebab-case, versioned (`-v1.0`), no spaces, no em-dashes or special characters,
no capture artifacts. The filename is the document's identity — clean and resolvable.

## §7 — Referential Integrity

Every cross-reference is a `[[wikilink]]`; the `related:` field lists them. On any rename or
move, the Hands sweep **all** inbound links across the whole vault — zero dangling links
permitted. This is the integrity the Hands guarantee that the Brain cannot: the Brain sees
only the curated working set; the Hands see the whole disk.

## §8 — Versioning & Supersession

`draft` → `living` (increments in place) or `locked` (frozen; changes only by patch-bump
`v1.0 → v1.0.1` or by supersession). Every document carries a CHANGELOG. Superseded documents
move to `09_Archive/Superseded-Versions/{year}/` per VMA §15 — never deleted. ADRs follow the
canonical ADR structure (Status, Context, Decision, Rationale, Alternatives, Consequences,
Amendment Protocol, Changelog).

**Freeze-in-place — status transitions never rename.** A status transition (`draft → living`, `living → locked`) is a frontmatter-only change: it does not bump the version or rename the file, and so triggers no §7 link sweep. A version (hence filename) change occurs only on a *substantive content amendment* — a living document incrementing in place, or a locked document's patch-bump/supersession above — which then does trigger the §7 inbound-link sweep. This keeps batch promote/lock passes atomic and link-stable across the vault.

## §9 — Commit Discipline

Conventional commits with scope: `feat(edu-os):`, `fix(edu-os):`, `chore(vault):`. One
logical unit per commit; the document's CHANGELOG is updated in the same commit (per
[[Cowork-Operating-Protocol-v1.0]] A1/A10). Push to `main`; project knowledge re-syncs.

## §10 — Git & Working-Set Hygiene

Only `.md` (+ referenced assets) and root tooling files (`AGENTS.md`, `opencode.json`) are
tracked. `.gitignore`: `**/.obsidian/`, `*.pdf`, `*.docx`, `*.html`, `*.xlsx`, vertical
`*-os.json`. New Edu OS documents land in the linked working-set folders (`08_Edu-OS`,
`03_MindFleet-Academy-Platform`, `01_Canonical`) so the Brain can verify them. Keep documents
lean — authoring happens into a capacity-constrained project-knowledge layer.

## §11 — Prime Directive: Zero New Drift

Every new Edu OS document is born VMA-compliant — canonical status, sanctioned type, complete
frontmatter, clean filename, no dangling links. Legacy drift is quarantined to a separate
scheduled sweep; new content never adds to it. A non-compliant document is not committed.

## §12 — Pre-Commit Self-Check (Hands, before every commit)

- [ ] frontmatter complete (VMA §8.1)
- [ ] status canonical (five-state vocab)
- [ ] type sanctioned (ADR §6.2 enum)
- [ ] version present if required
- [ ] filename clean (VMA §7)
- [ ] placement correct (§5)
- [ ] no dangling wikilinks
- [ ] CHANGELOG updated

Any fail → STOP, report, fix. Flags: `non-canonical-status | non-canonical-type |
missing-version | no-frontmatter | dangling-link | bad-placement`.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-21 | Finalized pre-promotion: §5 folder-column = physical-placement semantics; §8 freeze-in-place convention (status transitions frontmatter-only — no version bump/rename; renames only on substantive amendment → §7 sweep). Promoted draft→living. Type-sanction (protocol) tracked under the deferred VMA §6.2 pass (Edu OS PMO Drift D4). | Founder (Anand Ganesan) |
| v0.1 | 2026-06-19 | Initial draft. Establishes the Brain/Hands division, the gated loop, the frontmatter contract (canonical status + §6.2 type enum), placement, naming, referential integrity, versioning/supersession, commit discipline, git hygiene, the zero-new-drift prime directive, and the pre-commit self-check. Extends VMA v1.2 and Vault-Architecture-ADR v1.0. | Founder (Anand Ganesan) |
