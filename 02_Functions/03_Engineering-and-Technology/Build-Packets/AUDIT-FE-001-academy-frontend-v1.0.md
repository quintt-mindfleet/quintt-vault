---
title: "AUDIT-FE-001 — academy-frontend read-only audit"
type: audit
packet_type: audit
packet_id: AUDIT-FE-001
status: living
version: v1.1
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-frontend
changes_repository: false
estimated_minutes: 20
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-FE-001-academy-frontend-v1.0.md"
tags: [build-packet, audit, read-only, academy-frontend, design]
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[BUILD-FE-001-academy-frontend-v1.0]]"
  - "[[Design-System]]"
  - "[[academy-platform-completion-tracker]]"
---

# AUDIT-FE-001 — academy-frontend read-only audit

> **This packet changes nothing — it is READ-ONLY (Rule 1).** It reads the repository and prints what it finds. Run every command from the repository root.
>
> **This audit has one question above all others:** has the design that exists in the vault (`Design-System.md` v0.3, and 646 lines of Phase-2 design instructions) actually been built in this repository? Step 5 answers it mechanically by counting the design tokens the system defines.

## RULES — read before running anything

1. **READ-ONLY.** Create, modify, move or delete no file. No commit, push, install, build, deploy or configuration change. If a step appears to need a write, stop and report the step number.
2. **NO SECRETS.** Never print the value of an environment variable, token or key. Names only. Redact anything that looks like a credential.
3. **VERBATIM OUTPUT.** For each step, print a heading `=== STEP n ===` then the raw output. Do not summarise or tidy. No commentary inside the output.
4. **NO FIXES.** If a command fails, paste the error and continue. Do not repair anything.
5. **RESPECT THE BOUNDS.** Do not remove a `| head -N`.
6. **STAY IN THIS REPOSITORY.** Do not read `~/.ssh`, `~/.aws`, `.env` values, or sibling repositories.

---

## Step 1 — Identity

**Expect:** branch, 40-character SHA, dirty state.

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

## Step 2 — Toolchain and CI presence

**Expect:** Node and pnpm versions, and — per tracker row B-13 — **no CI workflow and no lint script**. If CI exists, that row is wrong and the packet wants to know.

```bash
node -v 2>&1; echo "---"; (pnpm -v || npm -v) 2>&1
ls -1 package.json pnpm-lock.yaml package-lock.json 2>&1
grep -E '"(packageManager|node)"' package.json 2>/dev/null | head -5
echo "--- scripts ---"
node -e "const s=require('./package.json').scripts||{};console.log(Object.keys(s).sort().join('\n'))" 2>&1 | head -40
echo "--- lint/test script values ---"
node -e "const s=require('./package.json').scripts||{};for(const k in s) if(/lint|test|typecheck|build/.test(k)) console.log(k+' :: '+s[k])" 2>&1 | head -20
echo "--- CI ---"
ls -1a .github/workflows 2>/dev/null || echo "NO .github/workflows DIRECTORY"
find .github -name '*.y*ml' 2>/dev/null | head -10
echo "--- pnpm build-dependencies setting (B-14) ---"
grep -n 'onlyBuiltDependencies' package.json pnpm-workspace.yaml 2>/dev/null || echo "NOT FOUND"
```

---

## Step 3 — Route and page inventory

**Expect:** a list of pages and a count. The shape (app router vs pages router) matters for estimating redesign work.

```bash
echo "router type:"
ls -d app src/app pages src/pages 2>/dev/null || echo "none of the usual roots found"
echo "--- page files ---"
find app src/app pages src/pages -name 'page.tsx' -o -name 'page.ts' -o -name 'index.tsx' 2>/dev/null | grep -v node_modules | head -80
echo "--- count ---"
find app src/app pages src/pages \( -name 'page.tsx' -o -name 'page.ts' -o -name 'index.tsx' \) 2>/dev/null | grep -v node_modules | wc -l
echo "--- layouts ---"
find app src/app -name 'layout.tsx' 2>/dev/null | head -20
```

---

## Step 4 — Component inventory

**Expect:** a component directory with a count, and whether a component library or design-system package is used.

```bash
find . -path ./node_modules -prune -o -type d \( -name components -o -name ui -o -name primitives \) -print 2>/dev/null | head -10
echo "--- component files ---"
find . -path ./node_modules -prune -o -type f -name '*.tsx' -print 2>/dev/null | grep -iE 'components?|ui/' | head -60
echo "--- count ---"
find . -path ./node_modules -prune -o -type f -name '*.tsx' -print 2>/dev/null | grep -iE 'components?|ui/' | wc -l
echo "--- styling approach ---"
ls -1 tailwind.config.* postcss.config.* 2>/dev/null || echo "no tailwind config"
grep -E '"(tailwindcss|styled-components|@emotion/react|sass|class-variance-authority|shadcn|radix-ui)' package.json 2>/dev/null | head -10
```

---

## Step 5 — **Was the design system built?** (the decisive check)

