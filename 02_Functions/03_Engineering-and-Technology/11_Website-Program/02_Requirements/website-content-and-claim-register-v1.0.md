---
title: "Website Content and Claim Register"
type: registry
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [cmopod, ethicspod, masterpod]
related:
  - "[[Canonical-Facts-v2026-05]]"
  - "[[Quintuple-Moat-v1.0]]"
  - "[[corporate-narrative-and-messaging-framework-v0.2]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-content-and-claim-register-v1.0.md
tags: [claim-register, governance, copy, evidence]
---

# 13 — Content and Claim Register

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · **Authority: what may be said, and on what evidence**

Governing rule (D-SEO-01): **no claim ships without a source, a verification date and an approver.**
Every row below is either usable, blocked, or retired. There is no fourth state.

Status: **LIVE** = publishable · **BLOCKED** = cannot publish until satisfied · **RETIRED** = must never appear

---

## 1. The claim register

| ID | Claim | Surface | Source | Verified | Approver | Status |
|---|---|---|---|---|---|---|
| C1 | Quintuple builds governed AI infrastructure | All | D-BR-02 | 2026-11-07 | AG | **LIVE** |
| C2 | A wrong cross-tenant query is refused by the database, not filtered by the app | Home, Proof, Security | `Website-Canonical-Facts-S-63` §1 (permitted) | 2026-11-07 | AG | **LIVE** |
| C3 | Quintuple Technology Private Limited, Chennai, founded 2025 | About, Footer | `Canonical-Facts` §1 | 2026-11-07 | AG | **LIVE** |
| C4 | I = MC² — Intelligence = Models × Context² | Home, About | `Quintuple-Moat-v1.0` | 2026-11-07 | AG | **LIVE** |
| C5 | The Academy platform is live; learners progress through the programme | Academy, Home | Platform fetched 2026-11-07; `enrollments` 17 rows | 2026-11-07 | AG | **LIVE** |
| C6 | 100+ professors and 50+ education experts were interviewed during development | Academy | `Academy-Delivery-Roadmap` v1.13 | 2026-11-07 | AG | **LIVE** *(confirm exact wording)* |
| C7 | First Quintuple product to generate revenue: ₹1.5 lakh, Jan–Mar 2026, one customer | About, Distribution, Proof | Founder ruling 2026-11-07 | 2026-11-07 | AG | **LIVE** |
| C8 | The customer demanded sole rights and on-premises-only deployment; Quintuple declined and disengaged | About, Distribution, Proof | `Canonical-Facts` §7; Founder 2026-11-07 | 2026-11-07 | AG | **LIVE** *(public phrasing: "significant equity stake" — never the % figure)* |
| C9 | Quintuple Distribution is production-ready and has no live tenant today | Distribution, About | `Canonical-Facts` §7; `Website-Canonical-Facts` H1 | 2026-11-07 | AG | **LIVE** |
| C10 | AI Governance Programme (Stage 1): 15 weeks, 25 sessions, 75 hours, 3 blocks, 3 capstones | Academy | Annexure A | 2026-11-07 | AG | **LIVE** — *Stage 1 only. Whole programme is 180+ hours (D-PRC-01). Never present 75 hours as the total* |
| C11 | FDE Programme is live from 9 November 2026 | Academy, Home | Founder ruling 2026-11-07; D-PROD-01 | 2026-11-07 | AG | **LIVE from 9 Nov** |
| C12 | FDE requires completion of Stage 1 (AI Governance) | Academy | `FDE-Programme-Blueprint` §1.2; D-PROD-02 | 2026-11-07 | AG | **LIVE** |
| C13 | Curriculum covers DPDP 2023, RBI Master Direction, IRDAI guidelines, EU AI Act, NIST AI RMF and OWASP LLM Top 10 | Academy | Annexure A, sessions T2-S01…T2-S13 | 2026-11-07 | AG | **LIVE** |
| C14 | Certificate in AI Governance issued by Quintuple; co-branding available with partner college | Academy | Annexure A p7 | 2026-11-07 | AG | **LIVE** |
| C15 | Stage 1 ₹10,000; full programme ₹17,500 (B2C only) | Academy | D-PROD-03; `programmes` table | 2026-11-07 | AG | **LIVE** |
| C16 | Quintuple Campus unifies six institutional functions | Campus | Founder 2026-11-07 | 2026-11-07 | AG | **LIVE** |
| C17 | Campus has been demonstrated to a state government | Campus, Proof | `Quintuple-Rapid-Engineering.pdf`; canon | 2026-11-07 | AG | **LIVE** |
| C18 | Under DPDP the institution is Data Fiduciary and Quintuple is Data Processor | Campus, Security, Privacy | `Edu-OS-Technical-and-Governance-Record` | 2026-11-07 | AG | **LIVE** |
| C19 | Government receives aggregate-only, minimum-cohort-floored intelligence; never an individual record | Campus | Canon | 2026-11-07 | AG | **LIVE** |
| C20 | Quintuple runs on AWS in `ap-south-1` (Mumbai) | Security | `AWS-Activate` doc; **D-INFRA-01 resolved 2026-11-07** | 2026-11-07 | AG | **CONFIRMED 2026-12-11** — Founder confirmed the live site serves from AWS `ap-south-1` (region stated; website DB `zhjwxamqeypgtvbvwcpd` already `ap-south-1` per D-DATA-10). Residency claims publishable. Cutover hygiene: verify response headers (AWS/CloudFront edge) once under S5. |
| C21 | Marketing data and product data are deliberately separated; the site database never touches learner records | Security, Privacy | D-DATA-01 | 2026-11-07 | AG | **LIVE** *(true once the new project is live)* |
| C22 | The 13-function governed model | About | `personas.csv` | 2026-11-07 | AG | **LIVE as architecture only — never as counts (D-PROD-07)** |
| C23 | Withdrawal within 15 days of payment, running through cohort start; pro-rata against undelivered sessions after | Academy/Programme, Refunds | L4 v0.2 §3–§4 (ratified 2026-11-07) | 2026-11-07 | AG | **LIVE** |

