# B-31 — Search baseline, keyword map and the India-first FDE plan

**Programme:** Quintuple Technology Private Limited — Corporate Website
**Date:** 2026-12-23
**Status:** ANALYSIS COMPLETE · PLAN READY TO RUN · two decisions requested (§11)
**Inputs:** the three Search Console exports dated 2026-12-22 (Drive folder `1FP2ksvjUM4FIC9DTWYBTsiskAcUe1W4-`), the v1.0.4 live site (`881313b`), the approved narrative plan v1.0, the claim register v1.1.
**Supersedes:** the placeholder keyword thinking in strategy v0.9. Does not touch the narrative plan's copy rulings — this document adds search machinery around approved copy, it does not rewrite it.

---

## 1. What was read, and what it covers

| Export | Files | Window | Note |
|---|---|---|---|
| Performance on Search | 7 CSVs | 2026-09-21 → 2026-12-20 (91 days) | Web, text-based results |
| Performance on Search — Generative AI Features | 5 CSVs | same window | Google's AI surfaces (AI Overviews / AI Mode), same impressions partitioned by surface |
| Coverage (Page Indexing) | 4 CSVs | snapshot 2026-12-21 | Reason counts only — Google exports no URL list |

Coverage caveat, stated once: the export gives counts per reason, not the URLs. §5 therefore reasons from counts plus the Performance page list, and the fix list in §4 is driven by URLs that are *known* to carry impressions.

---

## 2. The baseline in numbers

**91 days, all surfaces:** 3,220 impressions · 129 clicks · 4.01% CTR · average position ~8.

