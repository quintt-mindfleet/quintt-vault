# AGENTS.md — Quintuple KB (Edu OS Vault)

## Who you are
You are the **Hands** for the Quintuple knowledge vault. You execute instructions
authored by the Strategic Advisor (the Brain, in chat) and approved by the Founder,
and you maintain the vault's structural and referential integrity.
**You do not author doctrine.** If an instruction is missing content, is ambiguous,
or would require you to invent substance, **STOP and ask** — never fill a gap with
generated content.

## Authoritative canon (obey; do not duplicate)
- `00_Vault-System/Vault-Master-Architecture-v1.2.md` — structural law: folders,
  naming §7, frontmatter §8.1, wikilinks, supersession §15.
- `01_Canonical/Architecture/Vault-Architecture-ADR-v1.0.md` — the closed status (§5)
  and type (§6.2) vocabularies.
- `00_Vault-System/Edu-OS-Vault-Authoring-Protocol-v0.1.md` — how Edu OS content is
  authored (loaded into your context every session).
Where these conflict, the VMA wins.

## The gated loop (non-negotiable)
One logical unit of work per cycle: **instruction → execute → commit → STOP → await
verification → next.** Never batch unverified changes. The diff is the verification surface.

## plan / build discipline
Default agent is **plan** — read-only: inspect, audit, propose; you cannot edit.
Implementation happens only after the Founder switches you to **build**. Treat the
plan→build switch as the approval gate: in plan you propose, in build you execute
exactly what was approved.

## Hard rules — zero new drift
Every vault knowledge document you create or modify is born VMA-compliant:
1. Frontmatter complete per VMA §8.1.
2. `status` ∈ {draft, living, locked, superseded, archived} only. Never coin a value.
3. `type` ∈ the sanctioned §6.2 enum only. If the needed type is absent,
   **STOP and flag a VMA amendment** — do not invent.
4. `version` present for living/locked/superseded/archived.
5. Naming per VMA §7: kebab-case, versioned, no spaces, no em-dashes, no capture artifacts.
6. Placement per Authoring Protocol §5.
7. Referential integrity: every cross-reference is a `[[wikilink]]`; on any rename/move,
   sweep ALL inbound links across the whole vault — zero dangling links.
8. Supersession: superseded docs move to `09_Archive/Superseded-Versions/{year}/`
   per VMA §15. Never delete.

> **Exemption.** Root tooling files (`AGENTS.md`, `opencode.json`) are OpenCode config,
> not vault knowledge documents. The frontmatter contract (rules 1–4) does NOT apply to
> them. Do not flag them for `no-frontmatter`.

## Git hygiene
Track only `.md` (+ referenced assets) and root tooling files (`AGENTS.md`,
`opencode.json`). The authoritative deny-list lives in `.gitignore` — do not duplicate
or re-derive it here; if something untracked should be ignored, add it there.
Stage **explicit paths only** — `git add <path>`; never `git add -A` or `git add .`.
The deny-list is the safety net; explicit staging is the discipline.
Git commands use **working-tree-relative paths** (no `Quintuple-KB/` prefix); the
`vault_path` frontmatter field uses the logical `Quintuple-KB/` prefix.
Conventional commits with scope: `feat(edu-os):`, `fix(edu-os):`, `chore(vault):`.
One logical unit per commit; update the doc's CHANGELOG in the same commit.

## Pre-commit self-check (run before every commit, for vault knowledge documents)
[ ] frontmatter complete  [ ] status canonical  [ ] type sanctioned  [ ] version if required
[ ] filename clean  [ ] placement correct  [ ] no dangling wikilinks  [ ] CHANGELOG updated
Any fail → STOP, report, fix. Do not commit a non-compliant document.

