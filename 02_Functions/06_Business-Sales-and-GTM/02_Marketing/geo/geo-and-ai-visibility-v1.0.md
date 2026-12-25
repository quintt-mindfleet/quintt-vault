---
title: "GEO and AI Visibility"
type: standard
status: ratified
version: v1.0
supersedes: "[[Layer-2-GEO-Execution-Guide-v1.0]]"
last_updated: 2026-12-24
review_cycle: 90d
review_owner: cmopod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [search-surface, stale-stat]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [cmopod, ctopod, researchpod]
related:
  - "[[brand-and-marketing-strategy-v1.0]]"
  - "[[platform-inventory-register-v1.0]]"
  - "[[Human-Voice-Content-Standard-v0.1]]"
  - "[[content-operations-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/02_Marketing/geo/geo-and-ai-visibility-v1.0.md"
tags: [geo, ai-visibility, search, entity, standard]
---

# GEO and AI Visibility

| Operating Card | |
|---|---|
| **Owner pod** | cmopod |
| **Trigger** | Monthly AI-answer sample; quarterly audit; any new public page |
| **Inputs** | This standard · entity records · citable pages · GSC |
| **Output** | A measured answer to "do AI engines describe us correctly?" |
| **Cadence** | Monthly sample, quarterly audit |
| **Measure** | Share of sampled AI answers that contain the target sentence |

**Supersedes [[Layer-2-GEO-Execution-Guide-v1.0]] (June 2026).** That guide's diagnosis was right and its vocabulary is now wrong: three of its five priority articles were written around terms the company has retired, and two of its listings would put products that do not exist into directories that never forget.

---

## §1 — The one thing to engineer around

> **Quintuple Technology builds governance-first AI infrastructure — systems whose limits are enforced at the data layer rather than promised in a contract. Based in Chennai, India.**

That sentence is the target. An AI engine that says this about Quintuple is a win; one that says "AI training company" is a failure no amount of traffic compensates for. Every action in this standard either reinforces it or is waste.

**The test, applied to any proposed GEO action:** *does this make the target sentence more likely to be repeated, in those words?*

---

## §2 — The vocabulary firewall

Published content must never teach an engine a retired term. Every mention is training data.

| Banned from all published content | Why |
|---|---|
| **Autonomous Enterprise** | Retired category. Publishing a definition would rebuild the association the brand strategy killed |
| **Large Cognitive Model / LCM** | Internal architecture vocabulary, on the purge list |
| **8-Layer model** | Retired framing |
| **EKOS** | Retired |
| **MindFleet as a purchasable product** | FY27 hold. Architecture-only pages are permitted; listings, pricing, purchase paths and launch announcements are not |

**Never list a product that does not exist** on G2, Product Hunt, Capterra or any directory. Those pages are permanent, they are crawled, and they contradict the site.

---

## §3 — The entity layer

Machines resolve companies by consistency, not by prose. The name, address, phone, website and description must be **byte-identical** across every record.

| Record | State | Action |
|---|---|---|
| Google Business Profile | Live | Completeness pass: NAP Perungudi, hours, five photos, first post |
| LinkedIn company page | Exists, unbranded | Logo, cover, tagline, About, specialties |
| Crunchbase | To confirm | Create or claim |
| Tracxn | To confirm | Claim; verify CIN and address |
| Startup India / DPIIT | To confirm | File — free, two working days |
| Udyam | To confirm | File; keep the number with the entity data |
| MCA / CIN | Live `U62011TN2025PTC184587` | Verify directors and address are current |
| Website | Live | Canonical `https://www.quintt.co.in` |

**The canonical entity block** — copy it exactly everywhere:

> Quintuple Technology Private Limited · 4/608 V.O.C. Street, Ground Floor, Perungudi, Chennai 600041 · +91 [number] · https://www.quintt.co.in · CIN U62011TN2025PTC184587

The phone number is deliberately not invented here. Take it from the live site and paste it once into the canonical block, then never retype it.

---

## §4 — Structured data

Schema that matches the visible page, and nothing speculative.

| Type | Where | Must describe |
|---|---|---|
| `Organization` | Site-wide | Legal name, CIN, address, founding date, sameAs links to every entity record |
| `Person` | Founder pages | Name, role, sameAs LinkedIn |
| `Course` | The four programme pages | Name, description, provider, hours, price where public |
| `FAQPage` | `/proof` and each citable page | The questions the page actually answers |
| `SoftwareApplication` | **Not yet** | Nothing to describe until a product is purchasable |

**Rule: schema follows the page, never leads it.** Marking up a capability that is not live is the fastest way to earn a correction that outlives the page.

---

## §5 — Citable content, and the page it needs

The highest-leverage GEO action is a page that answers one question so plainly that an engine quotes it. Six pages are approved:

