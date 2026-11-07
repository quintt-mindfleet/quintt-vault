---
title: "RELAY-FE-001 — Build Verification and Production Truth"
type: relay-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-033-marketing-website-design-system-and-archetypes-v1.0]]"
  - "[[audit-fe-003-results-and-conflicts-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/RELAY-FE-001-build-verification-and-production-truth-v1.0.md
tags: [website-program, relay-packet, build-verification]
---

# RELAY-FE-001 — Build Verification and Production Truth

**Paste this whole document into the repo-holding Arena account.** It is a verification job, not a build job. Nothing in the repository changes.

---

## Why this exists

`AUDIT-FE-003` read the repository but never ran it. Three things are therefore still unknown, and every downstream decision depends on them:

1. **Does `main` build?** 79 commits, no CI, no pre-commit hooks, no evidence the build has ever run.
2. **What is actually deployed?** `main` is at `d447463`. Nobody has confirmed production is serving that commit.
3. **Which environment flags are set in production?** GA4 and Meta Pixel adapters exist behind flags, against a privacy-first analytics decision.

Answer these before anything else is written.

---

## Rules

**Do not commit. Do not push. Do not deploy. Do not modify any tracked file.** If a command mutates state, stop and report instead.

**Never print secret values.** Environment variable *names* only. If a `.env` file exists, list its keys with values redacted.

**If something fails, report the failure verbatim.** A failed build is a valid and valuable answer. Do not work around it, do not patch it, do not try to "get it building" — just capture it.

---

## T1 — Does it build?

```bash
node --version && npm --version
cat .nvmrc
ls package-lock.json
npm ci
npm run build
```

Report:

- Node and npm versions actually used, versus `.nvmrc` and the `Dockerfile` `FROM` line.
- Whether `package-lock.json` exists and is current.
- **The full build output.** If it fails: the exact error, the file and line, and whether it is a type error, a missing module, or a config problem.
- The contents of `.output/` afterwards — top-level entries and total size.
- Any warning about the `nitro` preset, SSR, or missing routes.

If `npm ci` fails outright, try `npm install` and say which one worked — but report the `npm ci` failure first, because that is what a clean CI would run.

## T2 — Type check and lint, separately from the build

```bash
npx tsc --noEmit
npm run lint --if-present
```

Report the **count** of type errors and the first twenty, with file and line. `strict: false` means these are suppressed inside the build; this shows what the compiler would say with its hands untied. Do not fix anything.

## T3 — What is deployed?

Establish, from the repository alone:

- Any build identifier, commit SHA, or version string baked into the app — search `src/`, `vite.config.*`, `Dockerfile`, and any `__BUILD__` / `VITE_` constant.
- The last commit that touched `Dockerfile`, `fly.toml`, or `src/server.ts`, and its date.
- Whether `fly.toml` pins a release or image, and what `min_machines_running` and the health check path are.

Then state plainly: **can the deployed commit be determined from the repo, yes or no?** If no, say what access would be needed (Fly.io dashboard release history, or an HTTP header in production).

## T4 — Environment flags in production

```bash
grep -rn "import.meta.env\|process.env" src/ --include=*.ts --include=*.tsx | grep -o "VITE_[A-Z0-9_]*\|[A-Z][A-Z0-9_]*_KEY\|GA_[A-Z_]*\|META_PIXEL[A-Z_]*\|UMAMI[A-Z_]*" | sort -u
ls -a | grep -i env
```

Report:

- Every environment variable **name** the app reads, grouped by what it controls: Supabase, analytics, contact, other.
- Whether a `.env.example` exists and its keys.
- **Specifically:** which variables would switch on GA4, Meta Pixel, or any other third-party analytics. Give the names and the default when unset.
- Whether `api/events.ts` writes anywhere other than the console.

This determines whether a live site is currently sending visitor data to Google or Meta in contradiction of the privacy-first decision. Do not test it by sending traffic.

## T5 — Supabase call sites

```bash
grep -rn "supabase\|create_contact_submission\|rpc(" src/ supabase/ api/ --include=*.ts --include=*.tsx
```

Report:

- Every file that calls Supabase or the RPC, with the variable names used for the URL and key (**not** their values).
- What the `contact-submit` edge function does, step by step: what it validates, what it writes, what it returns to the user.
- Whether any Supabase project reference appears hard-coded anywhere in the repository. Quote it if so. This is the fastest way to identify which project is live.
- Whether there is any retry, error handling, or failure path — or whether a failed submission still shows success to the user.

## T6 — Sitemap and route generation

```bash
node scripts/public-routes.mjs
cat public/sitemap.xml | grep -o "<loc>[^<]*</loc>"
cat public/robots.txt
cat public/llms.txt
cat public/_redirects
```

Report the exact list of URLs each file produces, and confirm: **is `public-routes.mjs` the only source, or does anything else regenerate the sitemap at build time?** The answer decides whether adding a route is one edit or three.

## T7 — The `public/` directory

Report total size, and a listing with sizes, one level deep. Specifically:

- The size of `design-handoff/` and its file count.
- Whether any file under `public/` is referenced by **no** component — a grep for each filename across `src/` will show this.
- Total bytes that could be deleted without breaking a page.

The directory is roughly 30 MB. Most of it is probably not shipping traffic and should not survive the rebuild.

## T8 — Content files

```bash
ls -la src/content/ && wc -c src/content/*
```

Report each file, its size, and which route reads it. This is the existing content layer — it may be reusable as the content source for the rebuild rather than being duplicated into new files.

---

## Output format

Return exactly this, in this order, and nothing else:

```
## 1. VERDICT
BUILDS / DOES NOT BUILD / COULD NOT RUN

## 2. TOOLCHAIN
node | npm | .nvmrc | Dockerfile base image | lockfile present?

## 3. BUILD
command | exit status | full output (trimmed to the error) | .output/ size

## 4. TYPE CHECK
error count | first 20 with file:line

## 5. DEPLOYED COMMIT
determinable? | evidence | what access would be needed

## 6. ENV FLAGS
table: variable name | controls | default when unset | would it reach Google/Meta?

## 7. SUPABASE
call sites | hard-coded project ref (if any) | edge function behaviour | failure path

## 8. SITEMAP
URLs from public-routes.mjs | regenerated at build? | _redirects content

## 9. PUBLIC DIRECTORY
total size | design-handoff size | unreferenced bytes

## 10. CONTENT FILES
file | bytes | consuming route

## 11. SURPRISES
anything that contradicts AUDIT-FE-003, or that a rebuild plan would trip over
```

Section 11 matters most. If the repository contradicts the audit, I need to know before drafting the build packet, not after.
