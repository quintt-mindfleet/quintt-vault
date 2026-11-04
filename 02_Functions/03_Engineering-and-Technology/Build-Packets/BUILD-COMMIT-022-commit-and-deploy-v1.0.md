---
title: "BUILD-COMMIT-022 — Commit, push, and deploy the work that is already done"
version: v1.2
status: active
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[BUILD-CONTENT-020-criteria-3-and-5-v1.0]]"
  - "[[BUILD-CATALOGUE-021-two-programmes-and-pricing-v1.0]]"
  - "[[BUILD-FE-019-supabase-key-recovery-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
tags: [build, commit, deploy, relay, uncommitted, migrations]
---

# BUILD-COMMIT-022 — Commit, push, and deploy

**v1.1 — Part I of this packet is DONE. Prompts 1 and 2's commit halves are complete; the deploy halves remain and are rewritten in Part II, because `main` moved and the build must now be pinned to a SHA.**

**RUNS ON: `academy-platform` → `academy-api` → `academy-frontend`, one repository per prompt, in that order.**
**The founder does not type a command.** Each prompt below is pasted whole into a chat window that can see **one** repository.

---

## Why this packet exists

**Five finished items exist in a working tree and nowhere else.** `BUILD-CONTENT-020` reported *"No commits made"*: `A.2`, `A.3`, `A.4(a)`, `B.1`, `B.2` are done and verified (`tsc --noEmit` exits 0) and **none of them is a pushed byte**.

**Two more things exist only in production and not in a repository:**

| Thing | In production | In a repository |
|---|---|---|
| `20261104141849 two_programmes_and_payments_sku` | **applied and verified** | **no file** |
| `0101_learner_content_strip_vault_paths.sql` | not applied | **file exists, misnumbered** |

**This is the fifth recorded instance** (`N-241`, `N-253`, `N-332`, `N-355`, `N-376`). **A rebuild from a dirty tree is not a rebuild from `HEAD`, so step 4 of `BUILD-CATALOGUE-021` — "deploy the API from `HEAD`" — is not executable until this packet runs.**

---

## Preconditions, and when to stop

| Precondition | Check | If it fails |
|---|---|---|
| SSH to the box | `ssh -o ConnectTimeout=8 -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'echo ok'` | **HALT before deploying.** Prompts 1 and 3's commit halves still run — **committing needs no SSH** |
| Repositories are clean apart from the known work | `git status --short` | **Report every unexpected file and stop.** Do not stash, do not discard |
| The ledger tail | `supabase migration list` or the version list | **Report it.** The names chosen below depend on it |

**HALT RULES, all four:**
1. **Do not `git add -A`.** Stage the named files only. **Anything else printed in `git status` is a finding, not a task.**
2. **Do not force-push, rebase, or amend a commit that is already pushed.**
3. **Do not run any migration in production in this packet.** Two files are committed; **neither is executed.**
4. **If any command fails, stop and print the output.** Do not fix forward.

---

## PROMPT 1 — `academy-platform` (commit the two migrations; run nothing)

> Paste this whole block into a chat window that can see **`academy-platform` only**.

