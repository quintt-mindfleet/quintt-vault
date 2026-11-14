---
title: "HANDOFF-ARENA2 — coding-agent topology and first work order"
type: build-packet
status: active
version: v1.0
last_updated: 2026-11-14
owner: Founder
classification: internal
agent_scope: internal-exclude
tags: [build-packet, handoff, arena-2, discipline, academy-platform]
related:
  - "[[Build-Packets-Index-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# HANDOFF-ARENA2 — coding-agent topology and first work order

**Audience:** the new coding-agent account ("Arena-2") executing in the code repositories. You have no prior session context. Everything you need is in this file. The founder relays your output to the vault; the vault rules on it.

**Topology (ruled 2026-11-14):** Arena-2 = code implementation only (clone → implement → push branch → PR). Founder local terminal = `git pull`, image builds, deploys, RDS/SSH/SQL. Vault = doctrine, rulings, ledger. One repo per Arena-2 session; repos are worked sequentially.

---

## §1 — Standing doctrine (non-negotiable; violations void the work)

1. **Gates cite commits, never trees.** Any "it works" evidence must trace to a pushed commit SHA, not a working-tree state.
2. **Applied migrations are ledger-canonical.** The RDS chain ledger defines what ran. Applied-migration files are never edited in place; fixes go forward as new migrations. Never force the tree onto history.
3. **Grants ride with creation** (N-626): any migration that creates a table includes its role grants in the same migration.
4. **Branch ritual (full lifecycle; founder rulings 2026-11-15):** work on your session branch → push → open PR to `main` → paste the PR URL. **The lane ends there.** The founder reviews, merges, verifies the merge SHA, and deletes the remote branch **manually — every repo, every lane, no size exceptions; GitHub auto-delete stays off by ruling.** Agents never merge, never delete branches, never push to `main`, never force-push. No repo automation may substitute for the founder's manual merge. **Hold exception:** the vault may flag a PR as *held-unmerged* for deploy coordination (example: frontend PR #35 during the D-auth cutover) — then PR and branch stay open, the tracker row records hold reason + release condition, and the founder merges+deletes when the vault releases the hold.
5. **Scope-only commits.** Touch only the files the work order names. No drive-by refactors, formatting sweeps, dependency changes, or "fixes" of things you notice. Notice them → report them; do not fix them.
6. **No infrastructure reach.** You do not SSH, deploy, build production images, or touch RDS. Where the order requires RDS, you PREPARE the artifact (script/SQL, committed) and the founder runs it.
7. **STOP conditions halt everything:** if reality diverges from the order's stated expectations (unexpected dirty files, different hashes, missing precedents), stop and report — do not improvise.
8. **Report evidence, not adjectives:** paste exact command outputs, SHAs, byte counts, test counts.

## §2 — Environment facts (replicated; you cannot read the vault)

- GitHub org: `quintt-mindfleet`. Repos in play: `academy-platform` (migrations, seeds, scripts; Supabase chain ledger), `academy-api` (Hono API), `academy-frontend` (TanStack), `academy-infra` (AWS codification), `academy-tutor`.
- Current canonical heads: platform `b67dcfdee827707a26ce285495a8cacd6ab1deb4`, api `ee4f0b4e7c25ebdf0e9867c3924b235ef9463b44` (B6 committed tonight), frontend `969698008ca99274dcd4f9a6e8be54fdc3a40127` (B6).
- AWS: account `486208158119`, home region ap-south-1; prod API runs as docker container `docker-api-1` on the `academy-tutor` EC2 box; image tags `<lane>-<YYYYMMDD>-arm64`. All of that is founder-terminal's world — yours ends at `git push` + PR.

## §3 — Mission 1 (your only mission this session): academy-platform disposition

**Pre-flight:** `git status --short` must show EXACTLY these 6 entries and nothing else:

```
 M scripts/verify-learner-headings.ts
 M supabase/migrations/0058_lesson_segments_alignment.sql
 M supabase/migrations/0100_demo_callouts_s01_s03.sql
 M supabase/seed.sql
?? DEEP-AUDIT-2026-11-06.md
?? FULL-STACK-AUDIT-2026-11-06.md
```

Anything else present → STOP, paste status, await ruling.

**Step A — quarantine the 0058 tree-mutation (evidence, not deletion):**

