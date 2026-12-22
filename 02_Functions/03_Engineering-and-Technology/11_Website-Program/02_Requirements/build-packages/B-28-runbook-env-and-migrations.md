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

## Confirmed values, read from the v1.0.3 source (2026-12-21)

```
src/server/mail/adapter.ts:25   if ((process.env.MAIL_ADAPTER ?? "smtp") !== "smtp") throw ...
src/server/crm/adapter.ts:21    const system = process.env.CRM_ADAPTER ?? "local-log";
src/server/contact/abuse.ts:7   const rawDifficulty = Number(process.env.CONTACT_POW_DIFFICULTY ?? 16);
```

- `MAIL_ADAPTER=smtp`, or unset. **Any other value throws "Mail adapter unavailable".**
- `CRM_ADAPTER` defaults to `local-log`. HubSpot is **not** the default.
- `CONTACT_POW_DIFFICULTY` defaults to **16**.
- `src/server/contact/contact.test.ts:10` stubs **`CONTACT_POW_SECRET`** with "at least thirty-two
  characters". This key was absent from the field inventory because it is read by a pattern the first
  grep did not match. **The inventory must be treated as incomplete until a bracket-access and
  destructuring grep has run.**

## Database creation on Aurora PostgreSQL 17.9

`CREATE DATABASE … OWNER website_app` as `academy_admin` fails:

```
ERROR:  must be able to SET ROLE "website_app"
```

The master user is not a superuser; it needs membership first:

```sql
GRANT website_app TO academy_admin;
CREATE DATABASE quintt_website OWNER website_app;
```

Fallback if the grant is refused: create it owned by `academy_admin`, then as `website_app` inside
`quintt_website` run `GRANT CREATE, USAGE ON SCHEMA public TO website_app;` — Postgres 15 and later no
longer grant CREATE on `public` to PUBLIC, so the migration would fail on its first `CREATE TABLE`.

Snapshot `pre-website-migration` taken before any migration ran. ✅

## Recurring operator hazard: placeholders and rich text are pasted literally

Twice now a `<…>` placeholder has been executed verbatim — first as a shell filename, then as a role
password. `website_app` was created with the literal string `<openssl rand -hex 24>` as its password.
**Never print an angle-bracket placeholder inside a copyable block.** Use a psql `\set` with a
backtick `cat` of a 0600 file instead, so no secret is typed or left in shell history.

## `src/server/contact/abuse.ts` — three fail-closed gates, read 2026-12-21

```ts
function secret(name: string): string { const value = process.env[name]; if (!value || value.length < 32) throw ...
```

1. **`IP_PEPPER` is required, minimum 32 characters.** It is read through `process.env[name]`, so it is
   **invisible to every static grep** — including the two run in this session. Any environment inventory
   assembled by grep is therefore provably incomplete. Only the contract document or the acceptance run
   can close this.
2. **`SITE_ORIGIN` is fail-closed.** `originAllowed()` returns `false` when it is unset, and compares
   `site.origin === configured` — so a trailing slash, a missing scheme, or a non-canonical host makes
   `https://www.quintt.co.in` a **403 on every enquiry**. Value must be exactly
   `https://www.quintt.co.in` with no trailing slash.
3. **`CONTACT_POW_SECRET` is required, minimum 32 characters.** `CONTACT_POW_DIFFICULTY` must be an
   integer 8–22; anything outside that range throws rather than degrading.

## `X-Forwarded-For` must be replaced, not appended

`clientHashes()` uses `request.headers.get(header)?.split(",")[0]` — the **first** element. nginx's
`$proxy_add_x_forwarded_for` *appends* to a client-supplied header, which puts a forged value first and
the real address second. A client sending `X-Forwarded-For: 1.1.1.1` would then be hashed as `1.1.1.1`.

```nginx
proxy_set_header X-Forwarded-For $remote_addr;
proxy_set_header X-Real-IP $remote_addr;
```

The code comment says as much: *"A configured header is trusted only when infrastructure strips
client-supplied values."* Since the IP hash feeds dedupe and abuse limits, appending would let an
attacker mint unlimited distinct "clients".

## Database layer complete — 2026-12-21

`npm run contact:migrate` applied **001 → 006 in order**, all as `website_app`. Fourteen relations,
every one owned by `website_app`:

```
audit_log  brochure_tokens  consent_events  contacts  mirror_map  notifications
organisations  rate_events  routing_rules  schema_migrations  state_history
submission_idempotency_aliases  submissions  suppression
```

Six migrations, six `Applied` lines — including `006_dedupe_and_token_reissues`, the B-19 §1 fix.

## TIER 1 for the `pg` driver: `sslmode=require` IS `verify-full`

```
Warning: The SSL modes 'prefer', 'require', and 'verify-ca' are treated as aliases for 'verify-full'.
```

`pg` 8 (via `pg-connection-string`) does **not** implement libpq's semantics. `require` performs full
certificate verification, and Node's trust store does not contain the Amazon RDS CA, so the connection
dies with:

```
code: 'UNABLE_TO_GET_ISSUER_CERT_LOCALLY'
```

The connection string must therefore carry the CA:

```
?sslmode=verify-full&sslrootcert=/etc/quintt/global-bundle.pem
```

with `global-bundle.pem` installed **mode 644** at `/etc/quintt/` because the service runs as a
`DynamicUser`. Do not reach for `uselibpqcompat=true` — that disables verification entirely.

## Two shell-layer traps, both hit in this deployment

1. **`&` in a sourced env file.** `DATABASE_URL=…?sslmode=verify-full&sslrootcert=…` is parsed when
   sourced as an assignment plus a **background job**, so the variable never reaches the foreground
   shell. Symptom: `Error: DATABASE_URL is required` and psql falling back to a local socket.
   **Quote every value** in `website.env`; systemd strips the quotes and bash needs them.
2. **`$(cat /root/…)` inside a `sudo tee` heredoc runs as the invoking user**, not root. `/root` is mode
   700, so it fails with *Permission denied* for a file that may not even exist. Either run the whole
   block under `sudo bash -s <<'ROOT'`, or write to a path the invoking user owns.
