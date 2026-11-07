---
title: "BUILD-FE-041 — Go-Live Runbook"
type: build-packet
status: ready-to-relay
version: v1.0
last_updated: 2026-11-08
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [ctopod, pmopod]
related:
  - "[[BUILD-FE-040-release-packet-v1.0]]"
  - "[[build-fe-040-implementation-review-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/Build-Packets/BUILD-FE-041-go-live-runbook-v1.0.md
tags: [website-program, build-packet, runbook, launch]
---

# BUILD-FE-041 — Go-Live Runbook

**No new pages. No new components.** This is the operational sequence for putting the site live on AWS, and the checks that prove it is working.

Nothing here is design. Everything here is the difference between a site that is deployed and a site that is verified.

---

## 1. First, a correction

`BUILD-FE-040` §8 expected **21** sitemap entries. The correct launch figure is **17**, and the current tree has exactly 17.

The 21 counted route *files* — 17 public pages, plus `404` and `500` (never indexable), plus `/status` and `/kaniyan`. Those last two are **P1, out of scope until launch**: `website-archetype-and-component-specs` §2, *"`/kaniyan`, `/careers`, `/status` are P1 and out of scope until launch."*

**The build account was right to refuse to invent four pages.** A 17-entry sitemap is complete. Nothing is missing; my arithmetic was.

`FE-040` §8 is corrected, and §11 records why.

---

## 2. What is already done

For the record, so nothing here reopens closed work:

| Item | State |
|---|---|
| GA4, Meta Pixel, `/api/events` | **Deleted** — not disabled |
| Umami | Implemented, optional, four funnel events |
| Release identity, `/healthz`, security headers | In place on static and dynamic responses |
| `public/` | **2.1 MB**, down from 30 MB |
| Runtime audit (`--omit=dev`) | **1 moderate**, down from 11 including 7 critical |
| CI | **Passing** — first CI this repository has ever had |
| Tests | 28 passing |
| Five legacy 301s, 404 handling | Verified locally |

That is a materially safer repository than the one the audit found.

---

## 3. Pre-cutover — the build account

### 3.1 Build-time environment

`VITE_*` variables are **baked at build time**. Setting them at runtime does nothing.

| Variable | Needed for | If absent |
|---|---|---|
| `VITE_SUPABASE_URL` | Contact form | Form renders, submission fails visibly |
| `VITE_SUPABASE_ANON_KEY` | Contact form | Same |
| `VITE_UMAMI_SCRIPT_URL` | Analytics | No analytics; site unaffected |
| `VITE_UMAMI_WEBSITE_ID` | Analytics | Same |

Verify by grepping the built output for the Supabase host — not by trusting a dashboard:

```bash
grep -r "zhjwxamqeypgtvbvwcpd" .output/ | head
```

One match, in the client bundle, means the URL was baked. Zero matches means the form will fail in production while working locally.

### 3.2 Image

```bash
docker build --build-arg GIT_SHA=$(git rev-parse --short HEAD) -t quintt-web:$GIT_SHA .
docker run -p 3000:3000 -e PORT=3000 quintt-web:$GIT_SHA
curl -sI localhost:3000/ | grep -i x-release   # must be the SHA
curl -sf localhost:3000/healthz | jq .         # {"ok":true,...}
```

If `X-Release` reads `unknown`, the build arg did not reach the build stage. Fix that before pushing the image — it is the only way to answer "what is deployed" later.

---

## 4. Umami — the part that is still unset

Umami is implemented but has no instance and no settings. Two paths:

**Recommended — self-hosted in `ap-south-1`**, alongside everything else:

1. Deploy Umami (container + Postgres) in the same AWS account and region.
2. Put it behind the site's domain, not a `*.amazonaws.com` host: **`/stats/script.js` and `/stats/api/send` proxied through the app or the load balancer.**
3. Set `VITE_UMAMI_SCRIPT_URL=/stats/script.js` and the website id at build time.

**Why the proxy matters:** a script tag pointing at a third-party origin makes the `/cookies` page false on the day it publishes. The page claims a first-party aggregate measurement; a subdomain or vendor domain can be argued either way, and a different registrable domain cannot.

**Then correct `/cookies` to match reality.** Umami is cookieless — so the row claiming a *"30-day"* duration is wrong. It should read that no cookie is set and a random session identifier is held for the visit only.

**Do the page last, after the instance exists.** Writing the page from the intention rather than the implementation is how a site ends up misdescribing itself.

---

## 5. Cutover — the engineering team

### 5.1 Background

The repository still targets **Fly.io in Singapore**. Nothing in FE-040 changed that; it was out of scope. C20 — India residency — stays unpublished until this section is complete.

### 5.2 Sequence

