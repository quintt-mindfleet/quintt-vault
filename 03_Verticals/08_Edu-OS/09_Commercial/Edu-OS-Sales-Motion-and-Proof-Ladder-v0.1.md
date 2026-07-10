---
title: "Edu OS — Sales Motion & Proof-Ladder Operationalization (R47)"
type: vertical-kb
status: living
version: v0.2
last_updated: 2026-07-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [masterpod, salespod]
related:
  - "[[Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1]]"
  - "[[Edu-OS-GTM-and-Procurement-Pathway-v0.1]]"
  - "[[Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1]]"
  - "[[Edu-OS-Competitive-and-Category-Position-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/09_Commercial/Edu-OS-Sales-Motion-and-Proof-Ladder-v0.1.md
tags: [edu-os, commercial, sales, proof-ladder, credential-handover, conformance-suite, demo, b2g, stage-4, r47]
---

# Edu OS — Sales Motion & Proof-Ladder Operationalization (R47)

## §0 — Placement & Authority

R47 is a Track-09 authoritative artifact. It consumes R46 (the procurement map — where and to whom),
D9 (the five-rung PMF ladder), D10 (the comprehension instrument), and ADR-P006 D7 (the Conformance
Suite). It originates the *how* of selling — the motion run across R46's pathway — which R53
(proposal) and R54 (objection handbook) cite. **Register A; not externally citable.**

## §1 — Executive Summary

1. **The sale is proof, not persuasion.** Every competitor can claim governance. We are the only one
   who hands the buyer the tools to *verify* it, on our live system, in the room. The motion is
   built around demonstration, not deck.
2. **The core weapon is "try to break it."** The customer's own engineer runs the Governance
   Conformance Suite (ADR-P006 D7) against our live hosted instance and watches the database refuse
   a deliberately-wrong cross-tenant query — 0 rows, enforced at the DB layer, not the app. A claim
   the buyer proves themselves is worth more than any assertion we make.
3. **"When can you implement?" → "Today."** The product is live, in-India, serving real students.
   In a market of pilots-that-are-slideware, "today, on in-India infrastructure, with ≥100 users
   already" collapses the vaporware doubt that kills B2G deals. This is a commercial instrument, and
   it is only true because the build is done (Stage-3).
4. **The D9 proof ladder is the sales script.** The five PMF rungs are not just an internal metric —
   they are the sequence the buyer watches us climb, on their own data, each rung a gate that
   de-risks the next. Selling *is* walking the ladder in front of the buyer.
5. **The motion is relationship-heavy and proof-gated, because the cycle is 12–24 months (R46).**
   This is not transactional SaaS selling. It is trust built through repeated verifiable proof, over
   a long cycle, with the champion (R46 §2) as the internal sponsor.

## §2 — The Central Sales Weapon: "Try to Break It"

The single most differentiating moment in the motion. It converts the abstract claim "the database
makes it impossible" (ADR-P006 D2) into an experience the buyer authors.

**The demo, operationalized:**

1. We provision the buyer's technical evaluator with access to a live instance (managed T0/T1) or a
   copy they run themselves (T3 evaluation).
2. We hand them the **Governance Conformance Suite** (ADR-P006 D7) — a customer-runnable test battery
   they execute, not us.
3. They run a deliberately-wrong cross-tenant query — the kind an insider threat or a bug would
   produce. **The database returns 0 rows.** Not because the application filtered it; because RLS +
   `FORCE ROW LEVEL SECURITY` + the SECURITY DEFINER chokepoints make it structurally impossible
   (ADR-P006 D3).
4. They attempt to mutate the immutable ledger. **The trigger raises 42501.** The audit trail cannot
   be rewritten, even by us.
5. In a T3 (their-hardware) evaluation, they confirm the honest restatement themselves: the guarantee
   is *detection* — the trace anchors outside our control, and they hold it (ADR-P006 D3.4).

**Why this wins.** In a DPDP world (R45 §1) serving minors' data, a procurement officer's career risk
is a data incident. "Trust us" is not an answer to career risk. "Run this test yourself and watch it
be impossible" is. The buyer leaves having *personally verified* the one thing they cannot afford to
be wrong about. No competitor selling an ungoverned model or an app-enforced permission layer can
survive this demo — which is precisely why we lead with it.

