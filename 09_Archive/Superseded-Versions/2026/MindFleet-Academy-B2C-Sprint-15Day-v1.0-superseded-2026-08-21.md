---
title: MindFleet Academy — B2C Acquisition Sprint (15 Days)
version: v1.1
status: superseded
superseded_by: "[[Academy-B2C-Commercial-State-v0.1]]"
owner: Anand Ganesan (Founder & MD, Quintuple Technology Private Limited)
education_lead: Sharmila
audience: Content team, Paid-ads operators, Founder, William A
date: 2026-05-30
horizon: Days 1–15 (sprint) — feeds the 6-month blueprint
goal: 500 paid Foundations enrolments in 15 days
related:
  - MindFleet-Academy-B2C-Blueprint-6Month-v1.0-superseded-2026-08-21.md
  - MindFleet-Academy-Website-Build-Scope-v1_0.md
---

# MindFleet Academy — B2C Acquisition Sprint (15 Days)

> Single execution reference for the 15-day sprint. The team should be able to run this without the founder in the loop after the Day-0 gate clears. Everything in here serves one number: **500 paid Foundations enrolments in 15 days**, produced as a category-credibility billboard for the B2B motion that begins at day 20–25.

---

## 0 — WHAT THIS IS

- **In scope:** B2C only. Paid student enrolments into **AI Governance Foundations (₹2,000, self-paced)**. Tamil/Tanglish-led social acquisition driving traffic into a verified checkout.
- **Out of scope (this window):** College pitches, Edu OS, B2B pricing, Practitioner upsell campaigns. B2B begins day 20–25 as a separate workstream.
- **The strategic point of the number:** B2C is the *appetite* that opens the B2B door. A Tier-2/3 college with 3,000–3,500 students cannot ignore a market that paid for governance education in 15 days. The number is leverage, not the business.

---

## 1 — OBJECTIVE & FUNNEL MATH

### 1.1 Target
**Floor: 500 paid / 15 days.** Stretch: 700+. Read 600 as a clean success.

### 1.2 The funnel (planning assumptions — validate against live data by Day 5)

| Stage | Metric | Planning value |
|-------|--------|----------------|
| Cost per website visit (Meta, TN, 18–24) | CPV | ₹12–20 (plan ₹15; aim to drive ₹8–15 with strong Reels) |
| Website visit → checkout start | — | 8–15% |
| Visit → paid (blended, with agent + urgency + social proof) | CVR | **2.5–4%** |
| Visits required for 500 paid @ 3% | — | ~16,700 |

**Source split for 500 paid:** ~70% paid traffic (~350), ~30% organic + WhatsApp + referral seed (~150). Do not rely on paid alone — organic Reels and the WhatsApp social-proof loop lower blended CAC.

### 1.3 Budget pacing — a decision to record
₹2.5L is the entry envelope (covers ~30–45 days). To land **500 paid inside 15 days**, paid spend concentrates into the sprint window:

- Hitting 500 paid mostly-from-paid implies **~₹1.75–2.1L of the ₹2.5L spent inside the 15 days** (₹15 CPV, 3% CVR). That consumes most of the envelope faster than 30–45 days.
- **Recommendation: front-load.** The sprint number is the priority; sprint revenue (500 × ₹2,000 = ₹10L gross) refuels the motion and the ₹5L wave starts sooner. Alternative: pace ₹2.5L across 30–45 days and accept 500 lands nearer day 25–30 than day 15.
- **[CONFIRM]** front-load (500-in-15) vs. spread (500-by-day-30). Default in this plan: **front-load**.

### 1.4 The dominant lever
At a hard visit-budget cap, you cannot buy your way to the number — **on-site conversion is the controllable variable.** Moving CVR 2.5% → 4% adds ~250 enrolments at zero extra ad spend. Treat the checkout, the AI agent, social proof, and founding-batch urgency as the highest-ROI work in the sprint.

---

## 2 — DAY-0 GATE (must clear before paid traffic flows)

Paid traffic into a broken or non-compliant closer burns the budget and the window. Cold traffic does not return. Clear all before turning on spend:

