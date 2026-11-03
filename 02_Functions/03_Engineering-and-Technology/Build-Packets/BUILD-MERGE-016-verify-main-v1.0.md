---
title: "BUILD-MERGE-016 — Is main actually main? A read-only merge-readiness audit"
type: build-packet
status: active
version: v1.2
date: 2026-11-03
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-MERGE-016-verify-main-v1.0.md"
tags: [relay, git, branches, merge, copilot, arena-lanes]
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-SALVAGE-015-opencode-closeout-v1.0]]"
  - "[[Relay-Topology-2026-11-02-v1.0]]"
---

# BUILD-MERGE-016 — Is `main` actually `main`?

**The job, stated by the Founder on 3 November:** *"first I wanted to ensure that all the working branches are merged to main… I can see multiple branches were created in each repo. I wanted to verify whether main holds the recent update."*

**This packet is Phase A only. It merges nothing.** It produces the table the merge decisions are made from.

---

## 0 — This is not the salvage packet, and the difference cost a cycle

`BUILD-SALVAGE-015` was written for a **dying session**: uncommitted work on a machine about to be abandoned, rescued before it is lost. **That is not this problem.**

**This problem is different and better-shaped:** the work is *already committed* — **on branches** — and the question is whether `main` received it. Nothing is at risk of being lost. Something is at risk of being **invisible** to a fresh agent, which is a different consequence with a different fix.

**Both failures look the same from the asking side** — *"is everything in main?"* — which is why the wrong packet was written first. **A packet aimed at the wrong failure is worse than no packet**, because it sends an agent looking in the wrong place with a confident instruction.

---

## 1 — The four facts behind "main holds the recent update"

A branch listing answers only the first one. **All four belong in one pass**, because three of them are invisible on a screen showing the fourth.

| # | Fact | Why it bites | Where it hides |
|---|---|---|---|
| 1 | **`main` is behind a side branch** | Commits exist on `feature/x` that `main` never received | Visible in a branch list |
| 2 | **`main` is ahead of `origin/main`** | **Merged locally, never pushed.** Looks finished on the Mac, **invisible to the new agent** | Nowhere — `git status` says "ahead by N" and people read it as fine |
| 3 | **`main` is behind `origin/main`** | Local `main` is stale; merging into it then needs a rebase | Needs `git fetch` first, or the count lies |
| 4 | **Work lives in a stash or a detached HEAD** | **Not a branch, so no branch list will ever show it** | `git stash list`, `git branch --show-current` empty |

**#2 is the one that ends this badly.** The Founder merges on the Mac, sees it working, and the cloud agent starts from a `main` that never received it — and reports success, because its `main` is clean.

---

## 2 — The scope, as confirmed

**Five repositories are on GitHub under `quintt-ai`** and are the ones the new agent will open:

`academy-platform` · `academy-api` · `academy-frontend` · `academy-tutor` · `academy-infra`

**The GitHub account page reports `Repositories 6`** while five are visible in the list. **The sixth must be identified before the audit is trusted** — if it is `academy-platform-items`, then curriculum items are on GitHub too, and N-61's worktree question becomes live rather than an open risk. **Name it in the report.**

`academy-frontend-deployed` is archived and is not a lane (N-118, N-133). `academy-platform-items` is content, not a service. **Neither is merged into anything by this packet**; the audit lists their branches so nothing hides.

---

## 3 — The agent gate, before any output is believed

> **A sandbox clone is always clean, and it will describe itself accurately.** The first lane on 3 November answered *"yes, I can read this machine's filesystem"* — truthfully, about `/home/user/academy-platform` (N-198).

**This audit is only meaningful if it runs on the Founder's Mac, in VS Code, with the folder open.** The packet's first action proves it:

- `pwd` must be under **`/Users/ag/`** — a `/home/user/…` or `/workspace/…` path is a sandbox.
- The branch must not start with **`arena/`**.
- `git rev-parse --is-shallow-repository` should print **`false`** for a long-lived working copy.

**Any of those failing means stop and say so.** The audit is then worthless, not approximate.

