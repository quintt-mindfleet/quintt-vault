# B-27 · AWS deployment plan — website, Academy launch host, and the shared database

**Status:** issued 2026-12-21. Founder decisions: same cluster + new database; nginx on the existing
EC2 for the launch page; technical approach delegated.

## 1. What exists

| Resource | Value |
|---|---|
| EC2 `website-prod` | `i-0314d4a233bfe89d7`, t4g.small (arm64), AL2023, ap-south-1c, VPC `vpc-0253b48cf072eeb6a` |
| Public IP | `65.0.128.242` — **auto-assigned, no Elastic IP** |
| IAM role | `website-ec2-ssm-role` — SSM access exists, so secrets go in Parameter Store |
| RDS | Aurora PostgreSQL `academy-prod`, 1 × db.t4g.medium, ap-south-1c, ~$64/month |

## 2. DNS as it actually stands (Wix)

| Record | Points at | Action |
|---|---|---|
| `quintt.co.in` A | `213.188.213.251` (Fly.io — `_fly-ownership` TXT confirms) | **leave** |
| `www.quintt.co.in` A | `65.0.128.242` (the EC2) | **change** to the new Elastic IP |
| `learn.quintt.co.in` A | `15.252.127.161` | **leave until Academy launches** — see §3 |
| `www.learn.quintt.co.in` A | `15.252.127.161` | same |
| `api.quintt.co.in` A | `15.252.127.161` | leave |
| `app` / `portfolio` / `try` CNAME | Vercel | leave |
| `login` CNAME | Okta trial | leave |
| `www.academy.quintt.co.in` | **does not exist** | **create** → EC2 |
| `academy.quintt.co.in` | **does not exist** | **create** → EC2 |

## 3. The host I will not repoint yet

`learn.quintt.co.in` points at `15.252.127.161`, the same host as `api` and `www.learn`. Something is
serving there today. The approved plan was `learn` → 301 → `www.academy.quintt.co.in`, and **that is now
deferred to Academy launch.**

Redirecting a working host to a "launching soon" page is a downgrade, not a fix, and the new site's Enrol
does not go through `learn` at all — it points at `www.academy.quintt.co.in` directly. So `learn` keeps
doing whatever it does until the platform is live at the canonical host; then it becomes a 301, as
designed.

**Before any of that:** confirm what `learn` serves. If it is idle or a dead staging build, flip it early.

## 4. Elastic IP — and its one consequence

Attach an EIP to `website-prod`. Auto-assigned public IPs change on stop/start and on some maintenance
events; when it changes, `www.quintt.co.in` points at nothing and the site is down until someone notices.

**Consequence:** the EIP is a *new* address, so `www.quintt.co.in` must be updated to it. TTL is 1 hour.
Sequence the DNS change before the deploy, not after.

## 5. Certificates

**Launch host:** Let's Encrypt via HTTP-01, one certificate with three SANs —
`www.academy.quintt.co.in`, `academy.quintt.co.in`, `learn.quintt.co.in` (add the last only when it is
repointed). HTTP-01 needs port 80 reachable and the A record in place, so DNS first, cert second.

**`www.quintt.co.in`:** an existing certificate is in place. **Check its renewal method.** Wix DNS plus an
`_acme-challenge.www` TXT record suggests DNS-01, and a manual DNS-01 renewal expires in 90 days without
anyone touching it. Once the host is on a box we control with port 80 open, move renewal to HTTP-01.

`_acme-challenge.quintt.co.in` is CNAMEd to `flydns.net`, so DNS-01 for the apex belongs to Fly, not us.
Not a problem for the hosts we are configuring.

## 6. Database — decided

One cluster, one new database:

```
CREATE DATABASE quintt_website;
CREATE ROLE website_app LOGIN PASSWORD '…';      -- owns nothing in the academy databases
GRANT CONNECT ON DATABASE quintt_website TO website_app;
```

- Website user must not reach academy databases; academy user must not reach `quintt_website`.
- `PGSSLMODE=require` in the connection string.
- Security group: 5432 **from the EC2 security group only**, never `0.0.0.0/0`.
- Cost: **$0 additional compute.** The $64 is per instance, and there is no second instance.
- Snapshot the cluster before migration 005. Migration touches `quintt_website` only.

## 7. Server layout

```
/opt/quintt/releases/v1.0.3/        build, made on the host (linux-arm64)
/opt/quintt/current -> releases/v1.0.3
/etc/systemd/system/quintt-website.service      node .output/server/index.mjs, port 3000
/etc/nginx/sites-enabled/quintt                 www.quintt.co.in → 127.0.0.1:3000
/etc/nginx/sites-enabled/academy-launch         www.academy.* → /srv/academy-launch, and 301s
```

- **Build on the instance.** The Mac produces `darwin-x64`; the host is `linux-arm64`. Node 22 is packaged
  for AL2023 (`dnf install nodejs22`), which satisfies `engines` without overriding it.
- Secrets: SSM Parameter Store, SecureString — `DATABASE_URL`, `BROCHURE_TOKEN_SECRET`, SMTP credentials,
  `RELEASE_IDENTITY=v1.0.3`.
- SSH closed; use Session Manager. 80 and 443 open.
- Rollback: re-point `current` and restart. Ten seconds. Keep the previous release one week.

## 8. Order

1. EIP → update `www.quintt.co.in` → wait for TTL.
2. `CREATE DATABASE` + role + grants; snapshot.
3. Migration 005 against `quintt_website`; run twice, second run applies nothing.
4. Deploy `v1.0.3` to a new release directory; build on the host; systemd + nginx; site not yet serving.
5. Create `www.academy` + `academy` A records → EIP. Cert with SANs. Deploy the three static files.
6. Verify: `www.academy` 200 with valid cert; `academy` 301. Every Enrol control resolves.
7. Cut `current` to `v1.0.3`; reload nginx.
8. Live smoke: one real enquiry → submission row + two consent rows + CRM mirror + brochure token + eight-page PDF; direct PDF path 404; `/stats/script.js` 404.
9. Retention dry run.
10. Old release directory retained one week, then removed.

