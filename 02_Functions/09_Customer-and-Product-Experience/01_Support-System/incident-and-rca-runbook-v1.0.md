---
title: "Incident and RCA Runbook"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [first-sev1, incident, launch]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, masterpod]
related:
  - "[[service-operations-model-v1.0]]"
  - "[[metrics-instrument-v1.0]]"
cadence: "reviewed after every Sev1 or Sev2"
measure: "RCA published within 5 days of any Sev1"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/incident-and-rca-runbook-v1.0.md"
tags: [cx, support, incident, rca, standard]
---

# Incident and RCA Runbook

**What happens when things break at scale.** A college will ask for this during procurement — not because it expects failure, but because a supplier without an incident process is a supplier whose first incident will be improvised.

---

## Operating Card

| | |
|---|---|
| **Owner** | supportpod, with the Founder |
| **Trigger** | A Sev1, Sev2 or Sev3 is declared |
| **Inputs** | The alert or the complaint, who is affected, how badly |
| **Output** | Customer comms inside 30 minutes; a one-page RCA with three actions |
| **Cadence** | On event; reviewed after every Sev1 or Sev2 |
| **Measure** | RCA published within 5 days of any Sev1 |

## 1. What counts as an incident

| Sev | Definition | Example |
|---|---|---|
| **Sev1** | Many learners cannot use the product, or personal data is exposed, or money is taken without delivery | Platform down during a cohort; a payment captured with no access; a data exposure |
| **Sev2** | A significant subset is blocked, or a core journey is broken | Certificates not issuing; an assessment not submitting |
| **Sev3** | Degraded but workable | Slow pages; a single feature failing for some users |

**1.1 The test:** would a customer describe this as "the platform is broken"? If yes, it is at least Sev2, whatever the internal view.

## 2. The first thirty minutes

| Minute | Action | Owner |
|---|---|---|
| 0–5 | **Confirm and declare.** State the Sev in the support channel. No diagnosis yet | Whoever notices |
| 5–10 | **Tell the customers affected**, in plain language, with the next update time | supportpod |
| 10–20 | **Mitigate before fixing.** Restore access, pause a job, roll back a release — stop the bleeding first | Engineering |
| 20–30 | **Name an incident owner and a comms owner**, and put a clock on the next update (30 minutes while active) | Founder |

**2.1 Communicate before you understand.** The most common failure is silence while diagnosing. A customer who knows something is broken and when they will hear next does not call their account manager.

**2.2 Never estimate a fix time you have not confirmed.** Say what you know, and when you will next speak.

## 3. Communication

| Channel | What goes there |
|---|---|
| **Status page** | Sev1 and Sev2, with timestamps and updates every 30 minutes while active |
| **Affected customers, directly** | Email to the affected cohort or coordinator, plain language, no jargon |
| **Institutional contact** | A named person calls or writes to the coordinator for Sev1 — a college's principal should not learn about it from a student |
| **Internally** | One channel, one thread per incident |

**3.1 Template, not improvisation.** Three short templates — investigating, identified and mitigating, resolved — because writing from scratch during an incident produces either panic or silence.

## 4. Resolution and closure

An incident closes when the service is restored **and** the affected customers have been told. Then:

1. The affected customers are told what happened, in one paragraph, without blame-shifting.
2. Anyone who lost money or data is contacted individually by a human.
3. The RCA is scheduled — **within 5 days for Sev1**, 10 for Sev2.

## 5. The RCA

**Blameless, and short.** One page:

| Section | Content |
|---|---|
| **What happened** | Timeline, in facts and timestamps |
| **Impact** | Who was affected, for how long, and what it cost them |
| **Cause** | The technical cause *and* the process cause — the second is the one that recurs |
| **What we did** | Mitigation and resolution |
| **What we will change** | Three actions maximum, each with an owner and a date |
| **What we will tell customers** | The published version |

**5.1 Three actions, not thirteen.** An RCA with a long list changes nothing. The test: if only one action can be completed this month, which one prevents the recurrence?

**5.2 Blameless means about the system, not the person.** The question is "what made this easy to do", never "who did it". A runbook that names people gets followed less next time.

**5.3 Published where it matters.** A Sev1 affecting a college gets its RCA summary shared with that college. That is what turns an incident into evidence of competence.

## 6. On-call

| Period | Who | Expectation |
|---|---|---|
| **Cohort weeks, assessment windows, releases** | A named person, published internally | Reachable within 1 hour |
| **Outside those** | The Founder, with Orbi fronting | Best effort, stated honestly in the SLA |

**6.1 One number.** "Who do I call" must have exactly one answer at any moment, and everyone must know it.

## 7. After-action review

After any Sev1, one question for the function, not the incident: **did the customer find out before or after they noticed?** Before is a good system. After is a support function that is being used as a complaint desk.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Three severities, the first thirty minutes, three comms templates, a one-page blameless RCA with three actions, and the before-or-after test. |
