---
title: "ADR-ENG-002 AWS Demo-Tier Hosting — one instance, one load balancer, minutes to deploy"
type: architectural-decision-record
status: living
version: v1.4
last_updated: 2026-10-30
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/ADRs/ADR-ENG-002-AWS-Demo-Hosting-v1.0.md"
tags: [adr, hosting, aws, infra, deployment, demo]
related:
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[AI-Governance-Experience-v1.0]]"
  - "[[ADR-ENG-001-Service-Role-Runtime-Posture-v0.1]]"
  - "[[academy-platform-completion-tracker]]"
---

# ADR-ENG-002 — AWS Demo-Tier Hosting

**Status:** accepted, 30 Oct 2026
**Supersedes:** the Fly.io hosting assumptions in `Distributor-OS-Pilot-Ready-Plan-v0.1` §A7, §WP7 and `MindFleet-Academy-Platform-Technical-Status-v1.0`

## Context

Six services run on Fly.io today — `academy-api`, `academy-frontend`, `academy-tutor`, `academy-litellm`, `academy-embeddings`, `quintt-official-website` — across thirteen machines in Singapore, serving `learn.quintt.co.in`.

Three facts force a move:

1. **The Fly account is being deactivated within 3–5 days.**
2. **The observed bill is $10–15/day ($300–450/month)** for a product with no users. Fly's shared-cpu-1x is $1.94–10.70/month per machine, so thirteen shared machines should cost roughly $60–80/month. The gap implies dedicated `performance-*` presets, a managed Postgres cluster that is not needed (the database is Supabase), or both.
3. **$1,000 of AWS credits are available**, and AWS is a recognised name in the procurement conversations now underway with colleges and government bodies.

The workload is **demo-tier**: ~10 concurrent viewers during a meeting, daily deployments by the founder, and no paying users until a college signs. It must nonetheless be *always available during demo windows* and *updatable in minutes*, because the deployment cadence is daily and the meeting schedule is back-to-back.

## Decision

Run the existing six services as **Docker Compose on a single EC2 instance behind an Application Load Balancer**, with images built in CI and pushed to ECR.

```
Route53 (quint.co)
  → ACM certificate
  → Application Load Balancer    ← health checks, target swapping
      → Target Group
          → EC2 t4g.large (8 GB, 2 vCPU), Docker Compose:
              api · frontend · tutor · litellm · embeddings · website
  → Supabase (managed, unchanged)
  → ECR (image registry)
```

**Cost: ≈ $79/month.** Breakdown:

| Line item | Monthly |
|---|---|
| EC2 t4g.large (8 GB) | ~$49 |
| ALB + minimal LCU | ~$21 |
| EBS 50 GB gp3 | ~$4 |
| CloudWatch logs (7-day retention) | ~$3 |
| ECR | ~$1 |
| Route53 hosted zone | ~$0.50 |
| ACM certificate | $0 |
| SSM Parameter Store for secrets | $0 |
| **Total** | **≈ $79** |

Against $1,000 credits: **≈ 12.5 months.**

## Options considered and rejected

### AWS Lightsail — 8 GB, $44/month

Cheapest and simplest, and genuinely close. Rejected for one reason: **no load balancer, therefore no health-check-based target swapping and no zero-downtime deploy.** With a daily deploy cadence against a back-to-back meeting schedule, a 40-second restart at the wrong moment is the failure that matters. Lightsail's load balancer costs ~$18/month, which closes most of the gap to EC2+ALB while offering less control.

### ECS Fargate + ALB

Rejected on cost, not capability. Fargate for six services plus ALB lands at **$160–200/month**, and the deciding line is the **NAT Gateway at $32.85/month per AZ** — required for tasks in private subnets, and two AZs is $65.70 before a single container runs. At demo scale this buys nothing the single instance does not already provide.

### Amazon EKS

Rejected. Control plane alone is $73/month. Six containers do not need an orchestrator.

### Migrating the database to RDS

Rejected. The database is Supabase and is not the problem. A migration project with no revenue behind it, during a deadline.

### Staying on Fly with rightsized machines

Rejected on the harder constraint: the account is being deactivated. Worth noting anyway that the same rightsizing discipline applies — see the calculator note under *Consequences*.

