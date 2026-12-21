# B-28 · Production runbook — environment, migrations, jobs

**Status:** 2026-12-21, drafted from the v1.0.3 tree on the host.

## Server-side variables (read from `process.env`)

| Variable | Purpose | Set it? |
|---|---|---|
| `DATABASE_URL` | Postgres connection | **yes** — `quintt_website` on the academy cluster, `sslmode=require` |
| `BROCHURE_TOKEN_SECRET` | HMAC for download tokens | **yes** — `openssl rand -hex 32` |
| `SITE_ORIGIN` | canonical origin | **yes** — `https://www.quintt.co.in` |
| `CONTACT_IP_HEADER` | which header carries the client IP | **yes** — `x-forwarded-for` (nginx in front) |
| `CONTACT_POW_DIFFICULTY` | proof-of-work difficulty | yes — per contract |
| `MAIL_ADAPTER` | mail transport selector | **yes** — per contract |
| `SMTP_HOST` `SMTP_PORT` `SMTP_SECURE` `SMTP_USER` `SMTP_PASSWORD` | mail credentials | **yes** |
| `CRM_ADAPTER` | CRM selector | **yes** — per contract |
| `CRM_HUBSPOT_TOKEN` `CRM_PIPELINE_ID` `CRM_STAGE_MAP` | HubSpot mirror | **yes** |
| `INDEXNOW_KEY` | search-engine ping | optional |
| `UMAMI_ORIGIN` | analytics | **leave unset** — analytics ships off (B-23) |
| `RELEASE_IDENTITY` | build stamp | **yes** — `v1.0.3` |

## Build-time variables (`import.meta.env`) — baked in at build, not readable at runtime

`VITE_SITE_URL` · `VITE_CONTACT_SUBMIT_ENDPOINT` · `VITE_INTERNAL_API_BASE` ·
`VITE_ANALYTICS_ENABLED` (**must be false**) · `VITE_UMAMI_*` (unset) · `VITE_SUPABASE_*`

**Consequence:** a wrong `VITE_*` value cannot be fixed by editing the service environment. The client
bundle must be rebuilt. Set these before `npm run build`, not after.

## Migrations — six, not one

```
db/migrations/001_contact_funnel.sql
db/migrations/002_routing_rules.sql
db/migrations/003_notification_lifecycle.sql
db/migrations/004_routing_ownership.sql
db/migrations/005_brochure_download.sql
db/migrations/006_dedupe_and_token_reissues.sql
```

Runner: `npm run contact:migrate` (`tsx scripts/contact/migrate.ts`). All six apply to an empty
`quintt_website`. 005 is the brochure download; **006 is the dedupe and token-reissue fix** — the one
B-19 §1 ruled on. Running only 005 would leave the dedupe defect in production.

## Jobs are separate entry points — timers are required

```
job:notifications   node dist/jobs/notifications.mjs
job:mirror          node dist/jobs/mirror.mjs
job:retention       node dist/jobs/retention.mjs
```

`croner` is bundled but nothing schedules these; they are invoked. **B-17 Tasks 5 and 6 stand: three
systemd timers.**

## A production acceptance script exists

`npm run contact:acceptance` — `tsx scripts/contact/acceptance.ts`. It exercises the funnel against the
configured database. This is how the ten T5 rows get verified **against production** rather than against
a disposable local database.

Also available: `erase` (`scripts/contact/erase.ts`), `contact:interrupt-probe`, `contact:test-smtp-catcher`.

## Deploy order (unchanged, now concrete)

1. `CREATE DATABASE quintt_website` + scoped role + grants, in the existing Aurora cluster.
2. Snapshot the cluster.
3. Write `/etc/quintt/website.env` (0600 root), including `DATABASE_URL` and the generated secret.
4. `npm run contact:migrate` with that env — all six apply.
5. `npm --prefix /opt/quintt/current run contact:acceptance` against production.
6. Repoint the unit at `/opt/quintt/current`; remove the drop-in; `daemon-reload`; restart.
7. Three timers; retention dry run.
8. Live smoke: one real enquiry.
