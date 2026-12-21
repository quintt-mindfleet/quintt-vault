# B-26 · Deployment shape confirmed from the release build

**Status:** recorded 2026-12-21. Source: the operator's build of `e80d074` on macOS.
**Release under test:** `v1.0.3` = `e80d074`. Local `main` reset to it; `backup/local-main-017d27b`
holds the six pre-rebuild commits.

## Verified

- **263 tests across 45 files.** The earlier 93 was the pre-merge tree.
- Build green, lint green, TypeScript green.
- **The four PDFs are in the artefact**, logged as `Private runtime asset`:
  `.output/assets/brochure/quintuple-academy-*.pdf` — four entries, outside `.output/public/`.
- Server bundle carries `pg`, `nodemailer`, `croner`, `sanitize-html`, `zod`.

## Two open items closed

1. **Target is a Node server, not Vercel.** `◐ Building [Nitro] (preset: node-server)` →
   `.output/server/index.mjs`. The AWS/systemd plan in B-17 stands; there is no Vercel Cron problem.
   *(The pre-rebuild tree built with `preset: vercel` — that is where the contradiction came from.)*
2. **PDFs are bundled.** The "works locally, 404s in production" hazard does not apply to packaging.
   What remains is the hosted behaviour: direct path 404, API stream 200 with the four headers.

## The six pre-rebuild commits are superseded architecturally

`git cherry` marks all six as not upstream, but the reason is not lost work — it is a replaced design.
They add Supabase Edge Functions (`supabase/functions/brochure-request/`, `contact-submit/`), which the
release tree **deletes** in favour of Nitro server routes: `submit`, `brochure-download`,
`brochure-token`, `schema`, `abuse`, `worker`. The submit contract is covered by 39 edge-v2 tests plus
the edge-contract suite.

**Verdict: archival.** Nothing to port. `backup/local-main-017d27b` is the record.

## Four items still open

| # | Item | Why it matters |
|---|---|---|
| 1 | **Do not ship the Mac-built `.output` to Linux.** Build on the host. | The build says `Ensure your production environment matches the builder OS and architecture (darwin-x64)`. A macOS artefact on a Linux host is the classic "works on my Mac" failure. |
| 2 | Pin Node 22 (`engines` says `22.x`; local is `24.15.0`) | Built by an unsupported runtime; native modules are where that bites. |
| 3 | `npm audit --omit=dev` | Four criticals total; need to know if any reach production. |
| 4 | `RELEASE_IDENTITY` unset | Build stamps "release identity unknown". The artefact should name `v1.0.3`. |

## B-17 deltas

- Task 2 now verifies **`.output/assets/brochure/`** in the on-host build, then the two behaviours that
  matter: direct path 404, API stream with four headers.
- **Task 5/6 need one answer first:** `croner` is in the server bundle. If the app schedules its own
  retention, SLA and erasure jobs in-process, the three `quintt-contact-*` systemd timers are
  unnecessary and Task 6 becomes "confirm the worker runs and a dry run logs". If it does not, the
  timers stay.

## Non-blocking observations

- `Circular chunk: _libs/pg-pool -> _libs/pg -> _libs/pg-pool` — bundler warning, historically benign
  with Nitro, but the first post-deploy smoke must exercise a real DB write, not just a page load.
- `SiteHeaderCurrent.test.tsx` emits a jsdom "navigation not implemented" noise line and passes.
- `fetchPriority` prop warning on the hero image — React casing, cosmetic.