The vault's `Design-System.md` v0.3 names **32 tokens** (`--accent` through `--tutor-tint`, counted from the document itself, not from memory). This step counts how many of those exact names exist anywhere in the repository. A low count means the design exists on paper and not in the product.

**Expect:** the count is the finding. Report it as printed; do not interpret.

```bash
echo "=== token occurrences (name : count) ==="
for t in accent accent-hover accent-tint ease err err-tint ink ink-faint ink-soft line line-soft mono paper r-lg r-md r-pill r-sm sans shadow success success-tint surface surface-2 t-2xl t-base t-lg t-num t-sm t-xl t-xs tutor tutor-tint; do
  n=$(grep -rhoE --include='*.css' --include='*.scss' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.json' -- "--$t([^a-z0-9-]|$)" . 2>/dev/null | grep -v node_modules | wc -l | tr -d ' ')
  echo "--$t : $n"
done
echo "=== tokens found in total (unique) ==="
grep -rhoE -- '--[a-z0-9-]{3,}' . --include='*.css' --include='*.scss' 2>/dev/null | grep -v node_modules | sort -u | head -60
echo "=== where tokens are defined ==="
grep -rlE -- '--(ink|accent|surface|mono)\b' . --include='*.css' --include='*.scss' 2>/dev/null | grep -v node_modules | head -15
```

---

## Step 6 — Governance-first UI features (Design-System §5)

Each of these is named as mandatory in `Design-System.md` §5, which lists eight. Report presence, not quality. The eight are: citations traceable · abstention styled not shown as error · audit microline · mono for governed facts · consent-led onboarding · observability handed off to Grafana · gold credential gates · verifiable credential.

```bash
echo "1 citations/traceability:"
grep -rniE "citation|source_path|chapter_id" --include='*.tsx' --include='*.ts' . 2>/dev/null | grep -v node_modules | head -12
echo "2 abstention as a styled state:"
grep -rniE "abstain|abstention|escalat" --include='*.tsx' --include='*.ts' . 2>/dev/null | grep -v node_modules | head -12
echo "3 audit microline:"
grep -rniE "audit|grounded|cited" --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -12
echo "4 credential / verification surface:"
grep -rniE "certificate|verify|credential|viva" --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -15
echo "5 onboarding consent:"
grep -rniE "consent|purpose|minimi" --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -12
echo "6 mastery states:"
grep -rniE "mastery|gate_met|progression" --include='*.tsx' --include='*.ts' . 2>/dev/null | grep -v node_modules | head -15
echo "7 gold credential gate styling:"
grep -rniE "gold|credential.?gate|capstone|viva" --include='*.tsx' --include='*.css' --include='*.scss' . 2>/dev/null | grep -v node_modules | head -15
echo "8 observability handed off, not rebuilt:"
grep -rniE "grafana|infra|observability|dashboard" --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -12
echo "mono marks governed facts (token --mono usage):"
grep -rn -- "--mono\|font-mono" --include='*.tsx' --include='*.css' --include='*.scss' . 2>/dev/null | grep -v node_modules | head -12
```

---

## Step 7 — Tracked defects in the frontend

**7a — B-19: empty page title on the assessment route. Expect: `<title>` or metadata present; note whether the assessment route sets one.**

```bash
grep -rn "<title" --include='*.tsx' --include='*.ts' . 2>/dev/null | grep -v node_modules | head -10
grep -rn "export const metadata" --include='*.tsx' --include='*.ts' . 2>/dev/null | grep -v node_modules | head -15
find . -path ./node_modules -prune -o -type d -name 'assessment*' -print 2>/dev/null | head -5
```

**7b — B-51: `POST /v1/orgs/claim` fired on every render. Expect: a claim call that is idempotent but unconditional.**

```bash
grep -rn "orgs/claim" --include='*.ts' --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -10
f=$(grep -rln "orgs/claim" --include='*.ts' --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -1); [ -n "$f" ] && grep -n -B3 -A6 "orgs/claim" "$f" | head -40
```

**7c — B-53: prototype stubs with fake learners and hardcoded KPIs. Expect: absence of the words fake/hardcoded/mock in faculty surfaces, or their presence.**

```bash
grep -rniE "fake|hardcoded|hard-coded|dummy|placeholder data|TODO" --include='*.tsx' --include='*.ts' . 2>/dev/null | grep -v node_modules | head -20
find . -path ./node_modules -prune -o -type d -iname '*faculty*' -print 2>/dev/null | head -5
```

**7d — B-66: an internal seed note leaking into the module page. Expect: absence of the literal string `AP-S9-P12`. This is the packet's required absence check.**

```bash
echo "EXPECT: nothing below except the NOT FOUND line"
out=$(grep -rn "AP-S9-P12" . --include='*.tsx' --include='*.ts' --include='*.json' --include='*.md' 2>/dev/null | grep -v node_modules | head -10); echo "${out:-"NOT FOUND — absence confirmed"}"
```

**7e — C-00: does the frontend build against committed API mocks?**

