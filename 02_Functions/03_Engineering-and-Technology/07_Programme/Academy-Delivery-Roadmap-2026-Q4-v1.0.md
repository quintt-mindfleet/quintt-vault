---
title: "Academy Delivery Roadmap — Q4 2026: go live on AWS, then make AI Governance worth watching"
type: plan
status: superseded-for-current-delivery
version: v1.19
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Programme/Academy-Delivery-Roadmap-2026-Q4-v1.0.md"
tags: [academy, roadmap, pmo, hosting, aws, ai-governance, pilot]
related:
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
  - "[[Delivery-Programme-Status-2026-10-30-v1.0]]"
  - "[[MindFleet-Academy-Platform-Technical-Status-v1.0]]"
  - "[[Distributor-OS-Pilot-Ready-Plan-v0.1]]"

persona_routing:
  - ctopod
  - pmopod
  - masterpod


# Academy Delivery Roadmap — Q4 2026

> **Current-state pointer — 13 Nov 2026.** This dated four-week roadmap is retained for its original
> planning rationale and historical sequencing. It is **not** the current delivery or release authority.
> Use `[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]` for the active distinction
> between source completion, AWS-only MVP-cutover readiness, and full production-live approval.
>
> Platform PR #33 (including stacked PR #34) has merged to `academy-platform/main` at
> `d15dcba2ff3bd477d099fea540ca5d2566600245`, completing the canonical schema-1 Platform
> execution/safety contract in source control only. It did not deploy, execute a migration/bootstrap,
> grant AWS/production/database/secrets access, mutate data, or authorize MVP launch. Infra PR #7 is
> blocked until it consumes that schema-1 contract and real Platform artifacts, then is independently
> reviewed. The AWS-only MVP remains pending its removal proof for active Supabase/Resend traces,
> AWS-path integration and controlled operational acceptance; full production-live additionally requires
> all G1–G7, Founder browser acceptance, a named pilot, observation/rollback evidence, and a separate
> broader-rollout decision. Frontend redesign and non-gate Analytics work remain frozen until MVP launch.
>
> **Written 30 Oct 2026.** At the time of writing, this was the four-week plan of record. It superseded the hosting assumptions in `Distributor-OS-Pilot-Ready-Plan-v0.1` and `MindFleet-Academy-Platform-Technical-Status-v1.0`, both of which named Fly.io.

## Where the platform actually is

**Live, on Fly.io, at `learn.quintt.co.in`.** Six apps, thirteen machines, Singapore. Working — a learner can log in, enter the AI Governance Programme, and progress through lessons.

**The account is being deactivated within 3–5 days.** That is the only hard deadline in this document. Everything else is sequenced behind it.

**Commercial context it has to survive:**

| Fact | Consequence |
|---|---|
| 3–4 colleges piloting in November | demos start imminently |
| 100–200 learners each; ₹10K per learner, annual, **non-recurring** | ~₹30–80 lakh pipeline depending on conversion |
| Learners typically active 2–3 months of the 12 | concurrency is front-loaded, then decays |
| Demos to colleges **and government officials** | credibility is a product feature |
| Tutor inference runs on **GLM / Kimi**, not Claude | inference cost is a rounding error; **not** a constraint |
| AWS credits ≈ $1,000 | covers demo-tier hosting for ~12 months |
| Supabase upgrade deferred until agreements sign | accepted risk, see **R-3** |

**One programme is live: AI Governance** (25 lessons, Tier 1 + Tier 2). Everything else in the catalogue is a placeholder. That is where all product effort goes.

## The sequencing problem, stated honestly

The request was: finish development → verify locally → then host on AWS.

The enhancement list — interactive labs, TTS, STT, motion, governance diagrams, sophisticated UI/UX — is **6–10 weeks of work**. The Fly cutoff is **3–5 days**. In sequence, that fails.

It succeeds in parallel, because the two tracks touch different things:

