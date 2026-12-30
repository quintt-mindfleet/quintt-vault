---
title: "Function and Persona Map"
type: registry
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: Founder
last_reviewed: 2026-12-26
review_triggers: [function-reauthored, persona-updated, new-function, headcount-change]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
  - lumipod
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[legal-and-governance-blueprint-v2.0]]"
  - "[[business-sales-and-gtm-blueprint-v2.0]]"
cadence: "reviewed quarterly, and whenever a function is reauthored"
measure: "a person who joins can find their function and their persona in five minutes"
vault_path: "Quintuple-KB/00_Vault-System/Function-and-Persona-Map-v1.0.md"
tags: [vault-system, functions, personas, governance, map]
---

# Function and Persona Map

**One page that answers two questions:** which function owns this work, and which persona does it.

Written because the vault is now the reference for building MindFleet. A teammate who cannot tell whether a document belongs to People or to Legal cannot use the vault; an agent that cannot tell which function a request belongs to will route it to the wrong one.

---

## §1 — The nine functions

**A function is how Quintuple *operates* a product. A vertical is the *product itself*.** Engineering does not own MindFleet Academy — it owns the engineering discipline that builds and runs it. That distinction is why products live in `03_Verticals/` and functions live here.

| # | Function | Docs | Blueprint | State | Today |
|---|---|---:|---|---|---|
| 01 | Strategy and Capital | 10 | — | Undesigned | **Later** |
| 02 | Research and Intelligence | 4 | **v2.0** | **Reauthored** — cadence and registry pending | **Today** |
| 03 | Engineering and Technology | 267 | locked | Undesigned as a function | **Later** |
| 04 | People and Education | 26 | `locked` v1.2.2, Aug 2026 | **Reauthoring now** | **Today** |
| 05 | Finance and Capital Operations | 12 | **v2.0** | **Reauthored** — blueprint + 4 new; 9 stewardship documents remain | **Now** |
| 06 | Business Sales and GTM | 41 | v2.0 | **Complete, merged** | Done |
| 07 | Operations and PMO | 1 | — | Undesigned | **Later** |
| 08 | Legal and Governance | 38 | v2.1 | **Authored, closed** | Done |
| 09 | Customer and Product Experience | 11 | **v2.0** | **Reauthored** — 8 documents | **Today** |

**Why these four and not the others.** They are the four a two-to-five person team actually runs day one, and three of them own documents that contradict something the company has since decided. Engineering waits because its 267 documents are mostly product work that belongs in Verticals; Strategy and PMO wait because there is no team to operate them yet.

## §2 — Who owns what, in one line each

The value of this table is the *boundary*, not the description. Every overlap the vault has today is a place where two documents each claim the same ground.

| Function | Owns | Does not own |
|---|---|---|
| **02 Research** | Market, competitor and regulatory intelligence; standing sources; what the company knows about the outside world | Product research (03), customer feedback (09), legal interpretation (08) |
| **04 People** | Hiring, roles, performance, culture, learning; **HR policy including the POSH policy as operated**; the education side of People | Employment *law* (08), payroll *execution* (05), the POSH *statute* (08) |
| **05 Finance** | Books, burn, unit economics, pricing arithmetic, statutory filing **execution** (GST, TDS, ROC), cap-table registry | Contract terms (06/08), liability positions (08), the obligations *calendar* (08) |
| **09 Customer and Product Experience** | Customer journey, product experience, support, brand and design, what a user feels | Marketing strategy and copy (06), IP and trademark (08), the canon brand hierarchy (01) |

## §3 — The fourteen personas

Every persona keeps its three files — `Scope`, `KB-Routing`, `Prompt`. **All fourteen stay**, because the vault is the blueprint for MindFleet and a persona is the unit MindFleet will eventually run. What changes is what each one is anchored to.

