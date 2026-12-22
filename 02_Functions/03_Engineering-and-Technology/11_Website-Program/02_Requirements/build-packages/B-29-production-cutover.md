# B-29 · Production cutover — v1.0.3 serving www.quintt.co.in

**2026-12-22 00:11 UTC.** The public site moved from `candidate-2a41994` to release **`v1.0.3`
(`e80d074`)**, built on the host for `linux-arm64`.

## What changed

| Item | Before | After |
|---|---|---|
| Unit | base + drop-in `90-candidate-2a41994.conf` | one base unit, no drop-ins |
| WorkingDirectory / ExecStart | `/opt/quintt/releases/candidate-2a41994` | `/opt/quintt/current` |
| Node | `node-22` on the candidate path | `node-22` on the symlink |
| Environment | none | `EnvironmentFile=/etc/quintt/website.env` |
| Port | 3000 | 3000 (unchanged — nginx untouched) |

`/opt/quintt/current` → `/opt/quintt/releases/v1.0.3`. Every future deploy is `ln -sfn` + restart.

**No nginx change was required.** `quintt-website.conf` already carried
`proxy_set_header X-Forwarded-For $remote_addr;` — a replace, not an append — so the hashed client IP
cannot be forged. That was verified before cutover, not assumed.

## Verified after cutover, at the public hostname

```
https://www.quintt.co.in/                      200
<title>Quintuple Technology | Governed AI Infrastructure
/assets/brochure/…-individual-v2.0.pdf         404
/stats/script.js                               404
```

Earlier, on the second port before switching: `home 200`, `mindfleet 200`, `pdf-direct 404`,
`api-get 400`, `stats-js 404`. `POST /api/brochure` → `405` (it is a GET endpoint).

## Rollback, retained

`/root/quintt-website.service.base.bak` and `/root/90-candidate-2a41994.conf.bak` reproduce the old
service exactly. `/opt/quintt/releases/candidate-2a41994` is untouched.

## Environment — `/etc/quintt/website.env`, mode 600, root-owned

Read by systemd as root and passed in, so a `DynamicUser` service never needs file permission on it.
`global-bundle.pem` is 644 at `/etc/quintt/` for the `sslrootcert` parameter.

Secrets generated on the host and never transmitted: `db.pass`, `pow.secret`, `ip.pepper`,
`brochure.secret` — all in `/etc/quintt/`, 600.

## Not yet done

- Three systemd timers (notifications, mirror, retention).
- One real enquiry, verified in SQL: submission + two consent rows + notification + brochure token.
- SMTP credentials — `MAIL_ADAPTER=smtp` with no host configured means notifications will fail.
- `CRM_ADAPTER=local-log` — HubSpot mirror deliberately off until token, pipeline and stage map exist.
- Two Fly DNS records still in Wix.
- `learn.quintt.co.in` still on `15.252.127.161`; its 301 to the Academy host is deferred to launch.

## The acceptance harness cannot run here

`scripts/contact/acceptance.ts` requires **both** `CONTACT_TEST_DISPOSABLE=yes` **and** a database whose
host is `localhost`/`127.0.0.1`. It is a development harness, by design unrunnable against RDS. The
proof of the funnel is therefore a real enquiry plus SQL, not that script.

**Never put `CONTACT_TEST_DISPOSABLE` in the production env file** — it is the interlock that stops a
test script from writing to, or clearing, real tables.

## Appendix 1 — the 502, and the rule it produced

Rebuilding in place as root left `.output/server/index.mjs` at **mode 600, owner root**. The service runs as
a `DynamicUser`, so it could not read the file and Node reported `MODULE_NOT_FOUND` — a misleading error
that reads like a missing artefact rather than a permission denial.

Compounding it: 39 consecutive failed starts tripped systemd's rate limiter, so `systemctl restart` became
a no-op and the rollback to `candidate-2a41994` appeared to fail as well. `systemctl reset-failed` is
required before the unit will start again.

**Deploy procedure, now mandatory:**

```bash
sudo chmod -R a+rX <release>/.output <release>/dist     # after every build
sudo systemctl reset-failed quintt-website.service      # after any crash loop
```

A drop-in `/etc/systemd/system/quintt-website.service.d/10-startlimit.conf` with
`StartLimitIntervalSec=0` removes the lockout risk permanently.

## Appendix 2 — the contact API contract, read from a validator response

