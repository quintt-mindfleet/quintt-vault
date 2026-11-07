---
title: "Website Requirements Specification"
type: plan
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, pmopod, designpod]
related:
  - "[[website-decision-register-v1.0]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-requirements-specification-v1.0.md
tags: [requirements, scope, p0-p1-p2, definition-of-done]
---

# 11 — Website Requirements Specification

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · Master requirements · **Authority: what must be built**

Governed by `10-Decision-Register-v1.0`. Every requirement ID below traces to a decision.

---

## 1. Purpose

Replace the current static site with an **enterprise-grade corporate website that generates and converts institutional and individual demand**, backed by a working funnel and a governed assistant.

The current site is a philosophy that converts nothing. The target site must do four things in order:

1. State what Quintuple is in one sentence a stranger can repeat
2. Prove it with something checkable
3. Convert the right visitor into the right action
4. Capture, own and attribute every enquiry that results

## 2. Scope

**In scope:** public website, page architecture, copy, funnel capture, consent, claim governance, structured data, discovery assets, legal pages, Kaniyan assistant specification, operational monitoring.

**Out of scope:** product application changes, AWS/Supabase migration of product databases, the console UI (specified, built after launch), MindFleet productisation, pricing changes, paid media.

## 3. Non-goals — explicit

| Not building | Reason |
|---|---|
| A generic "AI company" brochure site | The category must be specific or it is invisible |
| A MindFleet product page | Held to FY27 (D-NAME-06) |
| Public pricing for institutional products | D-BR-06 |
| A roadmap of future products | D-NAME-07 |
| A full CMS | Content volume does not justify it at launch |
| End-user accounts or login | D-DATA-04 |
| A marketing automation platform | Volume too low; theatre (D-FUNNEL-04) |
| An ungoverned chatbot | D-BOT-02 |

## 4. Audiences

| # | Audience | Arrives via | Primary action |
|---|---|---|---|
| A1 | **College leadership** (dean, principal, HOD, IQAC) | Search, referral, direct outreach | Book institutional demo |
| A2 | **Individual learner** | FDE / AI-governance search | Enrol (hands off to product) |
| A3 | **Government / state education** | Referral, demonstration follow-up | Request institutional briefing |
| A4 | **Distributor owner** | Search, referral | Request pilot conversation |
| A5 | **Enterprise / agency** | Referral | Send requirement |
| A6 | **Investor / press / talent** | Direct | Read, verify, contact |

A1 and A2 carry the commercial load. A3 is strategic. A4 is proof. A5 is utility. A6 is credibility.

## 5. Requirements

### 5.1 P0 — launch blocking (must ship 10–11 Nov)

| ID | Requirement | Traces to |
|---|---|---|
| R-P0-01 | Home page states the category in one sentence within the first viewport | D-BR-02 |
| R-P0-02 | Primary CTA site-wide = institutional Academy demo | D-BR-04 |
| R-P0-03 | Academy page presents **one programme, two semesters** at ₹10,000 / ₹17,500 | D-PROD-03 |
| R-P0-04 | FDE is presented as live, and only as semester two | D-PROD-01/02 |
| R-P0-05 | All four product names per D-NAME-01…05; zero legacy names on any surface | D-NAME |
| R-P0-06 | MindFleet appears only as architecture, never as an offering | D-NAME-06 |
| R-P0-07 | Every form writes to `enquiries`, records consent, and stamps SLA + source | D-FUNNEL-03 |
| R-P0-08 | Legal pages L1, L2, L4, L5 published and linked in footer | D-LEGAL-01 |
| R-P0-09 | Seller identity published (name, address, contact, grievance route) | D-LEGAL-03 |
| R-P0-10 | `robots.txt`, `sitemap.xml`, `llms.txt` rewritten for new names and FDE | D-SEO-01 |
| R-P0-11 | Structured data: Organization, Course+Offer (×2), FAQPage | D-SEO-01 |
| R-P0-12 | Privacy-first analytics live, consent-respecting | D-SEO-02 |
| R-P0-13 | Uptime + error monitoring and alerting on AWS | D-OPS-01 |
| R-P0-14 | WCAG 2.2 AA on all P0 pages — forms, contrast, keyboard | D-OPS-02 |
| R-P0-15 | Form anti-abuse: honeypot + rate limit + Turnstile | §14 |
| R-P0-16 | Claim register populated for every launch claim | D-SEO-01 |
| R-P0-17 | 301 redirect map from all retired URLs | §12 |
| R-P0-18 | Enquiry notification reaches a human (deliverability verified, not assumed) | §16 |
| R-P0-19 | Deployed on AWS with valid TLS | D-DATA-03 |
| R-P0-20 | Anonymous DB key cannot read anything but published content | D-DATA-01 |