```
Track A — HOSTING             ──●──────────────────→  live on AWS, day 2
                                 ╲
Track B — EXPERIENCE (local)      ●──●──●──●──●──●──→  continuous
                                   ╲
Track C — DELIVERY                  ●──●──●──●──●──→  each push = 90s, zero downtime
```

**Track C is the load-bearing idea.** If a deploy takes 90 seconds with no downtime, Track B never needs to stop, and Track A never needs to be rebuilt. That is what "upgrades in minutes" is actually for — not the upgrade itself, but keeping the two tracks independent.

## Track A — Get live on AWS

**Deadline: hard. 3–5 days.** The design is in `ADR-ENG-002`. What matters here is the running order and where it can be blocked.

| # | Step | Est. | Blocked by |
|---|---|---|---|
| A0 | ~~Confirm DNS access~~ **Done:** `quintt.co.in` at Wix. Decide canonical domain (`quint.co` vs `quintt.co.in`) | 1 h | *nothing — do first* |
| A1 | Inventory the six services; write any missing Dockerfile | 1 day | repo access |
| A2 | ECR repositories + CI image build | 2 h | A1 |
| A3 | EC2 + Docker Compose + ALB + ACM, CNAME added at Wix | 4 h | A0, A2 |
| A4 | Deploy mechanism: target-group swap, health checks | 3 h | A3 |
| A5 | Observability: uptime alert, log retention, daily snapshot | 2 h | A3 |
| A6 | Cutover, then 48 h with both stacks running | 48 h | A3–A5 |
| A7 | Decommission Fly | 1 h | A6 |

**A0 is the only step that cannot be compressed or re-done.** Everything else can be rebuilt in an afternoon. If the domain is registered somewhere nobody has credentials for, that is the whole deadline and it needs to be known today.

**A6 is not optional padding.** Running both stacks for 48 hours means a DNS mistake costs an hour, not a demo. Given the meeting schedule, this is the cheapest insurance in the plan.

### Definition of done — Track A

The platform is "live and livable" when all nine hold:

1. `learn.quintt.co.in` resolves over HTTPS with a valid certificate
2. **Any** visitor can log in and reach the dashboard, first attempt, no manual step
3. The AI Governance Programme loads and a lesson can be completed
4. A container can die and be replaced without the site going down
5. A deploy takes under 2 minutes and causes no interruption
6. You can roll back to the previous version in one command
7. You get a phone alert if the site is down for 2 minutes
8. Logs are readable without SSH
9. A daily snapshot exists and one restore has been rehearsed

> Points 4, 5 and 6 are what "load balancing" actually buys at this scale. Not throughput — **self-healing and reversibility.** Ten concurrent demo viewers need neither autoscaling nor multi-AZ.

## Track B — Make AI Governance worth watching

**Priority 1, and the only product work that matters until the pilot signs.** Detail in `AI-Governance-Experience-v1.0`.

The finding behind it: **100+ professors and 50+ education experts were interviewed, and the consistent verdict was that the content is valuable and the presentation is boring.** The design system was built (31 of 32 tokens, 7 of 8 principles) — this is a presentation problem, not a greenfield one.

| # | Work | Est. | Demo-visible |
|---|---|---|---|
| B0 | Design direction sign-off | 2 h | — |
| B1 | Shell: remove the watermark overlay, use the viewport, fix learner sidebar | 1 day | **yes** |
| B2 | Programme catalogue redesign | 1.5 days | **yes** |
| B3 | Lesson experience: type scale, progress, completion feedback | 2 days | **yes** |
| B4 | **Governance diagrams** — decision rights, risk flow, escalation ladder | 3 days | **yes, highest value** |
| B5 | Certificate reveal | 1 day | yes |
| B6 | Motion system | 1.5 days | yes |
| B7 | Demo seed data: 3 colleges, rosters, one issued certificate | 1 day | **yes** |