---

## Discovery on the host — 2026-12-21

```
nginx.service              active running
quintt-website.service     active running   "Quintuple website interim v1.0.2"
/opt/quintt                exists
/var/www                   absent
/etc/letsencrypt/live      absent
/etc/nginx/sites-enabled   no output (likely absent on AL2023)
```

**Conclusion:** nginx terminates and `quintt-website.service` runs the Node process. The deployment is a
**swap**, not a new build-out: new release directory, updated unit, nginx reload.

**Open, and needed before the runbook is final:**

1. Where the nginx server blocks live (`/etc/nginx/conf.d/` is the AL2023 convention) and what
   `server_name` / `proxy_pass` they contain.
2. **Where TLS for `www.quintt.co.in` comes from.** `/etc/letsencrypt` is absent, so it is not certbot in
   the default location. Until this is known, the certificate renewal question is unanswered.
3. The unit's `ExecStart`, `WorkingDirectory`, `User` and `EnvironmentFile` — the swap must match them.
4. Node version on the host (`engines` requires 22.x).
5. **Free memory.** t4g.small is 2 GB. A vite + nitro production build can exhaust that; add a 2 GB
   swapfile before the first on-host build rather than discovering it during the cutover.

## Host facts — 2026-12-21, from `systemctl cat` and nginx

**Base unit** `quintt-website.service`: `/usr/bin/node`, port 3000 on 127.0.0.1, `DynamicUser=yes`,
`ProtectSystem=strict`, `ProtectHome=yes`, `PrivateTmp=yes`, `Restart=on-failure`.

**Drop-in** `90-candidate-2a41994.conf`: overrides `WorkingDirectory` and `ExecStart` to
`/opt/quintt/releases/candidate-2a41994` with `/usr/bin/node-22`.

### Finding — production runs a candidate

The live site is **`candidate-2a41994`**, and `2a41994` is one of the six pre-rebuild commits sitting
unpushed on the operator's `main`. So:

1. Production is not a tagged release. It is a candidate build of a tree that exists in one place.
2. The unit has **two sources of truth** — a base unit naming `interim-v1.0.2` and a drop-in naming a
   candidate. Anyone reading the base unit draws the wrong conclusion, as this document did.

**Fix in the same change that deploys:** delete the drop-in, point the base unit at
`/opt/quintt/current`, and let the symlink carry the version. One source of truth.

### Node on the host

`node -v` → **v22.23.4**; `/usr/bin/node-22` proven by the running process. `engines: 22.x` is satisfied
natively. Keep `/usr/bin/node-22` in `ExecStart` — it is the binary with a working process behind it.

### Swap

1840 MB RAM, 1350 MB available, no swap at discovery. 1.3 GB swapfile created and in `/etc/fstab`.
Confirm with `free -m` that it is active before the first on-host build.

### TLS — correction to §5

`/etc/letsencrypt` appeared absent because a non-root `ls` cannot read it. nginx serves
`/etc/letsencrypt/live/www.quintt.co.in/{fullchain,privkey}.pem`, so **certbot is installed and issuing**.
Renewal must still be confirmed: `sudo certbot certificates` and the `certbot.timer` state.

---

## Addendum — Fly.io is decommissioned; the apex must move to AWS

Founder 2026-12-21: *all deployment happens on AWS only; Fly was decommissioned long ago.*

**Consequence:** `quintt.co.in` A → `213.188.213.251` (Fly) points at a retired host. The apex has been
answering nothing, while `www` answers correctly. The domain root is the URL people type.

### Records to remove — after the apex works, not before

| Record | Why it exists | Remove when |
|---|---|---|
| `quintt.co.in` A → `213.188.213.251` | Fly app | replaced by `43.204.70.17` |
| `_acme-challenge.quintt.co.in` CNAME → `quintt.co.in.yjzm3r6.flydns.net` | Fly-managed DNS-01 validation | after `certbot renew --dry-run` passes on HTTP-01 |
| `_fly-ownership.www.quintt.co.in` TXT | Fly domain ownership proof | immediately, harmless either way |

**Order is not optional.** Point the apex at the box and confirm the certificate covers it *first*;
remove the Fly validation CNAME *last*, once renewal no longer depends on it.

### Apex on the EC2

`quintt.co.in` → `43.204.70.17`, nginx returns `301 → https://www.quintt.co.in`, certificate expanded to
carry both names. This replaces Fly's redirect with one we control and can see.

### Records that stay

`api`, `learn`, `www.learn` → `15.252.127.161`; MX → Zoho; SPF (Zoho, SES, `send`/`mail`, zeptomail,
resend); the three SES DKIMs; `login` → Okta; `app`, `portfolio`, `try` → Vercel (pending Founder
confirmation on which of these are still live).

## Build on the host — 2026-12-21, succeeded

- Deploy key added read-only; clone + `git checkout v1.0.3` → `e80d074`.
- Swap 1286 MB active; `npm ci`, `npm run build` → **Nitro preset node-server, linux-arm64**.
- `.output/assets/brochure/` — four PDFs, 404,360–404,890 bytes each.
- `dist/academy-launch/` — `index.html` 2,080 · `styles.css` 3,915 · `academy-background.webp` 18,214.

The artefact is built by the same architecture that will run it, which was the point of building on the
host rather than on the Mac.

**Still required before the unit is repointed:** the environment variable names the app actually reads,
and the migration command. Neither may be guessed.
