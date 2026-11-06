---
title: "Branch Remediation — 47 to 3 on 31 October 2026"
type: decision-log
status: locked
version: v1.0
last_updated: 2026-10-31
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/05_Audits-and-Assessments/Branch-Remediation-2026-10-31-v1.0.md"
tags: [branch, git, remediation, decision-log, hygiene]
related:
  - "[[Delivery-Programme-Status-2026-10-30-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
---

# Branch Remediation — 47 to 3

Executed 31 October 2026 on `quintt-mindfleet/quintt-vault`.

## §1 What the repository actually held

**Forty-seven branches on `origin`**, accumulated since the repository began. The perception was "a few branches from this week." The reality was seven weeks of them, because Arena's merge flow does not delete head branches — only 38 pull requests' worth of names had been quietly accumulating.

The authoritative list comes from `git ls-remote`, not `git branch -r`. **The local clone is shallow** (`is-shallow-repository: true`), so `git branch -r` showed only `main` and would have given the opposite answer. This is the same instrument class as everything else in this programme: a command that returns a confident, wrong-looking result because it was asked the wrong question.

## §2 The split, established by measurement

Every branch was checked with the GitHub compare API (`compare/main...<branch>`), which reports `ahead_by` as the number of commits on the branch that are not on `main`.

| Group | Count | `ahead_by` | Content |
|---|---|---|---|
| `arena/*` — every PR from this programme | 37 | **0** | nothing unique |
| `feat/*` — feature branches | 5 | **0** | nothing unique |
| `staging/*` — merged | 2 | **0** | nothing unique |
| **`staging/canon-eng-proposals-ratified`** | 1 | 1 | **28 Aug ratification work** |
| **`staging/engineering-freshness-wave1`** | 1 | 1 | **27 Aug function refresh** |

**Forty-four branches carried nothing that `main` did not already contain.** Deleting them was a no-op on content, verified branch by branch immediately before deletion rather than in one earlier pass.

## §3 What was deleted, and what was kept

**Deleted: 44.** All `arena/*`, all `feat/*`, and the two merged `staging/*`.

**Kept: 2.** Both `staging/canon-eng-proposals-ratified` and `staging/engineering-freshness-wave1` remain on `origin`, unmerged, by Founder decision. They are not abandoned — they are parked, and §5 records what is in them so the decision to merge or discard can be taken on evidence.

**Result: 47 → 3 branches on `origin`** — `main`, and the two named above.

## §4 The going-forward rule

1. **Work happens on a branch, is merged to `main`, and the branch is deleted in the same turn.** No branch outlives the work that created it.
2. **`main` is always the newest true state.** Every repository, every time.
3. **The only standing exception is a deliberate holding branch**, and there are exactly two.

**The documented constraint, stated plainly:** this agent session is pinned by the platform to a named branch, so a working branch exists *during* a turn and cannot be avoided. What can be — and now is — guaranteed is that it does not survive the turn. Anyone reading `origin` between turns sees `main` and the two parked branches, and nothing else.

**Why this matters more than tidiness.** Main currently carries 38 commits whose messages are `Merge pull request #N from arena/<hash>`. That is most of why the repository *felt* like it was full of branches. History should read as a list of changes, not a list of pull requests.

## §5 The two parked branches, measured

Not merged, and not to be merged blindly. Both are **265+ commits behind**, from late August, and `main` has moved on wherever they overlap.

### `staging/canon-eng-proposals-ratified` — one commit, `c997d5d`, 28 Aug

| File | State versus `main` |
|---|---|
| `01_Canonical/Architecture/LiteLLM-Gateway-Seam-v1.0.md` | **exists, and main's is newer** — 54 lines of frontmatter against the branch's 36; main added `owner`, `persona_routing`, `related`, `tags` |
| `01_Canonical/Architecture/Default-Shared-Retrieval-Embedding-Standard-v1.0.md` | same — main's version is the later revision |
| **`07_Operations/Decision-Log/2026/Q3/D-2026-08-28-LiteLLM-Gateway-Seam-Ratification.md`** | **absent from `main`** |
| **`07_Operations/Decision-Log/2026/Q3/D-2026-08-28-Shared-Embedding-Standard-Ratification.md`** | **absent from `main`** |
| `_Inbox/…LiteLLM-Gateway-Seam-Proposal-2026-08-27.md` | differs; main has a later revision |
| `_Inbox/…Shared-Retrieval-Embedding-Default-Proposal-2026-08-27.md` | differs; main has a later revision |

**The only real gap is the two Decision-Log entries.** The canonical documents themselves are in `main` and improved. But a **ratification with no decision-log entry** means canonical status was granted with no record of who granted it or when — which is precisely what a decision log exists to prevent. Those two files are worth recovering.

### `staging/engineering-freshness-wave1` — one commit, `d2aa9da`, 27 Aug

**Six files absent from `main`:**

- `02_Functions/03_Engineering-and-Technology/Engineering-Operating-Reality-Addendum-v1.0.md` (87 lines)
- `02_Functions/03_Engineering-and-Technology/AI-ML-Infrastructure-Corpus-Store-Provider-Boundary-v1.0.md`
- `07_Operations/Project-Tracking/Engineering-Build-Status/Engineering-Build-Status-Index-v1.0.md`
- `07_Operations/Project-Tracking/Vault-to-Living-System/Vault-to-Living-System-Programme-Charter-v0.1.md` (183 lines)
- `07_Operations/Project-Tracking/Vault-to-Living-System/Vault-to-Living-System-Master-Build-Register-v0.1.csv` (75 rows)
- `_Inbox/Engineering-Audit-Observability-Separation-Proposal-2026-08-27.md`

**Fifteen files differ** — mostly `Website-Releases/**` frontmatter sweeps that `main` has since redone, plus three `04_Personas/03_ctopod/*` edits.

**Two of the six are substantial and look load-bearing:** an 87-line operating-reality addendum and a 183-line programme charter. Either they were superseded by something in `main`, or they were simply never landed. Nobody currently knows which.

## §6 The error made while answering this question

The first attempt to classify these files used `md5sum` on both sides and compared the hashes. **`md5sum` of empty output still returns a hash**, so a file missing from `main` produced a hash of nothing and compared as "differs" rather than "absent". The measurement could not distinguish *missing* from *changed*.

The consequence nearly shipped: an early reading concluded "the branch content already exists in main" when six files existed nowhere at all.

Corrected with `git cat-file -e origin/main:<path>` for existence and `git diff --quiet` for equality, which answer the two questions separately. **Fifth instrument defect in this programme**, and the second in a row where the failure mode was a plausible-looking table rather than an error.

## §7 Open, and not closed by this document

1. **Recover the 2 Decision-Log entries, or record why not.** A ratification without a log entry is an authority gap.
2. **Decide on the 6 orphaned files**, each on its own merits rather than as a group. `Engineering-Operating-Reality-Addendum` and `Vault-to-Living-System-Programme-Charter` are too substantial to discard without reading.
3. **Then delete both parked branches.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-31 | Branch remediation executed: 47 branches reduced to 3. 44 deleted after per-branch `ahead_by: 0` verification; 2 parked with their contents measured. Establishes the merge-and-delete workflow. Records the `md5sum` instrument defect that nearly reported orphaned work as duplicate. | masterpod (Strategy & Capital) |