**B4 is the highest-leverage item in this list.** The product is called AI Governance and the current dashboard contains zero governance artefacts. A government official or a college dean forms their judgement in about four seconds, and diagrams are what they will remember.

**B7 is not optional.** Demos on empty states are not demos. The org dashboard and the learner journey both need populated data to be legible.

**Sequence:** B0 → B1 → B7 → B2 → B4 → B3 → B5 → B6. Seed data early so every later change is judged against a realistic screen, not an empty one.

## Track C — After the first demos

Deliberately **not** in the pre-demo window. Both are real features with real risk, and a half-built one is worse than none.

| # | Work | Est. | Why it waits |
|---|---|---|---|
| C1 | **Interactive labs** | 4–8 weeks | needs a runtime, sandboxing, state, grading. Biggest item on the list |
| C2 | **Text-to-speech / speech-to-text** | 2–3 weeks | provider choice, streaming, browser fallback, latency budget |
| C3 | Supabase Pro + compute upgrade | hours | trigger: first signed agreement |
| C4 | Second app instance behind ALB | hours | trigger: >50 concurrent, or first paying college |
| C5 | **Reconcile the production migration ledger** — `0061` → `0099` | 1–2 days | **R-1.** Nothing carrying a migration deploys until this closes |

**On labs specifically:** a polished lesson → item → certificate flow with good motion and a real diagram is a *complete story*. A half-built lab is a broken one. The pilot is 1 month; ship the thing that works.

## Risks, ranked by what actually hurts

