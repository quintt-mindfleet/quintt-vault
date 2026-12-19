---
title: "Website Content and Claim Register"
type: registry
status: living
version: v1.2
last_updated: 2026-12-14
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
Version v1.2 · 14 December 2026 · **Authority: what may be said, and on what evidence**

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
| C10 | AI Governance Programme (Stage 1): 15 weeks, 25 sessions, 75 hours, 3 blocks, 3 capstones | Academy | Annexure A | 2026-11-07 | AG | **RETIRED 2026-12-14** — structure superseded by C32 (§4a numbers ruling: vault canonical). Never publish 15 weeks / 75 hours / 3 blocks / 3 capstones. Whole-programme ≈180 hours stands (D-PRC-01) |
| C11 | FDE Programme is live from 9 November 2026 | Academy, Home | Founder ruling 2026-11-07; D-PROD-01 | 2026-11-07 | AG | **LIVE from 9 Nov** |
| C12 | FDE requires completion of Stage 1 (AI Governance) | Academy | `FDE-Programme-Blueprint` §1.2; D-PROD-02 | 2026-11-07 | AG | **LIVE** |
| C13 | Curriculum covers DPDP 2023, RBI Master Direction, IRDAI guidelines, EU AI Act, NIST AI RMF and OWASP LLM Top 10 | Academy | Annexure A, sessions T2-S01…T2-S13 | 2026-11-07 | AG | **LIVE** |
| C14 | Certificate in AI Governance issued by Quintuple; co-branding available with partner college | Academy | Annexure A p7 | 2026-11-07 | AG | **LIVE** |
| C15 | Stage 1 ₹10,000; full programme ₹17,500 (B2C only) | Academy | D-PROD-03; `programmes` table | 2026-11-07 | AG | **LIVE** — *re-noted 2026-12-14: presentation re-issued via C34 (bundle launch ₹17,500 = 30% off ₹25,000, ex-GST, FDE bundle-only); base figures stand* |
| C16 | Quintuple Campus unifies six institutional functions | Campus | Founder 2026-11-07 | 2026-11-07 | AG | **LIVE** |
| C17 | Campus has been demonstrated to a state government | Campus, Proof | `Quintuple-Rapid-Engineering.pdf`; canon | 2026-11-07 | AG | **LIVE** |
| C18 | Under DPDP the institution is Data Fiduciary and Quintuple is Data Processor | Campus, Security, Privacy | `Edu-OS-Technical-and-Governance-Record` | 2026-11-07 | AG | **LIVE** |
| C19 | Government receives aggregate-only, minimum-cohort-floored intelligence; never an individual record | Campus | Canon | 2026-11-07 | AG | **LIVE** |
| C20 | Quintuple runs on AWS in `ap-south-1` (Mumbai) | Security | `AWS-Activate` doc; **D-INFRA-01 resolved 2026-11-07** | 2026-11-07 | AG | **CONFIRMED 2026-12-11** — Founder confirmed the live site serves from AWS `ap-south-1` (region stated; website DB `zhjwxamqeypgtvbvwcpd` already `ap-south-1` per D-DATA-10). Residency claims publishable. Cutover hygiene: verify response headers (AWS/CloudFront edge) once under S5. |
| C21 | Marketing data and product data are deliberately separated; the site database never touches learner records | Security, Privacy | D-DATA-01 | 2026-11-07 | AG | **LIVE** *(true once the new project is live)* |
| C22 | The 13-function governed model | About | `personas.csv` | 2026-11-07 | AG | **LIVE as architecture only — never as counts (D-PROD-07)** |
| C23 | Withdrawal within 15 days of payment, running through cohort start; pro-rata against undelivered sessions after | Academy/Programme, Refunds | L4 v0.2 §3–§4 (ratified 2026-11-07) | 2026-11-07 | AG | **LIVE** |
| C24 | Customer data is never used to train AI models | Security, Privacy, Home | Founder ruling 2026-12-14 (Security §9a) | 2026-12-14 | AG | **LIVE** |
| C25 | All AI models are served through AWS Bedrock only | Security, Home | Founder ruling 2026-12-14 (Security §9a) | 2026-12-14 | AG | **LIVE** |
| C26 | Incident notification within 72 hours of confirmation | Security, Home | Founder ruling 2026-12-14 (Security §9a) | 2026-12-14 | AG | **LIVE** |
| C27 | Academy launches only after security, privacy and accessibility tests pass (release gate) | Security, Accessibility, Home | Founder ruling 2026-12-14 (Security §9a) | 2026-12-14 | AG | **LIVE** |
| C28 | DPDP compliance posture is current; institution = Data Fiduciary, Quintuple = Data Processor (C18 unchanged) | Security, Privacy | Founder ruling 2026-12-14 | 2026-12-14 | AG | **LIVE** |
| C29 | Mission, ratified verbatim: "To build governed AI infrastructure that institutions can adopt without being asked to trust a vendor." | About | Founder ratification 2026-12-14; vision-mission-and-values v0.1 | 2026-12-14 | AG | **LIVE** |
| C30 | Vision statement, locked verbatim (page centerpiece, on-page status label ASPIRATIONAL): "To redefine how humans and intelligent systems collaborate, creating a world where autonomy serves purpose and innovation remains accountable." | About | vision-statement v1.0 LOCKED; Founder 2026-12-14 | 2026-12-14 | AG | **LIVE** — *publishable for the first time* |
| C31 | Values = five names only, no definitions published: Governance-First · Architect Mindset · Practitioner-Led · Compounding Intelligence · Built in India | About | Canonical Facts §6 (names verified); Founder pick B 2026-12-14 | 2026-12-14 | AG | **LIVE** |
| C32 | AG structure: 8 modules · 25 lessons · ≈60 hours · validity = 6 months (time to complete) | Programme, Academy | AG structure v1.0; §4a numbers ruling (vault canonical) 2026-12-14 | 2026-12-14 | AG | **LIVE** — *supersedes C10* |
| C33 | FDE structure: 5 modules · 12 units · 36 lessons · ≈120 hours; sold only inside the AG + FDE bundle | Programme | FDE structure v0.1; W-11 closed 2026-12-14 | 2026-12-14 | AG | **LIVE** — *standalone blocked (B6)* |
| C34 | AG + FDE bundle ₹17,500 launch price (30% off ₹25,000), ex-GST; bundle validity = 1 year (time to complete) | Programme | W-11 closed (Founder 2026-12-14) | 2026-12-14 | AG | **LIVE** — *re-issues C15 presentation* |
| C35 | FQP (Faculty Qualification Programme) runs by selection — not a separate exam | Academy, Programme | §3a/§4a approved 2026-12-14 | 2026-12-14 | AG | **LIVE** |
| C36 | FDE roles in India up +1,807% year over year (Indeed, June 2026) | Programme | §4a stat register A (approved 2026-12-14) | 2026-12-14 | AG | **LIVE** |
| C37 | FDE roles globally up +729% year over year (Indeed, April 2026) | Programme | §4a stat register B (approved 2026-12-14) | 2026-12-14 | AG | **LIVE** |
| C38 | AI-governance skills demand up +150% year over year (LinkedIn, 2026) | Programme | §4a stat register C (approved 2026-12-14) | 2026-12-14 | AG | **LIVE** |
| C39 | 60% of the Fortune 118 expected to appoint a head of AI governance by end-2026 (Forrester) | Programme | §4a stat register D (approved 2026-12-14) | 2026-12-14 | AG | **LIVE** |
| C40 | OECD TALIS 2024: teachers average 3.0 hours/week on general administration; 69% name it their top workload stressor | Campus | §5 stat register A (approved 2026-12-14); OECD TALIS 2024 | 2026-12-14 | AG | **LIVE** |
| C41 | Naming law: QUINT = the public-facing technology layer today; MindFleet = the system it becomes (by FY27); vault-internal names never appear publicly | All | D-NAME-06 amended; §8 approved 2026-12-14 | 2026-12-14 | AG | **LIVE** |
| C42 | FY27 is the public date string for roadmap timelines; Q2 2027 is internal only and never published | MindFleet, About, Home | Founder ruling 2026-12-14 (§8) | 2026-12-14 | AG | **LIVE** |
| C43 | Audience tenure (approximate completion — schedule, never outcome): individual ~6 months at 2–3 hrs/day · college cohort ~9 months at 1–2 hrs · organisation ~2–3 months intensive; total ≈180 hours | Academy, brochure | §3b tenure matrix, Founder 2026-12-14 | 2026-12-14 | AG | **LIVE** — *validity ≠ tenure; never phrase as readiness* |
| C44 | Kaniyan is a Q&A layer, not a product | Security, Home | Founder ruling 2026-12-14; D-BOT-02 | 2026-12-14 | AG | **LIVE** |
| C45 | DPDP Act obligations commence 13 May 2027 (statute date, published in home `#why-now`) | Home | DPDP Act statute; date per approved §1b copy | 2026-12-14 | AG | **LIVE** |
| C46 | QUINT = Quintuple Unified Intelligence Neural Technology — the governance-first technology layer (identity, roles, citation and refusal, enforced at the data layer); definitional only, no deployment implied | Home, About | D-554 register extension; approved §1b GEO block | 2026-12-14 | AG | **LIVE** — *definitional; never as deployment* |
| C47 | Anand Ganesan — fifteen years structuring enterprise execution across BPO, banking and distribution; 100+ automation bots deployed across 20+ countries; Six Sigma Black Belt | Home, About | Founder confirmation 2026-12-17 | 2026-12-17 | AG | **LIVE** — *personal credentials, attestable by the Founder only; never aggregated into a company statistic, never rounded, never restated as a business metric* |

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
| B13 | NACUBO stat: administrative costs 24–28% of expenditure (vs 18% in 2000) | W-12 primary-source verification pending | Verified primary source (W-12) |
| B14 | Self-paced refund post-window trigger ("materials not yet made available") | Drafted in legal-pages-copy v1.0; not Founder-ratified | Legal review sign-off |
| B15 | Any published contact response SLA ("we reply within X") | W-13 — no number given | Founder SLA number |
| B16 | Studio five indicative price ranges as currently published | W-1 refresh pending (MVP band vs ₹5–20L market norm) | Founder reconfirm or refresh |
| B17 | MindFleet moonshot counts (13+ personas, 115+ leads, 600+ specialist agents) as public claims | FY27 architecture-only ruling (§8) | FY27 + register refresh |
| B18 | The 6–7-day demo claim | Named in §6 build gates; no source row yet | Source + Founder approval |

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
| X11 | AG structure figures "15 weeks / 75 hours / 3 blocks / 3 capstones" | Superseded by C32 (2026-12-14, vault-canonical numbers ruling); never publish |

