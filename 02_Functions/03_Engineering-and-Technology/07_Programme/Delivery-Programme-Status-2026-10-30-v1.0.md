---
title: "Delivery Programme — Where We Are, and What Is Actually Pending"
type: project-tracking
status: living
version: v1.3
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Programme/Delivery-Programme-Status-2026-10-30-v1.0.md"
tags: [status, programme, delivery, track-a, track-b, blockers]
related:
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[BUILD-FE-011-shell-and-palette-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
  - "[[BUILD-AWS-010-Step1-Results-2026-10-30-v1.0]]"
  - "[[Branch-Remediation-2026-10-31-v1.0]]"

persona_routing:
  - ctopod
  - pmopod
  - masterpod


# Delivery Programme — Where We Are, and What Is Actually Pending

Written because the programme has accumulated enough detail that its current state stopped being legible from the tracker. The tracker is accurate and it is 198 rows long; this document is the one page.

## §1 The answer in one paragraph

**Deployment is paused, and that is now a decision rather than an obstacle.** The Wix account is behind 2FA on a phone number the Founder no longer holds; recovery is raised and will take three to four days. Without Wix there is no DNS, without DNS there is no certificate, and without a certificate there is no cutover — so Track A stops at six of nine steps and stays there, complete and resumable. **What matters is that this costs nothing that was not already spent:** the migration work is written down and re-executes in an afternoon. The programme moves to local development, where the next three weeks of product work can happen with no credentials, no domain and no cloud account. Fly still deactivates in three to five days and the existing platform may go dark; that is accepted.


**Fly deactivates in three to five days.** That deadline has been true for the whole programme and it has not moved.

## §2 The board

| Track | What it is | State |
|---|---|---|
| **A — Hosting** | Fly → AWS, lift-and-shift, no refactoring, production-ready for demos | **6 of 9 steps done. PAUSED — Wix 2FA blocks domain, no domain blocks everything.** |
| **B — Experience** | AI Governance programme, visually redesigned for colleges and government | **ACTIVE. Starts with the local environment, then the shell, then the diagrams.** |
| **D — Local** | The whole product running on a laptop, five services and a database, no cloud | **New. This is the next packet.** |
| **C — Product depth** | Interactive labs, TTS/STT | **Deliberately deferred.** Post-demo. |
| **Reconciliation** | The migration ledger and the item-binding chain | **Chain done and proven. Production ledger not reconciled — this is R-1.** |

## §3 What is done, with evidence

### §3.1 Vault and programme management

| Artifact | Version | What it settles |
|---|---|---|
| [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] | v1.10 | The sequencing, the cost model, the decision log, seventeen risks |
| [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] | v1.4 | The architecture: EC2 + ALB + Wix DNS, `ap-south-1`, ≈$79/mo |
| [[AI-Governance-Experience-v1.0]] | v1.1 | Palette measured for WCAG, seven defects, five WOW moments, B0–B6 |
| [[academy-platform-completion-tracker]] | v1.53 | 198 rows; §N holds the 48 delivery rows `N-63`…`N-110` |
| [[Build-Packets-Index-v1.0]] | v1.20 | Both executable packets and their ordering |
| [[Vertical-Core-Docs-Linkage-Registry-v1.0]] | v1.0 | All 36 vertical documents joined to the programme |
| [[BUILD-AWS-010-Step1-Results-2026-10-30-v1.0]] | v1.0 | The census, and four stop conditions adjudicated |

Eleven pull requests merged to `main` (#25 → #35). Every document parses and every wikilink resolves.

### §3.2 The vertical is now joined to the programme

All **36 documents** in `03_Verticals/03_MindFleet-Academy-Platform/` carry a programme-link banner naming the function documents that govern them. Eight carry an explicit *known divergence* paragraph.

**The contradiction this resolved:** the vertical contained three different answers to "where does the frontend run" — Cloudflare Workers in the Infra Spec and System Architecture, Fly.io in the Frontend Spec, AWS in the new ADR. All three were correct when written; none was marked superseded. The authority rule is now written down: **the vertical says what the product is; the function says what we are doing about it now.**

### §3.3 Track A — six of nine steps

| Step | What it produced | Result |
|---|---|---|
| **0** | Preflight | Added after a missing CLI was silently read as success |
| **1** | Census | **Four of six Dockerfiles exist.** No AWS artefacts in `academy-infra` |
| **2** | Embeddings resolved, packaging | **It is Ollama on 11434, on the tutor request path.** Five images from two sources |
| **3** | ECR design, OIDC workflows | **Four workflows committed and merged.** No PAT, no stored key |
| **3g** | Environment matrix | **56 parameters. No `[env]` blocks anywhere — it is all Fly secrets** |
| **3h** | Two silent defects found and fixed | The frontend was being built with `undefined` endpoints |
| **3j** | Provenance triage | **49 PENDING / 7 REFUSED / 5 BLOCKED / 0 SET** |

**What Step 3h proved, because it is the best evidence in the whole programme:** the frontend was built twice. With no build args the bundle contained `undefined`, `localhost`, and the literal string `VITE_SUPABASE_URL`. With the correct args it contained real hosts. **The defect was real, it was shipped in the planned pipeline, and it would have produced a frontend that loads and reaches nothing.**

## §4 What is actually pending — the complete list

### §4.1 Founder-only, and they block Track A

| # | Item | Type | Cost | Blocks |
|---|---|---|---|---|
| **1** | **Name the canonical domain:** `learn.quintt.co.in` or `learn.quintt.co.in` | **decision** | **one word** | the frontend image, then the load balancer, then the cutover — `VITE_API_URL` is baked at build |
| **2** | **Install AWS CLI v2 and authenticate**, region `ap-south-1` | task | ~1 hour | Steps 3a, 3i, 4, 5, 6, 7, 8, 9 |
| **3** | **`fly auth login`** on the executing machine | task | ~1 minute | the machine census, `fly secrets list`, the embeddings image identity, Step 9 |
| **4** | **Where did `BEDROCK_MANTLE_API_KEY` come from?** | **decision + credential** | unknown | **the tutor.** Without it the product has no model |

**On #1, corrected.** There was no `learn.quint.co`. The Founder confirmed the real setup on 30 October: **`www.quintt.co.in` purchased at Wix, `learn.quintt.co.in` as the subdomain.** The two-domain ambiguity that blocked the frontend build for three days was an error in these documents, not a fact about the business. It is closed.

**The blocker that replaced it is access, not naming.** The Wix account is behind 2FA on a phone number the Founder no longer holds. Recovery is raised and will take three to four days. Until then no DNS record can be created, so no certificate can be validated, so no cutover can happen.

**On #4, plainly:** this is the one that worries me most. `BEDROCK_MANTLE_API_KEY` appears exactly once in the estate — as `os.environ/BEDROCK_MANTLE_API_KEY` in `deploy/litellm/config.yaml` — and it is the credential that authenticates **every inference call the product makes.** There is no dashboard note, no runbook, no second reference. `fly secrets` cannot recover it; that command returns names and digests, never values.

**Without it, the migration succeeds and the product does not work.** Containers up, health checks green, learner logged in, tutor silent. If it was issued by AWS it can be re-issued from the console. If it came from somewhere else, that somewhere has to be identified before Step 5 — no amount of AWS work substitutes for it.

### §4.2 Executable now, with no blockers at all

**[[BUILD-FE-011-shell-and-palette-v1.0]]** — the AI Governance experience. Seven steps, `academy-frontend` only, no credentials, no domain, no Fly. This is the packet currently sitting un-run.

It does the first half of Track B: apply the official palette, remove the watermark overlay from above the content, use the viewport, collapse three identical locked tiles into one meaningful block, label progress, and cut a learner's navigation from twelve items to four.

### §4.3 Pending but not blocking anything today

| Item | Why it is not urgent |
|---|---|
| `academy-api` PR #13 open, `main` CI red | The API image is built by hand instead. The real fix is `BUILD-CI-005` |
| `academy-litellm` builds from a floating tag | Rollback is faithful only while ECR holds the image. Pin by digest later |
| Vertical frontmatter debt — 21 statuses, 17 types | Mechanical, with a judgement component. `N-82` |
| Marketing website — sixth repo, deferred | Not the demo surface. `R-10` |
| Langfuse keys, `API_VM_CLASS`, `REDIS_URL` | Omit, omit, and drop. Each recorded with a reason |
| Track B remaining: B2, B3, B4, B5, B6, B7 | Need the shell settled first. B4 (governance diagrams) is the highest value |

## §5 The two hard gates, in plain language

### R-1 — the production database is 38 migrations behind

The code chain has **97 migrations** — corrected 31 October; the earlier figure of 99 came from reading the highest filename (`0099`) rather than counting, and the series has two gaps by origin at `0007` and `0010`. It builds cleanly from zero. The **production database has applied 61.** Anything that carries a migration cannot be deployed until those two numbers are reconciled.

**What it does not block:** the lift-and-shift. Moving to AWS runs the *same images that run on Fly today*, so it deploys no new code. Steps 0–8 are safe while R-1 is open. The cutover step must carry no new code, and the packet says so inside that step.

**What it does block:** every real code deploy after that.

### R-17 — the inference credential nobody can find

Covered in §4.1. It is the difference between a working product and a very convincing empty shell.

## §6 Why the tracker says 129 open rows

The tracker holds **198 rows across fifteen sections**. Sections **A through M** are the history of the platform's construction — individual bugs, CI repairs, production-safety items, commercial and compliance work accumulated since the beginning. Many are still genuinely open; most are not part of what we are doing this week.

**The delivery programme is section N only** — 48 rows, `N-63` to `N-110`. Read that section if you want the current board. Read the rest only when you want the backlog.

This is stated because it is the likely source of the feeling that the programme is not moving: the tracker shows 129 open items and almost none of them are on the critical path.

## §7 The honest read

**What has gone well.** The migration is genuinely prepared rather than merely planned. The packaging exists, the CI exists, the parameter list exists, and three real defects were caught before they reached a demo — the `undefined` endpoint bundle, the `unknown` health stamp, and the mock flags that would have let the tutor invent uncited governance answers. Those three would each have been discovered in front of a college.

**What has not gone well.** The packets contained real errors and the executor caught them repeatedly: wrong container ports, a repository owner that does not exist, a shell glob that silently returned nothing, a build-arg list invented from a grep rather than read from the file, and a guard (`|| echo "exists"`) that converted every failure into reassurance. Each is fixed. The pattern is worth naming: **described commands read plausibly and do not run**, and the only defence has been an executor that verifies rather than complies.

**The real position.** Track A cannot advance an inch further without the Founder. Track B needs nothing and is sitting idle. **The highest-value hour available right now is FE-011 Step 1**, not another AWS step — and the highest-value minute available right now is naming the domain.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-10-31 | Deployment paused by Founder decision; programme moves local-first. `learn.quint.co` correction — the domain is `quintt.co.in` with `learn.quintt.co.in` as its subdomain, so R-8 never existed. | masterpod (Strategy & Capital) |
| v1.2 | 2026-10-31 | Branch remediation: 47 branches on origin reduced to 3 ([[Branch-Remediation-2026-10-31-v1.0]]). Merge-and-delete is the standing workflow. | masterpod (Strategy & Capital) |
| v1.0 | 2026-10-30 | Initial status board. Records Track A at six of nine steps, the four Founder-only blockers, the two hard gates (R-1 ledger, R-17 inference credential), and the reason the tracker's 129 open rows are mostly not the delivery programme. | masterpod (Strategy & Capital) |
