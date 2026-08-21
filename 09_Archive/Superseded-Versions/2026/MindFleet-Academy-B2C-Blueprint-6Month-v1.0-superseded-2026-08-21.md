---
title: MindFleet Academy — B2C Scaling Blueprint (6 Months → 5,000)
version: v1.0
status: superseded
superseded_by: "[[Academy-B2C-Commercial-State-v0.1]]"
owner: Anand Ganesan (Founder & MD, Quintuple Technology Private Limited)
education_lead: Sharmila
audience: Education Lead, Content team, Paid-ads operators, Founder
date: 2026-05-30
horizon: Month 1–6 — builds on the 15-day sprint
goal: 5,000 paid Foundations enrolments cumulative in 6 months
related:
  - MindFleet-Academy-B2C-Sprint-15Day-v1.0-superseded-2026-08-21.md
  - MindFleet-Academy-Website-Build-Scope-v1_0.md
---

# MindFleet Academy — B2C Scaling Blueprint (6 Months → 5,000)

> The sprint ignites. This compounds. The thesis: the sprint is a **seed**, not a cost — paid spend plus reinvested enrolment revenue plus a compounding organic + referral engine carries the motion to 5,000, while the B2B handoff at day 20–25 begins reducing B2C dependence. The 5,000 number is the credibility asset that de-risks every college and government conversation that follows.

---

## 1 — THE SELF-FUNDING FLYWHEEL

### 1.1 The mechanism
Each paid enrolment is ₹2,000 of gross revenue against a CAC of ₹250–500. The motion is **cash-positive from week one**, so it funds its own scaling:

```
₹2.5L seed → ~700 paid (M1) → ₹14L gross → reinvest into M2 wave
   ↓
₹5L (M2–M3) + reinvested revenue → larger waves
   ↓
Organic audience compounds + referral loop lowers blended CAC
   ↓
B2B (day 20–25) begins absorbing demand → B2C paid dependence falls
```

The founder's I = MC² logic applies directly: **context compounds.** Each cohort's testimonials, work, and word-of-mouth become the next wave's cheaper-converting content. Month 6 acquisition is structurally cheaper than Month 1 because the context (proof, audience, referrers) has compounded — not because the model (ads) got better.

### 1.2 Budget envelope
- **Direct marketing:** ₹2.5L (M1, ~30–45 days) + ₹5L (M2–M3, ~60 days) ≈ **₹7.5L over ~90–105 days.**
- **Plus reinvested revenue** from enrolments (the dominant fuel after M1).
- **Referral/ambassador incentives: revenue-funded, never upfront** — they never compete with reach spend.
- M4–M6 paid spend comes from reinvested revenue, sized to maintain CAC discipline (pause paid if blended CAC exceeds ₹600).

---

## 2 — 6-MONTH MODEL (planning assumptions, not forecast)

| Month | Primary fuel | Paid (direct + reinvest) | New paid enrolments | Cumulative | Blended CAC trend |
|-------|--------------|--------------------------|---------------------|------------|-------------------|
| **M1** | ₹2.5L seed + sprint | ₹2.5L | ~700 | ~700 | ₹300–500 |
| **M2** | ₹5L wave begins + proven creative | ₹3L | ~1,000 | ~1,700 | ₹300–450 |
| **M3** | ₹5L wave + referral launch | ₹3L | ~1,100 | ~2,800 | ₹250–400 |
| **M4** | Reinvest + organic + referral | ₹2.5L | ~900 | ~3,700 | ₹220–380 |
| **M5** | Referral-dominant + retarget | ₹2L | ~800 | ~4,500 | ₹200–350 |
| **M6** | Organic + referral + B2B absorbing | ₹1.5L | ~700 | ~5,200 | ₹180–320 |

**Read:** 5,000 is reachable with buffer **if** (a) the sprint validates CVR ≥2.5% and CPV ≤₹20, (b) the referral loop activates by M3, (c) revenue is reinvested rather than extracted. If any fails, 5,000 slips to M7–M8 — flag early, don't paper over it.

**Sensitivity:** the single biggest swing factor is **blended CVR**, not ad budget. At 2% CVR the model lands ~3,800; at 4% it overshoots 6,500. Conversion optimization (site, agent, social proof, referral trust) is where the 5,000 is won or lost.

