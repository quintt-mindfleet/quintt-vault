# B-13 · Contact funnel P0 — build package

**Status:** issued as an inline work order (Arena 2 has no repo access).
**Architecture:** `contact-funnel-architecture-v0.1.md` §1–§14.
**Replaces:** `contact-and-lead-db-requirements-v1.0.md` where the two differ.
**Unblocks:** Contact row 9 · `/contact` deployability · the Privacy Notice's purpose list.

---

## 0. Build constraint

Deployment has not been executed. There is no live RDS, no verified SES domain, no provisioned secrets.

So the build targets **interfaces, not infrastructure**:

| Concern | P0 (now) | At deploy |
|---|---|---|
| Database | Postgres 16 in Docker, SQL migrations | RDS in `ap-south-1`, same migrations |
| Mail | Mailpit (SMTP catcher) | SES, verified domain |
| CRM | `CrmAdapter` → `LocalLogAdapter` | `CrmAdapter` → `HubSpotAdapter`, token from Secrets Manager |
| Abuse | self-hosted PoW, DB rate limits | same, plus WAF rule |

Nothing in P0 may import an AWS SDK at module scope in a way that breaks local start. Adapters are selected by env.

---

## 1. Schema — nine tables

```sql
create extension if not exists pgcrypto;

create table organisations (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  name_norm text not null,
  domain text,
  industry text,
  size_band text,
  institution_type text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create unique index org_domain_uq on organisations(domain) where domain is not null;
create index org_name_norm_idx on organisations(name_norm);

create table contacts (
  id uuid primary key default gen_random_uuid(),
  email_norm text not null unique,
  full_name text,
  role text,
  organisation_id uuid references organisations(id),
  first_seen timestamptz not null default now(),
  last_seen timestamptz not null default now(),
  status text not null default 'active'
    check (status in ('active','erased','suppressed')),
  consent_version text,
  erasure_requested_at timestamptz
);

create table submissions (
  id uuid primary key default gen_random_uuid(),
  contact_id uuid not null references contacts(id),
  organisation_id uuid references organisations(id),
  intent_key text not null,
  intent_raw text,
  source_page text,
  source_param text,
  payload jsonb not null default '{}'::jsonb,
  free_text text,
  priority smallint not null default 3,
  queue text not null,
  owner text,
  state text not null default 'new'
    check (state in ('new','acknowledged','in_conversation','qualified',
                     'proposal','procurement','won','lost','spam','duplicate','erased')),
  idempotency_key text not null unique,
  created_at timestamptz not null default now(),
  respond_by timestamptz,
  first_response_at timestamptz,
  closed_at timestamptz,
  close_reason text
);
create index sub_state_idx on submissions(state, created_at);
create index sub_contact_idx on submissions(contact_id);

create table consent_events (
  id uuid primary key default gen_random_uuid(),
  contact_id uuid not null references contacts(id),
  submission_id uuid references submissions(id),
  purpose text not null check (purpose in ('enquiry','marketing')),
  granted boolean not null,
  notice_version text not null,
  surface text not null check (surface in ('form','brochure')),
  ip_hash text,
  ua_hash text,
  created_at timestamptz not null default now(),
  withdrawn_at timestamptz
);
create index consent_contact_idx on consent_events(contact_id, purpose);

create table state_history (
  id uuid primary key default gen_random_uuid(),
  submission_id uuid not null references submissions(id),
  from_state text,
  to_state text not null,
  actor text not null,
  reason text,
  created_at timestamptz not null default now()
);

create table routing_rules (
  intent_key text primary key,
  queue text not null,
  priority smallint not null,
  sla_minutes int not null,
  notify_to text[] not null default '{}',
  active boolean not null default true
);

create table notifications (
  id uuid primary key default gen_random_uuid(),
  submission_id uuid not null references submissions(id),
  channel text not null,
  template text not null,
  provider_id text,
  status text not null check (status in ('queued','sent','failed')),
  error text,
  sent_at timestamptz
);

create table audit_log (
  id uuid primary key default gen_random_uuid(),
  actor text not null,
  action text not null,
  entity text not null,
  entity_id uuid,
  before jsonb,
  after jsonb,
  created_at timestamptz not null default now()
);

create table suppression (
  email_norm text primary key,
  reason text not null check (reason in ('erasure','marketing_optout','complaint')),
  created_at timestamptz not null default now()
);

create table mirror_map (
  entity_type text not null,
  local_id uuid not null,
  system text not null default 'hubspot',
  external_id text not null,
  synced_at timestamptz not null default now(),
  primary key (entity_type, local_id, system)
);

create table rate_events (
  id bigserial primary key,
  scope text not null,
  key_hash text not null,
  created_at timestamptz not null default now()
);
create index rate_events_lookup on rate_events(scope, key_hash, created_at);
```