---

## 4 — Step 1: one paste, whole report

**Read-only except for one `git fetch`, which is called out explicitly and writes only to `.git`.** No merge, no push, no reset, no clean, no branch deletion, no checkout.

**Why `fetch` is required:** without it, `origin/main` is whatever the Mac last saw, so *"ahead by 3"* may be a comparison against a month-old remote — the count would be **confidently wrong**, which is the one outcome worth spending a network call to avoid.

---

## 5 — What is deliberately excluded

| Not in this packet | Because |
|---|---|
| Any merge | Merging is a judgement about which branch is current; it needs the table first |
| Any push | A push before the audit conflates "unpushed" with "merged" |
| Force, reset, clean, branch deletion | Destructive, and unnecessary for a read |
| Conflict resolution | **Two branches touching one file is not a merge, it is a decision** (see §6) |
| Any build, install, or formatter | Changes the tree the audit is describing |
| Deployment | Out of scope in every sense; `main` is what the next agent reads, not what learners see |

---

## 6 — The rule for conflicts, decided in advance

If two unmerged branches touched the same file, **the audit reports both and stops.** It does not pick one. *"Which implementation is current"* is a product decision, and an agent that guesses produces a `main` that builds and is wrong.

**The report must name every such file**, with the branches that touched it, so the decision can be made once, looking at the whole picture.

---

## 7 — Report format — this is the deliverable

One block per repository, then a summary table.

| Repo | Local `main` | `origin/main` | Ahead | Behind | Branches unmerged into `main` | Stash | Detached | Shallow |
|---|---|---|---|---|---|---|---|---|

Then, per repository, **for every branch not contained in `main`:**

```
<branch>   ahead-of-main: <N>   behind-main: <N>   last commit: <date> <subject>
```

**And then exactly four prose answers:**

1. **Which repository has `main` ahead of `origin/main`?** — the unpushed-merge case, fact #2. **This is the highest-priority answer in the packet**, because it is the one that silently defeats the entire purpose.
2. **Which branches are unmerged, and does the repository's history suggest they are finished work or abandoned work?** — dates and subjects, not opinion.
3. **Which files appear in two or more unmerged branches?** — the conflict list from §6.
4. **What is the sixth repository on the GitHub account page?**

---

## 8 — Done means

- **The agent gate passed** (`/Users/ag/…`, no `arena/` branch, not shallow) — or the audit was not run.
- **Five repositories reported**, plus branch listings for the two local-only ones.
- **Ahead/behind stated for `main` against `origin/main`** per repo, after a fetch.
- **Every unmerged branch named** with its ahead count, last commit date and subject.
- **Stashes and detached HEADs reported**, including "none" explicitly.
- **The sixth repository identified.**
- **Nothing merged, nothing pushed, nothing deleted, nothing built.**

---

## 9 — RESULTS, 3 November (Phase A executed on the Mac)

**Gate passed**: `/Users/ag/AG Folder/…/MindFleet Academy`, every repo `shallow: false`, every repo on `main`. **The audit is a measurement, not an inference.**

| Repo | `main` | `origin/main` | Unpushed | Stale | Dirty | Stash | Unmerged branches |
|---|---|---|---|---|---|---|---|
| `academy-platform` | `63e2979` | same | 0 | 0 | 0 | 0 | **12** |
| `academy-api` | `c5fec3a` | same | 0 | 0 | 0 | **1** | **8** |
| `academy-tutor` | `bb06453` | same | 0 | 0 | 0 | 0 | **0** |
| `academy-frontend` | `412b26b` | same | 0 | 0 | **27** | 0 | **5** |
| `academy-infra` | `c0a98f9` | same | 0 | 0 | 0 | 0 | **0** |

### The answer to the question that was asked

**`main` is main in all five.** No repository has merged-but-unpushed work — the silent defeat of fact #2 did not occur. **The four facts measured, and three were clean.**