---

## 3 — PHASE MAP

### Phase 1 — IGNITE (Month 1)
- Run the 15-day sprint (see Sprint doc). Hit ≥500 paid; learn the CAC, the winning creatives, the converting hooks.
- **Exit criteria:** validated CVR + CPV, ≥3 proven creatives, Pixel with ≥500 conversion events (unlocks lookalikes), founding-batch closed and a second batch opened.

### Phase 2 — SCALE (Months 2–3)
- Deploy ₹5L on **proven** creative only (no cold experimentation at scale).
- Activate **lookalike audiences** + **retargeting** (pixel now has data).
- Launch the **campus-ambassador + referral loop** (§4).
- Convert each cohort into the next cohort's social proof (§5).
- **Exit criteria:** referral contributing ≥20% of enrolments; blended CAC trending down; cumulative ~2,800.

### Phase 3 — COMPOUND (Months 4–6)
- Paid becomes efficient, not dominant — referral + organic carry the majority.
- Retargeting + lookalikes sustain a low-CAC paid floor.
- **B2B begins absorbing demand** (day-20–25 handoff matured): college MoUs route students at institutional terms, reducing reliance on B2C paid acquisition.
- **Exit criteria:** cumulative ~5,000; a self-sustaining referral engine; ≥2 college MoUs in motion using the B2C number as leverage.

---

## 4 — REFERRAL & AMBASSADOR LOOP (revenue-funded)

### 4.1 Campus ambassadors
- Recruit ambassadors from each active cohort (start with the founding batch + SIASC via William).
- Incentive: cash or fee-credit **per verified paid referral**, funded from that referral's revenue (zero upfront risk).
- Ambassadors get: named status, a referral code, leaderboard visibility, Builder-Cohort consideration weight.

### 4.2 Referral mechanics
- Activate the dormant `academy_promo_codes` module (already specced in the build doc) for referral/ambassador codes.
- "Bring 2 friends" student mechanic: small bonus (extra content / founding-group access), not a discount that erodes the ₹2,000 floor.
- Track `source` on every enrolment (already a column) → attribute referral vs paid vs organic.

### 4.3 Why this lowers CAC structurally
A referred student converts higher (trust transfer) and costs only the incentive (~₹150–300 from revenue) vs ₹250–500 paid CAC. As referral share rises, blended CAC falls — the M4–M6 efficiency in the model.

---

## 5 — COHORT SOCIAL-PROOF ENGINE

Each cohort manufactures the next cohort's content:
- **Capture on enrolment + at milestones:** testimonials, "why I joined," first-week reactions, completed artefacts (even light, from self-paced learners).
- **Republish as F6/F3 formats** → social proof becomes the cheapest-converting creative.
- **Numbers as content:** "X students this month" (precise, never inflated) — honest momentum drives FOMO.
- **The compounding asset:** by M3 you have hundreds of real students; their collective presence is proof no competitor can fabricate. This is the C² in the founder's equation working for acquisition.

---

## 6 — PAID SCALING DISCIPLINE

| Lever | When | Rule |
|-------|------|------|
| Lookalike audiences | After 500 pixel conversions | 1–3% LAL off enrolment event |
| Retargeting | Continuous from M2 | Visitors + Reel-viewers who didn't enrol → batch-closing creative |
| Creative refresh | Every 10–14 days | Fatigue when CPV rises >30% on a winner |
| Budget scaling | M2 onward | +20–30%/day on winners; never reset learning phase with big jumps |
| CAC circuit-breaker | Continuous | Pause paid if blended CAC > ₹600 for 3 days; fix conversion or creative first |
| Channel expansion | M3+ (optional) | Test YouTube Shorts / Google only after Meta is saturated and profitable |

---

## 7 — THE DAY 20–25 B2B HANDOFF

The B2C number exists to open the B2B door. From day 20–25 (separate workstream), the number gets packaged for college and government conversations:

- **The room-ready claim:** "[N] students paid for governance education in [period]. The market has decided. The question for your institution is whether your students go elsewhere to learn it, or it comes to your campus — credit-bearing, co-branded, with a placement pathway."
- **Data to capture for the room (during B2C, log from Day 1):**
  - Total **paid** count + weekly run-rate (momentum > snapshot).
  - College/district distribution of enrolees (gives the number texture; supports the "your students are already paying" line where density exists).
  - Light activation signal + a handful of testimonials/artefacts (the number must survive a probe — a builder pitch needs builder evidence).
