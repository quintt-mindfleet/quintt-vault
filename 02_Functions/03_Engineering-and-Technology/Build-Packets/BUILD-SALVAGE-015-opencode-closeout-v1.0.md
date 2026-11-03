---
title: "BUILD-SALVAGE-015 — Close out the opencode session and hand the five repos to Arena lanes"
type: build-packet
status: active
version: v1.1
date: 2026-11-03
owner: Engineering
classification: internal
agent_scope: internal-exclude
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-SALVAGE-015-opencode-closeout-v1.0.md"
tags: [relay, salvage, opencode, copilot, arena-lanes, git]
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[Relay-Topology-2026-11-02-v1.0]]"
  - "[[BUILD-LOCAL-012-local-environment-v1.0]]"
  - "[[Platform-Completion-Definition-2026-11-03-v1.0]]"
---

# BUILD-SALVAGE-015 — Close out opencode, hand the five repos to Arena lanes

**Why this exists.** opencode is out of credit for ~19 h and the Founder is not waiting. The replacement is **one Arena session per repository**, five sessions, each blind to the other four. Before that can start, **every repository must be in a known, pushed state**, because a lane that starts from an un-pushed working tree starts from a version of the codebase nobody else can see — and the first thing it will do is write over it.

**What this packet is not.** It is not a build, a refactor, a cleanup, or an opportunity to fix anything. It is **evidence capture plus a push**. Any change in behaviour made during this packet is a change that arrives with no review and no packet — the exact thing the programme's process exists to prevent.

---

## 0 — The trap this packet exists to avoid

> **A cloud coding agent clones from GitHub. It cannot see your disk.**

Local uncommitted work exists **only on the Mac**. It is invisible to GitHub, to a PR-based cloud agent, to any browser session. If the salvage is attempted by an agent that clones from the remote, **it will report success on a repository that is missing the work** — and the work stays on the disused machine until someone deletes the folder.

> **FIRED IN PRACTICE, 3 November (N-198).** The first lane answered *"Yes — I can read this machine's filesystem directly"* while running at `/home/user/academy-platform` on branch `arena/f5158910-academy-platform` — **a sandbox clone of the GitHub repo, telling the truth about its own machine.** A fresh clone is always clean, so *"nothing to salvage"* and *"I cannot see where the work is"* are the same output.
>
> **The three discriminators, which belong in every future census:** `pwd` prints a `/home/user/…` or `/workspace/…` path · the branch starts with `arena/` · `git rev-parse --is-shallow-repository` prints `true`. **Any one of them means the agent is not on the Founder's machine, and the census must be run by the Founder instead.**

**So the salvage must run in a local agent with filesystem access to the working folder** — VS Code Copilot in the editor, on the Mac, with the repository folder open. **If the only Copilot available is the cloud PR agent, stop: it cannot do this job at all, and saying so costs one message instead of a silent loss.**

The same constraint applies in reverse to the Arena lanes: **they can only see pushed bytes.** Un-pushed work is, to them, work that never happened.

---

## 1 — The eight repositories, and which five are lanes

The academy working folder holds **eight** checkouts. Only five are lanes.

| Repository | What it is | Lane? |
|---|---|---|
| `academy-platform` | **Supabase migrations** — the schema chain, head `0099`, 97 files, builds from zero | **YES — lane 1** |
| `academy-api` | NestJS API — the only writer of learner data | **YES — lane 2** |
| `academy-frontend` | React app — every surface the learner sees | **YES — lane 3** |
| `academy-tutor` | Tutor service — citations, retrieval | **YES — lane 4** |
| `academy-infra` | Infrastructure — Docker, compose, deploy config | **YES — lane 5** |
| `academy-platform-items` | Curriculum item JSONL. **Has a worktree** (N-61) | **NO** — content, not a service. Accessed by whichever lane owns authoring. |
| `academy-frontend-deployed` | Diverged legacy checkout, ruled *never build from it* (N-118, N-133) | **NO** — salvage its state, do not extend it |
| `quintt-vault` | This vault | **NO** — already on `main` |

**All eight still get the read-only census in §2**, including the three that are not lanes. A census that skips the repos it considers unpromising is how `academy-platform-items` stayed invisible from 30 October to 2 November (N-156).

---

## 2 — Step 1: census every repository. Read-only. No writes.

Run in each repository root, in turn. **Open one window per repository**; do not use a workspace that contains several.

```bash
cd "/Users/ag/AG Folder/Quintuple/Development/Repositories/In-house/MindFleet Academy/<repo>"

echo "=== $PWD"
git rev-parse --show-toplevel
git remote -v
git branch --show-current
git log --oneline -1
git status --porcelain=v1
git stash list
git worktree list
git rev-list --count origin/main..HEAD 2>/dev/null || echo "no origin/main"
git rev-list --count HEAD..origin/main 2>/dev/null || echo "no origin/main"
```

**Answer for every repository, six facts:**