| # | Risk | Likelihood | Consequence | Mitigation |
|---|---|---|---|---|
| **R-1** | Production migration ledger stops at `0061` while the chain head is `0099` — **97 migrations on disk**, so up to 36 unapplied (exact count depends on which numbers the ledger holds) | **certain** | nothing that carries a migration is deployable | reconcile before any deploy of new code; lift-and-shift of existing images is unaffected |
| **R-2** | Fly deactivates before AWS is verified | **CLOSED 2026-11-12** | platform offline during demos | **Materialized: Fly is deactivated and unreachable.** The platform (frontend + API) was already on AWS since 2 Nov; the tutor and embeddings migrate to AWS (tracker N-574, N-575). |
| **R-14** | **All 56 parameters exist only as Fly secrets, and Fly will not return a secret's value** — 15 have no recorded provenance at all | **critical — now the true critical path** | a stack that deploys cleanly and cannot reach its own database. `REDIS_URL` alone could degrade under load | every parameter re-sourced from its owner; 3g provenance table; **no parameter may be `BLOCKED` on cutover morning** |
| **R-18** | **Wix account inaccessible** — 2FA registered to a phone number the Founder no longer holds; account recovery raised, 3–4 days | **certain, for 3–4 days** | no DNS change, no ACM validation, no cutover | **deployment is paused by decision, not by failure.** Resume at Step 3a when access returns |
| **R-19** | **The live platform may go dark while deployment is paused.** Fly deactivates in 3–5 days; nothing new will be running when it does | **high, dated** | the existing product stops being reachable | accepted by the Founder on 30 Oct, on the basis that development continues locally. If a November college demo lands inside the pause, the only pre-cutover option is the ALB's own DNS name over HTTP — no domain needed, no certificate |
| **R-17** | **`BEDROCK_MANTLE_API_KEY` has no recorded provenance** — and it is the credential every inference call authenticates with | **critical** | the migration succeeds and the product does not work: containers up, health checks green, learner logged in, tutor with no model to call | **RESOLVED 2026-11-12: Fly deactivated; the old key died with it.** ADR-ENG-003's IAM instance-role auth replaces static keys; Mantle locked as the direct surface (N-581). The tutor calls Bedrock Mantle directly — no gateway, no static key. |
| **R-15** | **Frontend `VITE_*` are inlined at build.** A build without them produces an image that starts, serves HTML, passes `/` and reaches nothing | **certain if unfixed** — fixed in Step 3h | a deployment that looks successful in every screenshot | `--build-arg` per name in `[build.args]`; grep the served output for a real hostname |
| **R-16** | **Mock flags in a demo.** `MOCK_RETRIEVAL` / `TUTOR_ALLOW_MOCK` produce fluent uncited governance answers that a buyer cannot distinguish from real ones | medium | **brand, not uptime** — the one failure a college would remember | assert both **absent**, not false, before cutover |
| **R-12** | **No AWS access on the executing machine.** CLI not installed, no credentials; the $1,000 credit account has never been used from there | **certain, and it is a calendar blocker** | every remaining Track A step (3–9) stops | install the CLI and authenticate once; nothing else in the programme waits on it |
| **R-11** | **Embedding model identity.** Tutor vectors in pgvector were produced by one model build; if AWS Ollama serves a different tag or quantisation, queries embed into a different space and retrieval returns plausible nonsense — **not an error** | **high, and silent** | the tutor answers badly, with citations, and nobody notices until a college does | pin `ollama/ollama:0.5.7` + `nomic-embed-text`; assert **768** dimensions in Step 5; compare three real queries' cited lesson IDs across both stacks before cutover |
| **R-13** | Service repositories are under **`quintt-ai`**, the vault under **`quintt-mindfleet`** — every earlier command named the vault org for code | certain | previously issued commands reference repositories that do not exist | `$ORG` set once in Step 0; no owner hardcoded anywhere |
| **R-10** | The marketing website is a **sixth repository**, outside the five-repo window and outside this migration | medium | site down if the Fly account stops rather than individual apps | `learn.` moves first (Step 9), website gets its own packet immediately after; a static build to S3 + CloudFront is about $1/mo |
| **R-8** | ~~Two domains in play~~ | — | — | **resolved 30 Oct by the Founder.** There is only one domain: **`quintt.co.in`**, purchased at Wix, with **`learn.quintt.co.in`** as the subdomain. No `learn.quint.co` exists. The confusion came from vault records, not from reality. **The domain decision is closed** — the only thing outstanding is access to Wix (R-18) |
| **R-9** | ~~Dockerfiles may not exist for every service~~ | — | — | **closed 30 Oct by measurement:** four of six exist (api, frontend, tutor, litellm); embeddings is an upstream image, not a build (N-85); website is out of scope (R-10) |
| **R-3** | Supabase Free pauses after 7 days idle | low (daily touches) | demo-blocking if it happens | you touch daily; if you stop, upgrade is $25 |
| **R-4** | ~~DNS credentials unavailable~~ | — | — | **resolved:** `quintt.co.in` is at Wix. One CNAME to the ALB, ACM DNS-validated. See `ADR-ENG-002` |
| **R-5** | Scope creep inside the 2-day migration | medium | migration fails ambiguously | lift-and-shift only; no refactors during A |
| **R-6** | Demo on empty data | high if B7 slips | weak impression with paying prospects | B7 in the first week |
| **R-7** | 200 concurrent learners at a college lab start time | not yet | not applicable — demos are ~10 concurrent | revisit at C4 before the first real cohort |

**R-1 deserves emphasis.** Today's work reconciled the *chain* — 97 migrations now apply from zero and assert their own content. What was never done is reconciling the **production ledger**, which stops at `0061`. Nothing that exists in the repositories right now can be deployed until that is closed. It is not a hosting problem and AWS does not change it.

## Decision log

Standing decisions made while this plan was formed, recorded so they are not re-litigated:

