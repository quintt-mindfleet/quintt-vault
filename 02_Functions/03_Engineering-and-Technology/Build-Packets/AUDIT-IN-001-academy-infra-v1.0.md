---
title: "AUDIT-IN-001 — academy-infra read-only audit"
type: audit
packet_type: audit
packet_id: AUDIT-IN-001
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-infra
changes_repository: false
estimated_minutes: 20
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-IN-001-academy-infra-v1.0.md"
tags: [build-packet, audit, read-only, academy-infra, deploy]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[BUILD-IN-001-academy-infra-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-IN-001 — academy-infra read-only audit

> **This packet changes nothing — it is READ-ONLY (Rule 1).** No deploy, no secret set, no stack up, no config apply. It reads files and prints what they say. Run every command from the repository root.
>
> **The repository's job** is the deployment substrate: Fly applications, the LiteLLM gateway, database roles, backups, alerting and the smoke harness. This audit establishes what the deploy configuration actually declares, because almost every "DONE" in the tracker is proven by something that lives here.

## RULES — read before running anything

1. **READ-ONLY.** Create, modify, move or delete no file. **Never run `fly deploy`, `fly secrets set`, `fly apps create`, `fly pg ...`, `docker compose up`, `supabase db push`, `terraform apply` or anything that mutates remote state.** Read commands only. `fly` and `docker` are used here **for local inspection only** (`fly config validate`, `fly apps list` are permitted; deploys are not).
2. **NO SECRETS.** Never print the value of a secret, secret name list is acceptable, `.env` values are not. Never print a full `DATABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `LITELLM_MASTER_KEY` or AWS credential. Redact any token that appears in a URL.
3. **VERBATIM OUTPUT.** For each step, print a heading `=== STEP n ===` then the raw output. Do not summarise or tidy.
4. **NO FIXES.** If a command fails — including because the toolchain is not installed — paste the error and continue. A missing CLI is itself a finding.
5. **RESPECT THE BOUNDS.** Do not remove a `| head -N`.
6. **STAY IN THIS REPOSITORY.** Do not read `~/.fly`, `~/.aws`, `~/.docker/config.json`, or sibling repositories.

---

## Step 1 — Identity

```bash
pwd
git rev-parse --show-toplevel
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain=v1 | head -40
git log -15 --format='%H|%ad|%an|%s' --date=iso-strict
git remote -v | sed -E 's#//[^@/]*@#//***REDACTED***@#'
```

**Expect:** a recent commit. The vault records infra activity around the 11–15 October deploys.

---

## Step 2 — Repository shape and toolchain

```bash
ls -1a | head -40
echo "--- dirs ---"
find . -maxdepth 2 -type d -not -path './.git*' -not -path './node_modules*' | head -40
echo "--- CLIs present? (names only) ---"
for c in flyctl fly docker terraform supabase k6 psql newman jq; do printf '%-10s ' "$c"; command -v "$c" >/dev/null 2>&1 && echo present || echo ABSENT; done
echo "--- versions ---"
docker --version 2>&1 | head -1
fly version 2>&1 | head -3
k6 version 2>&1 | head -2
```

---

## Step 3 — Applications declared (fly.toml census)

**Expect:** four applications — api, frontend, tutor, platform. Report exactly what is declared.

```bash
echo "--- fly config files ---"
find . -maxdepth 3 -name 'fly*.toml' 2>/dev/null | head -20
echo "--- per file: app, region, internal port, health check, image ---"
for f in $(find . -maxdepth 3 -name 'fly*.toml' 2>/dev/null | head -10); do
  echo "### $f"
  grep -nE '^\s*(app|primary_region|kill_signal|kill_timeout)|^\s*internal_port|^\s*\[\[http_service|^\s*\[\[services|^\s*\[env\]|^\s*\[build\]|^\s*\[deploy\]|^\s*dockerfile|^\s*min_machines_running|^\s*auto_stop|^\s*force_https' "$f" | head -25
done
```

---

## Step 4 — Health checks (tracker B-05 / B-05b / B-15)

**Expect:** the platform's own doctrine is that deploys stamp a commit SHA and the smoke suite asserts `/health` returns it. The tracker records that **the frontend carries no stamp** and that the API stamp is a hand-typed `--build-arg`. Report the declarations; they are what a later packet will have to change.

```bash
FLY=$(find . -maxdepth 3 -name 'fly*.toml' 2>/dev/null); if [ -n "$FLY" ]; then grep -nE "health|/health|grace_period|interval|timeout|checks" $FLY 2>/dev/null | head -30; else echo "NO fly.toml FOUND"; fi
echo "--- GIT_SHA build args and stamps ---"
grep -rn "GIT_SHA" . --include='*.toml' --include='*.sh' --include='*.yml' --include='*.yaml' --include='Dockerfile*' 2>/dev/null | head -20
```

---

## Step 5 — LiteLLM gateway (handoff A3, ADR-P-001)

**Expect:** `deploy/litellm/config.yaml` names the model catalogue. The tracker records a hard-coded fallback default that handoff A3 removes and a requirement that `LITELLM_DEFAULT_MODEL` be mandatory at boot. Report the catalogue and the routing, and report **whether the config contains any literal key**.

```bash
find . -path ./node_modules -prune -o -name 'config.yaml' -print 2>/dev/null | head -10
f=$(find . -path ./node_modules -prune -o -name 'config.yaml' -path '*litellm*' -print 2>/dev/null | head -1); echo "litellm config: ${f:-NOT FOUND}"
[ -n "$f" ] && grep -nE '^\s*(model_list|model_name|litellm_params|model|api_base|api_key|master_key|routing|fallbacks|retries|timeout|num_retries|router_settings)' "$f" | head -40
[ -n "$f" ] && echo "--- key-shaped literals (count only, values never printed) ---" && grep -cE 'api_key:\s*["'\'']?[^"'\''[:space:]]' "$f" 2>/dev/null
echo "--- model catalogue as named in the handoff ---"
grep -rnoE "glm-5|gpt-oss-20b|claude-[a-z0-9.-]+|titan[a-z0-9.:-]*|llama[a-z0-9.:-]*" . --include='*.yaml' --include='*.yml' --include='*.toml' 2>/dev/null | grep -v node_modules | sort -u | head -20
echo "--- region strings ---"
grep -rnoE "ap-south-[12]|us-east-[12]|eu-[a-z]+-[0-9]" . --include='*.yaml' --include='*.yml' --include='*.toml' --include='*.sh' 2>/dev/null | grep -v node_modules | sort -u | head -10
```

---

## Step 6 — Database roles (tracker B-34, B-35, F-09)

**Expect:** `metabase_ro` is to be retired after an `F-09` dump, and `quintuple_command_ro` is deferred under Model A. Both are role definitions; this step establishes whether the repository is still the place they are defined, or whether they exist only in the live database — because if only in the live database, **no packet can change them safely and a migration is missing**.

```bash
grep -rniE "metabase_ro|quintuple_command_ro|create role|alter role|nologin|noinherit" . --include='*.sql' --include='*.sh' --include='*.md' 2>/dev/null | grep -v node_modules | head -25
echo "--- F-09 dump procedure ---"
grep -rniE "F-09|pg_dump|backup" . --include='*.sh' --include='*.md' 2>/dev/null | grep -v node_modules | head -20
```

---

## Step 7 — Backup and restore drill (tracker F-03)

**Expect:** **NOT STARTED**, and dependent on a paid plan for managed backups. Report what the repository provides for logical dumps, because that is the stopgap the tracker names.

```bash
grep -rniE "backup|restore|pg_dump|pg_restore|snapshot" . --include='*.sh' --include='*.yml' --include='*.yaml' --include='*.md' 2>/dev/null | grep -v node_modules | head -25
find . -maxdepth 3 -iname '*backup*' -o -maxdepth 3 -iname '*restore*' 2>/dev/null | grep -v node_modules | head -10
```

---

## Step 8 — Alerting (tracker F-04)

**Expect:** **NOT STARTED** — health checks exist, alerting to a phone does not. Report every alerting hook, or its absence.

```bash
out=$(grep -rniE "alert|pagerduty|slack|webhook|telegram|sentry|uptime|healthchecks\.io" . --include='*.yml' --include='*.yaml' --include='*.sh' --include='*.md' --include='*.toml' 2>/dev/null | grep -v node_modules | head -25); echo "${out:-"NO ALERTING REFERENCES FOUND"}"
```

---

## Step 9 — DNS, mail and deliverability (tracker F-06)

**Expect:** Supabase custom SMTP via Resend is on with sender `noreply@quintt.co.in`; **SPF and DKIM state was never recorded**. That is exactly what this step is for. Report DNS records if and only if they are committed as code; do not query DNS.

```bash
out=$(grep -rniE "spf|dkim|dmarc|resend|smtp|quintt\.co\.in|noreply@" . --include='*.md' --include='*.yml' --include='*.yaml' --include='*.sh' --include='*.toml' 2>/dev/null | grep -v node_modules | head -25); echo "${out:-"NO SPF/DKIM/SMTP REFERENCES FOUND"}"
find . -maxdepth 3 -iname '*dns*' -o -maxdepth 3 -iname '*domain*' 2>/dev/null | grep -v node_modules | head -10
```

---

## Step 10 — The smoke harness (the proof backbone)

**Expect:** a hosted smoke suite that asserts `/health` returns an expected SHA, and a default `EXPECT_API_SHA` that the tracker records as **stale (`4826c9c`)**. Also the second manual artefact: `ap-probe.cjs`, which the tracker records as existing only on one machine.

```bash
find . -path ./node_modules -prune -o -type f \( -iname '*smoke*' -o -iname '*probe*' -o -iname '*newman*' \) -print 2>/dev/null | head -25
echo "--- EXPECT_API_SHA and stale default ---"
grep -rn "EXPECT_API_SHA\|EXPECT_.*SHA" . 2>/dev/null | grep -v node_modules | head -15
grep -rnoE "4826c9c[a-z0-9]*|[0-9a-f]{40}" . --include='*.sh' --include='*.cjs' --include='*.js' --include='*.ts' --include='*.yml' 2>/dev/null | grep -v node_modules | head -15
echo "--- postman collections ---"
find . -path ./node_modules -prune -o -name '*.postman_collection.json' -print 2>/dev/null | head -10
```

---

## Step 11 — Load test (tracker F-02, F-01)

**Expect:** **NOT STARTED**, with the stated reason being a corrected k6 reading. Report whether any k6 script exists and what it measures.

```bash
find . -path ./node_modules -prune -o -iname '*k6*' -print -o -iname '*load*' -print 2>/dev/null | grep -v node_modules | head -20
out=$(grep -rniE "k6|vus|ramping|thresholds" . --include='*.js' --include='*.ts' --include='*.md' --include='*.sh' 2>/dev/null | grep -v node_modules | head -20); echo "${out:-"NO K6 SCRIPTS FOUND"}"
```

---

## Step 12 — Deploy pipeline and CI

```bash
ls -1a .github/workflows 2>/dev/null || echo "NO .github/workflows"
find .github -name '*.y*ml' 2>/dev/null | head -10
for f in $(find .github -name '*.y*ml' 2>/dev/null | head -4); do
  echo "### $f"
  grep -nE 'on:|branches:|workflow_dispatch|jobs:|needs:|environment:|secrets\.|flyctl|deploy' "$f" | head -30
done
```

**Expect:** if deploys run from this repository, the gate's conditions are visible here. Report any `secrets.` name — names only, never values.

---

## Step 13 — Metabase leftovers (tracker B-38, B-34)

**Expect:** a `deploy/metabase` directory whose README claims an application that does not exist. This is the cheapest possible check of whether the tracker's descriptions still match the tree.

```bash
ls -1a deploy 2>/dev/null | head -20
echo "--- metabase ---"
find . -path ./node_modules -prune -o -ipath '*metabase*' -print 2>/dev/null | head -15
d=$(find . -maxdepth 3 -type d -ipath '*metabase*' 2>/dev/null | head -1); [ -n "$d" ] && { echo "### $d/README.md"; sed -n '1,40p' "$d/README.md" 2>/dev/null; } || echo "NO METABASE DIRECTORY"
```

---

## Step 14 — Boundaries of this audit

```bash
echo "--- files that could mutate remote state if run ---"
grep -rlnE "fly deploy|fly secrets|docker push|terraform apply|supabase db push|pg_restore" . --include='*.sh' --include='*.yml' --include='*.yaml' --include='*.md' 2>/dev/null | grep -v node_modules | head -15
echo "--- .env files at root (names only) ---"
ls -1a | grep -E '^\.env' || echo "no .env files at root"
```

**Do not run anything listed in the first block.** This packet is a reading exercise; the deploy sequences it describes are executed later, one at a time, from a different packet.

---

## Step 15 — Evidence bundle

```
=== BUNDLE AUDIT-IN-001 ===
1  ENVIRONMENT     <date -u> · <whoami> · <machine label>
2  BASE            branch=< > head=<40-char SHA> dirty=<yes/no + count>
3  TOOLCHAIN       flyctl=<v|ABSENT> docker=<v|ABSENT> terraform=<v|ABSENT> supabase=<v|ABSENT> k6=<v|ABSENT> newman=<v|ABSENT>
4  INVENTORY       top-level dirs=<n> deploy dirs=<list> shell scripts=<n> workflows=<n>
5  CLAIMS          B-15 stamp / F-03 backup / F-04 alerting / F-06 DKIM / F-02 k6 / B-34-B-35 roles — each against its tracker row
6  GAPS            absent scripts, absent gates, declarations the tracker assumes exist
7  APPS            fly configs=<n> apps=<list> regions=<list> internal_ports=<list>
8  HEALTH          /health declared=<per app> GIT_SHA stamp=<apps> stamp hand-typed=<y|n unspecified> frontend stamped=<y|n>
9  LITELLM         config=<path|ABSENT> models=<list> in-region=<y|n|unstated> literal key present=<count>
10 DB ROLES        metabase_ro in repo=<y|n> quintuple_command_ro in repo=<y|n> SQL-only roles=<list>
11 BACKUP          dump script=<path|ABSENT> restore step=<path|ABSENT> drill evidence=<y|n>
12 ALERTING        hooks=<list|NONE>
13 MAIL/DNS        SPF=<record|ABSENT IN REPO> DKIM=<record|ABSENT IN REPO> DMARC=<record|ABSENT IN REPO> sender=<value>
14 SMOKE           harness=<path|ABSENT> EXPECT_API_SHA default=<sha|unset> stale=<y|n> probe scripts committed=<list>
15 LOAD            k6 scripts=<n|NONE>
16 CI/DEPLOY       workflows=<n> deploy gate present=<y|n> secret names referenced=<names only>
17 METABASE        directory=<path|ABSENT> README references non-existent app=<y|n|n/a>
18 ABSENCE         alerting, k6, backup and metabase results: <as printed>
19 DEVIATIONS      <anything found that this packet did not ask for>
20 NOT EXAMINED    live Fly machines and their versions; DNS as resolved; actual backups; running deploys or load tests
21 CONTRADICTIONS  <where the repo disagrees with the packet's Expect lines>
=== END BUNDLE AUDIT-IN-001 ===
```

**Do not include:** any secret value, any full connection string, any `fly` token, any AWS credential, any value pasted from `fly secrets list`.

---

## What the vault does with this

This repository is the place where "done" becomes provable, which is why its audit matters more than its size suggests. The health-check stamp (§5) and the smoke harness (§10) are the only mechanisms that can prove a later packet reached production — if they are broken, every subsequent DONE rests on assertion. The absence results (§9, §12, §14, §15) are expected to confirm four tracker rows as genuinely not started, which is a useful thing to know before planning the infra work around them.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Fifteen read-only steps: identity, toolchain presence, the Fly application census, health checks and SHA stamping, the LiteLLM catalogue and region, database roles including the two the tracker wants retired, backup and alerting absence checks, mail deliverability, the smoke harness and its stale expected SHA, k6, deploy workflows, and the Metabase leftovers. Deploy commands are named so they can be avoided, never so they can be run. | masterpod (Strategy & Capital) |