## §3 — The "Implement Today" Instrument

**The question every B2G buyer asks, and the answer that separates us:**

> "When can you implement?" → **"Today. The system is live, in Mumbai, on in-India infrastructure,
> serving real students right now. We can onboard your institution this week."**

Most ed-tech B2G pitches answer this with a roadmap. Ours answers it with a URL. The build being
*done* (Stage-3: full stack live in ap-south-1, governed tutor teaching real students) is not just
an engineering fact — it is the commercial fact that de-risks the buyer's largest fear: paying for
something that does not yet exist.

**Operationalized as a sales instrument:**
- The first meeting ends with a *live demonstration on the real system*, never a slide of one.
- The proof-of-concept is measured in *days to a working pilot instance*, not months to a build.
- The ≥100-user threshold (Stage-3 END-bar, D9 rung 1) is the credibility floor — "not a prototype,
  a system with real usage." **This is why the carried Stage-3 END-bar (≥100 real users) is a
  commercial dependency, not just a hardening chore** — it is the number that makes "today" credible.

## §4 — The Proof Ladder as Sales Script (D9)

The five PMF rungs (D9) are the sales sequence. The buyer watches each rung clear on their own data,
in order; each cleared rung de-risks and unlocks the next conversation.

| Rung | What the buyer sees | What it unlocks in the sale |
|---|---|---|
| **1. Usage** | ≥100 real students actively using it (Stage-3) | "This is a system, not a demo" — the credibility floor (§3) |
| **2. Outcome** | Comprehension delta on the immutable-ledger instrument (D10) — measured, not claimed | The value case. The one metric no competitor can contest, because no competitor holds the instrument (R45 §6) |
| **3. Willingness to pay** | 2–3 B2B schools already paying (R46 §5) | Reference proof — "others like you already bought" |
| **4. Procurement fit** | A district pilot MOU at the published rate (R43) | "We fit your procurement mechanics" (R46 §2) |
| **5. Scale fit** | District→multi-district on a budget line | "This scales on your budget, not our promises" |

**The motion is: never assert a rung you have not shown.** A buyer who has watched rungs 1–2 clear
on their own students does not need to be persuaded of rung 3 — they ask for it. The ladder is
self-propelling because each rung is verifiable, and verified proof compounds into trust faster than
argument.

## §5 — The Relationship-Heavy, Proof-Gated Motion

The 12–24-month B2G cycle (R46) demands a motion built for duration, not velocity:

- **The champion is the axis (R46 §2 stage 1).** Everything routes through a named internal sponsor.
  The sales job is as much *equipping the champion to sell internally* as selling directly — the
  champion carries the proof into rooms we are not in.
- **Proof-gated cadence.** Each stage of the relationship is gated by a demonstrated proof, not a
  follow-up call. We advance when a rung clears, not on a calendar.
- **The founder-led motion (early).** At this stage the founder is the sales motion — the person who
  authored the architecture demonstrates it. This is a strength to operationalize now and a
  dependency to systematize later (handoff to a sales function is R48/HR-adjacent, out of scope here).
- **Never oversell the open questions.** Arm B (OI-2) is unresolved; the causal-governance claim is
  pending. The motion sells what is proven (custody, usage, the instrument) and does not stake the
  sale on what is not. Overselling an unproven claim to a government buyer is how a vendor gets
  blacklisted — the opposite of a 12–24-month relationship.

## §6 — Objection Pre-Handling (feeds R54)

The recurring objections, and the proof that answers each. R54 develops the full adversarial
handbook; R47 states the proof-anchored answers the motion relies on.

| Objection | Proof-anchored answer |
|---|---|
| "How is this different from DIKSHA?" | DIKSHA is content; it is procuring the adaptive layer (R45). We are that layer, and governed. |
| "How do we know it's safe for children's data?" | Run the Conformance Suite yourself (§2). Verify, don't trust. |
| "Is this vaporware?" | It's live, in-India, ≥100 users, today (§3). Here is the URL. |
| "You're one founder / a startup — continuity?" | The knowledge is in the governed vault + team system, not a person (D13); the SLA and incident-response model is contracted (R48). |
| "Prove it actually improves learning." | The comprehension delta, on an instrument we own and no competitor holds (§4 rung 2, D10). |
| "Why should we pay ₹50 when DIKSHA is free?" | Free content ≠ governed, provable, measured learning. You are buying the outcome and the proof, not the tokens (R43 §4). |