**Append-only by policy:** `consent_events`, `state_history`, `audit_log`. No UPDATE or DELETE paths exist in application code.

---

## 2. Endpoint contract — `POST /api/contact`

Request:

```json
{
  "intent_key": "security-review",
  "source_page": "/security",
  "source_param": "security_closing_discuss",
  "contact": { "name": "…", "email": "…", "organisation": "…", "role": "…" },
  "fields": { "questionnaire_handoff": "…" },
  "free_text": "…",
  "consent": { "enquiry": true, "marketing": false },
  "notice_version": "2026-12",
  "hp": "",
  "pow": { "challenge": "…", "solution": 12345 },
  "idempotency_key": "uuid-v4"
}
```

Responses:

| Code | Body | When |
|---|---|---|
| 201 | `{ok:true, submission_id, received_at}` | stored |
| 200 | `{ok:true, submission_id, replayed:true}` | same idempotency key |
| 400 | `{ok:false, code:"invalid", fields:{…}}` | validation |
| 403 | `{ok:false, code:"challenge_failed"}` | PoW failed |
| 429 | `{ok:false, code:"rate_limited", retry_after}` | limits |
| 503 | `{ok:false, code:"store_unavailable"}` | DB unreachable |

**Never 200 with a success body over a failed write.** The client shows success only on 201/200-with-replay.

**Validation:** zod schema shared between client and server. `email` RFC-lite plus MX-free format check. `free_text` ≤ 4000 chars, HTML stripped. `name` ≤ 120. Body ≤ 32 KB. Origin header must equal the site origin.

**Anti-abuse:** `GET /api/contact/challenge` returns `{challenge, salt, difficulty}`; solution verified server-side within 5 minutes. `hp` non-empty → 400 `code:"invalid"` without a stored row. Rate limits: 5/IP-hour, 3/email-day, both from `rate_events`.

**IP handling:** `ip_hash = substr(hmac_sha256(ip, IP_PEPPER), 1, 16)`. Raw IP never stored, never logged.

---

## 3. Write path, in one transaction

1. normalise email → `email_norm`
2. `contacts` upsert on `email_norm`, touch `last_seen`
3. `organisations` upsert by domain, **excluding free-mail domains** (gmail, yahoo, outlook, hotmail, rediffmail, icloud, proton)
4. `submissions` insert; `respond_by` computed from `routing_rules` + business calendar (Mon–Fri, 09:00–19:00 IST; after-hours rolls to next business day)
5. `consent_events` insert — **two rows always**: `enquiry` (must be true) and `marketing` (true/false)
6. `state_history` insert (`→ new`, actor `system`)
7. `audit_log` insert (`submission.created`)
8. commit, then enqueue acknowledgement + mirror

**Dedupe:** same `email_norm` + same `intent_key` within 10 minutes → mark the new row `duplicate`, return the existing id.

---

## 4. Routing seeds

| intent_key | queue | priority | sla_minutes |
|---|---|---|---|
| security-review | founder | 1 | 540 |
| campus-briefing | founder | 1 | 540 |
| distribution-operation | founder | 1 | 540 |
| studio-requirement | founder | 2 | 540 |
| studio-agency | founder | 3 | 540 |
| evidence | founder | 2 | 540 |
| talk | founder | 3 | 540 |
| cohort | programme | 2 | 540 |
| fqp | programme | 2 | 540 |
| enrol | programme | 3 | 540 |

