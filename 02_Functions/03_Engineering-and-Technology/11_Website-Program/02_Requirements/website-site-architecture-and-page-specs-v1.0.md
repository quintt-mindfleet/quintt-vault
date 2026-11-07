---
title: "Website Site Architecture and Page Specifications"
type: system-document
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, designpod, cmopod]
related:
  - "[[website-requirements-specification-v1.0]]"
  - "[[Customer-and-Product-Experience-Blueprint-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-site-architecture-and-page-specs-v1.0.md
tags: [site-architecture, ia, page-specs, navigation]
---

# 12 — Site Architecture and Page Specifications

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · **Authority: what each page contains**

Governed by `10-Decision-Register` and `11-Requirements-Specification`.

---

## 1. Site map

```
/                          Home — the category
/academy                   Quintuple Academy — programme, two semesters, pricing, FDE   ★primary CTA target
/campus                    Quintuple Campus — institutional
/distribution              Quintuple Distribution — proof + pilot
/studio                    Quintuple Studio — services
/about                     Company, team, architecture, the name
/proof                     Evidence: refusal, distribution story, framework coverage
/security                  Security posture (AWS + data separation)
/status                    Service status
/contact                   Enquiry intake
/careers                   Open roles
/kaniyan                   Assistant scope and limits            (P1)

/privacy                   L1 Privacy Notice (DPDP)
/terms                     L2 Consumer Terms
/refunds                   L4 Refund & Cancellation Policy
/grievance                 L5 Grievance Redressal
/cookies                   Cookie & Tracking Notice
/accessibility             Accessibility Statement
404 · 500
```

**Deliberately absent:** `/mindfleet` (D-NAME-06), any `/pricing` for institutional, any roadmap page, any "products" mega-menu of five items.

## 2. Navigation

**Primary nav (5 items maximum):** Academy · Campus · Distribution · Proof · About
**Right side:** Security · Contact · single CTA button "Book a demo"
**Footer:** all four products, Studio, legal set, `legal@quintt.co.in`, social, one-line category statement

Rule: the nav must not present five things to evaluate. It presents one thing to buy (Academy), one to aspire to (Campus), one proof (Distribution), one evidence page, one company.

## 3. Redirect map

| Retired URL | New | Code |
|---|---|---|
| `/edu-os` | `/campus` | 301 |
| `/distributor-os` | `/distribution` | 301 |
| `/mindfleet` | `/about#architecture` | 301 |
| `/academy` *(content replaced)* | `/academy` | 200 |
| `/proof` | `/proof` | 200 |
| `learn.quintt.co.in` | unchanged — CTA destination | — |

All 301s live before DNS cutover. Verify with a crawl of the old sitemap's 13 URLs.

---

## 4. Page specifications

### 4.1 `/` — Home

| | |
|---|---|
| **Purpose** | Name the category, prove it, route to the right audience |
| **Audience** | All; primary A1 |
| **Primary CTA** | Book institutional demo → `/contact?intent=demo` |
| **Sections** | 1. Hero: category sentence + one-line proof + CTA · 2. The problem (institution adopting AI under a statute) · 3. The mechanism (governance at the substrate; one sentence, no diagram at this depth) · 4. Proof strip (live Academy · distribution revenue · framework coverage) · 5. Who it's for (two lanes: college / learner) · 6. The refusal (single strongest claim, links `/proof`) · 7. Products, three cards, unequal weight · 8. CTA band |
| **Claims used** | C1, C3, C5, C7, C9 |
| **Schema** | `Organization`, `WebSite` |
| **Must not** | Stacked philosophy. No paragraph without a checkable referent |

### 4.2 `/academy` — Quintuple Academy ★

| | |
|---|---|
| **Purpose** | Sell the programme. This is the revenue page |
| **Audience** | A1 (institutional), A2 (individual) |
| **Primary CTA** | Institutional demo. Secondary: enrol → `learn.quintt.co.in` |
| **Sections** | 1. Hero: the outcome — the deployment role nobody can hire for · 2. **One programme, two semesters** — the spine of the page · 3. Semester 1: what you can do at the end (3 blocks, 25 sessions, 75h) · 4. Semester 2: FDE, live, 5 modules · 5. Why semester 2 requires semester 1 (the canon sentence) · 6. Pricing: ₹10,000 / ₹17,500 — two numbers only · 7. Assessment & integrity (verification gate, human-in-loop, what the record holds) · 8. Credential · 9. Framework coverage callout (DPDP, RBI, IRDAI, EU AI Act, NIST, OWASP) · 10. Live platform evidence (screenshots/video/walkthrough) · 11. Annexure A download · 12. Institutional CTA band (seats, invoicing, admin) |
| **Claims used** | C10, C11, C12, C13, C14, C15 |
| **Schema** | `Course` ×2 + `Offer` ×2, `FAQPage` |
| **Must not** | Three prices. Any learner count. Any placement claim. "FDE standalone" |