| Decision | Rationale |
|---|---|
| **AWS, not another VPS** | $1,000 credits; and colleges and government bodies recognise the name |
| **One instance + ALB**, not Fargate | Fargate at this scale costs $160+ with a $32.85/mo NAT gateway; the ALB alone delivers the properties that matter |
| **Lift-and-shift during migration** | no refactoring while a deadline runs; unambiguous failures |
| **Supabase stays** | the database is not the problem, and moving it is a project with no revenue behind it |
| **Supabase upgrade deferred** | founder's call; risk accepted and recorded as R-3 |
| **Inference is not a constraint** | GLM/Kimi at current pricing; Nova available as a Bedrock fallback if credits need to absorb it |
| **Labs and TTS/STT after the demos** | 6–10 weeks of work against a 3–5 day deadline |
| **AI Governance is the only product surface** | it is the only live programme, and the first one colleges buy |
| **Mantle locked as the direct Bedrock surface (2026-11-12)** | zero model change (gpt-oss-20b is a Mantle model), smallest diff from the LiteLLM setup, IAM instance-role auth; Converse remains the fallback in the in-app routing layer |
| **Tutor first, RDS in parallel; RDS immediate (2026-11-12)** | Fly's death forces the tutor; AWS credits and Wix access remove the RDS constraints |
| **One GPU box for both TTS deployments (2026-11-12)** | the batch is one-time; it runs in a window on the same instance that then serves live TTS |
| **Launch batch: WS-T1 S01–S10, English + Tamil (2026-11-12)** | 10 lessons covers a learner's first stretch; the pipeline cost is fixed regardless of lesson count |

## What "done" looks like at the end of this roadmap

A visitor reaches `learn.quintt.co.in`, logs in, and enters a programme that looks like it was built by people who take governance seriously. They complete a lesson, see something move, understand one idea better because of a diagram, and leave believing the certificate at the end means something.