```
You are working in the academy-platform repository. Your job is to commit two migration files and push them. You will not run any SQL, you will not touch the database, and you will not deploy anything.

Context you need:
- A migration named "two_programmes_and_payments_sku" is ALREADY APPLIED to the production database, recorded in the ledger with version 20261104141849. No file for it exists in this repository. You are creating that file, with the exact SQL below, named for its ledger version.
- A second migration exists in the working tree as supabase/migrations/0101_learner_content_strip_vault_paths.sql. Its number collides with 0101_activity_submissions.sql, which is a different, already-applied migration. You will rename it, not rewrite its content.

STEP 1. Print the current branch, the last three commits, and the full output of: git status --short
Print the last twenty entries of the migrations directory so I can see the naming convention actually in use.

STEP 2. Create the file supabase/migrations/20261104141849_two_programmes_and_payments_sku.sql containing exactly this SQL and nothing else:

-- BUILD-CATALOGUE-021 — two programmes admitted, the March classroom enum retired,
-- programme scoping for content, and the third SKU given a home on payments.
-- Founder rulings 2026-11-04: legacy -> ai_governance; 2 enrolments + a bundle SKU.
-- APPLIED to production 2026-11-04 as ledger version 20261104141849.
begin;
update public.entitlements
   set program = 'ai_governance',
       notes   = coalesce(nullif(notes,'') || ' | ', '') ||
                 'remapped foundations->ai_governance by BUILD-CATALOGUE-021 (legacy preview, 2026-08-25)'
 where program = 'foundations';
alter table public.enrollments drop constraint enrollments_program_check;
alter table public.enrollments
  add constraint enrollments_program_check
  check (program in ('ai_governance','fde'));
alter table public.certificates drop constraint certificates_program_check;
alter table public.certificates
  add constraint certificates_program_check
  check (program in ('ai_governance','fde'));
alter table public.coupons drop constraint coupons_program_check;
alter table public.modules
  add column if not exists programme text not null default 'ai_governance';
alter table public.modules
  add constraint modules_programme_check
  check (programme in ('ai_governance','fde')) not valid;
alter table public.modules validate constraint modules_programme_check;
alter table public.payments
  add column if not exists sku text;
alter table public.payments
  add constraint payments_sku_check
  check (sku is null or sku in ('ai_governance','fde','bundle')) not valid;
alter table public.payments validate constraint payments_sku_check;
commit;

STEP 3. Rename the strip migration so its number no longer collides. Do not edit its contents. Choose a timestamp strictly greater than 20261104141849 — use 20261104150000 — so the file becomes supabase/migrations/20261104150000_learner_content_strip_vault_paths.sql
Print the new filename and a one-line confirmation that the file contents are byte-identical to the original (compare with git diff --stat before and after).

STEP 4. Stage ONLY those two files. Run: git add supabase/migrations/20261104141849_two_programmes_and_payments_sku.sql supabase/migrations/20261104150000_learner_content_strip_vault_paths.sql
Then run: git status --short
If anything else is staged, unstage it and tell me.

STEP 5. Commit with this message:
"migrations: record 20261104141849 two_programmes_and_payments_sku (already applied), rename the learner_content strip off 0101

The two_programmes migration is applied to production and had no file. It
retires the March classroom enum (foundations/practitioner/builder), admits
fde on enrollments and certificates, drops coupons_program_check, and adds
modules.programme and payments.sku. It is recorded here with its ledger
version as its name, not a 01xx number.

The learner_content strip was numbered 0101, which collides with
0101_activity_submissions.sql. Contents are unchanged; only the name moved."

STEP 6. Push to main: git push origin HEAD
If the remote rejects the push, stop and print the rejection. Do not force.

STEP 7. Print this bundle:
(a) the branch name and the new commit sha
(b) the full git status --short output after the commit
(c) the last twenty filenames in supabase/migrations
(d) the exact text of the two new files' first five lines each
(e) confirmation that no SQL was executed against any database

Rules: do not add, delete or edit any other file. Do not run supabase db push, db reset, or psql. Do not create a branch. If a step fails, stop and report.
```

---

## PROMPT 2 — `academy-api` (commit, deploy, and the `422` check)

> Paste this whole block into a chat window that can see **`academy-api` only**. **Run it only after Prompt 1 has pushed.**

