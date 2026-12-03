---
title: "Academy — Infrastructure, Local Setup and Epic Planning Baseline"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-build-design-repository-and-local-baseline-proposal-v0.1]]", "[[academy-api-platform-repository-decision-v1.0]]", "[[academy-aws-infrastructure-and-credit-evidence-v0.1]]", "[[academy-experience-coverage-and-handoff-review-v0.1]]", "[[academy-product-scope-and-first-release-boundary-v0.8]]", "[[academy-founder-discussion-handoff-approval-v1.0]]"]
tags: [academy, infrastructure, local-development, aws, epics, planning, draft]
---

# Infrastructure, local setup and epic planning baseline

> **Founder-approved planning baseline at the discussed scope; this document remains a draft working record.** The Founder approved the proposed local-first, cost-conscious baseline and its service **candidates**, with compatibility, region, security, provider terms, full costs and exact versions still to verify. This records the Founder's epic and domain direction. It is not an approved physical architecture, package lock, service procurement, development green flag, deployment, DNS change, migration or public release. Existing approved requirements and gates remain in force; resolve any conflict with a locked source through controlled review, not silent amendment.

## 1. Intent and existing decisions

Academy is a **fresh rebuild**, with the visual experience and approved architecture as inputs. The experimental deployment is historical evidence, not a requirement to reuse its code, resources, stack or topology. The Founder reports that existing deployed data is already stored locally and intends to replace the existing build once development is complete; its scope, currency, integrity and suitability have **not** been independently inspected. Preserve existing users, enrolments, payments, records and certificate obligations where applicable through a separately planned and authorised transition. Do not assume a local copy is complete, current, a tested backup or an automatic migration source.

Previously selected foundations remain: AWS-first; fresh local PostgreSQL; S3 intended for suitable files/audio; India target for learner-data storage and AI processing; policy enforced in PostgreSQL for protected data held there and independent checks at files, actions, tools and external calls. The [[academy-build-design-repository-and-local-baseline-proposal-v0.1|repository and local baseline]] records the Founder's approved integrated modular platform, initially one PostgreSQL database with logical ownership and restricted cross-module access, and **Platform and Infra** repositories with the vault separate. [[academy-api-platform-repository-decision-v1.0|D-606]] places API in Platform initially; persona modules are not automatically separate repositories or services. This planning record does not reopen those decisions or establish live enforcement.

The Founder describes AWS credit as providing **approximately six to eight months of continuity**, used as an initial planning assumption, not an independently confirmed forecast. The [[academy-aws-infrastructure-and-credit-evidence-v0.1|earlier credit snapshot]] is historical. Actual balance, expiry, service eligibility, consumption and cash charges require later verification; credits are not a spend limit. The aim is the most cost-efficient **total operating solution**, not default reuse or lowest apparent compute price.

## 2. Four epics — founder validation, then public release

The Founder clarified that these are successive **internal validation milestones**, not public launches followed by user-feedback-led design of the next stage. The intended experience and architecture already guide the work. Build a section, deploy that section to a restricted AWS environment for the Founder to validate, then continue. Exact module scope, acceptance evidence, dates and dependencies for each epic remain to map.

| Epic | Founder direction | Working interpretation and prerequisites |
|---|---|---|
| 1 — B2C | Build the B2C experience with the full authentication foundation; deploy for Founder validation. | Direct-learner identity and the agreed B2C experience on shared foundations. Exact coverage of programmes, learning, commercial, personas and exceptions must be mapped against current sources; do not silently reduce this to an authentication-only public release. |
| 2 — B2B | Add the organisation experience and validate it. | Organisation, authorised representative, sponsored learner and seat/invitation/reporting capabilities, within independently scoped accounts and permissions; determine precise epic acceptance later. |
| 3 — complete platform and final release | Add the Quintuple platform-level experience; validate the connected Academy and prepare the complete public release. | Expanded operational, privacy and governance work with scoped human roles. A live validation deployment and Founder review do not by themselves authorise public release. |
| 4 — continuity | Discuss and improve operations, infrastructure and the platform after production. | Maintain and evolve using evidence; deferring this discussion does not defer baseline security, backup, support or release safeguards needed before learners are served. |

Even epic 1 needs minimum required identity, policy, trace, human operational/support and safe-failure capabilities. Full platform workspace presentation may be later, but a persona or incomplete admin screen cannot substitute for enforcement. B2B and direct accounts and their records remain separate. Persona denial handling and Founder-reserved decisions are not a manual approval of every routine AI response.

The locked [[academy-product-scope-and-first-release-boundary-v0.8|product scope and first-release boundary]] describes the intended complete first production release. These epics are described as **internal validation before that release**; do not silently present them as independent public releases or amend locked scope. If a later decision changes the public release boundary, reconcile it through a controlled amendment. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] continues to hold affected time-limited credit redemption until expiry-at-commit is enforceable.

## 3. Local development planning baseline