1. **Branch.** `main`, another branch, or **empty — which means detached HEAD.**
2. **Ahead / behind `origin/main`.** Ahead means committed-but-unpushed work; behind means the lane will start stale.
3. **Modified tracked files.** Count them.
4. **Untracked files.** List every path. This is where the work usually is.
5. **Stashes.** A stash is work that exists and that nobody will ever find again.
6. **Worktrees.** Especially `academy-platform-items` (N-61).

**Do not fetch with `--prune`, do not rebase, do not reset, do not clean, do not switch branches yet.** `git clean` in particular deletes untracked files, which is the category most likely to hold the salvage.

---

## 3 — Step 2: record the pre-salvage commit of every repository

**Before the first write.** This single step is what makes the salvage reversible.

```bash
cd "/Users/ag/AG Folder/Quintuple/Development/Repositories/In-house/MindFleet Academy/<repo>"
git rev-parse HEAD
```

Paste all eight hashes into the report in §7. **Every later step is revertible only because these exist**, and the vault's record of `academy-frontend main = 412b26b` stops being true the moment this packet runs.

---

## 4 — Step 3: salvage, one repository at a time

Per repository, in this order — **schema, API, frontend, tutor, infra, then the two non-lanes.**

### 4a — Nothing to do

If `git status --porcelain` is empty, there is no working tree to salvage. **Still check committed-but-unpushed work:**

```bash
git push origin HEAD:main        # fast-forward only; refuses to overwrite
```

Then go to the next repository. **An empty working tree is a normal outcome and not a failure** — most likely on `academy-infra`.

### 4b — Detached HEAD

If `git branch --show-current` printed nothing:

```bash
git switch -c salvage/detached-2026-11-03
```

**Commit onto that branch, push the branch, and do not touch `main`.** A detached HEAD means an agent checked out a specific commit — often deliberately, to build an image. Guessing that this belongs on `main` is how a half-finished experiment becomes the baseline.

### 4c — Secret gate, before anything is staged

```bash
git status --porcelain=v1 | grep -Ei '(^|/)\.env(\.|$)|\.pem$|\.key$|credential|secret' || echo "no secret-shaped files"
```

**If that prints anything: stop, report the paths, and stage nothing.** `.env` files are gitignored in all six service repos (N-130), so a `.env` appearing here means a new file, a renamed one, or a broken ignore — and none of those should be resolved by an agent pushing at speed.

### 4d — Stage modifications, then untracked files explicitly

```bash
git add -u
```

`-u` stages **modifications and deletions of already-tracked files only.** It cannot pull in a new secret, a database dump, or a 163 MB tarball, because it only touches paths git already knows.

**Then, for untracked files — one at a time, by explicit path, after reading the list:**

```bash
git add "src/path/to/file.ts" "src/path/to/another.ts"
```

**Never `git add -A`, never `git add .`.** Both were banned in this programme for good reason: on a machine where an agent has been building Docker images and writing tarballs, a directory-wide add commits whatever happened to be lying there.

**Before committing, two checks:**

```bash
# nothing secret is staged
git diff --cached --name-only | grep -Ei '\.env|\.pem$|\.key$|credential|secret' || echo "clean"

# nothing enormous is staged  (a 163 MB frontend tar would fail the push anyway)
git diff --cached --name-only | xargs -r du -k 2>/dev/null | awk '$1>4096'
```

**Any output from either check: unstage that path** with `git restore --staged <path>` **and report it.** Do not commit around it.

### 4e — Commit, with the pre-salvage hash in the message

```bash
git commit -m "wip: salvage opencode session residue (pre-salvage 0123abc)"
```

Substitute the hash from §3. **Say `wip:` and mean it.** This commit is a snapshot of unknown completeness, and its message should never imply it was reviewed, tested or built.

**One commit per repository. Not one per file, not a tidy-up.** A single commit is trivially revertible; five interleaved ones are not.

### 4f — Push, without force

```bash
git push origin HEAD:main
```

**If it is rejected:** `git fetch origin`, then **stop and report**. A rejected push means `origin/main` moved — most likely an unpushed rebuild or a concurrent commit — and the correct response is to look, not to force. **`--force` and `--force-with-lease` are both banned here.** Overwriting a remote `main` to make a local tree fit is how the one working baseline in this programme would be destroyed.

---

## 5 — Step 4: what must NOT happen

Each of these is a plausible instinct for a coding agent asked to tidy a repository. **All of them are out of scope, and several are destructive.**

| Do not | Because |
|---|---|
| Fix, refactor, or "improve" any code found | It arrives with no packet and no review (the process exists for this) |
| Run the formatter, linter, or `npm install` | Creates diff noise that hides the real salvage |
| Run a build to "check it works" | Sets `VITE_*` into a bundle, writes `dist/`, may overwrite a Docker image |
| Delete any branch, local or remote | Branches are evidence of what the agent was doing |
| Drop any stash | A stash is work with no other copy |
| `git clean`, `git reset --hard`, `git checkout --` | Discards exactly the untracked work being salvaged |
| Commit `node_modules`, `dist/`, `.next/`, tarballs | Bloats the repo permanently; the 163 MB frontend tar is in `/tmp` and stays there |
| Push to `learn.quintt.co.in` or touch the EC2 box | Deployment is manual and separate; **pushing to `main` does not deploy anything** — there is no GitHub→AWS link. This is why the salvage is safe. |
| Widen the security group, or use access keys | N-181/N-182 — out of scope here in every sense |

