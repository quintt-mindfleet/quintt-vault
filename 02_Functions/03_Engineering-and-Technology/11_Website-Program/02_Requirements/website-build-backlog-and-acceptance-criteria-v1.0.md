---
title: "Website Build Backlog and Acceptance Criteria"
type: plan
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, pmopod, masterpod]
related:
  - "[[website-requirements-specification-v1.0]]"
  - "[[Operations-and-PMO-Blueprint-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-build-backlog-and-acceptance-criteria-v1.0.md
tags: [backlog, acceptance-criteria, launch-gate]
---

# 17 — Build Backlog and Acceptance Criteria

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · **Authority: what to build, in what order, and how it is judged done**

Governed by docs 10–16. Priority: **P0** = launch blocking · **P1** = 30 days · **P2** = later.

---

## 1. Epics

| Epic | Name | Priority | Depends on |
|---|---|---|---|
| E1 | Brand and design foundation | P0 | **O-03 visual register** |
| E2 | Content and copy | P0 | Doc 13 |
| E3 | IA, routing, redirects | P0 | Doc 12 |
| E4 | P0 page build | P0 | E1, E2, E3 |
| E5 | Funnel and data | P0 | New Supabase project |
| E6 | Legal and compliance publishing | P0 | O-01, O-02, counsel |
| E7 | Discovery — SEO/AEO/schema | P0 | E3, E4 |
| E8 | Infrastructure and operations | P0 | AWS |
| E9 | Kaniyan assistant | P1 | E5, corpus |
| E10 | Staff console | P1 | E5 |

---

## 2. E1 — Brand and design foundation

| ID | Ticket | AC |
|---|---|---|
| E1-01 | Ratify visual register (O-03) | One decision recorded; `Brand-Color-System-v2.0` marked superseded or reinstated |
| E1-02 | Token set implemented | Colours, type scale, spacing, radii, motion as CSS custom properties; single source |
| E1-03 | Type system | Display + body + mono (if used); self-hosted; ≤ 2 families, ≤ 4 weights; fallback stack defined |
| E1-04 | Component library | Button (3 variants), input, textarea, select, card, callout, nav, footer, CTA band, consent banner, form-error |
| E1-05 | Contrast verification | All token pairs meet 4.5:1 / 3:1; recorded in a table, not asserted |
| E1-06 | Motion policy | `prefers-reduced-motion` honoured; no animation on critical path; no decorative AI imagery |

## 3. E2 — Content and copy

| ID | Ticket | AC |
|---|---|---|
| E2-01 | Home copy | Category sentence ≤ 20 words; answer-first intro ≤ 60 words |
| E2-02 | Academy copy incl. two-semester spine | Two prices only (₹10,000 / ₹17,500); FDE presented as semester two; no third SKU |
| E2-03 | Campus copy | Six functions named; no agent counts; no "live"; no "ERP replacement" headline |
| E2-04 | Distribution copy incl. the ₹1.5L story | Status stated plainly; no tenant/shop counts; no customer name |
| E2-05 | Studio copy | One page; not in primary nav |
| E2-06 | About revision | MindFleet reframed as architecture; AE absent; the name story present |
| E2-07 | Proof revision | Refusal described; distribution story; what is *not* proven |
| E2-08 | Security rewrite | AWS-anchored; data separation statement; verified claims only |
| E2-09 | Claim register populated | Every P0 claim has a row with source + approver + date |
| E2-10 | Vocabulary pass | Zero banned terms in rendered output (automated check) |

## 4. E3 — IA and routing

| ID | Ticket | AC |
|---|---|---|
| E3-01 | URL map implemented | Exactly the set in doc 12 §1 |
| E3-02 | 301 redirects | All 13 legacy URLs resolve 200 or 301; zero 404 |
| E3-03 | Nav and footer | 5 nav items + one CTA; footer carries products, legal, `legal@quintt.co.in`, registered office |
| E3-04 | 404 and 500 pages | Route to Home, Academy, Contact |
| E3-05 | `/mindfleet` retired | Redirects to `/about#architecture` |

## 5. E4 — P0 page build

| ID | Ticket | AC |
|---|---|---|
| E4-01 … E4-10 | Home, Academy, Campus, Distribution, Studio, About, Proof, Security, Contact, legal set | Each renders per doc 12 §4; one CTA each; answer-first; schema attached |
| E4-11 | Mobile pass | Usable at 360 px; tap targets ≥ 44 px; no horizontal scroll |
| E4-12 | Accessibility pass | axe-core zero critical/serious; keyboard-only completion of every form |

## 6. E5 — Funnel and data

| ID | Ticket | AC |
|---|---|---|
| E5-01 | New Supabase project | Created; region `ap-south-1`; ref + keys supplied; no Metabase or BI schema in `public` |
| E5-02 | Core schema | `enquiries`, `enquiry_events`, `consent_events`, `funnel_events`, `rate_limits`, `sla_policies` |
| E5-03 | RLS policies | anon has zero access to `enquiries`; **verified by attempting the read and recording the result** |
| E5-04 | `enquiry-submit` edge function | Turnstile → rate limit → consent row → enquiry row → SLA stamp → event → notify |
| E5-05 | Notification | Reaches a named human inbox (not spam) within 5 minutes, tested from a phone |
| E5-06 | Consent capture | Purpose-scoped; stored as events; withdrawal path exists |
| E5-07 | Anti-abuse | Honeypot + Turnstile + rate limit proven with a burst test |
| E5-08 | Analytics events | Custom events firing; no events before consent |
| E5-09 | Retention job | Scheduled purge per doc 14 §11 (can be P1 but must be scheduled, not deferred indefinitely) |