The earlier Founder-reported local setup is a **2019 Intel MacBook Pro, 16 GB RAM, about 213 GB free at the time of the screenshot**, with OrbStack, PostgreSQL, pgAdmin 4, Git, VS Code, 1Password and OpenCode reportedly installed. Hardware, available disk, versions, licensing, access and compatibility are not newly verified. Existing tools and databases are not to be replaced or altered by default. OrbStack and Compose are the approved planning approach for isolated local services; actual installation and configuration remain separate.

| Need | Planning approach | Boundary / verification |
|---|---|---|
| Local services | OrbStack with Docker Compose; reproducible startup, teardown and documented versions. | Check Intel/macOS and image compatibility; do not change the existing database. Test that teardown cannot destroy unrelated data. |
| Data and policy | Fresh local PostgreSQL instance, version-controlled migrations, separate runtime and migration roles, synthetic fixtures. | Verify policies using real PostgreSQL, including direct queries, pooled-context reset, privileged roles and cross-account denial. Never fetch production data as a fallback. |
| Development tools | Existing Git and VS Code; Platform and Infra repositories; vault separate. | Confirm actual local/remote repository ownership, paths, supported tool versions and access before any creation or change. |
| Secrets | Existing 1Password or another separately assessed mechanism; examples contain no secrets. | Never place credentials in Git, prompts, logs or chat. Runtime, migration, human and provider privileges are distinct. |
| External services | Simulated email, payment, identity and AI outcomes by default, including failures. | Use separately scoped AWS/provider sandbox credentials only when authorised. Simulation does not prove production identity, deliverability, model quality or provider behaviour. |
| Hardware | Start on the reported 16 GB machine. | Rough planning estimates: reserve 4–6 GB for containers and 30–50 GB free storage; actual usage and performance are unmeasured and may differ. Do not require a replacement machine or GPU without evidence. |

The approved local design requires individually scoped development/testing; synthetic data by default, separate roles, no production connections or real learner/payment/answer/chat data without separate approval. See [[academy-infrastructure-local-development-v1.0|local development requirements]] and [[academy-infrastructure-environment-separation-v1.0|environment separation]]. A local identity simulator is for development only and is not a production identity system.

## 4. Application and dependency baseline

The following are **approved planning starting points**, not installed software or locked exact versions. Compare support, compatibility, licences, security and actual operating costs before final selection:

| Area | Primary planning candidate | Remaining verification |
|---|---|---|
| Frontend | React, TypeScript and Vite | Public discoverability, rendering, accessibility, responsive behaviour and approved visual direction. |
| API | TypeScript on Node.js; Fastify primary framework candidate | Runtime validation, trusted identity propagation, streaming and provider compatibility; TypeScript types alone are not permission checks. |
| Runtime | Evaluate Node.js 24 LTS as a conservative baseline and Node.js 26 LTS as a longer-support alternative. | Select a supported, compatible release and security-patched version at implementation. [Node release schedule](https://github.com/nodejs/Release) is subject to change; no patch version is pinned here. |
| Database | PostgreSQL 18 primary candidate, local and managed where compatible. | Verify exact supported patch, RDS instance class, region, extensions and cost; choose another supported version if justified. AWS states [RDS supports PostgreSQL 18](https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-rds-postgresql-major-version-18/), not that the desired class is available in our account. |
| Background work | PostgreSQL-backed durable jobs as a starting candidate. | Test leases, duplicate/uncertain outcomes, failures and load; evaluate a managed queue if needed. A transactional intent is not proof of delivery or payment. |
| Verification | Vitest for application tests, Playwright for browser journeys, plus direct real-PostgreSQL, accessibility and security tests. | Actual versions, coverage, environment and independent human review remain open; tools do not themselves prove accessibility or security. |

Use a reviewed package and integration **bundle layer** with exact tested dependency locks, documented licences and update/patch procedure. Provide clear provider interfaces where useful, without inventing an extra deployment for the bundle. Separate editable 3D/persona/backdrop source assets, formats, ownership, performance and packaging remain undecided; flattened approved studies and the large Drive logo concept are not production-ready assets. The [[quintuple-experience-first-iteration-method-v0.1|experience-first method]] and [[quintuple-visual-foundation-batch-review-v0.1|draft visual foundation studies]] retain their scope.

## 5. AWS and external-service planning candidates

AWS is the primary direction, with the following **candidates**, not selected or running services. Avoid provisioning every component before its epic requires it. India processing and storage requirements apply to backups, logs, models, external processors and supporting flows as well as the database; an India endpoint by itself does not prove compliant routing.

| Need | Primary candidate / direction | Required selection evidence |
|---|---|---|
| Region | Mumbai `ap-south-1` starting candidate | Availability, actual routing, residency and service terms for each flow; other India regions may be evaluated. |
| Compute and ingress | ECS with Fargate, behind appropriate HTTPS routing; compare small EC2 deployment | Compare full cost and operations including application/container hours, load balancer, network/egress, public IPs, monitoring and recovery. Fargate is simpler to operate but not automatically cheapest; do not assume an availability outcome. |
| Database | RDS PostgreSQL | Compare supported version/class, private networking, size, backup, restore, availability and cost. A single instance has no automatic database failover; public-release recovery objectives and availability configuration need an explicit decision. |
| Files and prepared audio | S3 | Separate public and protected material, enforce current actor/resource access at the file boundary, version and protect objects; audio QC is needed for learner release. |
| Identity | Cognito | Prove appropriate email verification, recovery, context and B2C/B2B account separation. Identity provider login does not itself authorise actions. |
| AI | Bedrock behind a controlled interface | Evaluate actual model and India inference profile, quality, pricing, retention, terms, source access and independent action checks. A global profile is not equivalent to an India-only profile; see [AWS inference routing guidance](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html). |
| Email | SES | Sender/domain verification, deliverability, permitted notices and factual states; sandbox versus real sending remains separate. |
| Payment | Razorpay direction | Sandbox and independently verified evidence, idempotent reconciliation and failure/uncertainty handling. No prices or provider contract selected by this record. |
| Operations | IAM, CloudWatch, managed secrets, backup/recovery and cost alerts | Separate least-privilege human and service identities, MFA for privileged humans, appropriate log minimisation/retention, tested restores, defined owners and alert thresholds. |
| Domain and HTTPS | DNS and managed certificates; exact topology not selected | Validate domain control, certificates, callback paths, provider dependencies and proposed cutover before any change. DNS alone is not an HTTP redirect. |

Do not infer a selected model, GPU fleet, Kubernetes, separate persona servers, vector database, multi-region disaster recovery or specific paid availability tier. Add a service when its benefit and cost are justified; restore/recovery and operational controls are needed even without these additions.

## 6. Environments, domain and transition

| Environment | Intended purpose | Data / authority |
|---|---|---|
| Local | Reproducible development and verification. | Synthetic by default; no production credentials, data or cloud effects by default. |
| AWS founder-validation | Restricted internal deployment of each epic for Founder review. | Separate access, credentials and test data; sandbox integrations as appropriate; prevent public access and unintended messages/charges. Review is not public release. |
| Production | Complete Academy for learners after explicit release decision and evidence. | Independently protected real data, approved integrations, operations, support and recovery. Do not automatically copy production into lower environments. |

The Founder proposed **`www.academy.quintt.co.in`** for Academy and directing **`learn.quintt.co.in`** to the new address. This is a proposed hostname and redirect direction, not proof of domain control or an applied DNS/HTTP change. The recommended sequence is to keep the old address serving existing users during internal epics, then plan cutover at final release. Exact redirect timing, mapping, domain/certificate ownership and rollback require agreement. Assess old paths and query parameters, verification and invitation links, sessions, payment/provider webhooks and email callbacks; redirects must not leak sensitive tokens or cause duplicate financial effects. Backend callbacks may require provider-specific updates rather than a generic browser redirect. Do not redirect traffic to an incomplete private build or overwrite the existing system during planning.

## 7. Evidence and next decisions

1. Review the draft [[academy-experience-epic-map-and-validation-plan-v0.1|experience epic map and Founder-validation plan]], which maps S01–S16, commercial, B2B and platform destinations and their dependencies using [[academy-experience-coverage-and-handoff-review-v0.1|the coverage review]]. Decide epic placement and acceptance; visual approval is not proof of working journeys.
2. Validate the actual local machine, current tools and compatible versions without changing them. Complete the trusted-context, schema and policy design before claiming the local setup works.
3. Compare Fargate and EC2 end-to-end costs under a documented workload and availability scenario. Include RDS class/storage/backups, network, ingress, logs, S3 and transfer, email and AI use, credits and non-credit charges. No workload, price quote or six-to-eight-month forecast has been independently established.
4. Evaluate selected service candidates and real integration behaviour, including India handling, support, rights, legal/privacy and required independent review. Define operator/incident responsibility and measurable recovery objectives. No real provider or production data access follows automatically.
5. Record a transition plan for the existing system: authorised inventory, data/source currency and integrity, mapping, identity and payment obligations, protected backup, rehearsal, coexistence, cutover and rollback. Source reports of a local copy are not proof of a tested restore.
6. Complete the applicable Tech PMO and obtain the [[academy-founder-discussion-handoff-approval-v1.0|separate Founder development green flag]] before development; infrastructure setup, deployment, data migration and production release each remain governed by their applicable authority and evidence. No infrastructure, provider, database, DNS, repository, credential, product code or release has been changed by this record.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Recorded local-first infrastructure and dependency planning baseline; four founder-validation epics, primary service candidates, proposed domain/transition and verification needs. | Founder approved the presented planning baseline. Exact products/versions, configurations, costs, epic acceptance, implementation and public release remain separate. |
| Epic map route | Linked the draft destination-level epic map, dependencies and proposed Founder walkthroughs. | Founder requested the map; detailed placement and acceptance remain for review. |