```bash
mkdir -p docs/quarantine
git diff -- supabase/migrations/0058_lesson_segments_alignment.sql \
  scripts/verify-learner-headings.ts > docs/quarantine/0058-tree-mutation-2026-11-14.patch
```

Read the patch once: it must contain ONLY (a) the 0058 hunks (218-line `DO $e09$` headings block merged from the deleted duplicate version file; pre-state md5 checks rewritten to strip `##` headings; "already has headings" guard removed; N-212 comment blocks; statement-terminator semicolons) and (b) the verify-script hunks (retarget to `0058_lesson_segments_alignment.sql`, `match(/DO \$e09\$.../)` extraction). Foreign hunks → STOP.

Then revert both files to committed bytes:

```bash
git checkout -- supabase/migrations/0058_lesson_segments_alignment.sql scripts/verify-learner-headings.ts
git show HEAD:supabase/migrations/0058_lesson_segments_alignment.sql | md5   # paste this
```

Commit 1: `chore(db): quarantine 0058 tree-mutation as patch artifact (N-627); restore canonical bytes` containing ONLY `docs/quarantine/0058-tree-mutation-2026-11-14.patch` + the two reverted files.

**Step B — 0100 idempotency fix** (the tree's `CREATE FUNCTION pg_temp.rep1` → `CREATE OR REPLACE FUNCTION` is ruled GOOD; live DB post-state matches the applied effect):

Commit 2 (only `supabase/migrations/0100_demo_callouts_s01_s03.sql`): `fix(db): make 0100 rep1 helper idempotent (CREATE OR REPLACE)`

**Step C — seed guard narrowing** (tree change ruled GOOD; fresh-env-only):

Commit 3 (only `supabase/seed.sql`): `chore(seed): narrow rubric-abort guard to Foundations Capstone rubric`

**Step D — audit docs custody:**

```bash
mkdir -p docs/audits/2026-11-06
mv DEEP-AUDIT-2026-11-06.md FULL-STACK-AUDIT-2026-11-06.md docs/audits/2026-11-06/
```

Commit 4: `docs(audits): 2026-11-06 deep + full-stack audit snapshots` (only those two files; vault mirrors them separately).

**Step E — prepare the 0100 ledger-record migration (DO NOT RUN IT):**

0100 was applied live but is absent from the chain ledger (73 rows, no `0100`). The repo has precedent for recording already-applied migrations — commit `a8a06df` recorded `20261104141849 two_programmes_and_payments_sku (already applied)`. Run `git show a8a06df --stat` and read the recorded mechanism; replicate it **exactly** as a new forward migration (`0103_…` or next free number — confirm by `ls supabase/migrations | tail`) that inserts the `0100` ledger row computed **from the committed 0100 file bytes**, carrying this note verbatim:

```
applied-as CREATE FUNCTION (live post-state md5s verified 2026-11-14: S01 9ecb8c6df98c542f255883770816b96f / S02 46c45d5293d2ecd980aacc199a68265e / S03 c3f9c48faec563e20f33a6c69cb8c7f7); ledger bytes = post-fix committed file; effect-identical. Waiver recorded per vault tracker v1.272.
```

Commit 5: `feat(db): record applied-but-unledgered 0100 in chain ledger (waiver-noted)`. If mechanism `a8a06df` cannot be found or doesn't fit → STOP and report what the precedent actually is.

**Step F — close-out:**

```bash
git status --short          # must be EMPTY
git push origin <your-session-branch>
gh pr create --base main --title "Platform disposition: 0058 quarantine, 0100 idempotency+ledger record, seed guard, audit custody" --body "Per HANDOFF-ARENA2 packet. See commit bodies."
```

Paste the PR URL. Do NOT self-merge — founder merges.

## §4 — Report-back template (paste this filled)

```
Pre-flight status: [the 6 lines]
HEAD 0058 md5: [...]
Patch scope check: [clean / STOPEED at ...]
Commits: [...5 SHAs...]
PR: [url]
Final git status: [must be empty]
Deviations: [none expected; anything = full detail]
```

## §5 — What is NOT in scope tonight

No deploys, no RDS execution, no new lanes. After merge, founder-terminal pulls and runs only the Step-E migration over the tunnel. Next lanes (later sessions, one repo each): C4 batch artefacts in academy-infra; anything else waits for vault ruling.