## 7. E6 — Legal publishing

| ID | Ticket | AC |
|---|---|---|
| E6-01 | O-01 address supplied | Present in footer and L1 |
| E6-02 | O-02 officer named | Named individual + designation + `legal@quintt.co.in` on L5 |
| E6-03 | L1, L2, L4, L5, L7 live | Version + effective date + change log on each |
| E6-04 | Counsel review complete | Written confirmation on file before publication |
| E6-05 | Cookie banner | Reject-all ≥ as prominent; nothing fires pre-choice |
| E6-06 | Razorpay prerequisites | Terms, privacy, refund, contact all live |

## 8. E7 — Discovery

| ID | Ticket | AC |
|---|---|---|
| E7-01 | `llms.txt` rewrite | Zero retired terms; FDE present; correct product names |
| E7-02 | `sitemap.xml` regenerate | New URL set only; accurate `lastmod` |
| E7-03 | `robots.txt` | AI crawlers retained; sitemap referenced |
| E7-04 | Organization schema | Validates; address, sameAs, contactPoint |
| E7-05 | `Course` ×2 + `Offer` ×2 | `timeRequired` = PT75H; prices 10000 / 17500; zero errors |
| E7-06 | `FAQPage` | On Academy and Proof |
| E7-07 | Security headers | Grade A or better |
| E7-08 | CWV | Mobile p75 all "Good" |

## 9. E8 — Infrastructure

| ID | Ticket | AC |
|---|---|---|
| E8-01 | AWS deployment | Site served from AWS; TLS valid; custom domain |
| E8-02 | DNS | Control verified before cutover; no Wix dependency surprise |
| E8-03 | Email auth | SPF, DKIM, DMARC published and validated |
| E8-04 | Monitoring | Uptime + error alerting to a human |
| E8-05 | Backup | Automated; one restore rehearsed |
| E8-06 | Rollback | Previous version restorable in one command |

## 10. E9 / E10 — Post-launch

| ID | Ticket | AC |
|---|---|---|
| E9-01 | Kaniyan v1 | Answers only from corpus; cites; **abstains on out-of-corpus** (tested with 20 adversarial prompts) |
| E9-02 | `/kaniyan` scope page | Published with the bot |
| E9-03 | Corpus isolation | Vault contents provably absent from corpus; blocked-topic list enforced |
| E10-01 | Console | List, filter, detail, assign, log response, change status, export |
| E10-02 | SLA board | Breaches visible without querying |
| E10-03 | `fact_enrolments` pull | Nightly, HMAC-verified, person_key only |

---

## 11. Launch gate — go / no-go

The site does **not** ship until every line is checked. No exceptions, no "we'll fix it after".

| # | Gate | Owner |
|---|---|---|
| 1 | FDE `status` = `live` in the database, verified | Eng |
| 2 | `duration_minutes` = 4,500 | Eng |
| 3 | Zero legacy names in rendered output *(automated grep on built HTML)* | Eng |
| 4 | Zero "OS" outside MindFleet references | Eng |
| 5 | All 13 legacy URLs → 200/301 | Eng |
| 6 | `llms.txt` contains FDE, no retired terms | Content |
| 7 | Organization + 2 Course schemas: zero errors | Eng |
| 8 | Test enquiry from a phone → human inbox < 5 min | Founder |
| 9 | **Anon key cannot read `enquiries` — demonstrated, not asserted** | Eng |
| 10 | L1, L2, L4, L5 live with version + date | Legal |
| 11 | Grievance officer named | Founder |
| 12 | Registered office published | Founder |
| 13 | axe-core zero critical/serious on P0 pages | Eng |
| 14 | Mobile p75 CWV all "Good" | Eng |
| 15 | Security headers grade A | Eng |
| 16 | Uptime + error alerting proven (deliberately break it) | Eng |
| 17 | Claim register: 100% of P0 claims sourced | Founder |
| 18 | Visual register ratified and applied | Founder |

**Gate 9 and Gate 17 are the two a governance company cannot skip.** One proves the architecture; the other proves the discipline.

## 12. Four-day sequence

| Day | Work |
|---|---|
| **Fri 7 Nov** | O-03 ratified · O-01/O-02 supplied · decision register circulated · legal drafts started · copy started · Supabase project created |
| **Sat 8 Nov** | Tokens + components · Home/Academy/Campus copy · legal drafts to counsel · schema migration written |
| **Sun 9 Nov** | **FDE goes live** · page build · edge function · RLS + anon-key test · redirects · `llms.txt`/sitemap/schema |
| **Mon 10 Nov** | Legal published · QA against launch gate · mobile/CWV/axe passes · monitoring proven · **go/no-go** |
| **Tue 11 Nov** | Launch · monitor first 48 h · Kaniyan corpus work begins |

If the gate is not met on 10 Nov, **launch late, not broken.** A site that loses enquiries on day one teaches the team to distrust the funnel — which is the failure mode this programme exists to reverse.
