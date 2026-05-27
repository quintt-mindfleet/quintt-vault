---
title: Cowork Operating Protocol v1.0
type: sop
status: locked
canon_version: v1.0
version: v1.0.2
last_updated: 2026-05-27
mutability: append-only
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - pmopod
  - ethicspod
  - masterpod
related:
  - "[[Vault-Master-Architecture-v1.1]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[Vault-Index-v1.0]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/Cowork-Operating-Protocol-v1.0.md
tags: [sop, cowork, vault-operations, build-discipline, run-report, git-discipline, v1.0]
---

# Cowork Operating Protocol v1.0

> The standing rules under which Cowork mutates the live Quintuple-KB vault, and the mandatory
> structured report Cowork emits at the end of every task run. Chat decides and drafts instructions;
> Cowork reads the live files and executes; this protocol governs *how* it executes and *how* it
> reports back. Derived from the Vault-Architecture-ADR reconciliation run (2026-05-27), whose
> hard-won lessons (the `git add -A` deletion near-miss; the recurring `.git` lock friction) are
> codified in Part A.

---

## PART A — STANDING OPERATING RULES

These apply to **every** Cowork run, independent of the task instruction.

**A1 — Run from inside the vault root.** Confirm `git rev-parse --show-toplevel` resolves to the vault
before any write. Never operate against `~` or a parent repo. Always commit from inside the vault.

**A2 — Targeted adds only. Never `git add -A` / `git add .`.** A background process (Obsidian, sync,
indexing) can move or garbage-collect a file mid-run; `git add -A` will silently stage that deletion into
your commit. This happened on 2026-05-27 — a locked canonical ADR was dropped from disk and recovered only
because it existed in history. **Stage each file explicitly: `git add "<exact/path>"`.** One consequence:
commit granularity is whatever you explicitly stage — prefer per-logical-change commits.

**A3 — Git is Founder-executed; Cowork performs file edits only.** Under the sandbox bindfs mount, git cannot unlink `.git/` lock entries — every git operation creates an unclearable `index.lock`. Therefore Cowork edits files (Edit/Write work correctly across the mount) and supplies exact git commands; the Founder runs all `git add`/`commit` from the Mac Terminal. Cowork never attempts git from the sandbox. (Original lock-file recovery one-liner retained below for the rare manual case.)

```
rm "<vault>/.git/HEAD.lock"; rm "<vault>/.git/index.lock" 2>/dev/null; \
cd "<vault>" && git add "<exact/path>" && git commit -m "<message>"
```
Do not treat a lock failure as a content failure — verify the working tree is correct, then re-commit.

**A4 — Never hand-edit the Vault-Index.** It is a generated frontmatter projection. Regenerate it with
`generate-vault-index.py`; commit the regenerated output. Hand-editing reintroduces the drift the index
exists to eliminate.

**A5 — Per-batch commits with reasoned messages.** Use the vault convention `verb: subject (reason)` —
e.g. `reconcile:`, `amend:`, `lock:`, `archive:`, `normalize:`, `backfill:`, `index:`, `fix:`. One batch,
one (or a few explicit) commits. The git trail is the audit trail.

**A6 — Founder-only actions — never performed by Cowork.** Flag and stop for the Founder to do:
- Obsidian **rename** of any file carrying inbound wikilinks (a filesystem rename breaks every `[[…]]`).
- Anything in the **prohibited / explicit-permission** classes: permission/sharing changes, GitHub remote
  push, destructive deletes, applying patches that alter canonical state, handling Closed-IP movement.

**A7 — Flag, don't guess.** If a file falls outside the instruction's stated mapping (an unlisted `type`,
a missing field, an ambiguous class), **list it for the Founder** and hold it — do not default it. The
2026-05-27 run did this correctly with the two ambiguous `active` files and the migrated-review-pending set.

**A8 — Respect gates.** Where an instruction packet defines a gate (e.g. "verify Part 1 before Part 2"),
stop at the gate and wait for Founder confirmation. Do not run a rule-change and a bulk sweep in one pass.

**A9 — Verify before declaring done.** Regenerate the index and confirm the post-state matches the
instruction's success criteria (e.g. zero non-canonical statuses) before emitting the run report.

**A10 — Register-Update-On-Completion (Standing Rule).** Every Cowork run that authors, modifies,
locks, or otherwise completes a deliverable tracked by [[Master-P0-P1-P2-Action-Register-v1.0]]
(canonical reference) and its colocated live xlsx MUST update the register in the same run,
atomically with the deliverable change, in the same git commit. The register is never out of sync
with the vault for more than one Cowork run.

*Procedure (per affected deliverable):*

1. **Identify register row(s).** Match by Action ID (preferred) or Document Name. Multiple rows may
   be affected if the deliverable is cross-referenced via the Deduplication Ledger.
2. **Update Status column** per the canonical status-determination rules:
   - `locked` / `living` / `active` / `generated` → **✅ Complete**
   - `draft` → **🟠 In Progress**
   - file absent → **🟡 Not Started**
   - `superseded` / `archived` → **🟡 Not Started** (current version needs author)
3. **Update Notes column.** Format: `<actual-path> · status: <literal> · version: <literal> · updated <YYYY-MM-DD>`
4. **Columns that MUST NOT be modified by an A10 update:** Action ID, Source Blueprint, Document Name,
   Priority, Vault Path, Owner, Dependency, Due Date. (Vault Path is modified only when the packet
   explicitly scopes a path correction — never as a side effect of a deliverable update.)