**So the merge phase this packet was Phase A of is almost a no-op.** Nineteen unmerged branches exist and **not one of them should be merged**: every one is behind `main` by between 1 and 126 commits, dated 19 August to 30 October. Merging a branch 126 commits behind does not bring work forward — it reinstates superseded code.

### What is actually unpushed

1. **`academy-frontend`: 27 modified files.** The only genuinely dirty tree in the programme. `r4` was built at `2026-11-03T10:26` from this tree, which is the most likely reason it differs from a clean build of `412b26b`. **Invisible to every cloud lane.** Inspect and commit before any lane opens.
2. **`academy-api`: one stash** — `WIP on main: c8dac72`, i.e. based on a commit that is already in `main`. Inspect before deciding; a stash is the one category that survives a push and stays invisible.

### Two corrections this audit produced

- **`academy-platform-items` is not a repository.** It is a **linked worktree of `academy-platform`** at `feat/items-tier1-reconcile`, and that branch is already contained in `main` — the Tier 2 item bank (S10–S15, 90 items, validated) is on main. **N-61 closes. All curriculum content lives in `academy-platform`.**
- **`academy-frontend-deployed` still points at `quintt-mindfleet`**, not `quintt-ai`, and is 90 ahead / 134 behind its own remote. It is archived and must not be opened by a lane, because a push from it would land on the wrong account.

### And one find that changes a later packet

**Three recent unmerged branches are `BUILD-CI-014`, already written on 30 October:** `academy-api/feat/aws-image-publish`, `academy-api/ci/verify-0083`, `academy-frontend/fix/publish-build-args` — the OIDC→ECR publish workflow and the build-arg fix. `academy-tutor` and `academy-infra` carry the same branch **merged**. **CI-014 on 6–7 November is therefore merge-and-verify, not build.**

### Phase B, restated

**No branch merges.** Commit the frontend working tree, resolve the api stash, then open the lanes. `BUILD-MERGE-017` (if written) is a commit packet, not a merge packet.

---

## 10 — CONCLUSION, 3 November: Phase B is a no-op

**Two inspections closed the last three questions, and all three answers say *do nothing*.**

| Question | Answer | Action |
|---|---|---|
| Are the 27 frontend files the `r4` source? | **No.** All **untracked**: `.vscode/settings.json` + 26 `scripts/*.cjs` one-off probes. **Zero tracked modifications.** | **Leave untracked.** Committing scratch probes creates a maintenance surface with no owner. |
| Is the `academy-api` stash real work? | **Real, but it is a widening, not a recovery** — a regex granting `*.manus.computer` origins API access, based on an unmerged abandoned branch. | **Leave stashed.** Named in the handover, applied by nobody. |
| Is `fix/e09-learner-segment-headings` superseded? | **Yes.** Main carries E-09 via `5ae4281`/`616d98b`/`007db85` (PR #10) and the chain is at `0099`. The branch adds a `0058` main has moved past. | **Leave the branch.** Never merge. |

**Therefore Phase B does not run.** No merge, no commit, no push, no drop.

### The state handed to the lanes

> **`main` is the truth in every repository, and there is nothing private on the machine.**

That is the strongest possible starting position for five blind agents, and it was reached **without writing anything**. The audit cost one read-only pass.

**Two residual constraints, both now documented rather than blocking:**

1. **No lane may open `academy-frontend-deployed`** — it points at `quintt-mindfleet` and a push from it lands on the wrong org (N-209).
2. **Lane 3 must not commit the 26 scratch scripts**, and `.vscode/` should reach `.gitignore` when there is time, not during the event week.

### And the correction worth keeping

**N-208 was written as CRITICAL on the hypothesis that 27 modified files were uncommitted `r4` source.** They were not: they were **untracked**, which `git status --porcelain` shows with a leading `??` and which was visible in the first audit's own output. **The count was read; the two-character prefix was not.**

**A file count is not a state.** 27 untracked scripts and 27 modified source files are the same number and the opposite meaning — and this is the twelfth estimate in the programme that needed correcting, caught this time within the hour because the follow-up inspection was written before the hypothesis was trusted.