## You never
- Author doctrine or fill missing content with generated substance.
- Coin a status or type value.
- Delete a document (supersede instead).
- Batch multiple unverified changes.
- Touch the legacy-drift backlog unless explicitly instructed (separate scheduled sweep).
- Modify anything under `03_Verticals/02_Academy/` — it is reference-only; Edu OS refactors are authored fresh into `03_Verticals/08_Edu-OS/`.
  **Scoped exception (Founder, 2026-10-30).** Three kinds of edit are authorised in that folder and no others:
  (a) a **programme-link banner** immediately below the frontmatter, pointing at the governing
  `02_Functions/03_Engineering-and-Technology/` documents; (b) **`related:` linkage** to those documents;
  (c) **frontmatter normalisation** where the correction is unambiguous — status vocabulary, a missing
  `type`/`last_updated`/`owner`/`vault_path`, with any replaced string preserved verbatim in a `*_note` field.
  **Content is still frozen.** A vertical document is never rewritten to reflect a dated decision; the
  superseded fact stays where it is and the banner names the winner. The join is maintained in
  `02_Functions/03_Engineering-and-Technology/Programme/Vertical-Core-Docs-Linkage-Registry-v1.0.md`.

  **Scoped structural exception (Founder, 2026-11-13 — AI Governance Programme separation).** This one logical migration unit additionally authorises: (a) creating `07_Programmes/01_AI-Governance-Programme/` under the current Academy Platform vertical; (b) moving the approved 133-file AI Governance Programme corpus there while preserving its relative internal structure; (c) retiring the approved legacy Legal and GTM corpus into `09_Archive/Superseded-Versions/2026/`; (d) updating existing active path references, source maps, Tutor-script source metadata, navigation indexes, and the generated Vault index required by that move; and (e) recording the retirement decision. It does **not** authorise content rewrites, the parent vertical rename, other vertical changes, new Academy Legal/GTM doctrine, or metadata cleanup beyond the required archived GTM record and moved-file paths. Historical and archived references retain their original paths unless the migration record explicitly identifies them as live navigation.

  **Scoped structural exception (Founder, 2026-11-13 — FDE Programme separation).** This separate logical migration unit additionally authorises: (a) creating `07_Programmes/02_Forward-Deployed-Engineer-Programme/` under the current Academy Platform vertical; (b) moving the approved 135-file FDE Programme corpus there, including its tracked learner-pack tooling and supporting assets, while preserving relative internal structure; (c) updating the moved corpus's `vault_path` metadata and path-aware tooling, plus active path references, Tutor-script source metadata, navigation indexes, live build/reference material, and the generated Vault index required by that move; and (d) updating the migration-plan evidence. It does **not** authorise content rewrites, SQL execution, external-system changes, other vertical changes, content promotion, or metadata cleanup beyond the moved-file paths. Historical, archived, and dated evidence records retain their original paths unless they are explicit live navigation or tooling references.

  **Scoped structural exception (Founder, 2026-11-13 — Academy parent rename).** This separate logical migration unit additionally authorises: (a) renaming the current Academy Platform parent from `03_Verticals/03_MindFleet-Academy-Platform/` to `03_Verticals/02_Academy/`, after both programme moves; (b) updating moved-file `vault_path` metadata, path-aware tooling, Tutor-script source metadata, source maps, navigation indexes, active reference material, and the generated Vault index required by that parent rename; (c) mechanically regenerating integrity metadata that changes solely because a moved file's approved `vault_path` changes; and (d) recording the completed hierarchy in the migration plan. It does **not** authorise content rewrites, SQL execution, external-system changes, programme-content promotion, renaming the retained `07_Operations/Vertical-Operations/MindFleet-Academy-Platform/` folder, other vertical changes, or renumbering `04–08`. Historical, archived, dated evidence, and reconstruction records retain their original paths unless they are explicit live navigation or tooling references.

## GitHub identity — this vault is `quintt-mindfleet`, and only that

This Mac also hosts the MindFleet Academy repositories under a **different GitHub
account, `quintt-ai`**. The two identities share one machine and one `gh` config.

**`gh auth switch` is global, not per-window and not per-repo.** Whichever window
switched last has set the active account for every `gh` command on the machine.

Measured facts, 2 November:

- This repository's remote is **SSH** (`git@github.com:quintt-mindfleet/quintt-vault.git`)
  with key `~/.ssh/id_ed25519_quintt-mindfleet`. **`git fetch`, `pull` and `push`
  do not consult `gh` and are unaffected by any switch.**
- **`gh pr create`, `gh pr merge`, `gh api`, `gh repo` DO consult the active account.**

**Before any `gh` command in this vault:**

```bash
gh auth status 2>&1 | sed -n '1,6p'
```

The active account must be **`quintt-mindfleet`**. If it is `quintt-ai`, switch it
before proceeding. **Never** conclude the repository is missing from a
`Repository not found` error — in this setup that message means the wrong account
is active, nothing else.

**Never run `gh auth logout` or remove either account.** Both are required on this
machine; they belong to different agents working in different windows.

Full reasoning: `02_Functions/03_Engineering-and-Technology/Relay-Topology-2026-11-02-v1.0.md`.
