# B-17 · Deploy order — brochure download to production

**Status:** issued, **re-scoped 2026-12-21.** This order is executed by the **operator** (Founder's
machine, or the deployment team). It is **not** an Arena 2 work order.
**Precondition:** brochure download implemented locally, 14/14 (B-16 §8).

> **Why the re-scope.** Arena 2 reported Task 0 blocked: no production database, no cloud credentials,
> no account or instance identified in the runbook. That is correct behaviour and the correct answer.
> Arena 2's remit is the website build. Production credentials are not, and must not become, part of it.
> The order stands unchanged in substance; only its addressee changes.

> **macOS caveat.** Task 5 uses `systemctl`, `timedatectl` and `systemd-analyze` — Linux only. If the
> MacBook is the operator machine and the application runs on a Linux host (AWS ap-south-1), those
> checks run over SSH on that host. If the MacBook is itself the application host, Task 5 must be
> rewritten for `launchd` before it can pass, and this order should not be used as-is.
**Rule:** report each task as **done / blocked-on-access**, with the evidence named below. Do not report
"done" for a task you could not run. If you lack credentials for a task, say which and stop there —
that is a useful answer; a guessed one is not.

---

## Task 0 — Snapshot before anything

Take a database snapshot / backup and record its identifier. Do not proceed to Task 1 without it.
Report: snapshot id and timestamp.

## Task 1 — Migration 005

1. Open migration 005 and confirm two properties before running it: **additive** (no drops, no column
   retypes on existing tables) and **idempotent** (safe to run twice). If either is false, stop and
   report what it does.
2. Apply with the repository's own migrate command against the **real** database.
3. Run the same command a second time.

**Prove:** second run exits 0 and reports nothing to apply. New tables/columns exist. Row counts as
expected (0 for new tables).

**Report:** migration filename, one-line summary of what it adds, the exact command used, both run
outputs, and the snapshot id from Task 0.

## Task 2 — The four PDFs inside the deployed artefact

Source — Drive folder `1MEZaWKnQsgJkB0PcvMOPP0QLGr24QZz0`:

| Filename (exact) | Drive ID | Size |
|---|---|---|
| `quintuple-academy-individual-v2.0.pdf` | `1z5He11uYuojKAMkuhLzi_MIUfjnFc1ys` | ≈395 KB |
| `quintuple-academy-college-government-v2.0.pdf` | `1gmMflkqYu-dCQ3iCZ6jWWku77v1oKMP_` | ≈394 KB |
| `quintuple-academy-college-private-v2.0.pdf` | `1bM26p0Err_-RCmUjTR37X-YXYrhXDIxB` | ≈394 KB |
| `quintuple-academy-organisation-v2.0.pdf` | `1Fhy27JuXwimCYd-sfTY-nxQ0xWBy6xOj` | ≈394 KB |

1. Place them at `assets/brochure/` — **outside the web root**. Not `public/`, not `static/`.
2. Check the build's asset-copy step. If it copies only `public/`, add `assets/brochure/` to the copy
   so the files reach the artefact. This is the step that fails silently: the app works locally,
   the deployed build has no PDFs, and every download 404s.

**Prove:** the built artefact contains four files at that path with those sizes; each renders eight
A4 pages (`pdfinfo` or equivalent); a direct HTTPS request to each file returns **404**.

**Report:** artefact listing, four page counts, four status codes.

## Task 3 — `BROCHURE_TOKEN_SECRET`

1. Generate: `openssl rand -hex 32`.
2. Set it in the real environment's secret store. Never in git, never in a committed `.env`, never
   printed into logs or an error payload.
3. Redeploy or restart so the process reads it.
4. Signing must be HMAC over payload **and** variant, so a token for one variant cannot fetch another.

**Prove:** submitting the brochure form returns a token and the download streams the matching PDF
exactly once. A token minted under a different secret returns 403. A token for `individual` cannot
fetch `organisation` (403). The value does not appear in logs or in any response body.

**Report:** the command used with the value redacted, one successful submit→download cycle, the two
403 cases.

## Task 4 — Query-string redaction at the CDN / ingress

The token travels as `?token=`. Redaction depends on the platform — pick the line that matches and
report the config:

**nginx / equivalent reverse proxy** — log the path without the query string:

```
log_format quintt_redacted '$remote_addr - $remote_user [$time_local] '
                           '"$request_method $uri $server_protocol" $status $body_bytes_sent';
access_log /var/log/nginx/access.log quintt_redacted;
```

`$uri` excludes the query string, so `token=` never reaches the log.

**Cloudflare** — exclude the query string from Logpush fields (or disable the request-URL field that
carries it). If the plan cannot exclude it, say so and record the residual.

**ALB / other** — access logs always include the query string. If redaction is not possible, say so
plainly; do not claim Task 4 done.

**Prove:** make a request with `?token=<sentinel>`, then grep the access log for the sentinel — zero
hits, while the request itself still succeeded.

**Report:** config snippet, sentinel grep result, and — if unredactable — the platform and the residual.

## Task 5 — Host checks and timers

Run on the real host and paste raw output:

```
command -v node
systemd-analyze verify /etc/systemd/system/quintt-contact-*.service   # expect exit 0
timedatectl status                                                     # expect Asia/Kolkata
systemctl list-timers 'quintt-contact-*'                               # expect three timers, NEXT set
```

Then enable and start the three timers, and re-run the last command to show `NEXT` populated.

**Report:** all four outputs, before and after enabling timers.

## Task 6 — Retention dry run

1. Run the retention job in **dry** mode.
2. Before and after, count rows in the submissions and consent tables.

**Prove:** the dry run lists what it *would* delete and deletes nothing (counts unchanged). A brochure
lead older than the window appears in the plan — if it does not, `brochure` is outside the retention
scope, and Task 6 fails.

**Report:** planned deletions, counts before and after, and the age of the oldest brochure lead
included.

---

## Definition of done

Tasks 1–4 complete with evidence, 5 and 6 green. Then run the ten-row **delta QA** (issued separately,
2026-12-21) against the same tree, and the release is a go/no-go decision on those results alone.

## What this order does not cover

- No copy, layout or design changes. Brochure v2.0 is approved and frozen.
- No new pages, routes or intents beyond what is already built.
- The token remains in the query string by decision, with log redaction as the mitigation. Browser
  history and any browser-side capture are accepted residuals; the artefact is public marketing
  collateral and the token is single-use, 24-hour and variant-bound.