- **Cannibalization discipline (carried from strategy):** B2C = appetite (the ₹2,000 entry an individual *can* buy). B2B = what an individual *cannot* buy — credit integration, co-branded credential, live founder-anchored cohort, capstone mentorship, FDP, Builder Cohort → internship pipeline. Keep the value ladder visible so B2C reads as funnel, not substitute.
- **Sequencing flag:** never run B2C Practitioner upsell (₹8k–₹38k) and B2B (₹1,500/student) inside the *same* college population simultaneously — a discoverable price gap. Sequence per institution.

> Full B2B + Edu OS strategy is a separate document opened at day 20–25. This blueprint only defines the **handoff trigger and the data to capture** so the B2C motion feeds it cleanly.

---

## 8 — KPI DASHBOARD (weekly)

| Metric | Target trend |
|--------|--------------|
| New paid enrolments / week | Rising then plateauing at a profitable floor |
| Cumulative paid | Toward 5,000 by M6 |
| Blended CAC | Falling (₹500 → <₹300) |
| Blended CVR (visit → paid) | ≥2.5%, ideally rising |
| Source split (paid / organic / referral) | Referral share rising to ≥30% by M4 |
| Revenue vs marketing spend | Cash-positive throughout |
| Light activation (content accessed / started) | Tracked from M2 — feeds B2B credibility |
| College/district distribution | Logged from Day 1 — feeds B2B handoff |

---

## 9 — RISK REGISTER

| Risk | Impact | Mitigation |
|------|--------|------------|
| CVR below 2.5% | 5,000 slips to M7–M8 | Conversion is the first lever; fix closer before scaling spend |
| Paid fatigue / CAC creep at scale | Margin + pace | Creative refresh cadence; referral share; CAC circuit-breaker |
| Referral abuse / fake referrals | Wasted incentive | Pay only on *verified paid*; cap per ambassador; monitor `source` |
| Organic plateau | Over-reliance on paid | Cohort social-proof engine; ambassador content; channel test M3+ |
| Revenue extracted not reinvested | Flywheel stalls | Ring-fence a reinvestment % per month until M6 |
| B2C/B2B cannibalization re-emerges | Weakens college pitch | Value-ladder discipline (§7); per-college sequencing |
| Brand/claims drift at volume | Meta ban + credibility | Guardrails enforced on every asset (Sprint doc §5.7) |
| Payment-gateway transition friction | Drop-off during cutover | Run manual UPI + gateway in parallel; no hard cutover during a wave |
| Founder time creep | Distributor OS moat suffers | 8 hr/week cap; founder-light engine; batched assets |

---

## 10 — VISION / STRATEGY / TACTICS / NEXT STEPS

- **Vision:** A self-sustaining B2C engine that establishes MindFleet Academy as the recognised entry point to Governance-First AI education in Tamil Nadu — and a 5,000-strong credibility base that makes the B2B and government conversations near-unrefusable.
- **Strategy:** Treat the sprint as a seed; compound through reinvested revenue + a referral loop + cohort social proof; let B2B absorb demand from day 20–25 so B2C paid dependence declines as scale rises.
- **Tactics:** Proven-creative paid scaling, lookalikes + retargeting, revenue-funded ambassadors, cohort-as-content, CAC discipline with a circuit-breaker.
- **Immediate next steps (post-sprint):** (1) confirm sprint CVR/CPV against model; (2) build lookalike + retargeting structures at 500 conversions; (3) launch ambassador/referral loop in M2; (4) stand up the B2B handoff data capture from Day 1; (5) open the separate B2B/Edu OS strategy doc at day 20–25.

---

*End v1.0. This blueprint is contingent on the sprint validating its assumptions in Month 1 — update the model with real CAC/CVR after Day 15 before committing the ₹5L wave.*

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-08-21 | Superseded — priced/structured against a ₹2,000 self-paced offer and 60-day live-cohort format that were never the live offer; programme is self-paced under current commercial state. Retained as reusable GTM raw material (funnel math, channel architecture, hook system), not as active plan. | Chief Product Architect (AI) |