```
You are working in the academy-api repository. Your job is to commit work that is already finished, deploy it from HEAD, and prove one thing in the logs. You will not change application behaviour.

Context you need:
- Work was completed in this working tree and never committed. It concerns two things: (1) progress writes must stamp completion_source as 'server' or 'client_attested', never leaving it null or 'legacy_unverified'; (2) mastery is computed as correct/total on assessment submit. Both are reported DONE and verified; neither is pushed.
- The deployed image is stale. The fix is a redeploy from HEAD, not a code change. Do not rewrite the code.

STEP 1. Print the current branch, the last three commits, and the full output of: git status --short
For every modified or untracked file, print a two-line summary of what changed. If you find a change that is unrelated to progress provenance or mastery computation, list it separately and DO NOT stage it.

STEP 2. Confirm the two claims by reading the code, not by trusting me. Print the lines that show:
(a) where completion_source is assigned in the progress repository, with the surrounding five lines;
(b) where mastery or score is computed on assessment submit, with the surrounding five lines.
If either is not present, STOP and report which one is missing.

STEP 3. Stage only the files that carry those two changes. Print git status --short afterwards.
If anything unrelated is staged, unstage it.

STEP 4. Commit with this message:
"progress: stamp completion provenance and compute mastery on submit

Every write to progress now sets completion_source explicitly ('server' for
the assessment path, 'client_attested' for the client path) so no row is left
null or 'legacy_unverified' by omission. Mastery is computed as correct/total
on every submit rather than defaulting to zero.

Both were already correct in this working tree and had never been committed;
the deployed image predates them."

STEP 5. Push: git push origin HEAD
If rejected, stop and print the rejection.

STEP 6. Check the box is reachable. Run: ssh -o ConnectTimeout=8 -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'echo ok'
If this does not print ok, STOP. Print the error. Do not attempt the deploy. The commit and push above still stand.

STEP 7. Deploy the API from the pushed commit. Use whatever build-and-deploy command academy-infra's runbook already defines for the api service. Before running it, print the exact command you are about to run and the commit sha you are building.
Do not build from a dirty tree. If git status --short is not empty, STOP.

STEP 8. Wait for the api container to be healthy, then print: docker ps --format '{{.Names}}\t{{.Image}}\t{{.Status}}'
Confirm the api container is running the image you just built.

STEP 9. Prove the 422 is gone. Run: docker logs docker-api-1 --since 30m 2>&1 | grep -ci "422"
Then run: docker logs docker-api-1 --since 30m 2>&1 | grep -i "progress" | tail -20
Report both outputs verbatim. A count of 0 with no progress errors is a pass; a non-zero count is a finding, not something to fix in this packet.

STEP 10. Print this bundle:
(a) branch, commit sha, and push confirmation
(b) the exact deploy command used and the image tag/name it produced
(c) docker ps output
(d) the 422 count and the last twenty progress log lines
(e) confirmation that no source file was modified beyond what STEP 3 staged

Rules: do not refactor, do not touch the assessment limiter, do not change any threshold or gate. Do not deploy the frontend. If a step fails, stop and report; do not fix forward.
```

---

## PROMPT 3 — `academy-frontend` (commit, build with four args, deploy)

> Paste this whole block into a chat window that can see **`academy-frontend` only**. **Run it only after Prompt 2 has deployed.**

```
You are working in the academy-frontend repository. Your job is to commit finished work, build an image with every required build argument present, and deploy it. You will not redesign anything.

Context you need, and it is the reason this prompt is careful:
- Three images were built wrong before. One was built with an empty key and returned 500 on every route. One was built with a literal placeholder string in the client. The defence is to check the SHAPE of each build argument, not merely that it is non-empty.
- The image currently serving traffic must be recorded before you build, so a rollback target exists.
- Work in this tree is finished and uncommitted: the dashboard figure is relabelled from "mastery" to "complete", a citation instrument register was added, and a lesson sources component renders under every lesson.

STEP 1. Print the current branch, the last three commits, and the full output of: git status --short
For every modified or untracked file, print a two-line summary. List anything unrelated to those three changes separately and do not stage it.

STEP 2. Confirm the three claims by reading the code. Print:
(a) the line in the module route that labels the completion figure, with five lines of context;
(b) the instrument register module's path and the nine instrument keys it exports;
(c) the lesson route line that renders the lesson sources component, with five lines of context.
If any of the three is absent, STOP and report which.

STEP 3. Record the current production image BEFORE building anything. Run: docker images --format '{{.Repository}}:{{.Tag}}\t{{.ID}}\t{{.CreatedAt}}' | grep academy-frontend
Print the full list. State which tag is the one currently serving traffic and which tag you will roll back to if the new image fails.

STEP 4. Stage only the three changes' files and print git status --short. Unstage anything unrelated.

STEP 5. Commit with this message:
"lesson surfaces: label the figure complete, and render citations under every lesson

The dashboard called a completion count 'mastery'. It now says complete,
which is what the number is.

Adds a single instrument register for the nine instruments the programme
cites, with an authoritative source for each, and renders it under every
lesson. Internal vault paths keep going to editors, not to learners."

STEP 6. Push: git push origin HEAD
If rejected, stop and print the rejection.

STEP 7. Check the box is reachable: ssh -o ConnectTimeout=8 -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'echo ok'
If it does not print ok, STOP. Print the error. The commit and push stand.

STEP 8. Identify the four required build arguments. Read academy-infra's deploy runbook and the most recent good build command to find their exact names. Print all four names and state, for each, where its value comes from. Do NOT print any secret value; print only its length and its shape.
Then validate each value before building:
- the Supabase URL must begin with https:// and contain .supabase.co
- the anon key must look like a JWT: three dot-separated segments, the first beginning eyJ, total length over 100
- reject outright any value that is empty, contains a placeholder word, or contains angle brackets
If any check fails, STOP. Do not build. Report which argument failed and how.

STEP 9. Build with all four arguments, tagging the new image r11. Print the exact build command with secrets masked, then run it.
After the build, run a boot test against the new image before deploying it: start it on a spare port, curl its root, and confirm HTTP 200 and that the served HTML contains a Supabase URL starting with https://. Print the curl status and the match. Stop the test container.
If the boot test fails, STOP. Do not deploy a fourth broken image.

STEP 10. Deploy r11 and confirm: docker ps --format '{{.Names}}\t{{.Image}}\t{{.Status}}'
Then curl the deployed root and print the HTTP status.

STEP 11. Print this bundle:
(a) branch, commit sha, push confirmation
(b) the rollback tag and its image ID, recorded before the build
(c) the four build argument names, with length and shape only, and the result of each validation
(d) the boot test's curl status and the Supabase URL match
(e) docker ps output and the deployed root's HTTP status
(f) confirmation that no file outside the three changes was modified

Rules: do not deploy r7, r8 or r9. Do not deploy an image built without all four arguments. Do not redesign, do not change copy beyond the label. If a step fails, stop and report; do not fix forward.
```