## What this decision deliberately does not include

These are the omissions that keep the bill at $79 rather than $200+:

| Excluded | Would cost | Why it is not here |
|---|---|---|
| **NAT Gateway** | $32.85/mo per AZ | instance sits in a public subnet; the security group accepts traffic only from the ALB |
| **RDS / Aurora** | $30+/mo | Supabase |
| **Fargate** | +$60–100/mo | one instance is sufficient at this scale |
| **Secrets Manager** | $0.40/secret/mo | SSM Parameter Store is free at this volume |
| **Multi-AZ** | ~2× compute | demo-tier concurrency does not require it |
| **WAF** | $5+/mo | add at C4 when a real cohort arrives |
| **Paying support plan** | $29–100/mo | more than the entire compute budget |

**Unbounded-egress warning.** AWS egress is $0.09/GB beyond 100 GB/month free. A demo will not approach this, but a misconfigured asset loop can. Set a **billing alarm at $100/month** on day one.

## Consequences — the properties this buys

The reason to take an ALB with one instance is not throughput. It is four things:

1. **Health checks.** A container that fails is pulled from the target group and replaced. The site stays up.
2. **Zero-downtime deploys.** A deploy is: build image → push to ECR → register new task → ALB drains the old one. **60–90 seconds, no interruption.**
3. **Reversibility.** Rollback is repointing to the previous image. One command.
4. **A scaling path that needs no re-architecture.** A second college means a second instance registered to the same target group. The ALB is already there.

**Definition of a deploy:**

```bash
# 1. CI builds and pushes  →  <account>.dkr.ecr.<region>.amazonaws.com/academy-api:<sha>
# 2. on the instance:
docker compose pull
docker compose up -d --no-deps api
# 3. ALB health check confirms 200 /healthz, then retires the old container
```

Under two minutes end to end. **This is the mechanism that lets product development continue without ever touching the live site** — and it is the reason Track B and Track A do not block each other in `Academy-Delivery-Roadmap-2026-Q4-v1.0`.


## DNS — Wix, and why Route53 is not needed

**`quintt.co.in` is registered at and managed by Wix.** That removes one line item and one risk from the diagram above:

| | With Route53 | With Wix DNS |
|---|---|---|
| Hosted zone cost | $0.50/mo | $0 |
| Nameserver migration | required, propagation risk | not required |
| Records needed | full zone | **one CNAME** |

**The setup:**

1. In Wix DNS, create **`learn` → CNAME → the ALB's DNS name** (`k8s-…elb.amazonaws.com`). A subdomain CNAME is valid; an apex record would not be.
2. ACM certificate for `learn.quintt.co.in`, **DNS-validated** by adding the single validation CNAME Wix provides. Certificate issuance typically completes in under 30 minutes.
3. ALB listener on 443 with that certificate; HTTP 80 redirects to 443.

**Two consequences worth stating:**

- **Route53 disappears from the architecture.** The ALB is addressed by CNAME, not by an alias record, so it does not need to live in Route53.
- **Propagation is the only variable.** Wix DNS is not fast; allow up to an hour. The 48-hour dual-run in the roadmap covers this comfortably.

**One thing to confirm before building:** the platform is currently live at **`learn.quintt.co.in`** — `.co`, not `.co.in`. If both are in use, the CNAME above only covers `.co.in`, and whichever domain is on a business card or in a college's letter of intent is the one that must resolve on demo day. **Decide the canonical domain before A3**, not after.

## Security posture

- Instance in a **public subnet** but the security group accepts 443/80 **only from the ALB's security group**, and SSH **only from a single operator IP** (or SSM Session Manager, preferred — no inbound SSH at all).
- Secrets in **SSM Parameter Store** (SecureString), injected at container start. Not in the repository, not in the Compose file.
- Supabase keys remain least-privilege per `ADR-ENG-001`. The service-role key never reaches the browser.
- CloudWatch log retention set to **7 days** explicitly. The default is never-expire, and it is a silent bill.

## Migration approach — lift and shift

**No refactoring during the move.** The AWS deployment runs exactly the containers currently on Fly. Rationale: any change made during a migration makes a failure ambiguous, and the deadline does not permit debugging two variables at once.