## §7 — What This Fixes and Leaves Open

**Fixed:** the central "try to break it" weapon, the "implement today" instrument, the proof-ladder
sales script, the relationship-heavy proof-gated motion, the objection pre-handling.

| Open input | Blocks | Owner |
|---|---|---|
| Stage-3 END-bar (≥100 users, DD-survivable) | Rung 1 credibility (§3); the "today" claim's ≥100 floor | Brain (carried track) |
| Arm B (OI-2) | Whether the causal-governance claim can enter the motion (§5) | Brain |
| Conformance Suite build state | The "try to break it" demo must be a runnable artifact, not a described one | Brain (carried track) |
| Champion identification (R46) | Stage 1 of the motion | Founder |

## §8 — Falsifiers

| ID | If false → |
|---|---|
| SF-1 | If the Conformance Suite is not actually customer-runnable (still a described artifact) → the central weapon (§2) is a claim, not a proof; the whole motion weakens to persuasion. This is the load-bearing build dependency. |
| SF-2 | If the ≥100-user floor is not met → the "today / real system" instrument (§3) is not yet true; the motion cannot lead with it. Stage-3 END-bar gates this. |
| SF-3 | If comprehension delta (rung 2) cannot be shown → the value case rests on custody alone; still sells in B2G (governance-as-driver), weaker in B2B (outcomes-led). |
| SF-4 | If the founder-led motion cannot scale to a sales function → the motion is a bottleneck at multi-state scale; a systematization risk, not a viability one. |

## §9 — Commercial-Ready Status (PMO §2.1)

| Criterion | Status |
|---|---|
| (1) Stated motion | ✅ §2–§6 |
| (2) Proof-gated (not persuasion-gated) | ✅ §2, §4 (every claim buyer-verifiable) |
| (3) Maps to procurement (R46) | ✅ §5 (champion axis), §4 rung 4 |
| (4) Linked falsifiable proof rung (D9) | ✅ §4 (the ladder IS the script) |
| (5) No open input masked as fact | ✅ §7, §8 (Arm B + Conformance-Suite build state flagged) |

**R47 is `living` as of the G2 gate (S-61).** Not externally citable (Register A) — the
buyer-facing version of the demo and the objection answers derive in R53/R54. The motion's two
load-bearing dependencies (Conformance Suite runnable; ≥100 users) are on the carried Stage-3 track
and are flagged, not assumed.

## §10 — Handoff to R48

R47 sells "we implement today and we prove it." R48 (Support, Implementation & SLA) authors *what
happens after yes* — the onboarding that makes "today" real at scale, the teacher training the
five-stakeholder map (R46 §4) requires, the government-grade SLA, and the contracted incident-response
that answers the continuity objection (§6). R47's "implement today" is a promise R48 must be able to
keep at 100 schools, not just one.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.2 | 2026-07-11 | Promoted `draft`→`living` at the G2 gate (S-61). §9 promotion sentence corrected forward. The two load-bearing dependencies (Conformance Suite runnable, ≥100 users) remain flagged on the carried Stage-3 track, not assumed. No motion changed. Register A. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-07-11 | Initial draft (S-60). Authors the sales motion as proof, not persuasion. Central weapon: the "try to break it" credential-handover — the customer's own engineer runs the ADR-P006 D7 Governance Conformance Suite against the live instance and watches the database refuse a cross-tenant query (0 rows, DB-enforced) and the immutable ledger reject mutation (42501). "Implement today, in-India, ≥100 users" operationalized as the instrument that collapses B2G vaporware doubt — with the Stage-3 ≥100-user END-bar named as a commercial dependency, not just a hardening chore. The D9 five-rung PMF ladder authored as the sales script: the buyer watches each rung clear on their own data, never an asserted rung. Relationship-heavy, proof-gated motion for the 12–24mo cycle, champion-axed, founder-led early. Objection pre-handling (feeds R54) with proof-anchored answers. Four open inputs (two on the carried Stage-3 track: Conformance Suite runnable + ≥100 users; plus Arm B, champion ID), four falsifiers. Register A. Depends on R46/D9/D10/ADR-P006 D7. | Founder (AG) — with Chief Product Architect |