### 5.2 P1 — first 30 days

| ID | Requirement |
|---|---|
| R-P1-01 | Kaniyan v1 live, citing sources, with scope-and-limits page |
| R-P1-02 | Staff console: view, assign, update, close enquiries |
| R-P1-03 | `fact_enrolments` pull job from Academy (person_key only) |
| R-P1-04 | Refusal demonstration published |
| R-P1-05 | Quintuple Distribution case study (₹1.5L + walked-away story) |
| R-P1-06 | Gated assets: FDE guide, DPDP-for-institutions checklist |
| R-P1-07 | Demo booking with calendar integration and SLA start |
| R-P1-08 | Sub-processor register + DPA (L6), institutional terms (L3) |
| R-P1-09 | Status page |
| R-P1-10 | Annexure A public edition (PDF download) |
| R-P1-11 | B2B cadence: 5–8 touch sequence, tracked in DB |
| R-P1-12 | Backup + restore rehearsal on website DB |

### 5.3 P2 — later

WhatsApp click-to-call · proposal/quote generator · e-signature · B2B GST invoicing · careers/employer brand · Tamil/Hindi · brochure library · press page.

## 6. Success metrics

Launch is judged on conversion, not aesthetics.

| Metric | Target at 30 days |
|---|---|
| Institutional demo requests | ≥ 10 |
| Individual enrolments attributed to site | ≥ 25 |
| Enquiry→first-response median | < 4 working hours |
| Enquiries lost or unowned | **0** |
| Pages with a published claim source | 100% |
| Core Web Vitals (mobile, p75) | All "Good" |
| Kaniyan abstention on out-of-corpus questions | 100% |

## 7. Constraints

- **Timeline:** FDE live 9 Nov; site live 10–11 Nov. Three days.
- **Stack:** website on AWS; database on a new dedicated Supabase project.
- **Identity:** no website auth; B2C signup remains in the product.
- **Copy:** every claim requires a register entry.
- **Legal:** drafts may be prepared here; **publication requires Indian counsel sign-off**.
- **Data:** the website database must never contain learner or assessment data.

## 8. Dependencies

| # | Dependency | Owner |
|---|---|---|
| DEP-01 | New Supabase project created, ref + keys supplied | Founder |
| DEP-02 | AWS account, domain, TLS for the new site | Engineering |
| DEP-03 | `programmes.duration_minutes` corrected to 4,500; FDE `status` → `live` on 9 Nov | Engineering |
| DEP-04 | Registered office address (O-01) | Founder |
| DEP-05 | Named grievance officer (O-02) | Founder |
| DEP-06 | Visual register ratified (O-03) | Founder |
| DEP-07 | Legal counsel engaged for review (O-04..06) | Founder |
| DEP-08 | Deliverability: SPF, DKIM, DMARC + sender | Engineering |

## 9. Definition of done — programme level

The website is done when, and only when, all twelve hold:

1. A cold visitor describes Quintuple as "the governed AI infrastructure company" after 30 seconds
2. Every page carries exactly one CTA, appropriate to its audience
3. Every claim traces to a claim-register row with a source and an approver
4. Every form writes to the database, records consent, and notifies a named human
5. Zero legacy product names anywhere in the rendered output
6. Zero occurrences of "OS" outside MindFleet references
7. Every retired URL 301s
8. All P0 pages pass WCAG 2.2 AA automated + keyboard checks
9. Structured data validates with zero errors for Organization and both Courses
10. Mobile p75 Core Web Vitals all "Good"
11. A test enquiry submitted from a phone reaches a human inbox within 5 minutes
12. The anonymous key can read only published content — verified by attempting to read a protected table

**Item 12 is the one a governance company must be able to demonstrate rather than assert.**

## 10. Requirement traceability

```
Decision Register (10)  →  this document (11)  →  page specs (12)
                                              →  content + claims (13)
                                              →  data + funnel (14)
                                              →  legal (15)
                                              →  technical + SEO (16)
                                              →  backlog + acceptance (17)
```
