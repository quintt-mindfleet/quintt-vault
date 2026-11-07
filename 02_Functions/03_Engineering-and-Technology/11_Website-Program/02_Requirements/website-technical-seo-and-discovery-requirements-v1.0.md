---
title: "Website Technical, SEO and Discovery Requirements"
type: system-document
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, cmopod, pmopod]
related:
  - "[[website-requirements-specification-v1.0]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-technical-seo-and-discovery-requirements-v1.0.md
tags: [seo, aeo, geo, structured-data, performance]
---

# 16 — Technical, SEO and Discovery Requirements

**Quintuple Technology Private Limited**
Version v1.0 · 7 November 2026 · **Authority: how the site is found, served and measured**

Governed by D-DATA-03, D-OPS-01/02, D-SEO-01/02.

---

## 1. Stack

| Layer | Requirement | Note |
|---|---|---|
| Hosting | **AWS `ap-south-1`** — the app is **SSR** (Nitro `node-server`), so it runs as a container, not a static S3 upload. CloudFront in front for edge caching and WAF | D-INFRA-01. Makes C20 true |
| Database | **New dedicated Supabase project** | D-DATA-01 |
| Compute for writes | Supabase Edge Functions | Browser never holds a service key |
| DNS + TLS | Route 53 + ACM | Verify Wix DNS control before cutover |
| Email | Amazon SES (or equivalent) with SPF, DKIM, **DMARC** | Deliverability is a funnel dependency |
| Analytics | Plausible or Umami (privacy-first) | O-05 |
| Monitoring | CloudWatch alarms + Route 53 health checks + error tracking | D-OPS-01 |

**Current state to migrate from:** the marketing site runs on Fly.io (`quintt-web` v20). Moving it to AWS is a P0 dependency for any "we run on AWS" claim.

## 2. Performance budget

| Metric | Target (mobile p75) |
|---|---|
| LCP | < 2.5 s |
| INP | < 200 ms |
| CLS | < 0.1 |
| Total JS (initial) | < 180 KB gzipped |
| Total page weight | < 1.2 MB |
| Fonts | ≤ 2 families, ≤ 4 weights, `font-display: swap`, self-hosted |

Indian institutional traffic is majority mobile on variable networks. A slow site is not a design problem here; it is a lost enquiry.

## 3. Content architecture for discovery

Search, answer engines and generative engines reward the same three things: **answer-shaped structure, entity clarity, and original citable claims.**

**Page pattern (mandatory):**
1. H1 as the question or claim
2. Direct answer in ≤ 60 words
3. Evidence beneath
4. Structured data
5. One CTA

**Winnable ground — do not chase "AI governance":**

| Opportunity | Why it is winnable |
|---|---|
| **"Forward Deployed Engineer India" / FDE course / FDE certification** | The role went mainstream 2025–26; no definitive India page exists. Highest-value land grab, and it feeds the B2C channel directly |
| **DPDP for schools / colleges / education** | Statutory deadline 13 May 2027; thin competition; genuine architectural answer |
| **NAAC / NEP compliance software** | High commercial intent; a problem the buyer already budgets for |
| Branded: Quintuple, IaaGS, Quintuple Academy | Tiny volume, highest conversion intent |

**The six citable assets** (original, specific, verifiable — what actually earns citations):
1. The database refusal
2. I = MC²
3. The 13-function governed model (diagram, no counts)
4. The DPDP deadline analysis for Indian education
5. The FDE role explained for India
6. "We were paid, then walked away" (D-BR-07)

## 4. Structured data

| Page | Schema | Must include |
|---|---|---|
| All | `Organization` | legal name, url, logo, sameAs (LinkedIn), address, contactPoint, foundingDate |
| `/` | `WebSite` + `Organization` | — |
| `/academy` | `Course` ×2 + `Offer` ×2 + `FAQPage` | name, description, provider, `timeRequired` = **PT75H**, `hasCourseInstance`, price + currency + availability |
| `/campus` | `SoftwareApplication` | applicationCategory, operatingSystem, provider |
| `/distribution` | `SoftwareApplication` | as above |
| `/studio` | `ProfessionalService` | areaServed, provider |
| `/about` | `Organization` + `Person` ×N | team |
| `/proof` | `FAQPage` | — |
| `/academy` (annexure) | `DigitalDocument` | download URL |

**Validation requirement:** zero errors and zero warnings in the Rich Results Test for Organization and both Courses before launch.

`timeRequired: PT75H` must equal `programmes.duration_minutes = 4500`. One number, one source (D-PROD-04).

## 5. Crawl files

