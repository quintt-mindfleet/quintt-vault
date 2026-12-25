---
title: "Function Branch Standard"
type: standard
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 180d
review_owner: Founder
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [vault-architecture-change, merge-policy-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
  - salespod
  - cmopod
related:
  - "[[01-start-here-template-v1.0]]"
  - "[[02-lumi-charter-v1.0]]"
  - "[[Review-Register-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
vault_path: "Quintuple-KB/00_Vault-System/Function-Branch-Kit/00-function-branch-standard-v1.0.md"
tags: [vault-system, branch-standard, merge-policy, masterpod]
---

# Function Branch Standard

**One function, one branch, merged weekly by masterpod on the Founder's approval.** `main` is canon. A branch is a workspace where a function's incharge talks to the AI, produces deliverables, and decides what to propose. Nothing in a branch is company doctrine until it has merged.

This document is the rule set for that arrangement. It exists because a branch without a merge discipline stops being a workspace and becomes a second canon, and two canons is how an organisation ends up quoting two different prices on the same day.

---

## §1 — The model

| Element | Rule |
|---|---|
| **Branch** | One per function. The name carries the function slug. Two functions never share a branch |
| **Who works in it** | The function's **incharge**. Reportees do not get branches; the incharge delegates work and updates the vault by hand |
| **Canon** | `main`. Always. A document that has not merged is a draft, however finished it reads |
| **Merge authority** | **masterpod only**, which is Founder-only, and only after the Founder's approval |
| **Cadence** | Weekly. A branch that has not rebased on `main` within the week cannot merge |

**The `main` rule has a consequence worth stating.** Every merge makes `main` fresher than every branch, by definition. So the first act of any merge is a rebase, not a push. The failure this prevents is not theoretical: on 24 December 2026 a working tree was found anchored to the branch base while three commits sat on the remote, and the recovery cost half a turn of forensics. Rebase first, then propose.

**Recovery, when the branch seems to have lost commits.** This has now occurred twice on one branch: the working tree is found anchored to the base commit while the commits sit on the remote intact. It looks like lost work and is not. The recovery is three commands and no panic:

```
git fetch origin
git log --oneline -1 origin/BRANCH     # confirm the commits are there
git reset --mixed origin/BRANCH        # re-anchor HEAD, leave the working tree alone
```

`--mixed` is the operative word. `--hard` would discard exactly the uncommitted work you are trying to save. The rule that prevents the situation is §1's: rebase before proposing a merge, and commit often enough that a surprise costs one turn rather than a week.

---

## §2 — What a branch may and may not change

**May change:** its own function folder, in full — documents, copy assets, registers, and the branch's own `START-HERE`.

**May propose, not change:** vault-level documents (`00_Vault-System`, canon, ADRs), another function's folder, and any document whose `review_owner` is not a persona in this branch. A proposal is a diff and a note, carried at merge.

**May not change:** `main` directly · the review register (generated) · the vault index (generated) · any ratified price · any instrument awaiting signature.

**The one-sentence test.** If the change would make a document in another function wrong, it is a proposal, not an edit.

---

## §3 — The weekly cycle

| Day | What happens |
|---|---|
| Mon–Thu | The function works. Deliverables land in the branch. The review register is read at the start of each day, not the end of the week |
| **Fri** | **Freeze.** The incharge runs the §5 self-check and writes a one-line merge note: what changed, what it invalidates, what is still draft |
| Fri (later) | masterpod rebases on `main`, reviews the diff, and either merges or returns it with reasons |
| Fri (final) | Founder approves. Only then does masterpod merge |

**No approval, no merge.** A branch may sit unmerged for weeks; that is a design decision the function is allowed to make. What it may not do is call its unmerged work `live`.

---

## §4 — Status rule

| State | Meaning |
|---|---|
| `draft` | Default for anything authored in a branch. Not doctrine |
| `review` | The incharge has finished and is proposing it |
| `living` | **Merged, approved, and maintained.** The state an approved operating document carries in this vault. Approval is also recorded in `ratified_by` and `ratified_date` |
| `stale` | Past its review date by a full cycle (see §6) |
| `superseded` | Replaced; kept for lineage with a banner |

**On the word "ratified".** Approval is recorded in the fields `ratified_by` and `ratified_date`; the status stays inside the ADR's controlled vocabulary. Writing `status: ratified` invents a sixth status and flags every approved document in the index — which is exactly what happened on 24 December, to forty documents.

**Status inflation is the failure mode to watch.** An incharge under pressure marks things `live` in the branch to make them feel authoritative. The merge gate is what makes that impossible rather than merely discouraged.

---

## §5 — The Friday self-check

Five checks, run by the incharge before proposing a merge. Each one has caught something in this vault already.

1. **Links.** Every new wikilink resolves to a file that exists. Twenty-three files moved in one week earlier this year; every stale link is a document nobody will find.
2. **Numbers.** Any price, seat count, or statistic matches its source register on the day of the merge. If the register changed this week, the derived documents changed with it.
3. **Invalidation.** Does this merge make another document wrong? Name them in the merge note. A price change invalidates two one-pagers, six citable pages, the enrolment flow and the quote template — the same day.
4. **Claims.** Nothing asserts a customer, a placement figure, or a market position without a dated artefact behind it.
5. **Register.** Is anything in this branch overdue for review? Overdue does not block the merge; it blocks promotion to `live`.

---

## §6 — The review obligation

Every document carries four fields, and the register is generated from them — see [[Review-Register-v1.0]].

```yaml
last_reviewed: 2026-12-24
review_cycle: 90d
review_owner: salespod
review_triggers: [price-change, dpdp-rules]
```

`next_review` is **computed and never written**. Three clocks run: the calendar cycle, the named events, and the decay of any external statistic (a document carrying an outside number gets 90 days regardless of its class).

**The ladder, and it is deliberate that it has teeth.**

| State | Consequence |
|---|---|
| Due | Review at the weekly merge window, or defer with a date |
| Overdue | Keeps authority; **may not be quoted in a client-facing artefact** |
| Overdue a full cycle | Presumed stale: `status: stale`, and **may not be executed from** |
| Event fired | Due immediately, whatever the calendar says |

A pricing register ninety days past review means nobody quotes a price from it. That is not bureaucracy; it is the only version of this rule that survives a busy month.

---

## §7 — What every function branch carries

| File | Purpose |
|---|---|
| `START-HERE.md` | Routing, from [[01-start-here-template-v1.0]] |
| `LUMI.md` reference in `START-HERE` §7 | Lumi's first-run is declared here, with the date it was completed |
| The function's documents | Authored in the branch, merged weekly |
| The review register | Generated, never edited; the branch sees its own docs |

**Lumi trains the incharge, and only the incharge, at present.** Reportees are trained by the incharge using Lumi's drills — which is why the drill questions in the onboarding script are written to be reusable out loud, not just on a screen.

---

## §8 — Failure modes

1. **The second canon.** A branch that stays open for months and is quoted from. Detected by: two versions of one document with different numbers.
2. **Silent divergence.** Merges stop, nobody notices, `main` and the branch describe different companies. Detected by: the merge note going quiet for two weeks.
3. **Status inflation.** `live` in the branch. Detected at §4.
4. **Lumi as oracle.** Someone asks Lumi what the policy is instead of reading the file. She refuses, and the refusal is the training.
5. **Merge without a diff review.** masterpod becomes a rubber stamp, which makes it worse than no gate, because it looks like one.

---

## §9 — Agent specification

**Authority tier:** masterpod holds T3 on merges and nothing else.

| Element | Definition |
|---|---|
| **Trigger** | Friday freeze · Founder approval · an event that invalidates a document |
| **Inputs** | The branch diff, `main`, the review register, the merge note |
| **Output** | A rebase, a diff review, a merge, and a note recording what the merge invalidated |
| **Refusal conditions** | Will not merge without the Founder's approval · will not merge a branch that has not rebased within the week · will not merge a document marked `live` in the branch without checking §5 · will not edit the generated register or index by hand · will not merge a change to another function's folder without that owner's proposal |
| **Escalation** | Conflicting edits to the same document · a merge that would invalidate a ratified price · any branch silent for two weeks |

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. One-function-one-branch model, merge authority and cadence, what a branch may change, the Friday self-check, the status rule, the review obligation, failure modes, agent specification. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