---

## PROMPT 4 — the founder's two-minute test (no agent, no repository)

**After Prompt 3 reports a successful deploy:**

| Step | Expect |
|---|---|
| 1 | Dashboard reads **"5 of 25 lessons · 20% complete"** — the word, not the number, has changed |
| 2 | Complete one new lesson end to end | 
| 3 | Reload the dashboard | **"6 of 25 · 24%"** |
| 4 | Sign out, sign in, reload | still **6 of 25** |
| 5 | Open any lesson | **a sources block listing the instruments it cites, with at least one real link** |
| 6 | Search the lesson body for the string `04_Canon-` | **nothing** — internal paths no longer render |

**Step 3 failing means the `422` still blocks the lesson-view write.** **Report it; do not fix it in the browser.**

---

## What this packet deliberately does not do

- **It does not run `20261104150000_learner_content_strip_vault_paths.sql`.** The file is committed; executing it is a separate founder decision. **It is idempotent, and opencode's local run removed 0 rows — which means the production row count is still unknown and is the whole point of running it.**
- **It does not run the mastery backfill (`0105`).** That waits until the redeploy makes new writes correct, and the 7 unrecomputable rows need a human decision.
- **It does not build the catalogue.** That is `BUILD-CATALOGUE-021` Parts C and D, and it needs its own prompts.
- **It does not commit anything outside the named files.** Three repositories, three commits, no opportunistic cleanup.

---

## Reporting contract

**Each prompt ends with a bundle. Paste the bundle back unedited.** **Nothing in this packet becomes `DONE` on a summary** — the vault marks it `VERIFIED` with the bundle cited, or `UNCONFIRMED` without one.

**The three failure signatures to watch for, all previously observed:**

| Signature | Meaning |
|---|---|
| `Resource not accessible by integration` | wrong token, wrong repository — stop, tell me |
| a build arg that is non-empty but contains `<` or `>` | a placeholder survived — **do not deploy** (`N-335`) |
| `git status --short` not empty before a build | the build is not from `HEAD` — **do not build** |

---

# PART II — AMENDED DEPLOY PROMPTS (v1.1)

## II.0 — What has happened since Part I was written