### `robots.txt`
Retain the existing AI-crawler allowances (OAI-SearchBot, GPTBot, Google-Extended, ClaudeBot, PerplexityBot, Applebot-Extended, Amazonbot, cohere-ai) — this is already correct and better than most peers. Add sitemap reference.

### `sitemap.xml`
Regenerate for the new URL set. Remove `/mindfleet`, `/edu-os`, `/distributor-os`. Add `/campus`, `/distribution`, `/studio`, `/kaniyan` (P1), legal pages. `lastmod` accurate, not fabricated.

### `llms.txt`
Rewrite entirely. Currently contains five errors:

| Current line | Problem |
|---|---|
| "Governance-First AI Operating System" | Retired term in company chrome |
| "MindFleet Academy is Edu OS's student-learning persona" | Superseded (D-NAME-08) |
| "Four independent builds — ... MindFleet ..." | MindFleet is not a product (D-NAME-06) |
| No FDE mention | **The core product is invisible to every AI crawler** |
| Pseudo product names | Renamed (D-NAME) |

Required content: one-line definition, entity facts, the four products with correct names, the FDE programme with price and hours, the DPDP position, and links. Written for a machine reader that will quote it verbatim.

## 6. Redirects

See doc 12 §3. Implementation: CloudFront Functions or host-level rules. **Verify by crawling all 13 URLs from the current sitemap** and confirming each returns 200 or 301 — never 404.

## 7. Security headers

`Content-Security-Policy` · `Strict-Transport-Security` (preload) · `X-Content-Type-Options` · `Referrer-Policy: strict-origin-when-cross-origin` · `Permissions-Policy` (deny camera/mic/geolocation) · `X-Frame-Options: DENY` or frame-ancestors CSP directive.

Verify with an A-or-better rating on a public header scanner before launch.

## 8. Analytics implementation

- Privacy-first, cookieless by default (D-SEO-02)
- Custom events: `cta_click`, `form_start`, `form_submit`, `form_error`, `pricing_view`, `annexure_download`, `enrol_click`, `demo_intent`
- **Server-side funnel events are the system of record** — the enquiry row and `funnel_events`, not the analytics tool
- Attribution captured at landing (`utm_*`, referrer, landing path) and stored on the enquiry — never reconstructed later
- No personal data in analytics events
- Consent state honoured: if analytics consent is refused, no events fire

## 9. Email deliverability

| Requirement | Detail |
|---|---|
| SPF | Published for the sending domain |
| DKIM | 2048-bit, rotated |
| DMARC | `p=quarantine` minimum, `rua` reporting to `legal@` or ops |
| Sender | `noreply@quintt.co.in` for system; a monitored reply-to for enquiries |
| Test | Submit a real enquiry from a phone; confirm arrival in inbox (not spam) within 5 minutes |

**This is the failure nobody sees in a dashboard:** forms succeed, database rows appear, notifications go to spam, enquiries die silently.

## 10. Accessibility (WCAG 2.2 AA)

- Semantic landmarks, one H1 per page, logical heading order
- Visible focus indicators, full keyboard operability, no keyboard traps
- Contrast ≥ 4.5:1 body, ≥ 3:1 large text — **verify against the ratified visual register (O-03)**
- Form labels programmatically associated; errors identified in text, not colour alone
- `prefers-reduced-motion` honoured on all animation
- Alt text on all meaningful images; decorative images `alt=""`
- Accessibility statement (L8) with contact route

## 11. Measurement

| What | How | Cadence |
|---|---|---|
| Branded search volume | Google Search Console | Monthly |
| AI-engine referrals | **Server logs** for `chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com` — analytics tools undercount these badly | Monthly |
| Citation share | 20 fixed prompts × 5 engines, manually recorded | Monthly |
| Funnel conversion | `enquiries` → demo → pilot → signed, from the database | Weekly |
| SLA adherence | `sla_due_at` vs `first_response_at` | Weekly |
| Core Web Vitals | CrUX / field data | Monthly |

**Do not buy an "AI visibility score" product.** At this scale the four measurements above are the whole game.

## 12. Acceptance criteria for this document

1. Every URL in the sitemap returns 200; every retired URL returns 301
2. `llms.txt` contains **no** retired term and **does** contain FDE
3. Organization + both `Course` schemas validate with zero errors
4. `timeRequired` matches the database
5. Mobile p75 CWV all "Good"
6. Security headers grade A or better
7. A test enquiry from a phone reaches an inbox in < 5 min
8. Zero non-essential cookies before consent
9. axe-core: zero critical or serious violations on P0 pages
10. Anonymous key cannot read `enquiries`