`540` minutes = same business day. **Target only — never printed on the page until measured for 30 days.**

---

## 5. Acknowledgement mail

Via `MailAdapter`. Template: received, what happens next, no response-time promise, no marketing, one line on consent withdrawal, no tracking pixel, plain text plus minimal HTML. Sent once per submission; `notifications` row records provider id.

**No SLA sentence.** The page's copy stays exactly as shipped.

---

## 6. HubSpot mirror

Worker run by cron, batch of 50 unsynced submissions, idempotent:

- contact upsert by email → `mirror_map`
- company upsert by domain → `mirror_map`
- deal create in the one pipeline, stage `New`
- `qt_` properties written; consent properties read-only in the UI
- state changes push stage updates using a stage-id map from config
- 429/5xx → exponential backoff, dead-letter at 5 attempts
- deletion on erasure (contact delete via API)

**Never** sends: passwords, tokens, learner data, marketing email.

---

## 7. Retention, erasure, audit

- **Retention job** nightly: submissions where `contacts.last_seen < now() - interval '12 months'` → PII nulled, `state='erased'`, audit row kept.
- **Erasure**: `npm run erase -- --email <x>` → null PII, `contacts.status='erased'`, `suppression` row, HubSpot delete, audit row with actor `admin`.
- **Suppression** blocks re-creation as `active`.
- **Audit** covers: creation, state change, erasure, consent withdrawal, mirror failure.

---

## 8. Page wiring

Remove the pre-launch block from `/contact`. States: idle · validating · submitting · success · error. Success renders on 201/200 only. 503 renders the honest failure sentence, **and the page remains deployable only when a real store answers**.

---

## 9. Acceptance — sixteen rows

| # | Row |
|---|---|
| 1 | nine tables exist, migrations idempotent, `migrate` from empty DB |
| 2 | 201 on valid submission; row count +1 |
| 3 | success body only over a committed row — kill the DB mid-request, expect 503 |
| 4 | two `consent_events` per submission; `enquiry` never false |
| 5 | marketing unticked by default; server stores false unless sent true |
| 6 | idempotency: same key twice → one row, 200 replay |
| 7 | dedupe: same email+intent within 10 min → `duplicate`, existing id |
| 8 | 5/IP-hour and 3/email-day enforced; 429 with `retry_after` |
| 9 | honeypot filled → 400, zero rows |
| 10 | PoW: wrong solution → 403; expired → 403 |
| 11 | raw IP absent from all tables and all logs; only 16-char hash |
| 12 | `respond_by` respects business calendar (Fri 19:30 → Mon 19:00) |
| 13 | ack mail sent once, contains no time promise, no pixel |
| 14 | mirror idempotent: run twice → one contact, one company, one deal |
| 15 | erasure nulls PII, writes suppression + audit, removes CRM contact |
| 16 | retention job purges >12 months idle, keeps audit |

**Logs discipline:** every acceptance run greps the full log output for the test email address and the free-text marker; a hit is a fail.

---

## 10. Out of scope for P0

Internal admin UI · SLA breach alerting · dashboards · brochure modal · attribution · scoring · WAF · CDN. P1 items, in that order.

---

## 11. Still needing the Founder

| # | Item | Blocks |
|---|---|---|
| OPEN-3a | Who owns first response | The name in `owner`; SLA is unenforceable without it |
| OPEN-5 | Grievance officer | Privacy Notice + grievance page |
| OPEN-6 | HubSpot data-hosting region | Privacy Notice processor wording |
| OPEN-7 | Fallback address | Contact row 9 deployability |

None of these block P0 construction. All block the deploy.

---

## 12. Stack correction — TanStack Start / Nitro, not Next.js

The repository runs **TanStack Start on Nitro**. §0 named Next.js; superseded. The API contract in §2 is unchanged — only its host changes.