| Repo | Commit | Contents | Deployed |
|---|---|---|---|
| `academy-platform` | **`a8a06df`** | both migration files; `0104` already applied | n/a |
| `academy-api` | **`9a715b9`** — unchanged | `A.3`/`A.4` were already here | **no — `r2` is stale** |
| `academy-frontend` | **`902a904`** | `A.2` label + `B.1` citations | **no** |
| `academy-frontend` | **`2c2f9c6`** | **`D-ADD`** — catalogue, FDE syllabus, enrolment screen | **no** |

**`academy-frontend`'s `main` now carries TWO unverified changes.** That breaks the one assumption Part I made: **a build from `HEAD` is no longer a build of `A.2` + `B.1`.**

**Consequence, and it is the reason this part exists: the build must name a commit, not a branch.** **`r11` is built from `902a904`. `r12` is built from `2c2f9c6`.** A build from `HEAD` would put the catalogue in the same image as the label change, and the founder's test could no longer say which one broke.

## II.1 — Prompt 1 is complete; do not re-run it

`academy-platform` is done: `a8a06df`, both files, strip renumbered off `0101`, SHA-256 unchanged. **The first attempt was rejected because `origin/main` had advanced five commits — including `bd948a5` `0101_activity_submissions` and `dec12e8` `0102_activity_sections_tier2`, which is the collision the packet predicted.** **It was resolved by rebase, not force.** **That is the correct outcome: nothing to redo.**

## II.2 — PROMPT 2-R1 — `academy-api` (deploy only; nothing to commit)

> Paste this whole block into a chat window that can see **`academy-api` only**.

```
You are working in the academy-api repository. A previous session established that there is NOTHING TO COMMIT: the completed work (progress writes stamping completion_source as 'server' or 'client_attested', and mastery computed as correct/total on submit) is already on main at 9a715b9. Your job is only to deploy it and prove two things in the logs. You will not change any code.

STEP 1. Print the current branch, the last three commits, and git status --short.
If git status --short is not empty, STOP and report what is there.

STEP 2. Confirm the two claims still hold at this commit by reading the code. Print the lines that show:
(a) where completion_source is assigned in the progress repository, with five lines of context;
(b) where mastery or score is computed on assessment submit, with five lines of context.
If either is missing at 9a715b9, STOP and report which.

STEP 3. Check the box is reachable: ssh -o ConnectTimeout=8 -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'echo ok'
If it does not print ok, STOP. Print the error verbatim. Do not retry more than twice.

STEP 4. Print the exact build-and-deploy command you are about to run for the api service, and the commit sha you are building (9a715b9). Then run it.

STEP 5. Wait for the api container to be healthy and print: docker ps --format '{{.Names}}	{{.Image}}	{{.Status}}'
Confirm the api container is running the image you just built, and print the image ID and creation time.

STEP 6. Prove the 422 is gone. Run: docker logs docker-api-1 --since 45m 2>&1 | grep -ci "422"
Then: docker logs docker-api-1 --since 45m 2>&1 | grep -i "progress" | tail -20
Report both verbatim.

STEP 7. Print this bundle:
(a) branch, commit sha, and confirmation nothing needed committing
(b) the two code proofs from STEP 2
(c) the deploy command and the resulting image name and ID
(d) docker ps output
(e) the 422 count and the last twenty progress log lines
(f) confirmation that no source file was modified

Rules: do not refactor, do not change any threshold, gate or limiter. Do not deploy the frontend. If a step fails, stop and report; do not fix forward.
```

## II.3 — PROMPT 3-R2 — `academy-frontend` (build `r11` from `902a904`, not from `HEAD`)

> Paste this whole block into a chat window that can see **`academy-frontend` only**. **Run it only after Prompt 2-R1 reports a healthy api.**