### 4.3 `/campus` — Quintuple Campus

| | |
|---|---|
| **Purpose** | Institutional platform for schools/colleges/government |
| **Audience** | A1 (institution-wide), A3 |
| **Primary CTA** | Request institutional briefing |
| **Sections** | 1. Hero: the institution's six jobs, in its own words · 2. The six personas as **architecture** (numbered, no counts of agents) · 3. What a department gets vs what an institution gets (Academy → Campus ladder) · 4. Compliance: NEP / NAAC / UGC audit-readiness as the wedge · 5. Aggregate-only intelligence; never an individual record · 6. DPDP posture: institution is Fiduciary, Quintuple is Processor · 7. Demonstration status — stated honestly · 8. CTA |
| **Claims used** | C16, C17, C18, C19 |
| **Schema** | `SoftwareApplication` |
| **Must not** | "Live". Deployment or district counts. "Free" until sign-off. "ERP replacement" as a headline |

### 4.4 `/distribution` — Quintuple Distribution

| | |
|---|---|
| **Purpose** | Prove the method generalises; second revenue line |
| **Audience** | A4 |
| **Primary CTA** | Request pilot conversation |
| **Sections** | 1. Hero: a new hire runs a territory in days · 2. The problem (business lives in one manager's head) · 3. What it does (route, dispatch, collections, multi-location) · 4. **The story** — first product to generate revenue; disengaged over exclusivity; zero tenants by choice (D-BR-07) · 5. Status stated plainly · 6. CTA |
| **Claims used** | C20, C21, C22 |
| **Schema** | `SoftwareApplication` |
| **Must not** | "Live", "in production", "in use", any tenant/shop count, any price, customer name |

### 4.5 `/studio` — Quintuple Studio

| | |
|---|---|
| **Purpose** | Validate referrals; fund runway |
| **Audience** | A5 |
| **Primary CTA** | Send requirement |
| **Sections** | 1. One-paragraph positioning · 2. Build / Rescue / Extend · 3. Seven-step delivery · 4. IP and payment discipline · 5. CTA |
| **Schema** | `ProfessionalService` |
| **Must not** | Appear in primary nav. "Delivered in weeks" as a headline. Any rate |

### 4.6 `/about`

Company story, the name ("Quintuple = the set of five"), team, `#architecture` anchor explaining MindFleet as the substrate (D-NAME-06), the 13-function governed model **as architecture**, funding discipline. Schema: `Organization` + `Person` for team.

### 4.7 `/proof`

The evidence page. Refusal demonstration (P1 for interactive; P0 for described), the distribution story, framework coverage, what is *not* yet proven. Schema: `FAQPage`.

### 4.8 `/security`

AWS-anchored posture: region, encryption, WAF, monitoring, backup, access control. **Explicit data separation statement:** marketing DB holds prospect data only; learner records never touch it. Sub-processor list link (P1). Schema: none.

### 4.9 `/kaniyan` *(P1)*

Scope and limits: what it answers, what it refuses, how it cites, how to reach a human, retention. This page is itself a product demonstration.

### 4.10 Legal pages (L1, L2, L4, L5, cookies, accessibility)

Per `15-Legal-and-Compliance-Requirements`. Each carries version and effective date. Footer-linked on every page.

---

## 5. Global chrome requirements

| Element | Requirement |
|---|---|
| Header | Logo → `/`; 5 nav items; "Book a demo" button; sticky but non-obstructive |
| Footer | Category one-liner; 4 products; Studio; legal set; `legal@quintt.co.in`; registered office (O-01); copyright |
| CTA band | Every page ends with exactly one CTA, audience-appropriate |
| Consent banner | Consent-first: nothing non-essential fires before choice (D-SEO-02) |
| Kaniyan launcher | Present on all pages (P1); never covers the primary CTA on mobile |
| Language | en-IN |
| 404 | Routes to Home, Academy, Contact — never a dead end |

---

## 6. Copy requirements

| Rule | Detail |
|---|---|
| Answer-first | Every page opens with a direct answer in ≤ 60 words |
| One CTA per page | No competing actions |
| Mechanism before adjective | Every superlative replaced by the thing that makes it true |
| State the limit early | Honesty about status converts better than confidence |
| No claim without register row | D-SEO-01 |
| Reading level | Plain English; assume a dean, not a CTO — except `/security` and `/proof`, which may be technical |

Full copy inventory and claim mapping: `13-Content-and-Claim-Register`.