| # | Persona | Function | Role in one line | Status |
|---|---|---|---|---|
| 01 | **masterpod** | All | Turns direction into instruction across every function | Active |
| 02 | **researchpod** | 02 | Supplies the context window every other persona decides inside | Active |
| 03 | **ctopod** | 03 | Engineering and platform decisions | **Dormant** — reframed, not deleted |
| 04 | **chropod** | 04 | Hiring, performance, culture, learning | Active |
| 05 | **cfopod** | 05 | Money: the ₹100 Cr plan, unit economics, the register, the close, cap table | Active |
| 06 | **salespod** | 06 | Pipeline discipline — no pipeline larger than the evidence | Active |
| 07 | **cmopod** | 06 | What the company says, where, and in whose voice | Active |
| 08 | **pmopod** | 07 | Programme execution — will fold **under coopod** as a discipline (Option B) | Active until the COO discussion |
| 09 | **legalpod** | 08 | Institutional legal memory — drafts, registers, references; **never advice** | Active |
| 10 | **supportpod** | 09 | Customer experience and structured interaction quality | Active |
| 11 | **designpod** | **03** (moved 26 Dec 2026) | Design system, components, UI/UX, accessibility implementation — it ships with the build | **Dormant** until Engineering is reauthored |
| 12 | **ethicspod** | 01 / canon | Keeps the governance-first claim verifiable at the architecture layer | Active |
| 13 | ~~coopod-Thaarai~~ → **coopod** | 07 Operations | **Retired as speculation** — Thaarai never existed. A real **coopod** (COO) is to be created in its own discussion, PMO folded in as a discipline | **Planned** — Option B agreed 26 Dec 2026 |
| 14 | **lumipod** | None | The vault's trainer; belongs to no function, appears in every branch | Active |

**What every persona refresh must contain**, because these are the five things a stale persona gets wrong:

1. **A current anchor** — "at lock date" statements describing a team, client or product that no longer exists are replaced with the position today.
2. **Live paths** — every `[[wikilink]]` and `KB-Routing` row pointing at a folder that has moved or been deleted.
3. **Honest authority** — the tier it actually holds, not the tier it held when the CEO function had staff.
4. **A refusal list** — what it will not do, in the same shape as legalpod's seven refusals.
5. **A measure** — one number, or the statement that no number exists yet.

## §4 — Conflicts to resolve in this pass

Six overlaps where two documents claim the same ground. Each one is a decision, not a tidy-up.

| # | Conflict | The decision needed | Recommendation |
|---|---|---|---|
| 1 | **Two POSH policies** — `04/Policies/quintuple-posh-policy-v1.0` and `08/05_Employment/posh-statutory-tracker-v1.0` | One authority. HR operates it; Legal tracks the statute | **04 owns the single policy.** 08 reduces to a statutory tracker + the ICC composition register (D-06). Two policies is how a complaint gets handled under the wrong one |
| 2 | **Three statutory compliance documents** — 04's HR audit, 05's audit, 08's obligations register | Which is the register, which is execution, which is retired | **08 registers, 05 executes, 04's is HR-only and renamed** |
| 3 | **Cap table in two places** — 05's registry and 08's corporate instruments | Numbers vs instruments | **05 holds the numbers, 08 holds the instruments that change them** |
| 4 | **Brand in three places** — 09's colour system, 08's IP doctrine, canon's hierarchy | Design, ownership, meaning | **09 designs, 08 owns, canon defines** |
| 5 | **Marketing copy in two places** — 06's marketing and 09's brand voice | Who writes what | **06 owns demand generation, 09 owns product and customer-facing experience** |
| 6 | **Grievance in two places** — 08's published policy and 04's internal SOP | Customer grievance vs employee grievance | **Two different things; both stay, both retitled so nobody confuses them** |

## §5 — Order of work, and what "done" means

| Wave | Work | Definition of done |
|---|---|---|
| **A** | This map | Every function and persona has a stated owner, state and boundary |
| **B1** | **02 Research** — 3 documents | Blueprint v2, START-HERE, cadence and index reauthored; stale paths gone |
| **B2** | ~~**09 Customer and Product Experience**~~ — **done 26 Dec 2026** | Blueprint, START-HERE, service operations, agent envelope, review loop, incident/RCA, taxonomy, VoC, metrics |
| **B3** | **05 Finance** — 8 documents | Same, plus GST trigger (D-07), cap-table boundary, and the burn model's honest position on having no actuals |
| **B4** | **04 People** — 26 documents | Same, plus the POSH consolidation and the statutory-audit rename |
| **C** | **Personas** | 13 live + coopod to be created; Thaarai retired. Scope, routing and prompt refreshed against the reauthored functions |

**Every reauthored function gets the 06/08 treatment:** a blueprint that states what it owns and refuses, a START-HERE a teammate can act on, a document set where nothing is left in `draft` by accident, and a ledger that says what is done and what is not.

## §6 — The standing test for "updated to current"

A document is current when all five are true:

1. It does not describe a team, client or product that no longer exists.
2. Every path it cites exists.
3. Every number traces to a register, and no number is invented.
4. It says which decisions it depends on, and whether they are taken.
5. It states its own review period, and surfaces when due.

**Applied to the four functions in scope, almost every locked blueprint fails at least three of the five.**

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created as the foundation for the four-function reauthor. Nine functions confirmed; products stay in Verticals; all fourteen personas retained. Six conflicts named with recommendations. |