```
You are working in the academy-frontend repository. Your job is to build and deploy ONE image from ONE named commit, and nothing more.

This is the most dangerous step in the recovery, and it has failed three times before:
- once with an empty Supabase anon key, which returned 500 on every route;
- once with the literal text "<the anon key>" baked into the client;
- and main has since moved, so an unqualified build would ship two unrelated changes in one image.

Context you need:
- main is at 2c2f9c6, which contains two separate pieces of work: A.2 + B.1 (commit 902a904) and a new catalogue (commit 2c2f9c6, called D-ADD).
- You will build r11 from 902a904 ONLY. The catalogue must NOT be in this image, because a person is about to verify the first change on its own and must be able to attribute any failure.

STEP 1. Print the current branch, the last three commits, and git status --short.
Then print: git log --oneline 902a904..HEAD --   and confirm the only thing in that range is the D-ADD commit.

STEP 2. Print the four required build arguments' names by reading academy-infra's deploy runbook and the most recent good build command. Do NOT print any secret value. For each argument, print its length and its shape only.
Validate each before building:
- the Supabase URL must start with https:// and contain .supabase.co
- the anon key must be a three-segment dot-separated JWT whose first segment starts with eyJ, total length over 100 characters
- reject outright any value that is empty, contains a placeholder word, or contains angle brackets < or >
If any validation fails, STOP. Do not build.

STEP 3. Check the box is reachable: ssh -o ConnectTimeout=8 -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'echo ok'
If it does not print ok, STOP and print the error.

STEP 4. Record the current production frontend image BEFORE building:
docker images --format '{{.Repository}}:{{.Tag}}	{{.ID}}	{{.CreatedAt}}' | grep academy-frontend
State which tag is serving traffic and which tag you will roll back to.

STEP 5. Build the image from commit 902a904 without moving main:
git archive 902a904 | tar -x -C /tmp/r11-src   (create the directory first)
Build inside /tmp/r11-src with all four arguments, tagging local/academy-frontend:r11.
Print the build command with secrets masked, then run it.
Do not check out, switch, reset or rebase main. main must still be at 2c2f9c6 afterwards; prove it with git rev-parse HEAD.

STEP 6. Boot-test the new image BEFORE deploying it. Start it on a spare port (for example 8081), curl its root, and confirm:
- the HTTP status is 200
- the served HTML contains a Supabase URL beginning with https://
- the served HTML does NOT contain an angle bracket placeholder or the literal text "your-anon-key"
Print the curl status and each match result. Stop the test container.
If any check fails, STOP. Do not deploy a fourth broken image.

STEP 7. Deploy r11 and confirm:
docker ps --format '{{.Names}}	{{.Image}}	{{.Status}}'
Then curl the deployed root and print the HTTP status.

STEP 8. Print this bundle:
(a) branch, HEAD sha (must be 2c2f9c6), and the 902a904..HEAD log proving only D-ADD is excluded
(b) the four argument names with length and shape, and each validation result
(c) the rollback tag and image ID recorded before the build
(d) the boot test's status, the Supabase URL match, and the placeholder-absence result
(e) docker ps output and the deployed root's HTTP status
(f) confirmation that main was not moved and no file was modified

Rules: do not deploy r6, r7, r8 or r9. Do not deploy an image built without all four arguments. Do not include the catalogue. Do not modify any file. If a step fails, stop and report.
```

## II.4 — PROMPT 4 — the founder's test, unchanged in substance, and it now has a narrower job

**`r11` carries `A.2` and `B.1` and nothing else.** **So this test answers exactly two questions: is the label right, and does the sources block render.**

| Step | Expect |
|---|---|
| 1 | Dashboard reads **"5 of 25 lessons · 20% complete"** |
| 2 | Complete one new lesson end to end |
| 3 | Reload → **"6 of 25 · 24%"** |
| 4 | Sign out, sign in, reload → still **6 of 25** |
| 5 | Open any lesson → **a sources block with at least one real link** |
| 6 | Search the lesson body for `04_Canon-` → **nothing** |

**Step 3 failing means the `422` still blocks the lesson-view write. Step 5 failing means `B.1` did not render. Neither implicates the catalogue, because the catalogue is not in this image.**

## II.5 — PROMPT 3-R3 — only after the test passes: build `r12` from `2c2f9c6`

**A second frontend prompt, identical to 3-R2 with three substitutions: build from `2c2f9c6`, tag `r12`, and roll back to `r11` rather than to `r10`.** **It is not written here on purpose** — **if `r11` fails its test, the right move is a rollback and a diagnosis, not the next build.** **The vault writes 3-R3 when the test passes, so that the prompt describes a state that exists.**

## II.6 — The correction this run produced

