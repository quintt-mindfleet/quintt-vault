---
title: "BUILD-LOCAL-012 — the whole product on one machine, no cloud, no domain"
type: sop
status: living
version: v1.2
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

## Step 3 — Tier 1: the frontend, the api, the database

Enough to build and judge every screen. No tutor, no inference, no Ollama.

```bash
cd /path/to/academy-platform && supabase status    # capture the local keys
```

Write **`academy-api/.env.local`** — names from `deploy/env/ssm-parameters.txt`, values from the local stack:

```bash
DATABASE_URL=postgresql://postgres:postgres@127.0.0.1:54322/postgres
SUPABASE_URL=http://127.0.0.1:54321
SUPABASE_ANON_KEY=<from supabase status>
SUPABASE_SERVICE_KEY=<from supabase status>
PORT=3000
LOG_PRETTY=true
GIT_SHA=local
FLY_REGION=local
# deliberately absent: MOCK_RETRIEVAL, TUTOR_ALLOW_MOCK, NOMIC_API_KEY,
# RAZORPAY_*, TROPHY_*, CERTIFICATE_*
```

Write **`academy-frontend/.env.local`**:

```bash
VITE_SUPABASE_URL=http://127.0.0.1:54321
VITE_SUPABASE_ANON_KEY=<from supabase status>
VITE_API_URL=http://localhost:8000
VITE_TUTOR_ENABLED=false
```

**`VITE_API_URL` is the line that ends three days of blockage.** It is baked at build time, so it could never be set without knowing the domain — in a local environment it is simply `http://localhost:8000` and the question disappears. When deployment resumes, the same variable is set to `https://learn.quintt.co.in` and nothing else changes.

Then run both, natively, in two terminals:

```bash
# terminal 1
cd academy-api && pnpm install && pnpm dev        # expect: listening on :3000

# terminal 2
cd academy-frontend && pnpm install && pnpm dev   # expect: ready on :5173 or :3000
```

**Expect:** the frontend loads, the login page renders, the browser console shows no failed requests to `undefined`.

**Stop if the api cannot reach the database.** That is almost always a `DATABASE_URL` pointing at `54322` for the *pooled* port versus `54323` for the direct — check which port `supabase status` actually printed rather than trusting this file.

**This is where `BUILD-FE-011` becomes possible.** Every screen in that packet can now be seen, changed and screenshotted.

---

## Step 4 — Seed data. The thing every redesign has been missing.

Judging a catalogue page against an empty database is judging typography against nothing. `B7` in the roadmap has been an open item since the plan was written; it is done here, locally, first.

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
| `DATABASE_URL` | `127.0.0.1:54322` | Supabase, `ap-south-1` |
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