---

## 6 — Step 5: the deployability question the salvage surfaces

The salvage produces, for the first time, **a pushed tree per repository**. That makes one question answerable rather than arguable:

**Does `academy-frontend` `main` build the image that is running?**

- The running image is **`local/academy-frontend:r3`**. Verified live: callouts on S01–S03, header, 68ch, SVG visuals, both decision labs.
- `r4` was **built but not deployed** — `sha256:960c0a5f…`, arm64, created `2026-11-03T10:26:04+05:30`, tar `/tmp/academy-demo/academy-frontend-r4.tar.gz`, sha256 `7115ced37…`, 163 MB.
- `academy-frontend main` was at **`412b26ba556f11ae39e16be233b057ccb6b02532`** at the start of this packet (N-183).

**Answer this from the report, without deploying:** after the salvage, does `main` differ from `412b26b`, and if so, in which files? **If the frontend salvage moved `main` past `412b26b` with source changes, then `r4` is a real delta and the running `r3` is behind `main`.** If it did not, `main` and `r3` agree and there is nothing to deploy.

**Do not deploy during this packet.** The delta question is answered by a diff, not by a transfer, and the transfer has a 163 MB failure mode on a link that has just recovered.

---

## 7 — Report format — this is the deliverable

*(§6 note, 3 Nov: `academy-platform` main is **`63e2979`**, not `1d10c56` — the callouts were pushed as a migration. See N-197.)*

One table, eight rows. Fill it as you go, and paste it whole.

| Repo | Branch | Pre-salvage HEAD | Dirty (M/U) | Stashes | Worktrees | Committed? | **New HEAD** | Pushed to |
|---|---|---|---|---|---|---|---|---|
| academy-platform | | | | | | | | |
| academy-api | | | | | | | | |
| academy-frontend | | | | | | | | |
| academy-tutor | | | | | | | | |
| academy-infra | | | | | | | | |
| academy-platform-items | | | | | | | | |
| academy-frontend-deployed | | | | | | | | |

**Then, in prose, exactly four answers:**

1. **Any repository where the push was rejected, or where a file was refused by the secret or size gate.** Name the path. Do not summarise.
2. **Any stash or branch that holds work, and is not on `main`.** A stash is the one category that survives a push and stays invisible; if one exists, it must be named in the report.
3. **Does `academy-frontend` `main` now differ from `412b26b`?** If yes, list the changed files.
4. **Where does lesson content live in source** — `academy-platform` migrations/seed, or `academy-platform-items` JSONL? **This decides which lane owns Tier 2 authoring**, and it is currently unknown from the vault side. The audit established that content is *served from the database*; it did not establish what writes the database.

**Item 4 is the only question in this packet whose answer changes the plan.** The other three are verification.

---

## 8 — After the report: the five lanes

The salvage report closes opencode. The lanes open next, and each one's first packet can only be written once the shas in §7 exist — **because a packet that references a commit the lane cannot see is a packet that produces invented code.**

| Lane | Repo | Owns | Must never touch | First work |
|---|---|---|---|---|
| 1 | `academy-platform` | Schema, migrations, RLS, seed | Any `.ts`/`.tsx` in another repo | **The activity-submission table (N-185)** |
| 2 | `academy-api` | Endpoints, persistence, auth | Migrations (lane 1 owns the schema) | Write/read activity submissions |
| 3 | `academy-frontend` | Every learner surface, UI/UX | The API contract, the schema | Redesign constrained to criterion 8 surfaces |
| 4 | `academy-tutor` | Retrieval, citations | Anything touching the corpus directly | Every claim shows its citation (criterion 6) |
| 5 | `academy-infra` | Docker, compose, deploy | Application source | Only when a deploy is authorised |

**One lane, one repo, one contract.** A lane that needs a change in another repo does not make it — **it reports the required change to the vault agent, which writes it into that lane's packet.** Two lanes editing the same fact is how two agents produce a codebase neither can build.

---

## 9 — Done means

- **Eight census rows reported**, including the three non-lane repositories.
- **Every dirty repository committed once**, with the pre-salvage hash in the message.
- **Every repository pushed**, or a rejection reported with its reason — never forced.
- **Every rejected path named** — secret gate or size gate.
- **`academy-frontend`'s new `main` compared to `412b26b`**, in file names.
- **Lesson-content source identified**, which decides lane ownership of Tier 2 authoring.
- **Nothing deployed, nothing fixed, nothing deleted.**