Underneath: two tracks that no longer block each other, a deploy that takes 90 seconds, and a platform that can be demonstrated on ten minutes' notice.

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.19 | 2026-11-13 | Reclassified this dated roadmap as a historical/reference plan and added the current Delivery Tracker pointer. Recorded the Platform schema-1 source-contract merge at `d15dcba2ff3bd477d099fea540ca5d2566600245` as source-only, with no implied execution or launch approval. | Arena |
| v1.18 | 2026-11-12 | **Auth plan clarified; SMS deprioritized.** Founder ruling: SES (email verification) is the priority; SNS SMS/OTP is not. New [[Academy-Auth-Migration-Plan-Cognito-v1.0]] explains Cognito and lays out Path A (interim Supabase Auth SMTP → SES, decommission Resend) vs Path B (straight to Cognito). New tracker rows N-588 (Supabase Auth SMTP → SES) and N-589 (Cognito auth migration); N-586 → NOT PRIORITY; N-587 notes SES priority. PMO tracker → v1.188. |
| v1.17 | 2026-11-12 | **SES + SNS setup moved ahead of the RDS cutover.** Founder ruling: SES + SNS land **before** N-576 so email and OTP are available when Supabase Auth and Resend are decommissioned in the same event. Packet [[BUILD-AWS-014-ses-sns-setup-v1.0]] (founder-executed): SES production access + domain/Easy-DKIM verification at Wix DNS + scoped IAM; SNS OTP topic + India sender ID/TRAI DLT (longest pole) + OTP Lambda/DynamoDB + `/v1/otp/*`. PMO tracker → v1.187. |
| v1.16 | 2026-11-12 | **Auth, email and verification committed to AWS — Supabase and Resend fully decommissioned.** Founder ruling: auth → Amazon Cognito (N-584), transactional email → Amazon SES (N-585), OTP phone verification → Amazon SNS on the onboarding screen (N-586). All identity, email and verification stay in AWS. New `Academy-Frontend-Completion-Plan-v1.0` created as the frontend scope note (FDE code-run first, branding from the renaming plan, deferred redesign, start gate). PMO tracker → v1.186; Migration ADR → v1.2. New `Website-Team-Relay-and-Handover-Note-v1.0` records all website-related requirements; final handover deferred until the frontend designs complete. |
| v1.15 | 2026-11-12 | **Phase 0 complete — tutor live on AWS.** N-574 DONE: tutor deployed on `academy-prod` (t4g.medium) as a container behind Caddy at `https://learn.quintt.co.in/tutor/*`, calling Bedrock Mantle directly (`openai.gpt-oss-20b`, `/v1`) via SigV4 on instance role `academy-tutor` — scoped `bedrock-mantle:CreateInference` + `ListModels` on `project/default`. N-574 gate passed 3/3 (citations in every run, identical chunk IDs; citation guard PR #7). N-575 DONE: Ollama `nomic-embed-text` on the app box, 768 dims asserted. R-17's verification closed. Open: N-582 (gateway features), N-583 (frontend tutor URL), N-576 (RDS cutover), N-577–N-579 (TTS deployments + S3). |
| v1.14 | 2026-11-12 | **Programme pivot: Fly is dead, tutor forced to AWS, Mantle locked, RDS immediate.** Fly deactivated and unreachable — R-2 materialized; the tutor, embeddings, and official website are down with it. R-17 resolved: the old Mantle key died with Fly, and ADR-ENG-003's IAM instance-role auth replaces static keys. Mantle locked as the direct Bedrock surface (N-581). Tutor migration is Phase 0, forced (N-574); RDS cutover is immediate and parallel (N-576). TTS: two deployments on one GPU box — live tutor TTS (Indic-Speak `g5.4xlarge`, 2-hour window, N-577) and one-time batch voiceover with launch scope WS-T1 S01–S10 in English + Tamil (N-578). New S3 bucket + `lesson_voiceovers` schema (N-579). New `Academy-Programme-Catalogue-v1.0` created as the catalogue layer; PMO tracker → v1.184. |
| v1.13 | 2026-10-31 | **R-1 figures corrected.** The chain is **97 migrations**, not 99: `0007` and `0010` never existed in this repository, and git history proves no such path was ever tracked. The earlier 99 came from reading the highest filename rather than counting. The gap against production is therefore 36 at most, not 38. |
| v1.12 | 2026-10-30 | **Deployment paused by Founder decision; programme moves local-first.** Two facts corrected. There is no `learn.quint.co` — the domain is **`quintt.co.in`** at Wix with **`learn.quintt.co.in`** as its subdomain, so the canonical-domain question that has been blocking the frontend build for three days **never existed**; it was a vault error propagating. **R-8 closed.** New **R-18**: the Wix account is behind 2FA on a phone number the Founder no longer holds — recovery raised, 3–4 days — which is why deployment pauses. New **R-19**: the live platform may go dark when Fly deactivates, and that is accepted. Track A is suspended, not abandoned; Track B becomes the active track and now begins with a local environment. |
| v1.11 | 2026-10-30 | Points at [[Delivery-Programme-Status-2026-10-30-v1.0]], the one-page board. Written because a 198-row tracker stopped being legible as a statement of where the programme is. |
| v1.10 | 2026-10-30 | Provenance triage complete: **49 PENDING / 7 REFUSED / 5 BLOCKED / 0 SET**, from 39/22/0. Six rows were promoted by reading the code. **R-17 added and it is the sharpest item in the programme:** `BEDROCK_MANTLE_API_KEY` has no recorded source and is the credential every inference call uses — without it the migration succeeds and the tutor has no model. `REDIS_URL` is downgraded to a non-issue (optional client, in-memory fallback) with a note that it becomes wrong the day a second instance exists. Track A can now go no further without the Founder; the programme moves to Track B. |
| v1.9 | 2026-10-30 | Step 3h proved: a no-arg build bakes `undefined` and `localhost` into the bundle; a build with `[build.args]` bakes real hosts — and the API host it bakes today is the **Fly-era** one. **R-8 escalated:** `VITE_API_URL` is build-time, so the domain decision now blocks the frontend image, which blocks the load balancer, which blocks the cutover. It is one word and it costs nothing to answer. Provenance stands at **39 PENDING / 22 BLOCKED / 0 SET** — the critical path is now data entry, not engineering. |
| v1.8 | 2026-10-30 | Step 3g executed. **R-14 escalated to critical:** there are no `[env]` blocks anywhere, so **all 56 parameters are Fly secrets**, and Fly returns names and digests but never values — every one must be re-sourced, and 15 have no known provenance. The instance is a twenty-minute job; sourcing the parameters is the migration. Adds **R-15** (build-time `VITE_*`, fixed in Step 3h) and **R-16** (mock flags — brand damage rather than uptime). |
| v1.7 | 2026-10-30 | Step 3-prep complete: four OIDC publish workflows on `feat/aws-image-publish`, dispatch-only, no PAT and no stored key. Adds **R-14** — the lift-and-shift failure mode is not the load balancer, it is one environment variable that exists only as a Fly secret and was never written down, producing a stack that deploys cleanly and cannot reach its own database. New Step 3g authors the parameter matrix without AWS; it cannot finish until the CLI is authenticated. |
| v1.6 | 2026-10-30 | Step 3 stopped correctly: **no AWS CLI and no credentials** on the executing machine, which blocks Steps 3–9 and is the first calendar blocker of the migration — Fly still deactivates in three to five days. Also corrects a standing fact: **the services live under `quintt-ai`**, not `quintt-mindfleet`, so every earlier command referenced repositories that do not exist. Adds **R-12** (credentials) and **R-13** (the two orgs). |
| v1.5 | 2026-10-30 | `BUILD-AWS-010` Step 2 resolved embeddings from source: it is **Ollama serving `nomic-embed-text` on 11434**, not a text-embeddings-inference server, and it is **on the tutor request path** (`tutor.controller.ts:128`). Two consequences: it is a cutover blocker rather than an optional service, and its model identity becomes **R-11** — a version mismatch returns plausible nonsense rather than an error. Also corrected: the container ports are **3000** (api) and **3001** (tutor), and `academy-litellm` builds from `academy-infra/deploy/litellm/`, not from its own repository. |
| v1.4 | 2026-10-30 | Step 1 of `BUILD-AWS-010` executed. **R-9 closed by measurement** — four of six Dockerfiles exist; embeddings is an upstream image; website is a sixth repository and is deferred as **R-10**. **R-1 numbers corrected:** the chain head is `0099`, not `0100`, and the ledger figure `0061` is unverified this session because production is unreachable from the executing machine. |
| v1.3 | 2026-10-30 | The vertical is joined to the programme: all 36 documents in `03_Verticals/03_MindFleet-Academy-Platform/` now carry a programme-link banner, and [[Vertical-Core-Docs-Linkage-Registry-v1.0]] maps each to its governing document here. The vertical contains three hosting stories — Cloudflare Workers, Fly, and now AWS — and the registry records all three rather than editing the two that are stale. |
| v1.2 | 2026-10-30 | A3 no longer names Route53. Execution packets written: `BUILD-AWS-010` (Track A) and `BUILD-FE-011` (Track B shell, seed data). |
| v1.1 | 2026-10-30 | Three inputs resolved. **R-4 closed:** `quintt.co.in` is at Wix, so Route53 leaves the architecture entirely — one CNAME to the ALB, ACM DNS-validated, no nameserver migration. **Region:** `ap-south-1` (Mumbai). **Dockerfiles:** unconfirmed, so A1 verifies rather than assumes, and R-9 records the schedule risk. Adds **R-8**, the two domains currently in play — the platform is live at `learn.quintt.co.in` while the registered domain is `quintt.co.in`, and a demo link that does not resolve is the one failure that cannot be explained away. B0 now includes applying the official palette. |
| v1.0 | 2026-10-30 | Initial plan. Records the Fly cutoff, the parallel-track structure that resolves development against a 3–5 day deadline, Track A's nine-part definition of done, Track B sequenced around the AI Governance programme as the only live surface, Track C deferred, and seven risks of which the production ledger (R-1) is the one that blocks everything regardless of hosting. | masterpod (Strategy & Capital) |
