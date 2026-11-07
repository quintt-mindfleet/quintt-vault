---
title: "Website Program — Founder Ratification Record"
type: decision-log
status: locked
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [masterpod, ctopod, pmopod, legalpod]
related:
  - "[[website-decision-register-v1.0]]"
  - "[[website-program-index-v1.0]]"
  - "[[website-build-backlog-and-acceptance-criteria-v1.0]]"
  - "[[legal-pack-status-v0.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/website-program-ratification-record-v1.0.md
tags: [website-program, ratification, founder-signoff, programme-control]
---

# Founder Ratification Record

**Approver:** Anand Ganesan, Founder & Managing Director
**Date of approval:** 7 November 2026
**Basis:** full read of the 18-document Website Program set
**Approver's words:** *"I have reviewed every docs that was created in the vault and it's all fine, so I can sign it off — consider this as my formal approval and sign off."*

This record exists so that a future builder does not re-litigate what has already been decided, and so that what has *not* been decided is equally visible.

---

## 1. What is approved

The following documents are approved as programme doctrine and may be used as the basis for design, copy, engineering and build:

| Folder | Document | Approved |
|---|---|---|
| `00_Program-Control/` | `website-program-index-v1.0` | Yes |
| `00_Program-Control/` | `website-decision-register-v1.0` | Yes |
| `00_Program-Control/` | `website-program-lead-and-conflict-register-v0.1` | Yes |
| `01_Strategy/` | `corporate-brand-strategy-v0.1` | Yes |
| `01_Strategy/` | `corporate-narrative-and-messaging-framework-v0.1` | Yes |
| `01_Strategy/` | `brand-architecture-and-service-positioning-v0.1` | Yes |
| `02_Requirements/` | `website-requirements-specification-v1.0` | Yes |
| `02_Requirements/` | `website-site-architecture-and-page-specs-v1.1` | Yes |
| `02_Requirements/` | `website-content-and-claim-register-v1.0` | Yes |
| `02_Requirements/` | `website-funnel-and-data-requirements-v1.0` | Yes |
| `02_Requirements/` | `website-legal-and-compliance-requirements-v1.0` | Yes |
| `02_Requirements/` | `website-technical-seo-and-discovery-requirements-v1.0` | Yes |
| `02_Requirements/` | `website-build-backlog-and-acceptance-criteria-v1.0` | Yes |
| `03_Legal/` | `legal-pack-status-v0.1` | Yes — as the legal work plan |

**Effect:** strategy, architecture, requirements and the build backlog are no longer draft. Engineering may build against them without further sign-off.

---

## 2. What this approval does not cover

Stated explicitly, because silence here is how scope drifts.

| Not covered | Why | Consequence |
|---|---|---|
| **Legal instruments as publishable text** | L1, L2, L4, L5 are agent-drafted instruments. They take legal effect only when executed by appointed Indian counsel | They remain `status: draft`. Launch gate #10 requires them *published*, which requires counsel's version |
| **O-03 — the visual register** | Not addressed in the approval. Three registers remain in circulation | **Still the only hard blocker on design and build** |
| **The pro-rata unit** | Referred to human counsel review (§3, item 2) | L4 §4 keeps the proposed default pending their ruling |
| **Claim-level sourcing** | Launch gate #17 requires 100% of P0 claims traced to a dated source | Approval of the *register's structure* is not approval of each claim. Evidence collection continues |
| **Canon corrections H-1…H-6** | Recorded in the conflict register, not fixed | `Canonical-Facts` §2/§7 and `Quintuple-Moat` §8 still carry public-claim errors |

---

## 3. Disposition of the six build blockers — 7 November 2026

| # | Blocker | Founder direction | Status |
|---|---|---|---|
| 1 | Appoint Indian counsel | **Appointed — done** | ✅ Closed. L3, L6, L7, L8 may now be drafted for their review |
| 2 | Pro-rata unit | *"Needs internal review — the legal team will review the request and update it in 15 days."* Human counsel reviews manually | ⏳ **Open until ~22 November 2026.** L4 §4 holds the proposed default (scheduled session) and must not be published as final until their ruling |
| 3 | Claim register / P0 sourcing | Covered by the formal sign-off above | ✅ Closed for structure; evidence collection continues per gate #17 |
| 4 | FDE flip — `status: live`, `duration_minutes: 4,500` | *"My eng team will handle this."* | ✅ Closed — moved to Engineering. No longer a programme blocker |
| 5 | AWS deployment setup | *"Same as #4"* — Engineering owns it | ✅ Closed — moved to Engineering |
| 6 | Kaniyan answer register | *"Let's finish the development first, then we can work on the answer register."* | ⏸ **Deferred by design.** The assistant ships after the site. The corpus rule stands unchanged: published pages + Founder-signed register only, never the vault |

---

## 4. Net effect on the programme

**Unblocked and ready for engineering today:** token set and component library (pending §5), P0 page build, IA and routing, the 13-URL redirect map, Supabase schema and RLS, edge function, the anon-key denial test, `llms.txt`, sitemap, Organization + Course schema, and AWS infrastructure.

**Still gated:** everything visual. Design cannot begin until O-03 is ruled.

**Still gated at launch, not at build:** legal publication (counsel), claim sourcing (gate #17), and the pro-rata wording in L4.

---

## 5. The single remaining decision

> **O-03 — which visual register governs?**

| Candidate | Definition | Standing |
|---|---|---|
| **S-67 white `--gov-`** | Governed teal `#0F5F54`, Hanken Grotesk, documented/calm register | Locked canonical layer. Recommended |
| `Brand-Color-System-v2.0` dark | Dark base, earlier brand system | Contradicts S-67 |
| Live-site third variant | What `www.quintt.co.in` uses today | No doctrine behind it |

Until this is ruled, E1-01 is open and E1-02 through E1-06 cannot start. Every downstream ticket depends on it.

---

## 6. Sign-off

| | |
|---|---|
| Approved by | Anand Ganesan, Founder & MD |
| Date | 7 November 2026 |
| Record status | **LOCKED** — this record does not change; later decisions are recorded as new entries |
| Next review | On ruling of O-03, and on receipt of counsel's pro-rata ruling (~22 November 2026) |