**The lane ran `npm run build` before `npx tsc --noEmit`, reversing Part I's step order, and it was right to.** **`src/routeTree.gen.ts` is generated by the TanStack Router plugin at build time**, so a `tsc` run against a stale generated tree fails on routes that exist. **The correct order in any repository with generated route types is: generate, then typecheck.**

**`BUILD-FE-023` and every later frontend packet must say `npm run build` first, then `npx tsc --noEmit`.** **The generated file is tracked in git and must be committed when it changes** — leaving it dirty would make every subsequent build-from-`HEAD` untrustworthy, which is the failure this whole packet exists to prevent.


---

# PART III — OUTCOME, 2026-11-04

## III.1 — What ran

| Step | Result |
|---|---|
| Security group | **port 22 opened to the founder's IP — the fix was one field**, exactly as `BUILD-OPS-024` predicted |
| **Prompt 2-R1** | **api had nothing to deploy. The premise was wrong — see III.2** |
| **422 check** | **`grep -ci "422"` = 3, and all three are substrings inside `request_id` values.** **True `"status":422` = 0 in 45 minutes**; 5 since container start, 17 h ago; **error-level lines = 0**; status mix **135×200, 2×404** |
| **Prompt 3-R2** | **`r11` built from `902a904`, boot-tested, deployed and live** |
| api container | **untouched — `r2`, up 17 h, healthy** |

## III.2 — The packet's premise was falsified, and it matters

**This packet, and `N-354`, both said the deployed api was stale (`r2` predating the provenance work) and that a redeploy would cure it. It is not, and it would not.**

**Measured by the lane:** `local/academy-api:r2` was built with `GIT_SHA=9a715b9`, its `dist` contains **both** changes (`client_attested` in `ProgressRepository.js`; `masteryPct = correct / denominator` plus the gate in `AssessmentService.js`), and **`/health` reports `sha=9a715b9`.** **Rebuilding would have been a no-op.**

**So `N-348` — every one of the founder's completions stamped `legacy_unverified`, including the one made on 2026-11-04 — survives as an unexplained live defect.** **The stamping code is deployed and working** (25 rows carry `completion_source = 'server'`), **and yet the 11:31 write did not use it.**

**Two constraints now bound the search, and they are the useful part:**

```
33 rows  completion_source = NULL                latest 2026-10-23   (all status = in_progress — by design)
25 rows  completion_source = 'server'            latest 2026-10-13   (a single batch)
12 rows  completion_source = 'legacy_unverified' latest 2026-11-04 11:31
```

**The `server` rows all carry the same timestamp minute — 2026-10-13 15:27–15:29 — which is the seeded demonstration account.** **So the stamping path is proven to work, and the question narrows to which write path the founder's own completion took.**

## III.3 — The founder's test is now also an experiment, and it tests the right path

**The founder has eight `in_progress` rows and only five `completed` ones.** **So the next lesson completed will very likely be a conflict-update, not an insert** — and the insert and the conflict-update paths are different statements.

**Complete `WS-T1-S05 — Data Governance in Practice`** (it is `in_progress`, so it exercises the update path). **Then the row's `completion_source` is read directly from the database.** **`server` ⇒ the update path stamps and today's anomaly was a one-off. `legacy_unverified` or `NULL` ⇒ the update path does not stamp, and the defect is located precisely in the `ON CONFLICT DO UPDATE` arm.**

## III.4 — Verification the lane produced that is better than the plan asked for

**`/programmes` returning 404 on the live `r11` is proof of the exclusion**, not a missing feature. **The `D-ADD` split existed so that an image could be built without the catalogue; the 404 is the evidence that it was.**

**Also correct and worth recording: the build was arm64 on the Mac, and the instance is Graviton (`t4g`), so the architecture matches.** **Two gaps noted for later, neither a risk tonight:** the frontend Dockerfile declares **`VITE_TUTOR_ENABLED`** as a fourth argument, not a build-sha, **and `GIT_SHA` is not declared at all — so `r11` carries no provenance label of its own.** **Adding one is a small packet, not a fix.**

## III.5 — Rollback

**`TAG=r10`, image `c9f842078b96`,** recorded before the build. **If the six-step test fails at step 3 or 5, roll back first and diagnose second** — `r10` is a known-working frontend and the event is tomorrow.
