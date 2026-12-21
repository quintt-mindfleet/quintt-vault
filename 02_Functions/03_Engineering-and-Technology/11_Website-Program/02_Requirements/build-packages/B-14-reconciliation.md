# B-14 · Cross-page reconciliation

**Status:** issued as one inline work order.
**Why:** each page closed in isolation and left a statement that another page has since made untrue. No deployment fixes these; they are content defects with engineering consequences.

---

## The five contradictions

| # | Where | What it says | Why it's now false |
|---|---|---|---|
| 1 | Studio §9 | MindFleet has no product page | `/mindfleet` exists and serves 200 |
| 2 | Security §11 | "Ask Kaniyan — it answers…" | Launcher is an unmounted stub; asking does nothing |
| 3 | Security §11 | Launch-gate testing completes "before Academy ships" | Home calls Academy live |
| 4 | Security §6 | "could be required" | Approved live copy is "may be required"; it was changed to satisfy a ban aimed at hedging the never-trained claim |
| 5 | Footer | MindFleet named, not linked | D-NAME-06 placement is footer + home `#method` pinch; the footer is the chrome's only route in |

---

## Fixes — exact copy

**1 · Studio §9.** Replace only the clause asserting there is no product page; leave the rest of the section untouched.

> MindFleet now has a page of its own — `/mindfleet` — describing what it becomes. It is not a product you can buy today.

**2 · Security §11.** Until the launcher answers from the five published claims and hands off to a human:

> If your question isn't answered here, ask us directly — we'd rather answer it than have you guess.

CTA unchanged: `/contact?cta=security_closing_discuss`.

**3 · Security §11.**

> Launch-gate testing completes as part of Academy's launch gate, and we will not claim a pass before it happens.

True whether or not Academy has shipped, which is why it replaces the ship-order claim rather than asserting one.

**4 · Security §6.** Restore the live string verbatim — **"may be required"**. The word ban was aimed at hedging the never-trained claim, not at the English word "may".

**5 · Security §9.** The operate → review → improve loop must be scroll-driven and reverse. A self-running loop is a decoration that plays at the reader; the mandatory motion rule is bidirectional.

**6 · Chrome.** Footer MindFleet becomes a real link to `/mindfleet`. Home `#method` pinch confirmed to point at `/mindfleet`. MindFleet stays **out** of primary nav — that is D-NAME-06, not an oversight.

---

## Also in scope — Privacy Notice additions

The funnel created new facts the Privacy Notice does not yet carry:

1. Purposes: enquiry reply, and marketing only where separately consented
2. Processors: HubSpot, hosted outside India
3. Retention: 12 months from last contact
4. Withdrawal route
5. **Grievance officer — blocked on the Founder's name.** Do not invent a placeholder name; leave the gap and report it.

---

## Acceptance

| # | Row |
|---|---|
| 1 | Studio §9 contains no claim that MindFleet lacks a page |
| 2 | Security §11 contains no "ask Kaniyan" instruction, and one `/contact?cta=security_closing_discuss` CTA |
| 3 | Security §11 does not order testing against Academy's shipping, and does not contradict Home's "live" |
| 4 | "may be required" restored verbatim in Security §6; "could be required" absent |
| 5 | Security §9 treatment is scroll-driven and reverses |
| 6 | Footer MindFleet is an `<a href="/mindfleet">`; home pinch points to `/mindfleet`; MindFleet absent from primary nav |
| 7 | `/mindfleet` returns 200 from both entry points |
| 8 | Privacy Notice lists both purposes, HubSpot as processor outside India, 12-month retention, withdrawal route |
| 9 | No grievance officer named anywhere — the gap is reported, not filled |
| 10 | No other page copy changed; diff shows only the six fixes plus the Privacy Notice |