| # | Item | Owner | Status |
|---|------|-------|--------|
| G1 | `/checkout` live, manual UPI works end-to-end, writes one row, returns ref ID | Eng | [ ] |
| G2 | Privacy / Terms / Refund reachable from the **academy checkout footer** (not only quintt.co.in) | Eng/Legal | [ ] (1–2 day fix) |
| G3 | Foundations-specific consent + enrolment terms at checkout | Legal | [ ] |
| G4 | **Meta Pixel + UTM tagging + attribution sheet/dashboard** live — without this the optimization loop is blind | Ads lead | [ ] |
| G5 | Academy-owned handles created & branded: Instagram, Facebook, WhatsApp Channel + Community (separate from Quintuple corporate) | Content lead | [ ] |
| G6 | Founding-batch cutoff date set and shown on `/enrol` | Founder/Eng | [ ] |
| G7 | 18+ gate on checkout (default); guardian path only if minors later admitted | Eng/Legal | [ ] |

---

## 3 — OFFER & URGENCY

Self-paced products have no natural deadline — which kills urgency and conversion. Engineer it **without touching the ₹2,000 price**:

- **Founding Batch.** "Founding Batch — first cohort of MindFleet Academy. Closes [DATE]." Public countdown.
- **Founding-batch bonuses (revenue-cost-zero):** named Founding Member status on certificate, priority consideration for the Builder Cohort selection, access to a closed founding-batch WhatsApp group with the team.
- **Honest scarcity only.** No fake "2 seats left" on a self-paced product. The cutoff date is the scarcity; it is real because the batch designation is real.
- **Anchor, don't discount.** On `/enrol`, keep the market-context line: IIT-branded AI programmes ~₹2,00,000; bootcamps ₹35,000–₹80,000; AIGP exam alone ₹60,000–₹74,000; **Foundations ₹2,000.** Price is the closer, not the hook.

---

## 4 — CHANNEL ARCHITECTURE

| Channel | Role in funnel | Cadence | Owner |
|---------|----------------|---------|-------|
| **Instagram (Academy)** | Primary discovery — Reels | 1–2 hero Reels/day + 8–15 Stories/day | Content + Editor |
| **Facebook (Academy)** | Mirror Insta; older/parent reach; paid delivery | Mirror Reels + boosted | Ads |
| **WhatsApp Channel** | Broadcast — announcements, countdown, social proof | 1–2/day | Community Mgr |
| **WhatsApp Community/Groups** | Nurture + conversion + peer FOMO | Continuous | Community Mgr + William |
| **Quintuple LinkedIn (corporate)** | B2B/investor — *not* student sales | 5–6 posts across sprint | Founder/Marketing |
| **X (corporate)** | Light repurpose | As convenient | Marketing |

**Rules:**
- **Reels carry reach.** From a new account, static posts reach almost nobody; Reels are the only format with organic distribution beyond followers. Feed stays quality-capped (1–2 Reels/day) so the algorithm doesn't read the account as low-retention.
- **Stories carry volume.** Your "100+ posts" instinct lives here — Stories don't cost feed reach and are the best driver of website link-taps. Use link stickers on every Story block.
- **WhatsApp converts, it does not acquire.** Push discovery into Insta/FB; convert and create FOMO inside WhatsApp.
- **Corporate channels stay clean.** No "Enrol ₹2,000" creative on Quintuple LinkedIn/X — it dilutes the Layer A platform narrative during the raise. Corporate *amplifies Academy as a traction story*, not as a sales channel.

---

## 5 — CONTENT ENGINE

### 5.1 Audience truth
TN Tier-2/3 college students. Final-years: job anxiety ("I learned Python/ML and still can't get hired"). Juniors: future anxiety ("AI will take my job / I'll be left behind"). Parents are frequent co-deciders on a ₹2,000 spend. Two registers needed: **aspiration/FOMO for the student**, **trust/credibility for the parent's glance**.

### 5.2 Language rule
Tamil/Tanglish carrier language; **English for technical and career nouns** (AI governance, risk, audit log, model, placement, portfolio). Code-mix: Tamil emotion + English keywords. *All Tanglish below is directional — the Tamil copywriter nativises the colloquial flow before shoot.*

