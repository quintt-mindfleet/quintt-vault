---
title: "BUILD-LOCAL-012 — the whole product on one machine, no cloud, no domain"
type: sop
status: living
version: v1.5
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: multiple
changes_repository: true
estimated_minutes: 240
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-LOCAL-012-local-environment-v1.0.md"
tags: [build-packet, local, development, docker, supabase, ollama, seed-data, no-cloud]
related:
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[BUILD-FE-011-shell-and-palette-v1.0]]"
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[Delivery-Programme-Status-2026-10-30-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-LOCAL-012 — the whole product on one machine

**Deployment is paused for three to four days** while Wix account recovery runs. This packet uses that time properly: get the entire product running locally, so that the next three weeks of development happen without AWS, without a domain, and without waiting on anyone.

It also does something the programme has needed all along and kept deferring: **it produces seed data.** Every redesign so far has been judged against an empty database, which is why "the catalogue looks thin" has been impossible to distinguish from "there are no programmes in it."

## Why this is not a step backwards

The AWS work is not wasted and it is not being undone. Two things make that true:

1. **`docker/compose.aws.yml` becomes `compose.local.yml`** — same services, same ports, same environment-variable names, local values. The packaging written for EC2 runs on a laptop unchanged, which is the clearest possible proof that the lift-and-shift analysis was correct.
2. **The environment matrix already exists.** Step 3g produced `deploy/env/ssm-parameters.txt` with 56 named parameters. Local development needs a `.env` with the same **names** and development **values** — so the work of discovering them is already done, and the local files become a template for the production ones.

**What is genuinely deferred:** the load balancer, the certificate, the DNS record, CloudWatch, the snapshot policy, and the deploy mechanism. All of it is written in `BUILD-AWS-010` and all of it re-executes in an afternoon once Wix is reachable.

## RULES

1. **One step per turn.** Run it, paste the output, stop.
2. **This is a development environment, not a deployment.** No AWS, no ECR, no Fly, no DNS, no ACM. If a step seems to need any of those, **stop and report** — it means the step is wrong.
3. **Hot reload beats containers for application code.** The api, frontend and tutor run natively (`pnpm dev`, `uvicorn --reload`) so a file save is a visible change. Only the things that are not being edited — Ollama, LiteLLM, the database — run in containers.
4. **Never point local development at the production database.** Step 2 decides this, and `REFUSED` is a valid answer.
5. **A `.env` may contain development credentials and must never be committed.** Every repository already has `.gitignore` rules; confirm rather than assume.
6. **Mock flags are allowed here and nowhere else.** Local development may run the tutor with mocks so frontend work is not blocked on inference. **They must be off in any build that leaves this machine**, and this packet writes that rule into the file so it travels.
7. **Stop on conflict.**

---

## Step 1 — What is on this machine

```bash
echo "=== runtimes ==="
for c in node pnpm npm python3 uv docker ollama psql; do
  printf "%-8s " "$c"; command -v "$c" >/dev/null && "$c" --version 2>&1 | head -1 || echo "MISSING"
done
docker info >/dev/null 2>&1 && echo "docker daemon: RUNNING" || echo "docker daemon: NOT RUNNING"
echo "=== hardware headroom ==="
free -h | head -2; df -h . | tail -1
```

**Expect and act:**

| Missing | Consequence |
|---|---|
| `node` + `pnpm` | the frontend and api cannot run natively. `corepack enable` gets pnpm |
| `python3` + `uv` | the tutor cannot run. `pip install uv` |
| **`docker` daemon** | **stop.** Supabase local and Ollama-in-container both need it. Install Docker Desktop or run `colima` |
| `ollama` | only needed for Tier 2 (the tutor). Tier 1 works without it |
| `< 8 GB free RAM` | run Tier 1 only and say so |

Then the repository census — this decides whether you can start now:

```bash
for d in /path/to/academy-api /path/to/academy-frontend /path/to/academy-tutor /path/to/academy-infra /path/to/academy-platform; do
  [ -d "$d/.git" ] || continue
  printf "%-24s %-28s %s\n" "$(basename "$d")" "$(git -C "$d" rev-parse --abbrev-ref HEAD)" "$(git -C "$d" status --porcelain | wc -l | tr -d ' ') dirty"
done
```

**Expect four branches that are not `main`:** `feat/aws-lift-and-shift` in infra, `fix/publish-build-args` in frontend, `feat/aws-image-publish` in api and tutor. **Leave all of them alone.** Local development happens on `main`, and those branches are migration artefacts that get merged or dropped when deployment resumes.

**Record and stop.**

---

### Step 1 — RESULT, 31 October: the machine is ready, and the glob was nearly a trap

**Docker is running** (Docker 29.8.2 via **OrbStack**), Node 24, pnpm 11, Python 3.12 with `uv`, and `psql` 18 — every runtime Tier 1 needs. **`ollama` is missing**, so Tier 2 is genuinely unavailable rather than merely optional. That is fine; nothing in `BUILD-FE-011` needs inference.

**RAM: 16 GB total, 5.8 GB available.** The packet's "under 8 GB free → Tier 1 only" rule fired and was applied correctly. **Tier 1 fits comfortably**: the Supabase local stack is roughly 1.5–2.5 GB across its containers, and two dev servers add about a gigabyte. Budget ~4 GB, leaving headroom.

One thing to set before Step 2, because it is the most common cause of a local stack dying halfway:

```bash
# OrbStack keeps a VM memory ceiling separate from macOS free-RAM reporting
orb config show 2>/dev/null | grep -i memory || echo "check OrbStack → Settings → System → Memory"
```

**Set that ceiling to at least 4 GB** if it is lower. A Supabase stack that gets OOM-killed mid-migration looks exactly like a broken migration.

### The repository that is not in this packet's model

The census found **seven** repositories, not five. The sixth and seventh are:

| Repository | Disposition |
|---|---|
| **`academy-frontend-deployed`** | **not a service. A diverged legacy checkout, already marked for archiving in the vault** ([[Academy-Platform-Frontend-Design-Thinking-AP-S6-2026-08-14]] records 31 vs 32 routes against `academy-frontend`; the Pilot Readiness Blueprint lists it under "archive"). **Ignore it. Never build from it, never copy from it, never port a screen out of it.** |
| `quintt-official-website` | the marketing site — sixth repo, out of scope, **R-10** |

**Why this matters more than a note.** Every command in the previous packets used `/path/to/academy-*`. That glob matches `academy-frontend-deployed` too. If a later step ever globs that prefix and takes the first match, it can build the *archived* frontend and spend an afternoon wondering why the design does not match the packet.

**From here, every path in this packet is written out in full.** No `academy-*` globs for anything that gets built, seeded or measured.

### The 27 untracked files

`academy-frontend` sits on `fix/publish-build-args` with 27 untracked files. Before Step 2 runs, identify them — they are almost certainly build output, but "almost certainly" is how a `dist/` directory ends up committed:

```bash
cd /path/to/academy-frontend
git status --porcelain --untracked-files=all | head -30
git status --porcelain --untracked-files=all | wc -l
```

**Expect** `dist/`, `node_modules/`, `.env.local` or similar. If **anything under `src/` or `app/` is untracked, stop** — that is uncommitted work on a branch that is supposed to contain only a workflow change, and it needs a decision before anything else touches it.

**And do this now, while you are here:** local development happens on `main`. The three migration branches (`feat/aws-lift-and-shift`, `feat/aws-image-publish`, `fix/publish-build-args`) are frozen until deployment resumes.

```bash
cd /path/to/academy-frontend && git switch main
cd /path/to/academy-api && git switch main
cd /path/to/academy-tutor && git switch main
cd /path/to/academy-infra && git switch main
```

Untracked files follow you across a switch, which is why the identification above comes first. `academy-platform` is already on `main` and should stay there.

---

## Step 2 — Which database. Decide before running anything.

This is the one decision in the packet that can cost real data, so it is made explicitly rather than by default.

```bash
cd /path/to/academy-platform
echo "=== is there a local supabase config ==="
ls supabase/config.toml 2>/dev/null && echo "local stack is configured" || echo "no local stack configured"
echo "=== how many migration files ==="
ls supabase/migrations/*.sql | wc -l
echo "=== chain head ==="
ls supabase/migrations/*.sql | sort | tail -1
echo "=== does anything already point at a local db ==="
grep -rn "localhost:54322\|127.0.0.1:54322" --include="*.env*" --include="*.toml" --include="*.json" . 2>/dev/null | head
```

**The chain head is `0099` and it builds cleanly from zero.** That was proven on 30 October. **The chain is 97 files, not 99** — corrected 31 October by counting rather than reading the highest filename: `0007` and `0010` are absent, and git history confirms no such file ever existed in this repository. The numbering has two gaps by origin, not by deletion. So a clean local build applies **97** migrations, and that number is now the expectation rather than 99.

| Option | When it is right | Risk |
|---|---|---|
| **A — `supabase start`** (local stack, Docker) | **default.** A real Postgres with the real schema, migrations applied from zero, throwaway | needs ~2 GB RAM and a first boot of a few minutes |
| **B — a second Supabase cloud project** as staging | if you want a shared environment for someone else to see | costs money; still not the production project |
| **C — point at the production project** | **never** | one bad migration or seed script against live learner data |

**Take A.** It is free, it is disposable, and it is the only option that makes "does the chain really build from zero" a repeated, daily fact rather than a one-off audit result.

```bash
cd /path/to/academy-platform
supabase start                      # first run pulls images, ~5 min
supabase db reset                   # applies all 97 migrations to a clean database
psql "$(supabase status -o env | grep DB_URL | cut -d= -f2-)" -Atc \
  "select count(*) from supabase_migrations.schema_migrations;"
```

**Expect `97`.** Not 99 — see the note above. A lower number is a real gap and worth more than this packet; a higher number means the chain grew since 31 October, which is fine but worth noting.

**Do not run `supabase db push`.** `push` targets a linked remote project. `reset` targets the local one. They are one character apart in muscle memory and completely different in consequence.

---

### Step 2 — RESULT, 31 October: 97 applied, 0 failures, and the chain checked itself

```
supabase db reset -> Finished on branch main
Applying migration lines: 97
Migration failures: none
NOTICE: item binding OK: 25 lessons, all approved items bound and quoted
select count(*) from supabase_migrations.schema_migrations -> 97
```

**Exactly 97. No bootstrap rows, no gap.** And the chain did not merely apply — the final migration asserted its own content and passed on a database built from nothing. That is the first time the self-checking chain has been proven on this machine rather than asserted in a document.

**The ports are not the documented ones.** This machine runs:

| | Documented | Actual |
|---|---|---|
| DB | 54322 | **54422** |
| API | 54321 | **54421** |
| Studio | 54323 | **54423** |

Shifted by 1000, because the defaults were already occupied when the stack was first created. **Every literal port in this packet was wrong for this machine**, and the packet even warned about port confusion two paragraphs after printing the wrong numbers. Fixed in Step 3 below: the env files are now **generated** from `supabase status -o env`, and no port is written into this document again. A port belongs to the machine, not to the project.

**`[db.seed] enabled = true`, `sql_paths = ["./seed.sql"]`, and `supabase/seed.sql` already exists — 6803 bytes.** So this repository already has a seed mechanism and a seed file. Step 4 is therefore a review and an extension, not a blank-page authoring exercise.

---

## Step 3 — Tier 1: the frontend, the api, the database

### 3a — BEFORE WRITING ANY ENV FILE: prove it is ignored

**Corrected in v1.3 after a stop.** `academy-frontend/.gitignore` ignores `.env.local` at line 14. **`academy-api` does not.** A `.env.local` written into the api repository containing a Supabase service-role key is one `git add .` away from a credential in history, and history is forever.

Run this **first**, in every repository that will ever hold a secret — not only the one you are about to write into.

```bash
for R in academy-api academy-frontend academy-tutor academy-platform academy-infra academy-frontend-deployed; do
  [ -d "/path/to/$R/.git" ] || continue
  printf '%-30s ' "$R"
  ( cd "/path/to/$R" && git check-ignore -q .env.local && echo "ignored" || echo "*** NOT IGNORED ***" )
done
```

**If any repository reports NOT IGNORED, add the rule there and commit it** before writing anything:

```bash
cd /path/to/<repo>
printf '\n# local development secrets — never commit\n.env.local\n.env.*.local\n' >> .gitignore
git check-ignore -v .env.local     # must now print a matching rule
git add .gitignore
git commit -m "chore: ignore .env.local and local env variants"
git push origin main
```

**Do not create an env file in a repository until `git check-ignore` returns a match.** The check is the gate, not the intention.

**Why a sweep and not a spot check (v1.4).** Two of the first three repositories checked lacked the rule. That is not two independent mistakes — it is one `.gitignore` template, copied from a common ancestor written before `.env.local` was in use. **A defect that appears in two places is a template defect, and the correct response is to find every copy rather than fix the two you happened to touch.** The same is likely true of every other ignored-secret pattern, which is why the sweep covers all six repos before any of them receives a key.

### 3a-ii — Check the past, not just the future

**`.gitignore` prevents the next commit. It says nothing about the last four hundred.** A repository that has never ignored `.env.local` may already have one in history, and the gate above would pass while the key sits in a public clone. This takes a minute:

```bash
cd /path/to/<repo>
git log --all --oneline -- '**/.env*' '**/*.pem' '**/*.key'   # files ever added
git log --all --oneline -S 'SERVICE_ROLE_KEY' --pickaxe-regex | head
git log --all --oneline -S 'service_role' | head
```

**Empty output is the pass. Do not read a blank screen as "nothing happened" — read it as "nothing matched", and only after confirming the command can match.** Test the command against something that exists first:

```bash
git log --all --oneline -S 'gitignore' | head -3   # must return commits
```

**Record the names of any variables found in a committed file, then go to 3a-iii before concluding anything.** A commit that matched this search is a *fact*; whether it is an *incident* depends entirely on which variable it was.

### 3a-iii — Classify what you found before reacting to it (v1.5)

**Corrected in v1.5.** 3a-ii said that a committed `.env*` file *is* a rotation. That was too blunt, and it fired on `academy-frontend-deployed/.env.production` — a file containing **four variables, every one of them designed to be public**. The instruction would have triggered a key rotation that fixed nothing and taught the team to distrust the gate.

**Not all committed values are secrets. Two classes exist, and only one requires action.**

| Class | Examples | Committed means | Action |
|---|---|---|---|
| **Publishable by design** | `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, `VITE_API_URL`, `VITE_RAZORPAY_KEY_ID`, any `*_PUBLIC_*` | **Nothing happened.** The browser already holds these — Vite inlines every `VITE_*` into the JS bundle at build time (risk `R-15`). Git history adds no exposure the deploy did not already create | none |
| **Secret** | `SUPABASE_SERVICE_ROLE_KEY` / `service_role`, `RAZORPAY_KEY_SECRET`, `*_PRIVATE_KEY`, `DATABASE_URL` with a password, any `.pem`/`.key` | **Rotation required**, and immediately | rotate, then purge |

**The reasoning that settles it:** an anon key's confidentiality is not a security boundary. It is protected by **row level security**, not by secrecy — which is precisely why Supabase ships it to browsers. Deleting it from history would be theatre. **History is not the exposure surface for a `VITE_*` variable; the production bundle is.**

So the rule is: **read the variable names in the file, place each one in the table above, and act on the highest class present.** A file with four publishable variables is a hygiene ticket. A file with one service-role key is an incident, whatever else it contains.

```bash
git show <commit>:path/to/.env.production | grep -oE '^[A-Za-z_][A-Za-z0-9_]*' | sort -u
```

**Names only. Never print the values** — values in a chat log are a second copy in a second system, which is a worse problem than the one being investigated.

**One exception that survives the table.** A **published anon key is safe only if RLS is actually enabled** on every exposed table. That is not a history question, it is a live-database question, and it is answerable right now — see 3a-iv.

### 3a-iv — The publishable key is only safe if RLS is doing its job

If a `.env.production` in history carries a real anon key, the correct response is not to rotate it. It is to **prove the key cannot read what it must not read.** With the local stack running, that takes one query and it is worth doing regardless of the history check, because it tests the schema this project actually ships:

```bash
cd /path/to/academy-platform
psql "$(supabase status -o env | grep '^DB_URL=' | cut -d= -f2- | tr -d '\"')" -c "
  select c.relname, c.relrowsecurity as rls_on, c.relforcerowsecurity as forced
  from pg_class c join pg_namespace n on n.oid = c.relnamespace
  where n.nspname = 'public' and c.relkind = 'r'
  order by rls_on, c.relname;"
```

**Read the result as three lists, and the first two are the only ones that matter:**

- **`rls_on = false`** on a table holding learner data → **this is the finding.** A publishable anon key plus a table without RLS equals public read access, and no amount of gitignore work changes it.
- **`rls_on = true` but zero policies** on that table → deny-all, which is safe but usually a bug: the screen will look broken rather than forbidden.
- `rls_on = true` with policies → expected.

**Expect `service_role` to bypass RLS** (it carries `bypassrls`). That is correct and by design; it is also exactly why the service-role key is the one value in this whole packet that must never reach a client.

**If any learner-data table reports `rls_on = false`: stop and report the table names.** That outranks the rest of this packet.

### 3b — Generate the values, never copy them

```bash
cd /path/to/academy-platform && supabase status -o env
```

That prints `DB_URL`, `API_URL`, `ANON_KEY`, `SERVICE_ROLE_KEY` and the rest, with **this machine's actual ports**. Write the files from that output — not from this document, and not from any earlier run.

**`academy-api/.env.local`:**

```bash
# every value below comes from `supabase status -o env` on this machine
DATABASE_URL=<DB_URL>
SUPABASE_URL=<API_URL>
SUPABASE_ANON_KEY=<ANON_KEY>
SUPABASE_SERVICE_KEY=<SERVICE_ROLE_KEY>
PORT=3000
LOG_PRETTY=true
GIT_SHA=local
FLY_REGION=local
# deliberately absent: MOCK_RETRIEVAL, TUTOR_ALLOW_MOCK, NOMIC_API_KEY,
# RAZORPAY_*, TROPHY_*, CERTIFICATE_*
```

**`academy-frontend/.env.local`:**

```bash
VITE_SUPABASE_URL=<API_URL>
VITE_SUPABASE_ANON_KEY=<ANON_KEY>
VITE_API_URL=http://localhost:8000
VITE_TUTOR_ENABLED=false
```

**`VITE_API_URL` is the line that ends three days of blockage.** It is baked at build time, so it could never be set without a domain — locally it is `http://localhost:8000` and the question disappears. When deployment resumes the same variable becomes `https://learn.quintt.co.in` and nothing else changes.

**`DATABASE_URL` must be `DB_URL`, not the pooler URL.** If the api starts and dies with a connection error, it is almost always the pooler port being used for a direct connection. Compare against what `supabase status` printed, never against a number in a doc.

### 3c — Run both, natively

```bash
# terminal 1
cd academy-api && pnpm install && pnpm dev        # expect: listening on :3000

# terminal 2
cd academy-frontend && pnpm install && pnpm dev   # expect: ready on :5173 or :3000
```

**Expect:** the frontend loads, the login page renders, and the browser console shows **no requests to `undefined`**.

**Stop if the api cannot reach the database**, and read the port out of `supabase status` rather than from this packet.

**This is where `BUILD-FE-011` becomes possible.** Every screen in that packet can now be seen, changed and screenshotted.

---



## Step 4 — Seed data. The thing every redesign has been missing.

Judging a catalogue page against an empty database is judging typography against nothing. `B7` in the roadmap has been an open item since the plan was written; it is done here, locally, first.

### 4a — Read what is already there before writing anything

**Corrected in v1.3.** `supabase/seed.sql` already exists — **6803 bytes** — and `[db.seed] enabled = true` means `supabase db reset` **runs it automatically**. So the question is not "what should we seed" but "what does this file already do, and what is missing from it".

```bash
cd /path/to/academy-platform
wc -l supabase/seed.sql
head -60 supabase/seed.sql
grep -icE "insert into" supabase/seed.sql
grep -oE "insert into [a-z_.\"]+" supabase/seed.sql | sort | uniq -c | sort -rn
```

**Report before writing a line:**

- which tables it populates, and roughly how many rows each
- whether it is **idempotent** — look for `on conflict`, `delete from`, or `truncate`
- whether it contains **real or plausible personal data**
- whether it seeds **colleges, cohorts and learners** at all, or only curriculum content

**Three possible outcomes, and they lead to different work:**

| Finding | What Step 4 becomes |
|---|---|
| seeds curriculum content only, no institutions | **extend it** — add colleges, cohorts, learners, progress. The existing content stays |
| already seeds institutions and learner progress | **judge it** — is the spread realistic? Does progress show 0/20/55/100? Is there an issued certificate? Adjust rather than rewrite |
| contains real or plausible personal data | **stop and report.** A seed file is committed and copied; real emails in it are a data incident waiting for a repository to be public |

**Do not replace the file.** It exists, it runs automatically, and it is 6.8 KB of somebody's considered work. Extension is a five-line diff; replacement is a regression nobody will notice until a demo.

### 4b — What the seed must additionally contain

**Seed the shape the product is actually selling**, not placeholder rows:

| Entity | Count | Why that number |
|---|---|---|
| Colleges | 3 | the November pipeline size; enough that a list looks like a list |
| Cohorts | 1 per college | a college with no cohort demonstrates nothing |
| Learners | 24, 18, 31 | uneven, so averages are not all identical |
| Enrolments | all learners on AI Governance | a programme with no learners has no progress to show |
| Lesson progress | a spread: 0%, 20%, 55%, 100% | **so the progress bar has something true to display** |
| Completed lessons | 5 for one cohort | a "5 of 25" that is real |
| Certificate | **1, issued** | one is enough to prove the path; zero proves nothing |
| Governance artefacts | decision rights, risk register, escalation ladder | the diagrams in `B4` need data, not just SVG |

```bash
cd /path/to/academy-platform
ls supabase/seed* scripts/seed* 2>/dev/null || echo "no seed mechanism exists yet"
grep -rn "seed" package.json supabase/config.toml 2>/dev/null | head
```

**Write the seed as a migration-free SQL file** at `supabase/seed/dev-seed.sql`, invoked by `supabase db reset` if the config supports `[db.seed]`, otherwise run by hand:

```bash
psql "$LOCAL_DB_URL" -v ON_ERROR_STOP=1 -f supabase/seed/dev-seed.sql
```

**`ON_ERROR_STOP=1` is not optional.** Without it `psql` reports success on a file that failed on line three, which is the same silent-success class as every other defect in this programme.

**Rules for the seed file:**

- **Idempotent.** `delete from` the seeded tables first, or `on conflict do nothing` throughout. A seed that only works once is a seed that gets abandoned.
- **No real personal data.** Invented names, `@example.test` addresses. A seed file gets committed and copied; real learner emails in it are a data incident waiting for a repository to become public.
- **Marked as seed.** Every seeded college carries a recognisable name — `Demo College — Chennai`, `Demo College — Coimbatore` — so nobody mistakes demo data for a customer.

**Do not seed production.** This file targets a local database and says so in its first line.

---

## Step 5 — Tier 2: the tutor, only if you need it

Skip this entirely until tutor work or a full local demo is required. Everything in `BUILD-FE-011` runs without it.

```bash
ollama pull nomic-embed-text
ollama serve &                    # :11434
curl -s http://localhost:11434/api/embeddings -d '{"model":"nomic-embed-text","prompt":"test"}' \
  | jq '.embedding | length'      # expect 768 — R-11
```

**The 768 matters here too.** If local Ollama serves a different model than production did, vectors written locally are in a different space from the ones in the hosted database. Locally that is harmless because everything is local; it becomes a real problem the day someone copies a local index into a hosted one.

**Inference is the open question, and it is R-17.** The production credential `BEDROCK_MANTLE_API_KEY` still has no recorded source. For local development the options are:

1. **A development GLM key**, if one can be issued — the model is fixed by your standing decision, and the provider is a configuration line in `config.yaml`.
2. **Mock mode for local UI work only** — `TUTOR_ALLOW_MOCK=true` in `tutor/.env.local`. Acceptable *here*, because the output never leaves the machine and is never shown to a college.
3. **Nothing** — leave the tutor off and build the frontend.

**Take 3, then 1, then 2 in that order.** Option 2 is last because a mocked tutor is visually indistinguishable from a working one, and the fastest way to demo a mock by accident is to have one running in the environment where demos are rehearsed.

```bash
cd academy-tutor && cp .env.example .env.local    # then fill the names, not the secrets
```

**If mocks are used, write the warning into the file itself**, as a comment on the flag:

```bash
# LOCAL UI DEVELOPMENT ONLY. Remove before any demo, screenshot or recording.
# With this on, the tutor answers without retrieval and without citations.
TUTOR_ALLOW_MOCK=true
```

---

## Step 6 — Record the environment, then commit

Two files, both in `academy-infra`, neither containing a secret:

**`deploy/env/local.md`** — how to bring the stack up from a cold machine, in order, with the commands. This is the file that saves three hours the next time someone needs it, including you in three weeks.

**`deploy/env/local-vs-prod.md`** — a two-column table of every parameter that differs between local and production. It is short, and it is the checklist that makes the cutover boring:

| Parameter | Local | Production |
|---|---|---|
| `DATABASE_URL` | `127.0.0.1:54422` — **this machine**; always read from `supabase status` | Supabase, `ap-south-1` |
| `VITE_API_URL` | `http://localhost:8000` | `https://learn.quintt.co.in` |
| `GIT_SHA` | `local` | build arg from the commit |
| `OLLAMA_HOST` | `http://localhost:11434` | `http://embeddings:11434` |
| `MOCK_*` | may be on | **must be absent** |

```bash
git add deploy/env/local.md deploy/env/local-vs-prod.md
git commit -m "docs(env): local development setup, and the local-vs-production delta"
git push
```

---

## What "done" means for this packet

1. `supabase db reset` applies all **97** migrations to an empty database, locally
2. The api runs natively on `:8000` and reaches that database
3. The frontend runs natively and reaches the api — **no `undefined` in the console**
4. A learner can log in, in the browser, against local data
5. The seed produces 3 colleges, one cohort each, learners with progress at 0/20/55/100%, and one issued certificate
6. `deploy/env/local.md` brings the stack up from cold without reference to this chat
7. `deploy/env/local-vs-prod.md` lists every difference between here and there

**Then `BUILD-FE-011` runs against a product with data in it** — which is the difference between demonstrating a design and guessing at one.

## What this does not do

- It does not deploy anything, and it should not.
- It does not resolve R-17. If the tutor needs real inference, that credential still has to be found.
- It does not replace `BUILD-AWS-010`. Steps 3a onward wait for Wix, and they will still be waiting on the day Wix returns.
