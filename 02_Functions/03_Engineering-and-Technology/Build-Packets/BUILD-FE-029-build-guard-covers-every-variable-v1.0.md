---
title: "BUILD-FE-029 — The build guard must cover every required variable"
type: build-packet
doc_kind: build
status: active
version: v1.0
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-029-build-guard-covers-every-variable-v1.0.md"
tags: [build-packet, frontend, build, guard, vite, incident]
related:
  - "[[RUNBOOK-FE-M1-shell-fix-to-production-v1.0]]"
  - "[[BUILD-FE-019-supabase-key-recovery-v1.0]]"
  - "[[BUILD-PLATFORM-027-closing-the-platform-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# BUILD-FE-029 — The build guard must cover every required variable

> **`r17` built cleanly and served `500` on every route.** **The guard in `vite.config.ts` refuses to build without `VITE_API_BASE_URL` — and said nothing about the two Supabase values that were also missing.** **A guard that enforces one of four required arguments reads, at a glance, as though it enforces all of them.** **That is the whole defect.**

**This packet changes one file and adds one test.** **No UI, no colour, no layout, no API.**

---

## RULES — read before doing anything

1. **One concern.** **The diff touches `vite.config.ts` and one new unit test.** **If a third file is needed, stop and say why.**
2. **Do not weaken the existing guard.** **`VITE_API_BASE_URL` must still fail the build when unset, with the same message.** **This packet adds, it never relaxes.**
3. **No secrets.** **Refer to variable names only; never print a value.** **The anon key is public by design and it still does not belong in a transcript.**
4. **Do not "improve" the error message into something vaguer.** **It must name every missing variable, not the first one found.**
5. **No deploy.** **PR only.**

---

## CONTEXT — why this exists

**`.dockerignore` excludes `.env`.** **Vite inlines `import.meta.env.VITE_*` at build time into `dist/client` *and* `dist/server`.** **So a missing build argument is not a runtime misconfiguration — it is compiled into the artefact as `undefined`.**

**The consequence, observed three times:**

| Image | Missing | Result |
|---|---|---|
| `r7` | placeholder key | site loads, auth fails |
| `r8`, `r9` | anon key | **`500` on every route** |
| **`r17`** | **`VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY`** | **`500` on every route, production down for minutes** |

**The existing guard catches exactly one of these.** **It caught `VITE_API_BASE_URL` and created confidence that the build was configured.**

---

## Step 1 — Read the current guard, and the Dockerfile's argument list

**Paste both verbatim before changing anything.**

```bash
grep -n "VITE_API_BASE_URL" -A 6 -B 6 vite.config.ts
```

```bash
grep -nE '^ARG |^ENV ' Dockerfile
```

**Expect four `VITE_` arguments: `VITE_API_BASE_URL`, `VITE_GIT_SHA`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`.** **If the Dockerfile declares a fifth, it goes in the guard too — the Dockerfile is the list, not this packet.**

---

## Step 2 — Extend the guard

**Replace the single-variable check with a list check.** **Shape, not exact syntax — match the existing file's style:**

```ts
// A production build must carry every VITE_ variable the runtime needs.
// A missing one is not a runtime misconfiguration: Vite inlines it into
// dist/client AND dist/server as undefined, so the build succeeds and the
// deployed app fails on every route. r8, r9 and r17 all shipped this way.
const REQUIRED_VITE = [
  'VITE_API_BASE_URL',
  'VITE_SUPABASE_URL',
  'VITE_SUPABASE_ANON_KEY',
] as const;

const missing = REQUIRED_VITE.filter((k) => !process.env[k] || !String(process.env[k]).trim());

if (production && missing.length > 0) {
  throw new Error(
    `Production build refused. Missing build argument(s): ${missing.join(', ')}. ` +
      `Pass each with --build-arg, or the app will compile with them undefined and 500 on every route.`,
  );
}
```

**Two properties matter more than the code:**

- **It names every missing variable, not the first one.** **`r17` would have failed with both names and the cause would have been obvious in one line.**
- **It fires at build time, not deploy time.** **A failed build costs a minute; a failed deploy costs a rollback, a downed site, and a founder's attention.**

**Do not add a fallback, a default, or a `warning` severity.** **The `localhost` default in `BUILD-PLATFORM-027` `B.2` is the precedent for why.**

---

## Step 3 — Prove it fails, then prove it passes

**A guard that has never failed is a guard nobody has tested.** **Both runs are required.**

```bash
# 1. Must FAIL, naming all three:
VITE_API_BASE_URL=https://api.quintt.co.in npx vite build --mode production
```

**Expect exit non-zero and the message listing `VITE_SUPABASE_URL, VITE_SUPABASE_ANON_KEY`.**

```bash
# 2. Must FAIL, naming the third:
VITE_API_BASE_URL=x VITE_SUPABASE_URL=y npx vite build --mode production
```

**Expect exit non-zero and the message naming `VITE_SUPABASE_ANON_KEY` only.**

```bash
# 3. Must PASS:
VITE_API_BASE_URL=https://api.quintt.co.in \
VITE_SUPABASE_URL=https://example.supabase.co \
VITE_SUPABASE_ANON_KEY=placeholder-for-build-only \
npx vite build --mode production
```

**Paste the exit code and the last 10 lines of each.**

**Then typecheck and build as normal, and confirm the normal path is unaffected.**

---

## Step 4 — Deliver

- **Branch `feat/build-guard-all-vite-vars`.** **One commit.**
- **`pnpm run typecheck` must pass.** **Paste the last 10 lines.**
- **Push and open a PR. Do not merge, do not deploy.**
- **PR body:** **the three runs from Step 3 with their exit codes, the two greps from Step 1, and one line stating that `r17` is the incident this prevents.**

---

## What done means

**A production build with any required `VITE_` variable unset fails, and the error names it.** **The next person who supplies two of four arguments gets a build error in their terminal instead of a `500` on production.**

**The image tag `r17` stays. It is evidence.**

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-05 | Initial packet, written the same hour as the `r17` outage. Extends the single-variable production guard to every required `VITE_` variable, derived from the Dockerfile rather than from this document, **naming all missing values rather than the first**, and requires the guard to be shown failing twice before passing. Explicitly forbids a fallback, a default, or a warning-level severity, citing the `localhost` default that `BUILD-PLATFORM-027` B.2 exists to prevent. | masterpod (Strategy & Capital) |