| Concern | Implementation |
|---|---|
| Routes | `src/routes/api/contact.ts` (POST), `src/routes/api/contact/challenge.ts` (GET) — TanStack file-based server routes exporting handlers |
| Runtime | Nitro Node server preset. `pg` is pure JS, no native build step |
| DB access | Module-scope `Pool` singleton (`max: 5`), never per-request |
| Adapters | `src/server/{db,mail,crm}/` — imported only inside route handlers, never from a component |
| Secrets | `process.env` read inside handlers. **`import.meta.env.VITE_*` is client-exposed and must never hold one** |
| Body limit | Check `Content-Length` before parsing; reject > 32 KB |
| Timeouts | `statement_timeout` and `lock_timeout` set per connection |

**Rejected:** a separate Next.js service behind a proxy. Two servers to deploy, two dependency trees, an extra failure point, and a cookie/origin boundary for no benefit.

**Watch items:** ensure the adapters never reach the client bundle (a server module imported by a component is a leaked secret waiting to happen); confirm the Nitro preset the site actually deploys with before writing the SES/RDS wiring.

---

## 13. Consent controls — exact wording

Consent controls are **form chrome, not page copy**: the nine sections and their text are untouched.

### Purpose notice — small text above the checkboxes

> We use what you send here to reply to your enquiry, and to keep a record of it for 12 months from your last contact with us. Never for anything else. Your details are stored in India, and a working copy is mirrored to our CRM workspace (HubSpot), which is hosted outside India, so our team can follow up. We never use your data to train AI models. To correct or delete it, see the Privacy Notice.

### Checkbox 1 — required

> I agree to Quintuple contacting me about this enquiry.

### Checkbox 2 — optional, unticked by default

> Also send me occasional updates about Quintuple's work. I can withdraw this at any time.

### Withdrawal line — below the checkboxes

> You can withdraw either consent at any time by replying to any email from us, or by writing to the address in our Privacy Notice.

### Rules

1. **Two controls, never one.** Marketing is never bundled with enquiry consent.
2. **Never pre-ticked**, never required-as-a-condition for the second.
3. Enquiry consent **must** be true to submit; marketing stores exactly what was sent.
4. Both write `consent_events` rows with `notice_version = "2026-12"`.
5. Every non-transactional email carries the withdrawal line.
6. `notice_version` changes whenever the purpose notice changes — a consent record pointing at a version nobody can produce is not evidence.

**Pending:** the notice names no grievance officer. DPDP requires one to be named and reachable, so this line is added to the notice the moment `OPEN-5` is answered. Until then the Privacy Notice carries the gap.

**Note on region wording:** the notice says *"hosted outside India"* rather than naming a country. That is true whatever `OPEN-6` returns, and it does not have to be rewritten when the data-hosting setting is confirmed.

---

## 14. P0 shipped + three rows rescoped

Twelve of sixteen rows pass fully. Three pass only against substitutes:

| Row | Passed | Not tested | Rescoped to |
|---|---|---|---|
| 13 ack mail | local SMTP catcher | Mailpit path, SES | **13a** adapter contract with fake · **13b** real SES delivery |
| 14 mirror | `LocalLogAdapter` | `HubSpotAdapter` | **14a** adapter contract with mock HTTP · **14b** live portal |
| 16 retention | manual invocation | nightly scheduling | **16a** job logic · **16b** schedule fires |

**That is my over-scope, not Arena 2's.** I wrote rows requiring infrastructure I knew did not exist. Running total of over-scoped rows in this build: **ten**.

### One honesty gap worth naming

SMTP cannot guarantee exactly-once delivery across a crash between send and mark-sent. Most teams discover this as an occasional double acknowledgement. The fix is not a promise — it is a state machine:

```
queued → sending → sent
                 → failed
unique (submission_id, template)
```

Janitor retries rows stuck in `sending` older than 10 minutes, **maximum two attempts**, then `failed` and a `notifications` audit line. The system is at-least-once, and says so.

### Two pre-deploy blockers the report surfaced

1. **`npm audit` findings untriaged.** No release with unresolved high or critical findings.
2. **`SERVER_PRESET` is listed as a runtime variable**, which means the deploy target is still unconfirmed — and pool sizing, cron mechanism and cold-start behaviour all depend on it.

### What P0 did not build

`HubSpotAdapter` (only the interface and the local implementation exist), the nightly schedule, and the notification state machine. All three are P0.5.