## 2. Blocked claims

| ID | Claim | Why blocked | Unblocked by |
|---|---|---|---|
| B1 | Any **learner or user count** ("100+ learners", "18 registered") | Three conflicting figures across three records | A dated, reconciled register |
| B2 | Quintuple Campus is a **"free institutional operating system"** | Currently on the live site; no canon source | Founder sign-off |
| B3 | Campus/Campus deployment or district counts | No deployment exists | A signed deployment |
| B4 | Any **placement, salary or outcome** claim | No outcome data | Verified cohort outcomes |
| B5 | Any **institutional pricing** | D-BR-06 | — (permanently blocked publicly) |
| B6 | FDE "standalone programme" | D-PROD-02 | — (permanently blocked) |
| B7 | MindFleet as a product, platform offering, or licence | D-NAME-06 | FY27 |
| B8 | ₹ amounts, margins, COGS, ROI | Firewall §2 (Register A) | — (permanently blocked publicly) |
| B9 | DPDP penalty figures (₹ crore) | Firewall §2 | — (permanently blocked) |
| B10 | Distributor OS customer name | NDA | Written consent |
| B11 | "The rubric is published before the cohort starts" | Asserted in the v2 reference; no record of publication | Founder confirmation that it is published, and where |
| B12 | "Most engineers carrying the forward-deployed title have done two of those five modules' worth of work" | A market assertion about candidates; no survey behind it | Either a first-hand hiring record, or rewrite as an explicitly attributed opinion |

## 3. Retired claims — must never appear

| # | Retired | Why |
|---|---|---|
| X1 | "Autonomous Enterprise" | Retired entirely (S-65/S-66). Also still inside Annexure A — must be renamed (D-PROD-05) |
| X2 | "234 live shops / in production" | **Factual error.** Recorded in `Quintuple-Moat-v1.0` §8 |
| X3 | "LCM / Large Cognitive Model / 8-Layer Architecture" | Pre-rebrand residue |
| X4 | "Governance-First AI Operating System" *(company chrome)* | Retired in chrome by S-65; survives only as an internal value name and the Campus descriptor lineage |
| X5 | "EKOS / Enterprise Knowledge Operating System" | D-BR-03 |
| X6 | "Four independent builds" | MindFleet is not a product |
| X7 | "MindFleet Academy is the student-learning persona of Campus" | Superseded (D-NAME-08) |
| X8 | "Edu OS", "Distributor OS", "MindFleet Academy", "IaaGS Studio" | Renamed (D-NAME-02…05) |
| X9 | "Delivered in weeks" | Services promise, not corporate positioning |
| X10 | "AI-powered", "cutting-edge", "seamless", "enterprise-grade", "revolutionary" | Mechanism-free adjectives |

## 4. Copy inventory

| Page | Copy status | Owner | Notes |
|---|---|---|---|
| `/` | **To write** | Programme | Needs the category sentence; the single most important paragraph on the site |
| `/academy` | **To write** | Programme | Longest page. Two-stage spine. Pricing block. Assessment section |
| `/campus` | **To write** | Programme | Six personas as architecture. Compliance wedge |
| `/distribution` | **To write** | Programme | Includes the ₹1.5L story — the highest-value paragraph in the site |
| `/studio` | **To write** | Programme | Short |
| `/about` | **Revise** | Programme | Existing page is good; needs MindFleet reframe, name story, AE removal |
| `/proof` | **Revise** | Programme | Existing page exists; needs the distribution story and refusal |
| `/security` | **Rewrite** | Engineering | Replace with AWS-anchored posture + data separation statement |
| `/contact` | **Revise** | Programme | Intent-based routing; consent; SLA copy |
| Legal L1/L2/L4/L5 | **Draft** | Programme + counsel | See doc 15 |
| `/kaniyan` | **To write** | Programme | P1 |
| Annexure A public edition | **Revise** | Programme | 10 changes, see doc 15 §5 |

## 5. Vocabulary

**Own:** governed AI infrastructure · IaaGS · the refusal · governed system · substrate · compounding context · state-of-knowledge not state-of-mind · preparation layer · production-ready

**Never:** see §3 above, plus "trust us" (the proposition being replaced) and "proven" without evidence.

## 6. Governance of this register

1. A claim is added **before** copy is written, not after
2. Each row has an approver — currently AG for all
3. Verification date is the date the source was read, not the date the copy was drafted
4. Claims expire: any LIVE claim unverified for 6 months reverts to BLOCKED until re-checked
5. Publishing a claim not in this register is a defect of the same severity as a broken form

> This register is the artefact that prevents the vault's existing failure mode — three versions of a learner count, a departed employee on a leadership page, "234 live shops" in a locked document — from recurring on the public surface.