`POST /api/contact` with an empty body and `Origin: https://www.quintt.co.in` returns **400**, not 403:

```json
{"ok":false,"code":"invalid","fields":{"intent_key":"Invalid","contact":"Invalid","consent":"Invalid",
 "notice_version":"Invalid","pow":"Invalid","idempotency_key":"Invalid","consent.enquiry":"Invalid"}}
```

Two conclusions. The origin gate passed. And the submit contract requires exactly: `intent_key`,
`contact`, `consent`, `notice_version`, `pow`, `idempotency_key`, and `consent.enquiry`.

**A 400 here is a pass.** It means the request reached the handler. A 403 would mean `SITE_ORIGIN`
comparison failed; a 500 would mean the handler reached for the database or a secret and missed.

## Appendix 3 — the 503, and the trap it came from

`POST /api/contact` returned **503** with a JSON body and wrote nothing. The cause was a directory mode I had
set myself:

```
sudo install -d -m 700 /etc/quintt
```

systemd reads `EnvironmentFile=` **as root**, so every variable arrived correctly — which is why the app
started and served pages. But `sslrootcert=/etc/quintt/global-bundle.pem` is opened by the **application at
runtime as a `DynamicUser`**, which cannot traverse a mode-700 directory. The database connection failed on
the CA file, and the handler answered 503.

**Rule:** a directory holding secrets is not a directory holding only secrets. Anything the service must
*open* — CA bundles, static assets, certificates — needs a traversable path (`755` directory, `644` file),
while secret *values* can stay at `600` because systemd reads them and passes them through the environment.

## Funnel proven end to end — 2026-12-22

- One real enquiry from a browser on an iPhone: **`submissions` = 1**.
- Brochure downloaded successfully through a signed token.
- `POST /api/contact` with an empty body returns 400 naming seven required fields; the same route with a
  real browser payload returns success. Origin gate, proof-of-work and schema all exercised.

The remaining gap is delivery: `MAIL_ADAPTER=smtp` with no SMTP host configured means the notification job
cannot succeed, so emails are not yet sent. The enquiry itself is stored, so nothing is lost.

## Appendix 4 — mail and CRM live, and the undocumented schema prerequisite

**SES:** `verify()` and `sendMail()` both succeeded against
`email-smtp.ap-south-1.amazonaws.com:587` (STARTTLS). Both failed notifications were requeued from
`status='failed'` to `'queued'` and reached `sent` with provider ids.

**HubSpot:** service keys have replaced private apps on this account; a plain
`Authorization: Bearer <key>` works unchanged, so no code change was needed. Pipeline is
`default` ("Academy Enrollment Sales") with stages `4878871246` New · `4878871247` Acknowledged ·
`4878871248` In conversation · `4878871249` Qualified · `4878871250` Proposal sent ·
`4878871251` Procurement / PO · `4878871252` Closed won · `closedlost` Closed Lost.
First mirrored records: contact, company and deal with numeric HubSpot ids.

### The prerequisite nobody documented

`createDeal` writes **nine** custom deal properties: `qt_intent`, `qt_source_page`, `qt_source_param`,
`qt_queue`, `qt_priority`, `qt_state`, `qt_submission_id`, `qt_consent_version`, `qt_consent_at`.
If any is missing, HubSpot returns `PROPERTY_DOES_NOT_EXIST` — a 400, which the adapter treats as
**non-retryable**:

```ts
const attempts = error instanceof CrmError && !error.retryable ? 5 : row.failures+1;
```

So a single attempt jumps straight to `attempt: 5, dead_letter: true` and the mirror silently never runs
again. Symptom from outside: the job logs `contact job complete` and exits 0. **The only place the failure
is visible is `audit_log` where `action='mirror.failed'`.** Any future mirror problem should be diagnosed
there first, not from the unit's exit status.

### State vocabulary (submissions_state_check)

`new`, `acknowledged`, `in_conversation`, `qualified`, `proposal`, `procurement`, `won`, `lost`, `spam`,
`duplicate`, `erased`. The worker excludes `spam`, `duplicate` and `erased` from mirroring — correct, since
a deal for an erased contact would be a compliance problem rather than a reporting one.

`CRM_STAGE_MAP` must cover every state the funnel can reach; a missing key throws `CrmError` and the
adapter falls back to `{}` if the JSON fails to parse, which fails the same way.