## 4. Copy inventory

| Page | Copy status | Owner | Notes |
|---|---|---|---|
| `/` | **Approved (§1b)** | Programme | Plan v1.7 |
| `/about` | **Approved (§2a)** | Programme | Plan v2.5; mission/values/vision = C29–C31 |
| `/academy` | **Approved (§3a)** | Programme | Plan v1.8 |
| `/academy/programme` | **Approved (§4a)** | Programme | Plan v1.9; numbers = C32–C35, stats = C36–C39 |
| `/campus` | **Approved (§5)** | Programme | Plan v2.0; TALIS = C40, NACUBO = B13 |
| `/studio` | **Approved (§6)** | Programme | Plan v2.1; pricing ranges = B16 |
| `/distribution` | **Approved (§7)** | Programme | Plan v2.2; C7/C8/C9 carry |
| `/mindfleet` | **Approved (§8)** | Programme | Plan v2.3; counts = B17; FY27 = C42 |
| `/security` | **Approved (§9)** | Engineering | Plan v2.4; C24–C28, Kaniyan = C44 |
| `/contact` | **Spec'd (no narrative)** | Programme | §11 rule 12 + contact-and-lead DB v1.1 |
| Legal set (privacy/terms/refunds/cookies/grievance/accessibility) | **Approved (legal-pages-copy v1.0)** | Programme + counsel | Formal legal review = standard practice before publish |
| Brochure PDFs (4 variants) | **Spec'd (§3b)** | Programme | Design phase; tenure matrix = C43 |
| `/proof` | **SKIPPED** | — | Founder 2026-12-14 |
| `/kaniyan` | **Superseded** | Programme | No standalone page; global widget (plan §10a) |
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
