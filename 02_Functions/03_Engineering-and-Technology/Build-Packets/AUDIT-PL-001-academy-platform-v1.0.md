---
title: "AUDIT-PL-001 — academy-platform read-only audit"
type: audit
packet_type: audit
packet_id: AUDIT-PL-001
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-platform
changes_repository: false
estimated_minutes: 20
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-PL-001-academy-platform-v1.0.md"
tags: [build-packet, audit, read-only, academy-platform, migrations]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[BUILD-PL-001-academy-platform-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-PL-001 — academy-platform read-only audit

> **This packet changes nothing — it is READ-ONLY (Rule 1).** No migration is applied, no database is contacted. It reads the repository and prints what it finds. Run every command from the repository root.
>
> **The repository's job** is migrations, seeds and the deploy pipeline. This audit establishes the migration head, whether the deploy gate exists as the tracker claims, and whether the schema contains the organisation and programme dimensions that later work depends on.

## RULES — read before running anything

1. **READ-ONLY.** Create, modify, move or delete no file. No commit, push, install, migrate (`supabase db push` and equivalents are forbidden), deploy or configuration change. If a step appears to need a write, stop and report the step number.
2. **NO SECRETS.** Never print the value of an environment variable, token, key, service-role key or connection string. Names only. Redact anything that looks like a credential.
3. **VERBATIM OUTPUT.** For each step, print a heading `=== STEP n ===` then the raw output. Do not summarise or tidy.
4. **NO FIXES.** If a command fails, paste the error and continue. Do not repair anything.
5. **RESPECT THE BOUNDS.** Do not remove a `| head -N`.
6. **STAY IN THIS REPOSITORY.** Do not read `~/.ssh`, `~/.aws`, `.env` values, or sibling repositories.

---

## Step 1 — Identity

```bash
pwd
git rev-parse --show-toplevel
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain=v1 | head -40
git log -12 --format='%H|%ad|%an|%s' --date=iso-strict
git remote -v | sed -E 's#//[^@/]*@#//***REDACTED***@#'
```

**Expect:** branch, HEAD SHA, and recent commits — the vault expects a merge of platform PR #1 around 2026-10-10, commit `ba29c05`.

---

## Step 2 — Repository shape

```bash
ls -1a | head -40
echo "--- top-level dirs ---"
find . -maxdepth 2 -type d -not -path './.git*' -not -path './node_modules*' | head -40
echo "--- docs in repo ---"
find . -maxdepth 2 -iname '*.md' -not -path './node_modules/*' 2>/dev/null | head -30
```

**Expect:** a migrations directory. If specification documents are also stored here, note it — the vault holds the specifications, and a second copy is a source-of-truth conflict the audit should record.

---

## Step 3 — Migration head and range

**Expect:** a contiguous range. The vault records `0001`–`0037` at the time of the August incident and a later `0055` (tracker B-04). Report the actual highest number.

```bash
M=$(find . -type d -name migrations -not -path './node_modules/*' -not -path './.git/*' | head -1); echo "migrations dir: ${M:-NOT FOUND}"
find "${M:-.}" -maxdepth 2 -type f \( -name '*.sql' -o -name '*.ts' -o -name '*.js' \) 2>/dev/null | wc -l
echo "--- last 25 by name ---"
find "${M:-.}" -maxdepth 2 -type f 2>/dev/null | sort | tail -25
echo "--- highest numeric prefix ---"
find "${M:-.}" -maxdepth 2 -type f 2>/dev/null | sed -E 's#.*/##' | grep -oE '^[0-9]{4}' | sort -u | tail -5
echo "--- full prefix list (to detect gaps and duplicates) ---"
find "${M:-.}" -maxdepth 2 -type f 2>/dev/null | sed -E 's#.*/##' | grep -oE '^[0-9]{4}' | sort | uniq -c | awk '$1>1{print "DUPLICATE PREFIX:",$0} END{}'
find "${M:-.}" -maxdepth 2 -type f 2>/dev/null | sed -E 's#.*/##' | grep -oE '^[0-9]{4}' | sort -u | wc -l
```

---

## Step 4 — The deploy gate (tracker B-01 / handoff A6)

**Expect:** a workflow that blocks deploy unless CI is green and approved, dispatched with `ref == main` and `confirm=DEPLOY`.

```bash
ls -1a .github/workflows 2>/dev/null || echo "NO .github/workflows"
echo "--- workflow files ---"
find .github -name '*.y*ml' 2>/dev/null | head -20
echo "--- deploy workflow conditions ---"
for f in $(find .github -name '*deploy*y*ml' 2>/dev/null | head -3); do
  echo "### $f"
  grep -nE 'on:|workflow_dispatch|inputs:|confirm|ref|needs:|if:|environment:|- name:' "$f" | head -40
done
echo "--- CI workflow triggers ---"
for f in $(find .github -name 'ci*y*ml' 2>/dev/null | head -2); do echo "### $f"; grep -nE 'on:|branches:|jobs:|runs-on:' "$f" | head -20; done
```

---

## Step 5 — INC-001 regression checks (the platform's own incident)

**Expect:** migration `0024` present, and both identity helpers defined as `SECURITY DEFINER` with `SET search_path = public`. These were the objects a previous hypothesis blamed; the vault records that the hypothesis was rejected, which makes the definitions worth keeping under audit.

```bash
echo "--- migration 0024 present? ---"
find . -type f -name '0024*' -not -path './node_modules/*' 2>/dev/null | head -5
echo "--- is_admin / is_trainer definitions ---"
grep -rn "is_admin\|is_trainer" --include='*.sql' . 2>/dev/null | grep -i "create or replace function\|create function" | head -10
grep -rn "SECURITY DEFINER" --include='*.sql' . 2>/dev/null | head -15
grep -rn "search_path" --include='*.sql' . 2>/dev/null | head -15
```

---

## Step 6 — Organisation dimension (handoff O1, tracker O-rows)

**Expect:** per the tracker, the organisation schema is **NOT STARTED**. If organisation tables already exist, the tracker is wrong and that is the finding.

```bash
grep -rniE "create table[^;]*\b(org|organi[sz]ation)" --include='*.sql' . 2>/dev/null | head -20
grep -rniE "\borgs?\b|\borganisation|\borganization" --include='*.sql' . 2>/dev/null | head -20
echo "--- roster / membership / claim ---"
grep -rniE "roster|membership|invite|claim" --include='*.sql' . 2>/dev/null | head -20
```

---

## Step 7 — Programme dimension (tracker I-04) — the FDE dependency

**Expect:** the vault's completion tracker records `I-04 programmes content packs and per-programme entitlements` as **NOT STARTED**, and the FDE Blueprint records that `enrollments.program` has no `fde` value. This step establishes the actual shape, because it determines whether FDE can be configuration or must be a migration.

```bash
echo "--- enum values containing program ---"
grep -rniE "type .*program|program.*enum|create type" --include='*.sql' . 2>/dev/null | grep -i program | head -15
echo "--- program / programme columns and tables ---"
grep -rniE "\bprogramme?s?\b" --include='*.sql' . 2>/dev/null | head -25
echo "--- any fde mention anywhere ---"
out=$(grep -rniE "\bfde\b" . --include='*.sql' --include='*.ts' --include='*.md' --include='*.json' 2>/dev/null | grep -v node_modules | head -10); echo "${out:-"NOT FOUND — no FDE reference in this repo"}"
echo "--- entitlements / tier ---"
grep -rniE "entitlement|\btier\b" --include='*.sql' . 2>/dev/null | head -20
```

---

## Step 8 — Seeds and demo data (handoff T1)

```bash
find . -path ./node_modules -prune -o -type d -iname 'seed*' -print 2>/dev/null | head -10
find . -path ./node_modules -prune -o -type f -iname '*seed*' -print 2>/dev/null | head -20
find . -path ./node_modules -prune -o -type f -iname '*.sql' -print 2>/dev/null | xargs grep -ln "insert into" 2>/dev/null | head -10
```

---

## Step 9 — Read-only database role (tracker B-35)

**Expect:** the tracker records `quintuple_command_ro` as loginless with 0 grants, and "spec section 10 wiring 0 of 2". Report what the repository shows.

```bash
grep -rn "quintuple_command_ro\|command_ro\|read_only\|readonly" --include='*.sql' . 2>/dev/null | head -15
grep -rniE "grant .* to " --include='*.sql' . 2>/dev/null | head -20
```

---

## Step 10 — Tooling and scripts

```bash
ls -1 package.json supabase/config.toml 2>/dev/null
node -e "const s=require('./package.json').scripts||{};for(const k in s) console.log(k+' :: '+s[k])" 2>&1 | head -30
find . -maxdepth 2 -name '*.sh' -not -path './node_modules/*' 2>/dev/null | head -15
echo "--- supabase CLI pinning ---"
grep -nE "supabase|version" package.json 2>/dev/null | head -10
```

---

## Step 11 — Boundaries of this audit

```bash
echo "--- anything that touches production ---"
grep -rlnE "supabase\.co|db\.push|apply_migration|service_role" . --include='*.sh' --include='*.yml' --include='*.yaml' --include='*.ts' 2>/dev/null | grep -v node_modules | head -15
echo "--- .env files (names only) ---"
ls -1a | grep -E '^\.env' || echo "no .env files at root"
```

**This step lists files that could reach production. Do not run any of them.**

---

## Step 12 — Evidence bundle

```
=== BUNDLE AUDIT-PL-001 ===
1  ENVIRONMENT     <date -u> · <whoami> · <machine label>
2  BASE            branch=< > head=<40-char SHA> dirty=<yes/no + count>
3  TOOLCHAIN       node=<v> supabase CLI=<v|ABSENT> psql=<v|ABSENT>
4  INVENTORY       migrations dir=<path|none> migration files=<n> highest prefix=<NNNN> unique prefixes=<n> duplicates=<list|none>
5  CLAIMS          B-01 gate / migration 0024 / org dimension / programme dimension / B-35 role — each stated matched or not against its tracker row
6  GAPS            migrations the tracker implies but the tree lacks; org tables absent; programme dimension absent; read-only role absent
7  DEPLOY GATE     workflow=<path|ABSENT> confirm=DEPLOY=<y|n> ref==main=<y|n> ci-gated=<y|n> environment reviewer=<y|n>
8  INC-001         0024 present=<y|n> is_admin DEFINER=<y|n> is_trainer DEFINER=<y|n> search_path set=<y|n>
9  ORG DIMENSION   org tables=<n> roster/membership=<y|n> claim=<y|n>
10 PROGRAMME       program enum=<values|none> programme table=<y|n> fde reference=<y|n> entitlements=<y|n>
11 SEEDS           seed files=<n> insert-into files=<n>
12 ABSENCE         FDE reference result: <"NOT FOUND — no FDE reference" | what was found>
13 DEVIATIONS      <anything found that this packet did not ask for>
14 NOT EXAMINED    database state; whether migrations are applied; production schema; CI run results
15 CONTRADICTIONS  <where the repo disagrees with the packet's Expect lines>
=== END BUNDLE AUDIT-PL-001 ===
```

**Do not include:** any connection string, service-role key, database password or project reference that functions as a credential.

---

## What the vault does with this

The migration head sets the base for every later packet. The programme dimension (§7) decides whether FDE enablement is configuration or migration — the single decision that gets expensive if deferred. The deploy gate (§4) decides whether later packets can prove that anything reached production.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Twelve read-only steps: identity, repository shape, migration head with duplicate-prefix detection, the deploy gate's actual conditions, the INC-001 regression objects, the organisation dimension the tracker calls not started, the programme dimension that governs FDE enablement, seeds, the read-only database role, tooling, and a boundary step listing any file that could reach production without running it. | masterpod (Strategy & Capital) |