Order: inventory and Dockerfiles → ECR and CI → instance and ALB → deploy mechanism → observability → **48 hours with both stacks live** → DNS cutover → Fly decommission.

The 48-hour overlap costs a few dollars and converts a DNS mistake from an outage into an inconvenience.

## Cost at the next tier

When the first college signs, two changes: a second instance behind the same ALB (+$49) and Supabase Small (+$15). **≈ $145/month**, still inside credits. No re-architecture required.

## Open questions

| # | Question | Owner | Blocks |
|---|---|---|---|
| 1 | ~~Registrar and DNS access for `quint.co`~~ | — | **resolved, see DNS below** |
| 2 | Which services currently have Dockerfiles, and were any built by hand on Fly | Engineering | the instance build |
| 3 | ~~Region~~ | — | **resolved: `ap-south-1`** |

**Answered 30 Oct: `ap-south-1` (Mumbai).** Commercial as much as technical — Indian colleges and government bodies will ask where learner data lives, and Mumbai is the answer they expect. Latency to Singapore from India is 40–70 ms; Mumbai is single-digit. Supabase project region should match if it does not already.

## Changelog

| Version | Date | Change | Author |
|---|---|---|---|
| v1.5 | 2026-11-07 | **SUPABASE MIGRATION RE-APPROVED.** The v1.0 rejection of RDS is overturned. Founder approved migrating the database from Supabase to AWS RDS PostgreSQL. $1,000 AWS Activate credit (ID 10070096768, valid through 2028-12-01) covers infrastructure. Eliminates Supabase as dependency. Accelerates 18 of 87 enterprise readiness tasks. See AWS-Activate-Credit-and-Supabase-Migration-v1.0.md for full analysis. | Anand Ganesan (Founder & MD) |
| v1.4 | 2026-10-30 | Two corrections that change the decision record rather than the design. **Ownership:** the service repositories are under **`quintt-ai`**, this vault under `quintt-mindfleet`; the ADR named one org for both. **Image builds move out of `academy-infra`**: one workflow per repository authenticating with GitHub OIDC, because a single cross-repository workflow needs a long-lived PAT and a `GITHUB_TOKEN` cannot read sibling private repositories. No credential is stored anywhere. Also records that **no AWS credentials existed** on the executing machine as of 30 Oct, which is why R-12 exists. |
| v1.3 | 2026-10-30 | `academy-embeddings` is resolved: it is **Ollama** serving `nomic-embed-text` (768-dim) on **11434**, on the tutor request path, with a rebuildable model-cache volume and the retrieval index in Supabase pgvector. It runs as a pinned upstream image on the same instance — no build, no ECR repository. `academy-litellm` is corrected to build from `academy-infra/deploy/litellm/` with that directory as context. Container ports corrected to api 3000 / tutor 3001, host ports preserved. Adds risk **R-11**, embedding model identity. |
| v1.2 | 2026-10-30 | Corrects the chain head from `0100` to **`0099`** — measured by the executor in `BUILD-AWS-010` Step 1. No `0100` exists in any branch. Also records that the scope is **five services**, not six: `academy-embeddings` has no Dockerfile in any repository and is expected to be an upstream image, and `quintt-official-website` is a sixth repository outside the relay window, deferred as risk **R-10**. |
| v1.1 | 2026-10-30 | Three open questions answered. **Region `ap-south-1` (Mumbai)** — procurement answer and single-digit latency. **DNS is at Wix**, so Route53 is removed from the architecture: one `learn` CNAME to the ALB plus one ACM validation CNAME, and no nameserver migration. Flags that the platform is live at `learn.quintt.co.in` while the registered domain is `quintt.co.in`, so the canonical domain must be decided before the cutover. **Dockerfiles unconfirmed** — founder believes they exist; A1 verifies rather than assumes. |
| v1.0 | 2026-10-30 | Initial record. Single EC2 + ALB + Docker Compose at ≈$79/month, chosen over Lightsail for health checks and zero-downtime deploys, over Fargate on the $32.85/month NAT gateway, and over EKS on the control-plane fee. Records the deliberate exclusions that keep the bill bounded, the four properties the ALB actually buys, the lift-and-shift constraint, and three open questions of which DNS access blocks the whole migration. | masterpod (Strategy & Capital) |