---

## 15. Preset confirmed — node-server, systemd timers

Deployment metadata returned 403, so the preset is confirmed by **decision**, not by record: **node-server**. Jobs run as systemd timers on the host, not EventBridge.

Three consequences that shape the implementation:

1. **The host timezone must be `Asia/Kolkata`.** systemd `OnCalendar` uses system local time; an unset TZ silently shifts the retention job. Interval timers (`OnUnitActiveSec`) are TZ-independent and are used for the two frequent jobs.
2. **Jobs must take a Postgres advisory lock.** `pg_try_advisory_lock(hashtext('job:<name>'))` at start, release at end. Without it, a manual run and a timer run can execute the same batch twice — the mirror is idempotent, but the acknowledgement janitor is not.
3. **Jobs use their own pool, `max: 2`.** node-server shares one process with the web app; a job borrowing from the request pool under load is how a lead form times out at 6pm.

**Unit files:** `quintt-contact-mirror`, `quintt-contact-notifications`, `quintt-contact-retention`. Env from `/etc/quintt/contact.env`, mode `0600`, root-owned. Direct `node` invocation of built entry points, not `npm run` — npm adds a process layer that complicates signal handling and logs.

**Retention uses `Persistent=true`** so a missed 02:30 run catches up after a reboot; the two interval timers do not, because catching up is meaningless for a five-minute sync.

---

## 16. P0.5 shipped + audit triage rule

240 tests. Job locks, crash recovery, notification retries and mocked HubSpot all exercised locally. Two Arena 2 corrections accepted without argument: the retry counter must not misclassify exhausted rows as dead letters, and a failed `sent` write must stay recoverable rather than strand a row.

### Audit triage rule — dev/test findings

Two critical and one moderate, all in dev/test tooling. Acceptable **only if all three hold**, each proven in the report:

1. The package appears in `devDependencies`, never in `dependencies`.
2. `npm ls <package> --omit=dev` returns empty.
3. Grepping the built output for the package name returns nothing.

If any of the three fails, it is a release blocker regardless of how it is described.

### A path problem I introduced

The units run `node dist/jobs/*.mjs`. **Nitro's build output is `.output/server/index.mjs`** — `dist/jobs/` will not exist unless it is built deliberately. So either the job entry points are compiled by a separate step into `dist/jobs/`, or the units point at real paths in the Nitro output. **Arena 2 reports the actual emitted paths and the units are corrected to match.** A unit referencing a file that does not exist fails at 02:30 with nobody watching.

### Verification available without a host

`systemd-analyze verify /etc/systemd/system/quintt-contact-*.service` validates unit syntax and paths on any Linux box, no activation and no timezone change required.

---

## 17. Audit criterion corrected — and sandbox limitation recorded

### The rule was wrong, not the packages

§16 criterion 1 said "appears in `devDependencies`". `@vitest/mocker` and `tinypool` are **transitive** dev dependencies — never listed directly by anyone, pulled in by vitest. The criterion excluded the entire transitive dev tree, which is most of it.

**Corrected criterion:**

> The package must be **unreachable from the production dependency graph** — proven by `npm ls <package> --omit=dev` returning empty, and by its absence from the build output.

Dev-only transitive packages pass. That is now the eleventh over-scoped row in this build, and the most avoidable: the question was never "is it in `devDependencies`", it was "can it ship".

**Expected outcome:** both findings pass, because vitest and tinypool exist only in the test runner. If either appears in `.output/`, that is a genuine blocker.

### Sandbox verification is not a failure

`systemd-analyze verify` exited 1 because `/usr/bin/node` does not exist in the sandbox. The unit text is correct; the sandbox is not a host. Recorded as an environment limitation, not a defect.

**Host checklist — four checks, all trivial on the real box:**

1. `command -v node` and confirm it equals the `ExecStart` path
2. `systemd-analyze verify /etc/systemd/system/quintt-contact-*.service` → exit 0
3. `timedatectl status` shows `Asia/Kolkata`
4. `systemctl list-timers 'quintt-contact-*'` shows three timers with a next run