5. **Orphan deliverables (no register row exists): HALT.** Report to Founder. Do NOT autonomously add
   register rows. Orphan additions require Founder approval per-instance and are executed only when
   explicitly scoped into a packet.
6. **Save updated xlsx** as part of the same git commit as the authored/locked deliverable. Targeted
   `git add` (per A1) — never `git add -A`.
7. **Increment the colocated Master Register markdown's `version:` field** and append a CHANGELOG row.
   Per VMA v1.1 §8.1, the register is a `living` document — it increments in place. CHANGELOG row format:
   `| vX.Y.Z | YYYY-MM-DD | <one-line summary of register changes> | Founder via Cowork |`
8. **Append "Register Updates" section to the Run Report.** Mandatory format:

```
Register Updates (this run):
- <Action ID>  <Document Name>  <old status> → <new status>  (<status reason>)
- …
Total transitions: N
Orphan halts encountered: M  (M=0 means clean run)
```

*Why this rule exists.* The register is the Plan-vs-Actual instrument. If task completion and register
update are separated in time, the register drifts from reality between updates — exactly the failure
mode the register exists to prevent. Atomic update closes that gap permanently.

*Exception — read-only recon packets.* Read-only Cowork runs that do not modify deliverables also do
not update the register. Recon outputs that surface state observations are advisory inputs to a
subsequent write packet, not register updates themselves. Read-only packets include
"Register Updates: none — read-only run" in the Run Report for explicit confirmation.

> **Numbering note (audit record).** The packet that introduced this rule (Stage-C, 2026-05-27) designated
> it "A4." The actual protocol contained A1–A9 at time of authoring, making A10 the correct append
> position. The rule is numbered A10 to avoid renumbering existing rules. All future references should
> cite A10. Deviation from packet spec noted in Stage-C Run Report §6.

---

## PART B — MANDATORY END-OF-RUN REPORT

At the completion of every task run, Cowork emits the following structured report (and only this — the
turn-by-turn narration stays in the working log). The Founder pastes it into Chat; Chat verifies the run
against it. **The state-delta arithmetic (B4) is non-negotiable — it is what makes the run self-verifying.**

```markdown
# Cowork Run Report — <task-name> — <YYYY-MM-DD>

## 1. Outcome
<COMPLETE | PARTIAL | BLOCKED> — <one line>.
Source of decisions: <instruction doc / ADR>.
Executor: Cowork. Founder actions taken: <e.g. Obsidian rename; lock-file rm ×N | none>.

## 2. Git trail
Baseline (start): <hash> (<date>)
<hash> — <commit message>
<hash> — <commit message>
...
Final commit: <hash>

## 3. What executed (terse, batch by batch)
- <Batch N>: <what was done> (<file count>)
- ...

## 4. State delta — SELF-VERIFYING (mandatory)
By status — before: <paste By status line from pre-run index>
By status — after:  <paste By status line from regenerated index>
By type   — before: <paste By type line>
By type   — after:  <paste By type line>
File count: <before> → <after>.  Δ = <n>.  Reconciliation: <explain every changed file —
   each status transition counted; every Δ in file count explained, e.g. "+1 new ADR, +1 archive snapshot">.
Assertion: the transition counts sum to the after-totals. <PASS | DISCREPANCY: …>

## 5. Exceptions & violations flagged
- <e.g. N type-enum violations: file → wrong-value> | none
- <e.g. N docs missing mandatory field> | none
- <frontmatter exceptions / stragglers> | none

## 6. Deviations from the instruction (audit honesty)
- <anything done differently from the packet — merged commit granularity, held-back files, order changes>
  | none

## 7. Founder open items
| Item | Priority | Note / recommended action |
|---|---|---|
| <item> | <P0/P1/P2> | <note> |

## 8. Next
Build resumes at: <where>. Blocked-on (if any): <gate>.
```

### B.1 Why the report is shaped this way
- **§4 closes the trust gap.** A long working log forces the reader to re-derive whether the sweep was
  correct. The before/after index lines plus the explained Δ let Chat verify in seconds and catch a
  miscount immediately.
- **§6 is mandatory even when empty.** "No deviations" is itself an audit assertion. Silent deviations are
  how drift re-enters.
- **§7 is the handoff.** Every run ends with an explicit, prioritised list of what now needs the Founder —
  no open item lives only inside the narration.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-05-27 | Added A10 — Register-Update-On-Completion standing rule. Status flip draft→locked. (Packet designated A4; renumbered A10 to avoid collision with existing A4–A9; audit note embedded in rule body.) mutability: append-only added. | Founder via Cowork |
| v1.0.1 | 2026-05-27 | A3 amended: git is Founder-executed (bindfs unlink constraint confirmed as permanent, not occasional). Cowork edits files; Founder runs git. | Founder |
| v1.0 | 2026-05-27 | Initial protocol. Codifies Part A standing rules (vault-root discipline; targeted-adds-only after the `git add -A` deletion near-miss; lock-file recovery pattern; never hand-edit the index; per-batch reasoned commits; Founder-only actions; flag-don't-guess; gate respect; verify-before-done) and Part B mandatory structured end-of-run report with self-verifying state-delta arithmetic. Derived from the Vault-Architecture-ADR reconciliation run. | Founder (Anand Ganesan) |

---

*Chat decides. Cowork executes against the live vault. This protocol is the contract between them —*
*safe mutation, and a report that proves the mutation was correct.*