| # | Step | Note |
|---|---|---|
| 1 | **Lower DNS TTL to 60s, 24h before** | Skipping this turns a rollback into an hour of waiting |
| 2 | Provision in **`ap-south-1`**: container host, load balancer, ACM certificate | Target shape in `BUILD-FE-033` §14.7 |
| 3 | Health check → **`/healthz`**, 200, 30s interval, 20s start period | Not `/` |
| 4 | Deploy the image; pass runtime env | `PORT`, `NODE_ENV`, `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` |
| 5 | Verify on the **AWS hostname**, before DNS | `curl -sI https://<lb>.elb.amazonaws.com/healthz` |
| 6 | Switch DNS; keep the Fly app running | It is the rollback |
| 7 | Run §6 in full | |
| 8 | Reduce Fly to zero only after 48 hours clean | |

### 5.3 Rollback

DNS back to Fly. The app has not been modified since `0c18213`, so the Fly deployment still serves the previous build — but note it serves the build **from before FE-040**, which includes the old analytics adapters. A rollback is a rollback: correct, and not a resting state.

---

## 6. Verification — run in this order, paste the output

```bash
BASE=https://www.quintt.co.in

# 1 — Identity. Proves what is running.
curl -sI $BASE/ | grep -i x-release             # a commit SHA, not "unknown"
curl -sI $BASE/ | grep -i strict-transport      # HSTS
curl -sI $BASE/ | grep -iE "x-frame|referrer|permissions|x-content"

# 2 — Health
curl -sf $BASE/healthz | jq .                   # ok:true, sha, built

# 3 — Retired routes. All five, permanent.
for p in /edu-os /distributor-os /mindfleet /mindfleet/edu-os /mindfleet/distributor-os; do
  printf "%-28s %s\n" "$p" "$(curl -s -o /dev/null -w "%{http_code} %{redirect_url}" $BASE$p)"
done                                            # 301 + correct target, 5 for 5

# 4 — Discovery. 17, and none retired.
curl -s $BASE/sitemap.xml | grep -c "<loc>"                              # 17
curl -s $BASE/sitemap.xml | grep -cE "mindfleet|edu-os|distributor-os"   # 0
curl -s $BASE/llms.txt | grep -c "Edu OS"                                # 0

# 5 — The funnel. The only check that proves the business works.
curl -s -X POST $BASE/functions/v1/contact-submit \
  -H 'Content-Type: application/json' \
  -d '{"name":"Go Live Check","email":"golive@example.invalid","interest":"other","message":"post-deploy verification","source_route":"/contact","consent":true}'
# {"ok":true,"submissionId":"..."}
```

Then, in a browser:

1. Submit the real form on `/contact`. Confirm the success screen shows a reference.
2. Confirm the row in `enquiries`, then **delete it** and confirm zero rows.
3. Block the network in devtools and submit. **Confirm the site shows an error, not success.** This is the failure mode the whole rebuild was built to remove — test it once, deliberately.
4. Load `/`, `/academy/programme`, `/proof` on a throttled mobile profile. Record LCP, INP, CLS.
5. Tab through `/` — every link and control in reading order, focus ring visible throughout.

Step 3 is the one people skip. It is also the one that failed silently for the entire life of the previous site.

---

## 7. First 48 hours

| Watch | Threshold | Action |
|---|---|---|
| Form failures | Any unexplained | Check function logs; an unexplained failure means the client and the schema disagree again |
| `429` responses | Any cluster | Global throttle tripping at 60/min — investigate before raising it |
| Row count | Rising without traffic | Something is submitting that should not be |
| `X-Release` changing | Unexpected | A deploy happened that nobody recorded |
| Error rate | > 1% of requests | Roll back rather than debug live |

**Publish C20 only after §6 passes.** India residency becomes true when the load balancer answers from `ap-south-1`, and not before. It is a genuine differentiator in institutional procurement, which is exactly why publishing it early would cost more than it buys — `/proof` is the only page on the site doing work no competitor can copy, and one premature claim would put its credibility up for question.

---

## 8. Post-launch backlog — deliberately not in launch

| Item | Why not now |
|---|---|
| `/status` | P1. A status page that tracks a system with no users yet is theatre |
| `/kaniyan` page and assistant | P1, and the answer register is Founder-deferred by design. Corpus rule stands: published pages plus a signed register, **never the vault** |
| Two critical and one high in **dev** dependencies | Not shipped in the runtime bundle; runtime is at 1 moderate. Triage by package, not with `audit fix --force` |
| Screenshots and media | Founder's task, and blocks nothing that is already live |
| `/careers` at W2 | Already built; its "no open roles" line stays true until it does not |

---

## 9. Done means

- `X-Release` returns a SHA on the live host.
- The post-deploy script passes, every line.
- A real submission is written, read back, and deleted.
- The failure path shows an error.
- `/cookies` describes the analytics that is actually running.
- C20 published, dated, and true.
- The first CI in this repository's history still green.

Twenty-one months of nothing, then one weekend. The site is 17 routes, one funnel, and a page that admits what it cannot prove.