```bash
grep -rniE "msw|mock|fixture" package.json 2>/dev/null | head -8
find . -path ./node_modules -prune -o -type d \( -name mocks -o -name fixtures -o -name __mocks__ \) -print 2>/dev/null | head -10
```

---

## Step 8 — API surface consumed

**Expect:** the base URL mechanism and the list of endpoints called. Used to check agreement with the api packet.

```bash
grep -rhoE "NEXT_PUBLIC_[A-Z0-9_]+" . --include='*.ts' --include='*.tsx' 2>/dev/null | grep -v node_modules | sort -u | head -20
echo "--- endpoints called ---"
grep -rhoE "['\"\`]/(v1/)?[a-z0-9/_{}$-]+['\"\`]" --include='*.ts' --include='*.tsx' . 2>/dev/null | grep -v node_modules | grep -E '/v1|/api' | sort -u | head -60
echo "--- fetch wrapper ---"
grep -rln "fetch(" --include='*.ts' --include='*.tsx' . 2>/dev/null | grep -v node_modules | head -10
```

---

## Step 9 — Build container and deploy shape

**Expect:** Dockerfile present, `pnpm@latest` and unpinned Node per B-14, no SHA stamp per B-05b/B-15.

```bash
ls -1 Dockerfile* 2>/dev/null || echo "NO DOCKERFILE"
[ -f Dockerfile ] && grep -nE 'FROM|corepack|pnpm@|node:|ARG|GIT_SHA' Dockerfile | head -20
ls -1 fly.toml 2>/dev/null && grep -nE '^app|primary_region|internal_port|min_machines|max_machines' fly.toml | head -10
find . -maxdepth 2 -name '*.sh' -not -path './node_modules/*' 2>/dev/null | head -10
```

---

## Step 10 — Boundaries of this audit

```bash
echo "Root entries:"; ls -1a | head -30
echo "--- top-level dirs ---"; find . -maxdepth 1 -type d -not -path './.git*' -not -path './node_modules*' | head -20
echo "--- docs present in repo ---"; find . -maxdepth 2 -iname '*.md' -not -path './node_modules/*' 2>/dev/null | head -20
```

---

## Step 11 — Evidence bundle

```
=== BUNDLE AUDIT-FE-001 ===
1  ENVIRONMENT     <date -u> · <whoami> · <machine label>
2  BASE            branch=< > head=<40-char SHA> dirty=<yes/no + count>
3  TOOLCHAIN       node=<v> pm=<pnpm|npm>@<v> CI=<present: workflow names | ABSENT> lint script=<present|ABSENT> pnpm pin=<yes|no>
4  INVENTORY       router=<app|pages|none> pages=<n> layouts=<n> components=<n> styling=<tailwind|css-modules|css-in-js|other>
5  DESIGN TOKENS   matched=<n of 32> defined-in=<files> · verdict line = the printed counts, unedited
6  §5 FEATURES     of the eight: citations / abstention / microline / mono / consent / grafana / gold gate / verifiable credential — each y or n
7  CLAIMS          7a titles / 7b claim-on-render / 7c stubs / 7d AP-S9-P12 / 7e mocks — each y or n, or the raw result
8  GAPS            tokens absent=<count of the 32 not found> · §5 features absent=<list> · claim surfaces absent=<list>
9  ABSENCE         7d result: <"NOT FOUND — absence confirmed" | what was found>
10 DEVIATIONS      <anything found that this packet did not ask for>
11 NOT EXAMINED    running the app; visual rendering; accessibility audit; browser behaviour; API behaviour
12 CONTRADICTIONS  <where the repo disagrees with the packet's Expect lines>
=== END BUNDLE AUDIT-FE-001 ===
```

**Do not include:** any token, key, password, or `.env` value.

---

## What the vault does with this

Step 5 and Step 6 decide the redesign question. If the token count is low and the §5 features are thin, the product the professors called *boring* is not the product the design system describes — and the work is **implementation**, not redesign. If the tokens are in place and the features exist, then the doctrine itself is the thing to change, and that is a different packet.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial packet. Eleven read-only steps. The decisive addition is Step 5: a mechanical count of the 32 design tokens named in the vault's `Design-System.md`, which answers whether the documented design was ever built. Step 6 checks the eight governance-first UI principles for presence. Step 7 tests four tracked frontend defects, with B-66 (`AP-S9-P12`) as the required absence check. | masterpod (Strategy & Capital) |
| v1.1 | 2026-10-30 | Corrects two defects found when the packet was first executed against `academy-frontend` at `a9aa8aa`. (1) Step 5 placed `--` before the token pattern, which ended option parsing and made every `--include=` argument a filename operand: the count was therefore not extension-filtered and scanned `.git/hooks/*.sample` as well (accent measured 17 unfiltered against 4 in CSS only). The presence/absence result survived, the density numbers did not. The corrected form puts the options before `--` and anchors the pattern so `--t-sm` cannot match `--t-sm-x`. (2) The changelog said 31 tokens; the document names 32. | masterpod (Strategy & Capital) |
