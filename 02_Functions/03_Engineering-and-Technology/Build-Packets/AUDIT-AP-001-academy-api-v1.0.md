---
title: "AUDIT-AP-001 — academy-api read-only audit"
type: audit
packet_type: audit
packet_id: AUDIT-AP-001
status: living
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-api
changes_repository: false
estimated_minutes: 20
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-AP-001-academy-api-v1.0.md"
tags: [build-packet, audit, read-only, academy-api]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[BUILD-AP-001-academy-api-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-AP-001 — academy-api read-only audit

> **This packet changes nothing — it is READ-ONLY (Rule 1).** It reads the repository and prints what it finds. Run every command from the repository root.

## RULES — read before running anything

1. **READ-ONLY.** Create, modify, move or delete no file. No commit, push, install, migrate, deploy, restart or configuration change. If a step appears to need a write, stop and report the step number.
2. **NO SECRETS.** Never print the value of an environment variable, token, key, password or connection string. Names only. Redact anything that looks like a credential.
3. **VERBATIM OUTPUT.** For each step, print a heading `=== STEP n ===` then the raw output. Do not summarise, reformat or tidy. No commentary between the heading and the output.
4. **NO FIXES.** If a command fails, paste the error and continue. Do not repair anything, even if the fix is obvious.
5. **RESPECT THE BOUNDS.** Do not remove a `| head -N`.
6. **STAY IN THIS REPOSITORY.** Do not read `~/.ssh`, `~/.aws`, `.env` values, or sibling repositories.

**If a step's actual result differs from its Expect line, run it anyway and paste what happened.** The difference is the finding.

---

## Step 1 — Identity

**Expect:** a branch name, a 40-character SHA, and a clean or explicitly listed dirty state.

```bash
pwd
git rev-parse --show-toplevel
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain=v1 | head -40
git log -10 --format='%H|%ad|%an|%s' --date=iso-strict
git remote -v | sed -E 's#//[^@/]*@#//***REDACTED***@#'
```

---

## Step 2 — Toolchain and scripts

**Expect:** Node version, package manager and lockfile, and a script list.

```bash
node -v 2>&1; echo "---"; (pnpm -v || npm -v) 2>&1
ls -1 package.json pnpm-lock.yaml package-lock.json yarn.lock pnpm-workspace.yaml 2>&1
sed -n '/"engines"/,/}/p' package.json 2>/dev/null | head -12
grep -E '"(packageManager|node)"' package.json 2>/dev/null | head -5
node -e "const p=require('./package.json');console.log(Object.keys(p.scripts||{}).sort().join('\n'))" 2>&1 | head -40
node -e "const p=require('./package.json');console.log(Object.keys({...p.dependencies,...p.devDependencies}).sort().join(' '))" 2>&1 | head -5
```

---

## Step 3 — Endpoint inventory

**Expect:** a list of route registrations and a count.

```bash
echo "route files:"; grep -rlE "\.(get|post|put|patch|delete)\(" src 2>/dev/null | head -40
echo "--- routes ---"
grep -rhoE "\.(get|post|put|patch|delete)\(\s*'[^']+'" src 2>/dev/null | sed -E "s/.*'([^']+)'/\1/" | sort -u | head -120
echo "--- count ---"
grep -rhoE "\.(get|post|put|patch|delete)\(\s*'[^']+'" src 2>/dev/null | sed -E "s/.*'([^']+)'/\1/" | sort -u | wc -l
```

---

## Step 4 — OpenAPI contract state

**Expect:** either an OpenAPI file with a path count, or no file. ADR-P-006 makes the contract the cross-repository interface, so its existence matters more than its contents here.

```bash
find . -path ./node_modules -prune -o \( -iname 'openapi*' -o -iname 'swagger*' \) -print 2>/dev/null | head -10
f=$(find . -path ./node_modules -prune -o -iname 'openapi*.y*ml' -print 2>/dev/null | head -1)
[ -n "$f" ] && { echo "file: $f"; grep -cE '^\s{2,4}/[a-zA-Z]' "$f"; grep -E '^\s*(info|version)' -A2 "$f" | head -8; } || echo "NO OPENAPI FILE FOUND"
```

---

## Step 5 — Tracked claims under test

Each of these corresponds to a row in the completion tracker. Run all of them; a missing result is itself a finding.

**5a — B-12: the `/formative` route should be GONE. Expect: no route match.** This is the packet's required absence check.

```bash
echo "EXPECT: nothing below except the NOT FOUND line"
grep -rnE "'/(v1/)?formative" src 2>/dev/null | head -10 || true
out=$(grep -rnE "/formative" src 2>/dev/null | head -10); echo "${out:-"NOT FOUND — absence confirmed"}"
```

**5b — A1/B-02: coupon rejection and 50% cap.**

```bash
grep -rn "COUPON_NOT_APPLICABLE" src 2>/dev/null | head -8
grep -rn "COUPON_MAX_PERCENT\|maxPercent\|0\.5\b" src 2>/dev/null | head -12
```

**5c — A4: rate limiting.**

```bash
grep -rniE "rate.?limit|ratelimit" src 2>/dev/null | head -15
```

**5d — A2/B-03: tutor fails closed (503).**

```bash
grep -rnE "503|SERVICE_UNAVAILABLE|fail.?closed" src 2>/dev/null | head -15
```

**5e — A7/B-04: the client cannot set completion, score or mastery.**

```bash
grep -rnE "CLIENT_COMPLETION_MODE|CERT_AUTO_ISSUE" src 2>/dev/null | head -10
grep -rniE "completed|mastery_state|score" src/routes 2>/dev/null | grep -iE "body|req\.|payload" | head -12
```

**5f — D2/B-05b: `/health` reports a commit SHA.**

```bash
grep -rn "GIT_SHA" . --include='*.ts' --include='*.js' --include='Dockerfile' 2>/dev/null | head -10
grep -rln "/health" src 2>/dev/null | head -5
f=$(grep -rln "/health" src 2>/dev/null | head -1); [ -n "$f" ] && sed -n '1,60p' "$f"
```

**5g — C7: escalation queue endpoints.**

```bash
grep -rn "escalations" src 2>/dev/null | head -20
```

**5h — Assessment: mastery gate and viva.**

```bash
grep -rniE "mastery|viva|capstone|rubric" src 2>/dev/null | head -25
grep -rn "ai_use_disclosure" src 2>/dev/null | head -8
grep -rnE "0\.95|95" src 2>/dev/null | grep -i mastery | head -8
```

**5i — B-51: the claim endpoint exists.**

```bash
grep -rn "orgs/claim\|/claim" src 2>/dev/null | head -10
```

---

## Step 6 — Environment variable names only

**Expect:** names, never values. This is used to compare against the infra packet.

```bash
grep -rhoE "process\.env\.[A-Z0-9_]+" src 2>/dev/null | sed 's/process\.env\.//' | sort -u | head -60
echo "--- .env files present (names only, no contents) ---"
ls -1a | grep -E '^\.env' || echo "no .env files at root"
git check-ignore -v .env 2>/dev/null || echo ".env is NOT ignored (or not present)"
```

---

## Step 7 — Test inventory (do not run the suite)

**Expect:** test file count and runner. The suite is not run: it needs a database and the tracker records parallel-mode flakiness (B-44). Running it belongs to a build packet, not an audit.

```bash
grep -rlnE "describe\(|it\(|test\(" --include='*.test.ts' --include='*.spec.ts' . 2>/dev/null | grep -v node_modules | wc -l
grep -rlnE "describe\(|it\(|test\(" --include='*.test.ts' --include='*.spec.ts' . 2>/dev/null | grep -v node_modules | head -40
echo "--- runner config ---"
ls -1 jest.config* vitest.config* .mocharc* 2>/dev/null || echo "no runner config at root"
echo "--- scripts that touch tests ---"
node -e "const s=require('./package.json').scripts||{};for(const k in s) if(/test|spec/.test(k)) console.log(k+' :: '+s[k])" 2>&1 | head -15
```

---

## Step 8 — Known script defects (B-16)

**Expect:** the newman script's handling of paths and reporters.

```bash
[ -f scripts/run-newman.ts ] && sed -n '1,80p' scripts/run-newman.ts || echo "scripts/run-newman.ts ABSENT"
```

---

## Step 9 — Boundaries of this audit

```bash
echo "Root entries:"; ls -1a | head -30
echo "--- src tree, two levels ---"; find src -maxdepth 2 -type d 2>/dev/null | head -40
echo "--- migrations in this repo (expected: none) ---"; find . -path ./node_modules -prune -o -type d -name 'migrations' -print 2>/dev/null | head -5
```

---

## Step 10 — Evidence bundle

Fill this from output already printed above. Do not add values you did not see.

```
=== BUNDLE AUDIT-AP-001 ===
1  ENVIRONMENT    <date -u> · <whoami> · <hostname or machine label>
2  BASE           branch=< > head=<40-char SHA> dirty=<yes/no + count> remote=<redacted URL>
3  TOOLCHAIN      node=<v> pm=<pnpm|npm>@<v> lockfile=<name|none> engines=<present|absent>
4  INVENTORY      route files=<n> unique routes=<n> openapi=<path|none> test files=<n>
5  CLAIMS         5a /formative present=<yes|no>  5b coupon 422=<yes|no>  5c rate limit=<yes|no>
                  5d tutor 503=<yes|no>  5e completion guards=<yes|no>  5f /health SHA=<yes|no>
                  5g escalations=<n endpoints>  5h mastery/viva=<yes|no>  5i claim=<yes|no>
6  GAPS           <which of 5a-5i produced nothing>
7  DEVIATIONS     <anything found that this packet did not ask for>
8  ABSENCE        5a result: <"NOT FOUND — absence confirmed" | what was actually found>
9  NOT EXAMINED   test execution; database state; deployed runtime; git history before HEAD~10
10 CONTRADICTIONS <where the repo disagrees with the packet's Expect lines>
=== END BUNDLE AUDIT-AP-001 ===
```

**Do not include:** any token, key, password, connection string, `.env` value, or full git remote URL.

---

## What the vault does with this

The vault compares the bundle against `academy-platform-completion-tracker.md` and `BUILD-AP-001-academy-api-v1.0.md` and marks each of the nine claims `VERIFIED` or `UNCONFIRMED`, citing this packet. Nothing in the tracker moves to `DONE` on the strength of a summary.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Ten read-only steps: identity, toolchain, endpoint inventory, OpenAPI state, nine tracked claims under test (including B-12 as the required absence check), environment variable names only, test inventory without execution, the B-16 script defect, and explicit boundaries. Ten-part evidence bundle. | masterpod (Strategy & Capital) |
