---
title: "Relay Topology — two agents, two GitHub identities, one machine"
type: sop
status: active
version: v1.2
date: 2026-11-02
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/03_Design-Documents/Relay-Topology-2026-11-02-v1.0.md"
tags: [relay, operations, github, agents, opencode, tooling]
related:
  - "[[Build-Packets-Index-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"

persona_routing:
  - ctopod
  - engineer


# Relay Topology — two agents, two GitHub identities, one machine

**Written because the split finally caused visible confusion**, and because the failure it produces is silent: an agent operates on the wrong account and reports success.

---

## 1 — The two repositories groups are under different GitHub accounts

| | Vault | Academy |
|---|---|---|
| GitHub account | **`quintt-mindfleet`** | **`quintt-ai`** |
| Repository | `quintt-vault` | `academy-api`, `academy-frontend`, `academy-platform`, `academy-infra`, `academy-tutor`, `academy-platform-items`, `academy-frontend-deployed` |
| Local path | `/Users/ag/AG Folder/Quintuple/Quintuple KB` | `/Users/ag/AG Folder/Quintuple/Development/Repositories/In-house/MindFleet Academy/` |
| Agent | **Vault agent** (writes) | **Codify agent** (writes) |
| VS Code window | one | the other |

**Both paths contain spaces. Every shell command must quote them.**

---

## 2 — The hazard: `gh auth switch` is machine-global, not window-local

The two VS Code windows *look* isolated. **They are not.** Both agents invoke the same `gh` CLI, which reads the same config on disk and holds **one active account at a time**.

Sequence that produces a silent wrong-account operation:

1. Vault agent runs, `quintt-mindfleet` is active, pushes the vault. Correct.
2. Codify agent runs `gh auth switch --user quintt-ai` to reach the academy repos.
3. Vault agent runs again. **`gh` is still `quintt-ai`.** It tries to push the vault as the wrong identity and either fails with a confusing `Repository not found` — which reads like the repo is gone — or succeeds against a fork nobody is watching.

**The error message is the trap.** `Repository not found` for a private repo under a different account is indistinguishable from a deleted repo, a typo, or a network fault. It is none of those.

**Observed on 2 November:** `Active GitHub account is quintt-mindfleet. quintt-ai is authenticated but inactive, which explains the Repository not found error.` — the diagnosis was correct and it took a human to spot it.

---

## 2a — CORRECTION, 2 November: the vault pushes over SSH, so `git` was never at risk

**Measured by the vault agent on the actual machine, and it narrows the hazard substantially.**

```
remote        git@github.com:quintt-mindfleet/quintt-vault.git
key           ~/.ssh/id_ed25519_quintt-mindfleet
gh protocol   https, active account = quintt-ai
```

**`git push` from the vault uses the SSH key named in the remote — it does not consult `gh` at all.** So the vault's commits and pushes were never affected by what the academy agent did to `gh`. The Git-over-SSH path was already correct, with the correct key, before any of this was written down.

**What is affected is narrower and more specific: every `gh` subcommand, and only those** — `gh pr create`, `gh pr merge`, `gh issue`, `gh api`, `gh repo clone`. Those use the active account, which is global. That is exactly the class of command this programme runs on every branch: create PR, merge it, delete the branch.

**So the corrected rule is narrower than v1.0 stated, and the distinction matters:**

| Operation | Mechanism | Exposed to account switching? |
|---|---|---|
| `git fetch / pull / push` | remote URL + SSH key | **no** |
| `gh pr create / merge / api` | active `gh` account | **yes** |

**Guessing which one a failing command used is the actual error.** A `Repository not found` in this setup means a `gh` command ran as the wrong account — never that the repo is gone, and never that the key is wrong.

## 3 — The rule, stated once

> **`gh auth status` is the first command of any relay that will use `gh`, and its output is the proof. `git` operations over SSH additionally require nothing.**

Every relay that touches `gh` opens with the same two lines:

```bash
gh auth switch --user <the-org-account> 2>&1 | tail -1
gh auth status 2>&1 | sed -n '1,6p'          # the active account MUST match
```

**Paste the `gh auth status` output.** Not "switched" — the output. An agent that says it switched and did not is the whole failure mode.

**If `gh auth status` shows two accounts and the wrong one active, stop and switch.** Do not proceed and interpret the resulting error later.

**And the reverse, which cost real time on 2 November:** the vault agent spent a cycle diagnosing this before anyone noticed the vault's `git` path was already correct. **Read the remote URL first.** `git remote -v` tells you in one line whether a push can depend on `gh` at all.