**Generative AI surfaces** (subset of the above, Google's own attribution): 492 impressions · 14 clicks · 2.85% CTR — **15.3% of all impressions and 10.9% of all clicks.**

| Dimension | Value | Read |
|---|---|---|
| Clicks from brand + misspellings | 94 of 94 query-attributed clicks | Nothing else is converting |
| Impressions from brand + misspellings | 2,255 of 2,396 query impressions (94%) | The site is understood as a name, not a subject |
| Real in-market impressions | ~141 (6%) | The entire non-brand surface |
| Most-impressed query | `quintuple` — 1,261 imp, 3 clicks, pos 7.31 | Dictionary word + other companies' name. Noise. |
| Best non-brand query | `edu operating system` — 81 imp, pos **2.25** | The one category the site actually owns |
| Second | `edu os` — 42 imp, pos 5.26 | Same category, abbreviated |
| Median competitor-name position | 50–77 | Invisible on every competitor query |
| Pages indexed | 11 of 44 submitted (~25%) | Two-thirds of the site is unknown to Google |
| First half vs second half | 1,685 → 1,535 impressions | Flat. The old site was not growing when we replaced it. |

### Page-level, with the strategic read

| Page | Impressions | Clicks | CTR | Position | Read |
|---|---|---|---|---|---|
| `/` | 2,290 | 111 | 4.85% | 7.85 | Brand home. Fine, not the problem. |
| `/about` | 969 | 7 | **0.72%** | 5.92 | Ranks well for brand terms and converts none of it. It is absorbing brand demand the home page should hold. |
| `/edu-os` | 386 | 6 | 1.55% | 5.86 | **A URL the new site does not serve.** Live equity draining. |
| `/contact` | 105 | 2 | 1.90% | 2.90 | Position 3 — strongest page on the site. |
| `/distribution` | 105 | 1 | 0.95% | 4.79 | Ranking under its own name. |
| `/campus` | 89 | 2 | 2.25% | 4.65 | Underweighted relative to its importance. |
| `/platform/architecture` | 53 | 0 | 0% | 3.21 | **Old URL shape.** |
| `/platform/mindfleet` | 44 | 0 | 0% | 4.80 | **Old URL shape.** |
| `learn.quintt.co.in` | 76 | 0 | 0% | 12.64 | Old host; will 301 to the Academy at launch. |

**The three old URL shapes together carry 483 impressions — 15% of everything — into paths the v1.0.4 site does not serve in that form.** That is the single largest recoverable loss on the property and it costs one redirect block.

### Geography, as expected

India 2,445 imp / 128 clicks (5.24% CTR). US 223 (0% CTR), Argentina 111 (0%), then a long tail. Non-India traffic is real volume but zero clicks — it is other people's brand noise and academic curiosity. The India-first decision is supported by the data, not just by preference: **98% of clicks are Indian.**

### Devices

Desktop 1,455 imp @ 5.77% CTR · Mobile 1,722 imp @ 2.61% CTR. Mobile gets more impressions and less than half the click rate. On AI surfaces the split inverts: Desktop 322 / Mobile 168. Read: mobile SERP presentation is costing clicks — worth a title/meta review once the new pages are indexed, not before.

---

## 3. Six findings

**F-1 · The site has no non-brand presence. At all.**
6% of impressions, and most of that 6% is one invented category term. Every commercial query the company cares about — FDE, governance, sovereign AI, AI infrastructure — is at **zero impressions**. This is not a ranking problem to be tuned; it is an absence.

**F-2 · Google has filed the property under "company name", not under any subject.**
The evidence is the competitor-query pattern: the site appears at positions 50–77 for `fintuple`, `entuple technologies`, `quintype`, `quintedge`, `toolyt`, `edulyt`, `doppelio`, `citriot`, `technopurple`, `bitpupil`. That is the signature of a domain matched on string similarity — a name — rather than retrieved for topical relevance. Until the site publishes subject matter at depth, it will keep being retrieved as a spelling of something.

**F-3 · `quintuple` is a trap, not an opportunity.**
1,261 impressions, 3 clicks, position 7.31. The word is a maths term and at least three unrelated companies use it (`quintuple solutions private limited` alone ranks 33.4 for its own name). Chasing it would teach Google to keep classifying the site as a dictionary entry, and its 0.24% CTR pulls the property's aggregate click-through down. The correct treatment is: never target it, keep the brand pages clean, and let the educational cluster carry the non-brand weight.

**F-4 · There is exactly one owned category, and it is defendable.**
`edu operating system` — 81 impressions at **position 2.25**, plus `edu os` at 5.26, `edu os` (no space) at 1.57, `edos educational operating system` 18, `school os` 53. That is a category Quintt named and still ranks for. It is the only non-brand foothold on the property and it must not be thrown away in the URL migration (§4). It is also the natural bridge into the India-first plan: an institution that needs an educational operating system is an institution that needs governance-first AI infrastructure.

**F-5 · AI surfaces are already 15% of the property, and they are the cheapest place to win.**
492 impressions, 14 clicks, 2.85% CTR — comparable to web CTR, on a surface most companies have zero presence on. `/` takes 342 of them, `/about` 101 (with 3 clicks — the best AI-surface click rate on the site), `/edu-os` 91 (dead URL, still being cited). Interpretation: AI surfaces respond to **clear, extractable, factual, well-structured pages** faster than classic rankings respond to authority. The `/about` result is the template — dense, declarative, entity-complete. That is why "be cited by AI search engines" is a *nearer* milestone than "#1 for FDE", and why the same work buys both.

**F-6 · The Academy is the only asset that can generate links at scale, and it arrives in days.**
Nothing else in the portfolio produces crawlable, dated, per-cohort, per-person, citable pages. Course pages, cohort pages, curriculum pages and graduate outcomes are exactly what earns links from education aggregators, local press, LinkedIn posts and college sites — and links are what F-2 says is missing. **Therefore the Academy is not a parallel workstream to the FDE objective; it is the engine of it.** That is the plan in §8.

---

## 4. The cheapest win on the property: stop the leak (one batch, one deploy)

Three URL shapes carrying 483 impressions (15% of the property) are still being served to Google in their pre-v1.0.4 form. Either they already 301 (likely for `/platform/*` — the four stale 301s to `/about#architecture` recorded in B-27), or they 404, or they resolve but to the wrong page. Confirm before touching anything:

```bash
for u in /edu-os /platform /platform/mindfleet /platform/architecture /programme /proof /kaniyan; do
  printf '%-26s ' "$u"
  curl -s -o /dev/null -w '%{http_code}  %{redirect_url}\n' "https://www.quintt.co.in$u"
done
```

Read it as: `301 + correct destination` = done · `301 + /about#architecture` for `/edu-os` = wrong destination, fix it · `404` = losing equity now · `200` = the page still exists, leave it.

**Canonical destination map (decided here, so the build cannot dither):**

| Old URL | Impressions at stake | Destination | Why |
|---|---|---|---|
| `/edu-os` | 386 | `/campus` | Campus is the institutional operating system. `/edu-os` was the education product page; Campus is its successor, and `edu operating system` at 2.25 is Campus intent. |
| `/platform` | — | `/mindfleet` | Platform index collapses to the platform product page. |
| `/platform/mindfleet` | 44 | `/mindfleet` | Same page, new shape. |
| `/platform/architecture` | 53 | `/about#architecture` | Already the recorded behaviour; keep it, it is correct. |
| `/quintt.co.in/edu-os` (double-path artefact) | 1 | `/campus` | Broken artefact from the old host config. |
| `http://` and apex `quintt.co.in` | 271 | `https://www.quintt.co.in` | Already correct; listed so it is not "fixed" by accident. |
| `learn.quintt.co.in/*` | 76 | Academy host | At launch, per B-20. One 301 at the edge, not in the app. |

**Rules for this batch:** 301 permanent, single hop (never a chain), destination returns 200, no redirect on any URL that currently returns 200. Then resubmit the sitemap and request indexing on `/`, `/campus`, `/mindfleet`, `/academy`.

---

## 5. Indexing: 11 of 44, and why

| Reason (Coverage) | Pages | What it means | Action |
|---|---|---|---|
| Discovered — currently not indexed | 15 | In the sitemap, never crawled. Google has judged them not worth the crawl yet. | Depth + links, not pings. The Academy launch is the fix. |
| Crawled — currently not indexed | 3 | Crawled, rejected as thin/duplicate. | Merge or enrich these three; identify them in GSC's URL list and decide per URL. |
| Page with redirect | 7 | Old URLs. Expected. | Confirm destinations per §4, then leave them alone. |
| Blocked due to other 4xx | 3 | A 4xx that is not 404. | Find them in GSC; almost always an asset path or a stale API route being crawled. |
| Not found (404) | 1 | One dead URL still linked somewhere. | Fix the internal link, not the URL. |
| Duplicate without user-selected canonical | 1 | Two URLs, no declared winner. | Set the canonical by hand. |
| Alternate page with proper canonical | 1 | Correct behaviour. | None. |
| Soft 404 | 2 | Passed validation. | None. |

**Read:** "Discovered — not indexed" at 15 of 44 is the honest signature of a site with no external links and shallow internal linking. No amount of Search Console button-pressing changes it. Links do, and only the Academy produces links (§3, F-6).

---

## 6. Keyword map — India first, Academy-timed

Each row is a target with an owner page, current evidence, and a horizon measured from **T0 = Academy launch day**. Terms with no current data are marked `0` — that is the point of them.

### Cluster A — FDE: the category the objective names

| # | Target query (India) | Evidence today | Owner page | Horizon |
|---|---|---|---|---|
| A1 | `FDE` / `what is an FDE` | 0 | `/fde` pillar (new, §7) | T0+7 publish; T0+45 top-10 |
| A2 | `forward deployed engineer` | 0 | `/fde` pillar | T0+60 |
| A3 | `FDE India` / `forward deployed engineer India` | 0 | `/fde` pillar | **T0+90 target: #1** |
| A4 | `FDE meaning` / `FDE full form` | 0 | `/fde` (definition block) | T0+45 — definitional capture |
| A5 | `FDE vs solutions architect` / `FDE vs consultant` | 0 | post 4 (§8) | T0+35 |
| A6 | `FDE salary India` / `forward deployed engineer salary` | 0 | post 5 (data post) | T0+42 — highest link magnetism in the cluster |
| A7 | `how to become an FDE` / `FDE training India` | 0 | `/academy/programme` | T0+30 |
| A8 | `hire FDE India` / `FDE engagement model` | 0 | `/fde` + `/studio` | T0+75 |

### Cluster B — Governance First AI infrastructure: the moat, enterprise intent

| # | Target query | Evidence | Owner page | Horizon |
|---|---|---|---|---|
| B1 | `governance first AI` / `governance-first AI infrastructure` | 0 | `/` method section, `/security` | T0+60 — the term is the company's to define |
| B2 | `AI infrastructure India` / `AI infrastructure company India` | 0 | `/` + `/mindfleet` | T0+90 |
| B3 | `sovereign AI India` / `AI sovereignty India` | 0 | post 6 | T0+75 |
| B4 | `DPDP compliant AI` / `AI governance DPDP` | 0 | `/security` + post 7 | T0+75 — the DPDP date (13 May 2027) is a register row |
| B5 | `AI audit trail` / `AI decision auditability` | 0 | `/security` | T0+90 |
| B6 | `AI operating system` / `institutional AI` | 0 | `/mindfleet` | T0+90 |

### Cluster C — The owned category: defend it, do not migrate it away

| # | Target query | Evidence | Owner page | Horizon |
|---|---|---|---|---|
| C1 | `edu operating system` | **pos 2.25**, 81 imp | `/campus` (via the `/edu-os` 301) | Hold. Add a definition block, FAQ, and one internal link from `/mindfleet`. |
| C2 | `edu os` / `edos` | pos 5.26 / 1.57 | `/campus` | Hold |
| C3 | `education operating system India` | 0 | `/campus` | T0+60 |
| C4 | `AI operating system for schools India` | pos 31 (`for educational institutions`), 1 imp | `/campus` | T0+90 |
| C5 | `school ERP vs operating system` | 0 | post 8 | T0+50 — high-intent, low competition, and the copy already argues it |

### Cluster D — Academy: the launch wedge (this is the priority for the next 5 days)

| # | Target query | Evidence | Owner page | Horizon |
|---|---|---|---|---|
| D1 | `AI academy India` / `AI academy Chennai` | 0 | `/academy` | T0+30 |
| D2 | `AI governance course India` / `AI governance certification` | 0 | `/academy/programme` | T0+45 |
| D3 | `FDE course` / `forward deployed engineer course` | 0 | `/academy/programme` | T0+45 — **first-mover: no Indian course page targets this** |
| D4 | `AI course Chennai` / `AI training Chennai` | 0 | `/academy` + GBP | T0+45 — local pack |
| D5 | `AI upskilling for faculty India` / `FQP` | 0 | `/campus` | T0+60 |
| D6 | `AI governance for universities India` | 0 | `/campus` | T0+75 |

### Cluster E — Entity and local

| # | Target | Evidence | Owner page | Horizon |
|---|---|---|---|---|
| E1 | `Quintuple Technology` | pos **1.02**, 88 imp, 42% CTR | `/` `/about` | Hold. Non-negotiable: it is the CIN-backed name. |
| E2 | `quintt` | 469 imp | `/` | Hold |
| E3 | `mindfleet` | pos 3.55, 29 imp | `/mindfleet` | Push to #1 — 29 impressions is far below what a named product should hold |
| E4 | `AI company Chennai` | 0 | GBP + LinkedIn + `/about` | T0+60 |

### Cluster F — Do not chase (recorded so it stops being discussed)

`quintuple` and its spelling variants (1,261 imp, 3 clicks) · competitor name queries at position 50–77 · `bpo companies in chennai` and `contact number email id` (rank 1 on 1 impression — noise, not intent) · the `-site:` operator query string (another user's saved search, not human demand).

**Total realistic ceiling, stated plainly:** the India FDE cluster is low-thousands of searches a month at most. Winning it produces a handful of qualified visits, not a traffic business. The reason to do it anyway is that the FDE pillar and its posts are the **entity and citation surface** — the thing AI engines quote, journalists link, and buyers check before a ₹17,500 enrolment or a Campus briefing. Measured as citations and brand-search lift, it wins. Measured as sessions, it never will. The gates in §9 are written accordingly, and the bare-acronym ambition is laddered honestly rather than promised flat.

---

## 7. The FDE pillar page — `/fde` (build spec, copy-ready)

**Why a new page and not `/academy/programme`:** the Programme page sells a ₹17,500 enrolment to a learner. The pillar answers a question for a buyer, a journalist, an AI engine and a candidate — what an FDE is, why the role exists, and what Quintt's version of it means. Two audiences, two jobs, one internal link between them. Splitting them also gives the site two URLs targeting one cluster instead of one URL half-serving both.

**URL:** `/fde` · **H1:** `What an FDE is — and why governance comes first`
**Title tag:** `FDE — Forward Deployed Engineer, explained for India | Quintuple Technology` (68 chars, `FDE` first)
**Meta description:** `An FDE takes AI from demo into a working institution. India's FDE demand grew 1,807% in a year. What the role is, what it is not, and how governance decides it.` (158 chars)

**Section order (each H2 becomes a citable answer block):**

1. **Definition** — one paragraph, then a standalone sentence beginning `An FDE is`. Self-contained, 40–60 words, no pronouns referring backwards. This block is the citation target.
2. **Why the role exists** — the last mile. A model that works in a notebook, and an institution that cannot adopt it. Register rows: FDE India +1,807% YoY (Indeed, June 2026) · global +729% (Indeed, April 2026) · AI-governance skills +150% (LinkedIn, 2026).
3. **Why governance comes first in an FDE engagement** — the company's actual thesis: the first decision is not the model, it is what the system is permitted to do and who can prove it afterwards. Links `/security` and `/about#architecture`.
4. **What an FDE does, in five movements** — discovery → frame → ship → prove → hand over. Reuses the F1–F5 programme structure so the two pages agree, but written for the buyer, not the learner.
5. **What an FDE is not** — not a solutions architect, not a pre-sales engineer, not a contractor with a different invoice. Table, four rows. This is what gets quoted.
6. **India, specifically** — why the role lands differently here: procurement, DPDP from 13 May 2027, on-premise expectations, price sensitivity. The India-first paragraph that makes the page win `FDE India` rather than the bare acronym.
7. **How Quintt makes FDEs** — the Academy path (AG ≈60 h → FDE ≈120 h, 5 modules · 12 units · 36 lessons, bundle ₹17,500 ex-GST, 1 year to complete). CTA: `See the programme → /academy/programme`.
8. **FAQ, six questions** — `What does FDE stand for?` · `What does an FDE do?` · `Is FDE a software engineering role?` · `How much does an FDE earn in India?` · `How do I become an FDE?` · `Does Quintt deploy FDEs for organisations?` (→ `/studio`, `engaging with prospective teams` status chip, no overclaim).

**Machine-readable, mandatory:**
- `Article` + `FAQPage` JSON-LD. The FAQ answers must match the visible text verbatim.
- `DefinedTerm` block for `FDE` / `Forward Deployed Engineer`, with `sameAs` to the Wikidata/Palantir-attributed origin only if the register approves a primary source (W-4 is still open — until then, describe, do not attribute).
- Breadcrumb: `Home › FDE`.
- Internal links **in**: `/`, `/about`, `/academy`, `/academy/programme`, `/studio`, `/mindfleet` (six, all contextual, above the fold on `/about`).
- Internal links **out**: `/security`, `/academy/programme`, `/studio`, `/campus`.

**Claim discipline:** every number on this page must exist in the claim register. The four market stats are approved (C-rows, register v1.1). The `60% of Fortune 118 to appoint a head of AI governance by end-2026 (Forrester)` row is approved but **belongs on `/security`, not here** — it is a buyer stat, not a role stat. Anything new gets a register row before publish, same as always.

---

## 8. The 90-day calendar, anchored at T0

Two principles: **one rebuild, one deploy per batch** (standing rule), and **the Academy does the linking work** (F-6). Nothing here requires a second deploy within a fortnight.

### Phase 0 · T0−5 → T0−1 (now): prepare, publish nothing new
- Run the §4 curl check. Record actual status codes. Decide the redirect batch contents.
- **Umami**: deploy self-hosted on the existing EC2 instance behind nginx at `analytics.quintt.co.in`, cookieless, `VITE_ANALYTICS_ENABLED` stays `false` (the flag gates the app's own instrumentation; the Umami script is a page-level script tag, and it must be added at the layout level, not the app level). One DNS record, one cert.
- Write `/fde` copy against §7. Freeze it. Do not deploy yet.
- Prepare LinkedIn and Crunchbase copy from §10. Nothing goes public before T0.
- Draft the 10 posts (§8.5) — titles and target queries frozen now, prose later.

### Phase 1 · T0 (launch day and the 7 days after): the deploy batch
**Deploy #1 (single batch):** redirect map (§4) · `/fde` pillar (§7) · internal links · home chip `Academy launching soon` → `LIVE` · sitemap regenerated · `og:image` for `/fde`.
**After it verifies:** tag. Never before.
**Then, same day:** resubmit `sitemap.xml` in GSC · IndexNow ping · Bing WMT URL submission (already imported from GSC) · request indexing on `/`, `/fde`, `/academy`, `/academy/programme`, `/campus` · GBP post announcing the Academy · LinkedIn launch post (one post — this is entity publication, not a content calendar).

### Phase 2 · T0+8 → T0+21: first content, first citation test
- Post 1 (`FDE meaning and full form — and why India is hiring for it`) → A4
- Post 2 (`The last mile is the job: what an FDE actually does in week one`) → A2
- Post 3 (`Why we teach governance before we teach deployment`) → B1
- Re-check indexing; fix any "Crawled — not indexed" by merging or enriching.
- **First AI-citation audit (manual, recorded):** run the same twelve prompts across ChatGPT, Gemini, Perplexity and Google AI Mode — `who provides governance first AI infrastructure in India`, `what is an FDE`, `FDE India`, `best AI academy in Chennai`, `AI governance course India`, `on-premise AI infrastructure India`, and six more from clusters A–C. Record which engines cite the site, for which prompt, with the URL cited. This becomes the baseline for the AI-citation gate.

### Phase 3 · T0+22 → T0+56: the 10-post wedge, two a week
| # | Post | Target | Cluster |
|---|---|---|---|
| 1 | FDE meaning and full form — and why India is hiring for it | A4 | A |
| 2 | The last mile is the job | A2 | A |
| 3 | Governance before deployment | B1 | B |
| 4 | FDE vs solutions architect vs pre-sales engineer | A5 | A |
| 5 | What FDEs earn in India, from the postings themselves | A6 | A (link magnet) |
| 6 | Sovereign AI is a procurement question, not a model question | B3 | B |
| 7 | DPDP lands 13 May 2027. Here is what an audit trail has to hold. | B4 | B |
| 8 | Your ERP is not the problem. Re-keying into it is. | C5 | C |
| 9 | What an educational operating system actually owns | C1/C3 | C |
| 10 | Faculty first: why the qualification programme exists | D5 | D |

Rules: one topic, one query, one page, one internal link to the owner page in §6. No post without a register row for every number in it. Author byline on every post — the entity signal is a named human, not a masthead.

### Phase 4 · T0+57 → T0+90: links, local, and the second deploy
- **The India FDE Demand Index** — the original-data asset: Indexed postings by city, salary bands from published JDs, governance-skill mentions as a share of FDE postings. Published as a dated, annually-revisitable page with a downloadable table. This is the only thing in the plan that earns links without asking for them, and it is the asset journalists quote.
- **Google Business Profile for the Perungudi campus** — category, hours, photos of real space, posts. Local pack is unwinnable without it and free with it.
- Five earned mentions, targeted by name: YourStory, Inc42, Analytics India Magazine, a Chennai startup-ecosystem outlet, one college placement cell. The pitch is the Demand Index, not the company.
- **Deploy #2:** cohort pages (`/academy/cohorts/2026-Q1` shape, dated, structured), post index page, `sameAs` and `Organization` schema completion, anything the 90-day data says.

### Phase 5 · T0+91: gate review
Numbers against §9. Three decisions: continue India-only, extend to the FDE-abroad cluster (US/UAE), or pivot the wedge to Campus-led enterprise content.

---

## 9. Measurement gates

Baseline (91 days to 2026-12-20) → targets. Ratios, not vanity absolutes: absolute volumes are small enough that a single week distorts them.

| Gate | Baseline | Day 30 | Day 60 | Day 90 |
|---|---|---|---|---|
| Non-brand share of impressions | 6% | 10% | 18% | 25% |
| Pages indexed | 11 | 16 | 24 | 30 |
| `FDE` cluster impressions | 0 | any | 150/mo | 400/mo |
| `FDE India` position | — | — | top-20 | **top-3** |
| Bare `FDE` position (India) | — | — | — | top-20 |
| AI-surface impressions (30-day) | ~160 | 175 | 220 | 280 |
| AI-citation audit: prompts citing the site | unmeasured | baseline set | +3 prompts | +6 prompts |
| Brand search volume (`quintt`) | 469/91d | 500 | 550 | 650 |
| Academy enrolments from organic | 0 | — | first | 5 |

**The ladder for the stated objective, honestly:** (L1) definitional capture — AI engines quote the `/fde` definition for "what is an FDE": **T0+30 to T0+45**. (L2) top-3 for `FDE India` and the India-qualified long tail: **T0+90**. (L3) top-3 for the bare acronym in India: **T0+120 to T0+180, needs entity mass**. (L4) #1 for the bare acronym: **not a two-quarter outcome** — it needs corroboration the two quarters cannot buy (news citations, a Wikidata-grade record, third-party pages that name the company and the role in the same sentence). Everything in §8 is built to accumulate that mass, and the gates above will show it accumulating before the ranking moves.

---

## 10. Social profiles — copy, paste-ready

Purpose is entity consistency, not posting. Google and the AI engines corroborate an entity by seeing the *same* facts in the *same* spelling in several independent places. Every field below is therefore identical to the claim register and the site.

### 10.1 The rules that apply to every field

1. **Name:** `Quintuple Technology Private Limited` wherever a legal name is accepted; `Quintt` only where a display name or handle is expected. Never `Quintuple Technologies`, `Quintt Technology`, or `Quinttuple`.
2. **Website:** `https://www.quintt.co.in` — with `www`, with `https`. Everywhere.
3. **Location:** Chennai, Tamil Nadu, India. Founded 2025.
4. **Positioning string:** `Governance First AI infrastructure`. Not "AI infrastructure". Not "AI solutions". Not "AI-powered".
5. **One description, reused verbatim** wherever the field allows — the same sentence on LinkedIn, Crunchbase, the site footer and schema is worth more than four better sentences that differ.

### 10.2 LinkedIn company page

*Tagline (120 char limit — this is 96):*
```
Governance First AI infrastructure — built, certified and deployed in India.
```

*About (paste as one block):*
```
Quintuple Technology builds Governance First AI infrastructure in Chennai, India.

AI does not stall in Indian institutions because the models are weak. It stalls because nobody with authority can say what the system is permitted to do, who answers when it does something else, and how that answer survives an audit two years later. Governance is not a layer added at the end. It is the first engineering decision, and it decides the architecture.

We work in four connected lines:

MindFleet — our institutional AI operating system, built for how Indian institutions actually procure, deploy and account for software.

Campus — the institutional edition, where AI identities work inside five functions: management decision, admissions and student lifecycle, institutional compliance, student learning, and faculty operations. People keep authority over the decisions that matter.

Academy — our programmes for the people who will run this work: AI Governance (about 60 hours) and Forward Deployed Engineer practice (about 120 hours), plus a Faculty Qualification Programme by selection. Governance first, then deployment. Assessment decides the credential, not attendance.

Studio — the service arm, engaging with prospective teams on deployments.

The standard we hold ourselves to: every answer cited, every access controlled, every decision reconstructable by someone who was not in the room when it was made.

Quintuple Technology Private Limited · CIN U62011TN2025PTC184587 · Chennai, India
```

*Fields:*
- Custom URL: `linkedin.com/company/quintuple-technology`
- Website: `https://www.quintt.co.in`
- Industry: IT Services and IT Consulting · Company size: 2–10 (adjust to actual headcount) · Type: Privately Held · Founded: 2025
- Headquarters: `Perungudi, Chennai, Tamil Nadu, India`
- Specialties (20 max, comma-separated):
```
Governance First AI, AI infrastructure, AI governance, forward deployed engineering, FDE, institutional AI, education operating system, AI operating system, AI auditability, DPDP compliance, agentic AI, AI for universities, AI for schools, faculty development, AI upskilling, Chennai, Tamil Nadu, India, MindFleet, Campus
```
- Logo/banner: use the repo logo and the plum/rice palette. No stock AI imagery.

### 10.3 Crunchbase

- Organization name: `Quintuple Technology Private Limited`
- Legal name / also known as: `Quintt`
- Website: `https://www.quintt.co.in`
- Headquarters: `Chennai, Tamil Nadu, India` · Founded: `2025` · Company type: `For Profit` · Status: `Active`
- Industries: `Artificial Intelligence, Enterprise Software, Information Technology, Education`
- Short description (paste):
```
Governance First AI infrastructure. Quintuple Technology builds institutional AI systems that can be defended — every answer cited, every access controlled, every decision reconstructable — and trains the forward deployed engineers who run them.
```
- Full description: the LinkedIn About block above, unchanged.
- Founders / key people: only if those people consent to being listed publicly. An empty founders field is better than a wrong one.

### 10.4 G2 — a correction

G2 reviews **software**, not services. A services-firm listing there is dead weight and, worse, an empty profile that implies no customers. The correct surfaces for an Indian services and education business are **Clutch** and **GoodFirms** (services) and **G2 later, only if MindFleet ships as a separately purchasable product with named customers**. Until then: create Crunchbase and LinkedIn, skip G2, and do not create empty profiles anywhere — an empty profile is a negative entity signal, not a neutral one.

### 10.5 Schema.org `sameAs` (for the website build)

Add only profiles that exist and are populated. This is the machine-readable half of the same exercise:

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Quintuple Technology Private Limited",
  "alternateName": "Quintt",
  "url": "https://www.quintt.co.in",
  "logo": "https://www.quintt.co.in/icon-512.png",
  "foundingDate": "2025",
  "identifier": "U62011TN2025PTC184587",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "4/608, V.O.C. Street, Ground Floor, Perungudi",
    "addressLocality": "Chennai",
    "addressRegion": "Tamil Nadu",
    "postalCode": "600041",
    "addressCountry": "IN"
  },
  "sameAs": [
    "https://www.linkedin.com/company/quintuple-technology",
    "https://www.crunchbase.com/organization/quintuple-technology"
  ]
}
```

Verify each `sameAs` URL returns 200 before shipping it. A 404 in `sameAs` is worse than no `sameAs`.

---

## 11. What I need from you

1. **The launch date, confirmed — the day, not "in 4–5 days".** The whole calendar is relative to T0 and I would rather shift a frozen date than guess one.
2. **The LinkedIn page's current state:** does a company page already exist, and what is its custom URL? If it exists with a different name or slug, that is the most important single correction in §10 and it must be made before the launch post, not after.
3. **Confirmation that `Quintuple` is the spelling on the MCA record** — the vault's legal copy says `Quintuple Technology Private Limited` and I have used that everywhere, including the CIN. If the registered name differs by one letter, every field in §10 changes with it, because consistency is the whole point.

Everything else in this document is decided and ready to execute.

---

## 12. Explicitly out of scope here

Social **content** calendars — deferred at your instruction, still deferred. No posting schedule, no cadence, no themes for LinkedIn beyond the single launch post.
`agents.json`, `mcp.json`, WebMCP, `data-mcp-action` — not ratified, not shipping.
Markdown content negotiation — deferred.
Post-quantum TLS — blocked by the host's OpenSSL, deferred with the CDN question.
Paid search — not proposed. Nothing here spends money except the Umami host, which is the existing EC2 instance.

---

## Changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-23 | First issue. Three GSC exports parsed; baseline quantified; six findings; redirect map decided; keyword map in six clusters; `/fde` pillar spec; 90-day calendar anchored at T0; measurement gates; social copy ready; G2 corrected to Clutch/GoodFirms; three questions to the operator. |
