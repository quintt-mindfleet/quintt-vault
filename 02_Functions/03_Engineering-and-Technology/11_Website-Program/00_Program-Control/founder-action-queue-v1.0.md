---
title: "Website Program — Founder Action Queue"
type: program-control
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Internal
access: full-read-all-team
persona_routing: [masterpod, ctopod, pmopod]
related:
  - "[[website-decision-register-v1.0]]"
  - "[[RELAY-FE-001-build-verification-and-production-truth-v1.0]]"
  - "[[BUILD-FE-033-marketing-website-design-system-and-archetypes-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/founder-action-queue-v1.0.md
tags: [website-program, program-control, action-queue]
---

# Founder Action Queue

**What is waiting on the Founder, in order.** Everything not listed here is with me or with the engineering team.

Last updated: 7 November 2026.

---

## Resolved this session

| Decision | Ruling |
|---|---|
| **D-INFRA-01** | New site deploys to **AWS `ap-south-1` (Mumbai)**. Fly.io `sin` retired at cutover. Nitro stays `node-server`, running as a container, so `src/server.ts` middleware and the 301 table survive untouched. Compute recommendation and cost in `BUILD-FE-033` §14.7 |
| **D-DATA-10** | Website DB is **`zhjwxamqeypgtvbvwcpd`** (`Quintt-website`, `ap-south-1`). Verified empty — no `public` schema at all |
| **C20** (India residency) | **RESOLVED 2026-12-11** — Founder confirmed the live site serves from AWS `ap-south-1`; residency claims publishable. Header check folded into the S5 cutover checklist |

---

## A1. Relay RELAY-FE-001 — build verification

**You:** paste `RELAY-FE-001` into the repo-holding Arena account, paste the output back.
**Time:** 10 minutes of yours, ~15 for the other account.
**Blocks:** everything. The build packet cannot be written against an unverified build.

Three unknowns, all downstream of this: does `main` build at all · what commit is actually deployed · whether GA4 or Meta Pixel are switched on in production today.

## A2. Who owns Supabase project `adbmjmkguhzcaxjeldxq`?

**You:** name the owner, and get either an organisation invite or a CSV export of the `enquiries` rows.

I verified this today: the project returns **403 from this programme's Supabase account** — it sits in a different organisation. The live contact form has been writing real enquiries into a database the business cannot currently read. If anyone has submitted the form since launch, those leads exist only there.

Two questions behind it: is there anything in it worth keeping, and who put it there.

## A3. AWS account and compute target

**Your engineering team:** confirm the AWS account, and pick the compute shape. Recommendation and honest cost in `BUILD-FE-033` §14.7 — ECS Fargate + ALB (~$40–55/mo) for the managed default, or a single EC2 `t4g.small` + Docker + Caddy (~$13–18/mo) if budget matters more than patching.

Worth knowing: this raises hosting from roughly $7/mo on Fly to $40/mo. That is what the residency claim costs.

## A4. FDE by Monday — needs a decision

FDE was to be live on the website by **Monday 9 November**. Today is Friday 7 November. The rebuild has not started; seven routes have copy out of twenty-one.

Something has to give. The options are in the question below.

## A5. Not yet, but on the clock

- **Screenshots and logo** — yours to take and upload, as agreed. Needed before media-dependent blocks can ship, not before the token layer.
- **Counsel review of L2 and L4** — the Stage-wording change must reach counsel with the drafts, not after.
- **Pro-rata internal review ~22 November** — manual human review, no published formula.

---

## What I do next, once A1 returns

1. If **the build passes**: write `BUILD-FE-034` — token layer replacement, the 13 components, route operations — against a working base.
2. If **the build fails**: write the repair packet first. A broken base makes every subsequent packet speculative.
3. In both cases: draft the `enquiries` schema for `zhjwxamqeypgtvbvwcpd`, with RLS such that the anon key cannot read it. That is a standing acceptance criterion and needs no one's decision.