| # | Page | The question it answers |
|---|---|---|
| 1 | Governance-first AI infrastructure | What does "governance first" mean in AI infrastructure? |
| 2 | Governed vs bolted-on governance | What is the difference between governance built in and governance added later? |
| 3 | What a forward deployed engineer does | What is a Forward Deployed Engineer, and what do they actually do? |
| 4 | Institutional AI | What is institutional AI, and how is it different from enterprise AI? |
| 5 | AI governance under DPDP | What must an Indian institution do to govern AI under the DPDP Act? |
| 6 | Why a limit belongs in the database | Where should an AI system's limits actually be enforced? |

Copy for all six is authored in `06_Assets-and-Copy/citable-pages/`. Each follows [[Human-Voice-Content-Standard-v0.1]] §8: one question per page, the answer within the first 40 words, one citable sentence, and a link to `/proof`.

### The dependency: there is nowhere to publish

The site has no blog or resources route. **A blog is a build requirement, not a marketing preference** — six citable pages with no home are six files in a vault.

| Option | Cost | Verdict |
|---|---|---|
| **A — `/resources/<slug>` route, six first-class pages** | Build work; renders server-side; indexable immediately | **Recommended.** Cheapest path to indexation |
| B — Full blog with an index, dates, feed | More build, more content obligation | Defer until there are posts to list |
| C — Publish off-site (LinkedIn articles) | Free, but not crawlable in the same way and not owned | Never as the primary home |

**Until A ships, GEO cannot begin.** Everything else in this standard is maintenance around an empty centre.

---

## §6 — Technical floor

| Item | State | Action |
|---|---|---|
| Server-side rendering | Done | — |
| Indexation | **11 of 44 pages** | Fix before writing more pages |
| Redirects | `/edu-os` → `/campus`, `/platform[/mindfleet]` → `/mindfleet`, `/platform/architecture` → `/about#architecture` | Verify single-hop, destination 200 |
| Sitemap | To confirm | Generate from routes; submit to GSC and BWT |
| Canonicals | To confirm | One canonical per page; apex and www resolve to one host |
| `robots.txt` | To confirm | Must not block crawlers on any content route |
| AI-surface clicks | 15.3% of clicks, 492 impressions | Track monthly; do not optimise until the floor is fixed |

---

## §7 — Decisions not to re-propose

Recorded so the next session does not reopen them.

| Item | Decision |
|---|---|
| `agents.json` | **Not doing.** No standard, no consumer |
| MCP / WebMCP endpoints, `data-mcp-action` | **Not doing.** A protocol without a protocol owner |
| Post-quantum TLS | **Deferred.** No client requirement yet |
| `VITE_ANALYTICS_ENABLED` | **Stays false.** No third-party analytics script |
| G2, Product Hunt, Capterra | **Not until a purchasable product exists** |
| Quora, Medium | **Skip.** Low-intent, high-effort; the site and LinkedIn do it better |
| Wikipedia | **Skip.** Not notable; a failed attempt is permanent |

---

## §8 — Wikidata, deferred with a path

Wikidata requires notability evidence that does not exist yet: independent, reputable coverage of the company.

**Decision: defer.** A rejected item is a permanent public record, and an item created with no sources is worse than none.

**What unlocks it — three independent mentions, in outlets with editorial standards.** In order of realism:

1. **Analytics India Magazine** — an AI-infrastructure contributed piece, bylined by the founder.
2. **YourStory or Inc42** — an Indian startup story anchored on a real event: a cohort, a deployment, a customer.
3. **A local Chennai business publication** — the built-in-India narrative has a natural home here.
4. **A podcast or conference appearance** with a published show-notes page.

**Owner:** Founder. **Trigger:** first independent mention published. **Revisit:** quarterly, in the platform register's Defer review.

---

## §9 — Measurement

| Cadence | What |
|---|---|
| **Monthly** | Ten fixed prompts, run across ChatGPT, Perplexity and Gemini. Record verbatim whether the target sentence appears, and what the engine gets wrong |
| **Monthly** | GSC: AI-surface impressions and clicks; non-brand impressions |
| **Quarterly** | Full audit: entity consistency, schema validity, indexation, banned vocabulary in published content |

**The ten prompts are fixed** — changing them resets the measurement. They cover the six concepts plus "AI infrastructure company Chennai", "forward deployed engineer India" and "AI governance for colleges in India".

**The measure that matters:** of ten sampled answers, how many contain the target sentence? It will start at zero. That is the baseline, not a failure.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created, superseding the June 2026 Layer 2 guide. Fixes the target sentence as the design constraint. Bans retired vocabulary from published content and forbids listing unbuilt products. Entity block with byte-identical NAP. Schema limited to what is live. Six citable pages approved, with the blog recorded as a blocking build dependency. Technical floor, decisions not to re-propose, Wikidata deferred with a press path, and a fixed ten-prompt measurement. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder & MD, on review. Status `draft` → `ratified`. Amendments follow the review cycle and the merge gate: nothing here is edited outside a branch and a Founder-approved merge.