### 5.3 The hook system (first 3 seconds decide reach)
Every Reel opens on one of these patterns:
1. **Contrarian:** "Python kaththukita AI job kidaikum-nu nenacha? Thappu." (You think learning Python gets you an AI job? Wrong.)
2. **Stakes:** "Adutha 5 varushathla, AI use panna theriyaravanga vela poduvanga. AI-ya govern panna theriyaravanga vela kudupanga." (In 5 years, people who can *use* AI get jobs; people who can *govern* AI give jobs.)
3. **Reveal:** "Idhu oru real AI system, real business-a run pannudhu. Most students idha vாழ்நாள்ல paaka maatanga. Nee paape." (This is a real AI system running a real business. Most students never see one. You will.)
4. **Proof/relatability:** "SIASC final-year student → ippo oru live AI system build pannran. Epdi-nu sollren." (SIASC final-year → now building a live AI system. Here's how.)
5. **Number/anchor:** "IIT AI program ₹2 lakh. AIGP exam ₹70k. MindFleet Foundations? ₹2,000."

### 5.4 Format library (the repeatable content types)

| # | Format | Job | Face | Reuse |
|---|--------|-----|------|-------|
| F1 | **Founder Hook** ("why join now") | Authority + urgency | AG | 1 shoot → 6–10 clips |
| F2 | **The Gap** (problem education) | Create the pain | Employee/faceless | Series |
| F3 | **William Story** | Relatability (student→engineer) | William | 1 shoot → 5–8 clips |
| F4 | **Live System Reveal** | Differentiation (real governed system) | Voiceover + screen | High |
| F5 | **Curriculum Teaser** | Show value (Risk Periodic Table, 8 Pillars) | Graphic + VO | High |
| F6 | **Testimonial** | Social proof | The 5 enrolees | As captured |
| F7 | **Myth-bust / Value** | Saves & shares ("what actually gets you hired") | Employee | Series |
| F8 | **Anchor/Comparison** | Justify price | Graphic + VO | Med |
| F9 | **FOMO / Countdown** | Convert | Stories-primary | Daily |
| F10 | **Behind-the-scenes** | Trust ("real company, real engineers") | Team | Continuous |

### 5.5 Founder shoot — extract maximum from 2–3 hours
Your time is the scarcest input. **One batched 2–3 hour shoot must yield 20–40 micro-clips.** Script it as discrete 30–60s answers, not one long speech. Shot list:

- **Welcome (1):** "I'm Anand. I run an AI company with a live system in production. I built this Academy to teach what colleges don't — the governance underneath AI." (90s)
- **The hook speech (1, 3–5 min) → cut into 6 clips:** why now, why governance, why a live system matters, why ₹2,000, why the founding batch, the one-line close.
- **Rapid-fire (15–20 × 30–45s):** one question each — "Python pora-ah?" / "AI vela edhuku govern theriyanum?" / "Free YouTube irukku, edhuku ₹2,000?" / "Idhu certificate-ku mattuma?" / "Naan arts student, enaku idhu vேndaam-ah?" Each answer = one clip.

### 5.6 Ready-to-shoot scripts (seed set — team multiplies using F1–F10)

**F1 — Founder Hook (master):**
> [Open, direct to camera] "Ungaluku oru honest truth solren. College la Python, ML, prompt engineering kaththukuduppanga. Aana neenga industry-ku poradhuku, andha company kekura kelvi — *can you build AI that is governed, auditable, risk-aware?* Adhuku answer illana, vela illa.
> Naan oru AI company run pannren. Engaluku oru live system production la odudhu. Adha vechu thaan idha kaththukudukren — *not theory, from a system we actually run.*
> Foundations ₹2,000. Founding batch [DATE] mudiyudhu. Link in bio. Idhu start panna right time — *now.*"

**F2 — The Gap (problem):**
> "AI-ya *use* panradhu — adhu ellarukum theriyum. AI-ya *govern* panradhu — adhu thaan ₹40,000 job. Audit log paathirukeengala? Governance gate? Data lineage? Model risk register? College la ivaye sollelai. Idha thaan MindFleet Academy kaththukudukudhu."

**F3 — William Story:**
> "Naan SIASC la BCA final year. Ippo Quintuple la engineer — oru live AI system la code pannittu irukken, every week production-ku ship pannittu. College la naan idha kaththukala. Inga thaan kaththuken. Same opportunity ungaluku — Foundations la start pannunga."

**F4 — Live System Reveal (screen + VO):**
> [Sanitised dashboard / governance approval flow on screen] "Idhu oru real Governance-First AI system — real business operations-a govern pannudhu, every day. Draft → Approve → Execute → Monitor → Audit. Most students oru real system-a vாழ்நாள்ல paaka maatanga. Foundations la, neenga ithை inside-irundhu paape."

**F7 — Myth-bust (value, saves/shares):**
> "3 myths AI careers பத்தி: 1) Coding theriஞ்சா podhum — illa, governance theriyanum. 2) AI vela ellam tech-ku mattum — illa, commerce, arts, ellathukum. 3) Expensive course thaan worth — illa, ₹2,000 la live system access kidaikum. Save this."

**F6 — Testimonial frame (for the 5):**
> Prompt each enrolee on camera/voice note: "Why did you join? One thing you didn't expect? Would you tell a friend?" Cut to 20–30s. Caption: real name + college + course.

### 5.7 Content guardrails — NON-NEGOTIABLE (protects brand + ad accounts)
- **Claims precision:** **one live production deployment.** Never "across Tamil Nadu," never invented metrics, never a second tenant claim. Defensible beats impressive — and Meta bans inflated education claims (account-ban risk).
- **Banned words/claims:** "the only," "no other programme," "10x," "100%," "guaranteed job/placement," "revolutionary," "cutting-edge," absolute "every."
- **No earnings/placement guarantees.** Talk about employability and skills, never promised salaries or jobs (Meta + consumer-law exposure).
- **18+ framing** in targeting and casting (default).
- Founder time on Academy stays inside the **8 hrs/week** cap post-shoot; the engine must run founder-light after the batch shoot.

---

## 6 — THE CONVERSION PATH (closer)

```
Reel (discovery) → profile / link sticker → /enrol → /checkout
   → AI agent assist (FAQ + guided enrolment) → UPI pay + UTR + screenshot
   → /confirmation (ref ID) → WhatsApp founding-batch group (immediate belonging)
   → finance verifies → access provisioned (LMS) + confirmation email
```

- **AI agent = enhancement, never blocker.** Site must convert without it. v1 = **bounded FAQ + guided-enrolment assistant** on an approved knowledge base — *not* a free-form sales agent (claims risk). Voice layer = later phase.
- **Reduce checkout friction:** clear amount, clear UPI step, masked UTR echo, fast manual-verification SLA stated ("usually within X business hours"). Friction here is where paid traffic dies.
- **WhatsApp on confirmation:** auto-route every confirmed enrolee into the founding-batch group — converts a transaction into belonging and seeds testimonials + referrals.

---

## 7 — PAID CAMPAIGN STRUCTURE (4–5 ads operators)

### 7.1 Phase logic
1. **Days 1–4 — Test (small spend, ~₹400–600/day).** 6–10 Reel creatives × 2–3 ad sets (interest/geo/age). Objective: cheap engagement/video-views + traffic to find winners. Identify low-CPV, high-hold creatives.
2. **Days 5–11 — Scale winners.** Kill losers, pour budget into top 2–3 creatives. Switch to Traffic (landing-page views); start a Conversions campaign once Pixel logs ~50 enrolments.
3. **Days 12–15 — Closing push + retarget.** Retarget visitors who didn't enrol with founding-batch-closing creative; raise frequency on the cutoff.

### 7.2 Targeting (initial — no pixel data yet)
- **Geo:** Tamil Nadu, weighted to Tier-2/3 college towns (incl. Tiruvannamalai, your pipeline districts — free incidental density).
- **Age:** 18–24 primary; 18–30 for final-year/working-student edge.
- **Interests:** higher education, technology, AI/ML, programming, competitive exams, job-search; layer college/education page interests.
- **Languages:** Tamil + English.
- Once ~500 site conversions exist → build **lookalikes** + retarget pools (carries into the 6-month blueprint).

### 7.3 Kill / scale rules (operators apply daily)
- **Kill** an ad set if CPV > ₹25 after ₹1,500 spend, or zero enrolment after ₹3,000 spend.
- **Scale** a winner +20–30%/day (avoid learning-phase reset from big jumps).
- **Creative fatigue:** if CPV rises >30% over 48h on a winner, refresh the hook/thumbnail.
- **Daily cap discipline:** front-loaded pacing toward ~₹1.75–2.1L across the 15 days; protect a retargeting reserve for days 12–15.

---

## 8 — DAILY PRODUCTION SYSTEM

### 8.1 Weekly content matrix (so the team never reinvents)
| Day | Hero Reel theme | Stories focus | WhatsApp |
|-----|------------------|---------------|----------|
| Mon | F1 Founder authority | Behind-scenes + poll | Week kickoff + count |
| Tue | F2 The Gap | Myth-bust micro + link | Value drop |
| Wed | F3 William / student story | Q&A box + link | Testimonial |
| Thu | F4/F5 Live system / curriculum | Screen teaser + link | "What you'll learn" |
| Fri | F6 Testimonial | Social proof ("X joined") | Founding-batch nudge |
| Sat | F8 Anchor/comparison | Price anchor + countdown | Weekend CTA |
| Sun | F9 FOMO / countdown | Recap + cutoff countdown | Weekly social-proof recap |

### 8.2 Daily output (per platform)
- 1–2 hero Reels (Insta → mirror FB).
- 8–15 Stories (link sticker on most; countdown sticker daily).
- 1–2 WhatsApp Channel broadcasts.
- Continuous Community engagement (Q&A, testimonials, peer prompts).
- Ads: daily check + kill/scale per §7.3.

### 8.3 Production discipline
- Batch-shoot founder + William once; batch-shoot employee formats weekly.
- Maintain a **creative bank** (20–30 ready clips) so daily posting never stalls.
- Manus AI: route to repurposing, caption variants, Stories volume, research — **not** hero creative. Throughput tool, not strategy.

---

## 9 — ROLES & OWNERSHIP (RACI)

| Function | Owner | Backup |
|----------|-------|--------|
| Sprint accountability (the number) | Education Lead (Sharmila) | Founder |
| Content strategy + scripts adaptation | Content Lead | — |
| Reel editing / design | Editor/Designer | Content team |
| Tamil/Tanglish copy nativisation | Tamil copywriter | Content Lead |
| Paid campaigns (setup/optimise) | Ads Lead + 3–4 operators | — |
| WhatsApp Community + testimonials | Community Mgr | William |
| On-camera founder assets | Founder (2–3 hrs, batched) | — |
| Student-relatability content | William | — |
| Payment verification SLA | Finance/Ops | Community Mgr |
| Daily metrics + optimization loop | Ads Lead | Education Lead |

---

## 10 — OPTIMIZATION LOOP

### 10.1 Daily standup (15 min)
Numbers reviewed: spend, CPV, visits, checkout starts, **paid enrolments**, top/bottom creatives, kill/scale actions, WhatsApp community growth. One owner logs to the attribution sheet.

### 10.2 Mid-sprint gate (Day 5 and Day 10)
- **Day 5:** Is blended CVR ≥2.5% and CPV ≤₹20? If no → the problem is the *closer* (checkout friction, weak landing copy, agent) before it's the *creative*. Fix conversion first.
- **Day 10:** On pace for 500? Project from run-rate. If behind, the levers in priority order: (1) conversion fix, (2) scale proven creative, (3) WhatsApp/referral push, (4) extend cutoff 2–3 days (last resort — protects integrity of the founding batch).

### 10.3 What "done" means
500+ **paid** (not registered, not free). A paid number is a real market signal; a free number is noise and breaks under B2B scrutiny.

---

## 11 — RISK REGISTER

| Risk | Impact | Mitigation |
|------|--------|------------|
| Closer not ready (G1–G3) at traffic-on | Burned budget + window | Day-0 gate is hard; no spend until cleared |
| Pixel/attribution missing (G4) | Blind optimization | Gate item; verify Day 0 |
| Hype creep in team content | Brand + Meta ban | §5.7 guardrails enforced on every post |
| Meta ad-account flag (education/financial claims) | Engine offline | No guarantees; precise claims; warm-up spend |
| Manual-UPI drop-off | Lost paid intent | Low-friction checkout; fast verify SLA; gateway upgrade in parallel |
| CPV creep / creative fatigue | CAC up | Kill/scale rules; refresh hooks; creative bank |
| Founder time overrun | Distributor OS moat suffers | Single batched shoot; founder-light engine; 8 hr/week cap |
| Low CVR | Miss 500 | Conversion is the first lever, not reach |
| Free-number temptation | Hollow billboard | Paid-only discipline; integrity > vanity count |

---

## 12 — VISION / STRATEGY / TACTICS / NEXT STEPS

- **Vision:** MindFleet Academy visibly owns Governance-First AI education for students — present everywhere students decide.
- **Strategy:** Buy a category-credibility billboard (≥500 *paid* in 15 days) that flips the college conversation from "partner or not" to "the market already wants this."
- **Tactics:** Paid-led, Tanglish, Reels-front + Stories-volume, founding-batch urgency, AI-agent-assisted checkout, WhatsApp social-proof loop.
- **Immediate next steps:** (1) clear Day-0 gate; (2) confirm budget pacing (front-load vs spread); (3) batch the founder + William shoots; (4) build the 20–30 clip creative bank; (5) turn on test spend Day 1.

---

*End v1.0. Clear the Day-0 gate and [CONFIRM] the pacing decision, then this is the locked sprint reference.*

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-08-21 | Superseded — priced/structured against a ₹2,000 self-paced offer and 60-day live-cohort format that were never the live offer; programme is self-paced under current commercial state. Retained as reusable GTM raw material (funnel math, channel architecture, hook system), not as active plan. | Chief Product Architect (AI) |