---

## 4 — The stronger fix, when there is time

Account switching is a shared mutable global — the same class of problem as a port number written into a document. The durable answer is **per-repository identity that cannot be switched by anything else**:

```bash
# per-repo, not global: this repo always authenticates as this account
cd "/Users/ag/AG Folder/Quintuple/Quintuple KB"
git config user.name  "Vault Agent"
git config user.email "AG <quintt.mindfleet@gmail.com>"
git remote set-url origin git@github-quintt-mindfleet:quintt-mindfleet/quintt-vault.git
```

with `~/.ssh/config`:

```
Host github-quintt-mindfleet
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_quintt_mindfleet

Host github-quintt-ai
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519_quintt_ai
```

**Two keys, two host aliases, no shared state, no switching.** Recommended when the event is over — not during it. Until then, the preflight in §3 is sufficient and costs two lines.

---

## 5 — The boundary that must not be crossed

**The codify agent may READ the vault. It must never WRITE to it.**

Rationale, already standing in this programme: the vault is authored deliberately, by one owner, with dated decisions. An academy agent that writes a report into the vault creates a second author with no ratification step, and this vault has already spent weeks untangling documents written by something other than a decision.

**Read allowed, write forbidden.** From the codify side:

```bash
VAULT="/Users/ag/AG Folder/Quintuple/Quintuple KB"
cat "$VAULT/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-AWS-013-event-deploy-v1.0.md"
```

**Never** `cd` into the vault and run `git add`, `git commit`, `git checkout`, or anything that mutates it. Comments and findings go back through the relay, and the vault agent writes them.

---

## 6 — Sync direction

**One-way, and it is the direction people get wrong.**

```
this session (vault, quintt-mindfleet)
        │  git push  →  origin/main
        ▼
local clone  "/Users/ag/AG Folder/Quintuple/Quintuple KB"
        │  git pull --ff-only
        ▼
Vault agent's Obsidian view
```

**The local clone is a consumer.** Nothing in it is authored and pushed back by the agents; the session is the author. That means the sync is a fast-forward pull and nothing more:

```bash
cd "/Users/ag/AG Folder/Quintuple/Quintuple KB"
git fetch origin
git switch main
git pull --ff-only
```

### 6a — The sync gate was too strict, and it blocked a correct pull

**Observed 2 November, on the first live run.** The vault agent stopped as instructed:

```
 M 02_Functions/08_Legal-and-Governance/Registrations/certificate-of-incorporation-v1.0.md
 M 02_Functions/08_Legal-and-Governance/Registrations/pan-card-v1.0.md
?? .axxa/
```

**The stop was correct behaviour under a badly written gate.** The instruction was *"if `git status` is not empty, STOP"* — and that is wrong, because **a dirty working tree does not prevent a pull.** Only a dirty file **that the incoming commits also modify** does.

Those two files live in `08_Legal-and-Governance/`. Every commit in this session touches `02_Functions/03_Engineering-and-Technology/` and `AGENTS.md`. **The sets do not intersect, so the pull would have fast-forwarded cleanly** — and it was blocked for nothing.

**The gate was over-broad in the same way as every other defect in this programme:** it tested the wrong condition. "Is the tree clean?" is not the question. **"Do the local changes overlap what is arriving?"** is.

**Corrected gate:**

```bash
cd "/Users/ag/AG Folder/Quintuple/Quintuple KB"
git fetch origin
git diff --name-only                         # local modifications
git log --name-only --pretty=format: main..origin/main | sort -u   # arriving files

# intersection:
comm -12 <(git diff --name-only | sort -u) \
         <(git log --name-only --pretty=format: main..origin/main | sort -u)
```

- **Empty intersection** → pull is safe. Proceed with `git pull --ff-only`.
- **Non-empty intersection** → genuinely blocked. **STOP** and report the overlapping paths. Do not stash, reset, or resolve.

**Untracked files (`??`) never block anything** unless an arriving commit adds a file at the same path, which the intersection above will show.

**`--ff-only` is the safety.** If it refuses, the local clone has diverged — which is worth knowing and is not worth auto-repairing. **Never `git reset --hard`, never `git clean -fd`, never `git stash` on the user's behalf**, and never force. A vault that appears to need a reset has a local change worth reading first.

---

## 7 — A census correction

The repository census in this programme has recorded **seven** academy repositories since 30 October. The academy working folder contains **eight** — `academy-platform-items` is present and was never listed.

**Not urgent, and not a blocker.** Recorded because a census that is short by one is a census, not a count, and this programme has already paid for that distinction twice.
