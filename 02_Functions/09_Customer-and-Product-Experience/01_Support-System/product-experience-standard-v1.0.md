---
title: "Product Experience Standard"
type: standard
status: draft
version: v1.0
last_updated: 2026-12-26
review_cycle: 90d
review_owner: supportpod
last_reviewed: 2026-12-26
review_triggers: [release, institutional-enquiry, accessibility-complaint]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing: [supportpod, designpod, masterpod]
related:
  - "[[Customer-and-Product-Experience-Blueprint-v2.0]]"
  - "[[knowledge-and-self-service-standard-v1.0]]"
cadence: "tested per release; reviewed quarterly"
measure: "every release passes the accessibility and usability gate"
vault_path: "Quintuple-KB/02_Functions/09_Customer-and-Product-Experience/01_Support-System/product-experience-standard-v1.0.md"
tags: [cx, experience, accessibility, wcag, usability, standard]
---

# Product Experience Standard

**The bar the product must clear — not how it is designed.**

Design belongs to **03 Engineering (designpod)** since 26 December 2026: components, screens, interaction. What lives here is the standard that design is measured against, and the evidence a buyer is shown when they ask. Which they do — **accessibility is the fourth question on every college questionnaire.**

## Operating Card

| | |
|---|---|
| **Owner** | supportpod, with designpod in 03 |
| **Trigger** | Any release; any institutional enquiry; any accessibility complaint |
| **Inputs** | The release, the journey map, the accessibility checklist |
| **Output** | A pass or fail per release, and the published accessibility statement |
| **Cadence** | Tested per release; reviewed quarterly |
| **Measure** | Every release passes the accessibility and usability gate |

---

## 1. The learner journey — five stages

Every stage has one question it must answer, and a failure at any stage is a support problem before it is a design problem.

| Stage | The learner's question | Must be true |
|---|---|---|
| **Discovery** | *Is this for me?* | Price, duration, eligibility, outcome and refund position visible **before** payment |
| **Enrolment** | *Did that work?* | Payment confirmation in under a minute, with a receipt; access live immediately |
| **First module** | *Am I doing this right?* | The first lesson complete inside 15 minutes of first login; a visible next step |
| **Assessment** | *What happens now?* | Submission acknowledged; expected result date stated; rubric visible before submitting |
| **Completion** | *What did I get?* | Certificate issued on the day criteria are met; verifiable; shareable |

**1.1 The 15-minute test.** A learner who has not completed something meaningful within fifteen minutes of first login does not come back. This is the single most important number in the journey and it belongs to Academy, not to support — but support will see its consequences first.

**1.2 Every stage is measured by a question, not a plan.** Where a stage has no instrument, it has no standard.

## 2. Accessibility — WCAG 2.2 AA

**2.1 The commitment:** the learning platform meets **WCAG 2.2 Level AA**. Published as a statement, tested per release, and named in every institutional response.

| # | Requirement | How it is checked |
|---|---|---|
| 1 | Keyboard operable — everything reachable without a mouse | Manual pass per release |
| 2 | Visible focus indicator | Manual pass |
| 3 | 4.5:1 text contrast, 3:1 for large text and UI components | Token audit against the colour system |
| 4 | Text resizes to 200% without loss | Manual pass |
| 5 | Captions on every video; transcripts for audio | Content check before publish |
| 6 | No content that flashes more than three times a second | Design review |
| 7 | Form fields have labels, and errors are described in text | Manual pass |
| 8 | Meaningful link text — no "click here" | Content review |
| 9 | Page has a logical heading order and a language attribute | Automated check plus manual |
| 10 | Focus not obscured by sticky headers or overlays | Manual pass |
| 11 | Dragging is never the only way to do something | Manual pass |
| 12 | Authentication does not rely on a cognitive test alone | Manual pass |

**2.2 Automated tools catch about a third of this.** A green scanner is not compliance; it is the absence of the easy failures.

**2.3 Accessibility is a build requirement, not a remediation project.** A release that fails the gate ships only with the Founder's written acceptance and a dated fix.

## 3. Usability testing

| Element | Standard |
|---|---|
| **Who** | Five learners per round — enough to find most severe problems, few enough to be quick |
| **When** | Before any major release, and once a quarter at minimum |
| **How** | Thirty minutes, one task at a time, thinking aloud, no coaching |
| **Recruitment** | Real or prospective learners, including one who is not comfortable with technology |
| **Output** | Written findings, ranked by severity, with the three worst fixed before release |

**3.1 Test the task, not the product.** "Enrol and start the first lesson" is a test. "What do you think of the platform" is a conversation.

**3.2 Five people find most of what is wrong.** The marginal value of the sixth is small; the marginal value of never testing is total.

## 4. Content design

| Rule | Why |
|---|---|
| **Plain language, short sentences** | A learner reading in a second language is the design case, not the edge case |
| **Name the thing the same way everywhere** | One name per concept, across the site, the platform and Orbi |
| **Say what happened, then what to do next** | Errors explain and instruct; they never blame |
| **No jargon, no acronyms without expansion** | Including our own — QUINT, IaaGS and MindFleet are explained on first use |
| **Never promise an outcome** | Placement, salary, employment: out of bounds |
| **Numbers come from a register** | Price, duration and refund figures are cited, never typed from memory |

**4.1 Error messages are the product's most-read copy.** They are written deliberately, reviewed, and never left to a default string.

## 5. The evidence pack

What 09 can produce for an institutional questionnaire, today and later:

| Question asked | Answer source | State |
|---|---|---|
| Support SLA by severity | [[service-operations-model-v1.0]] | Written, untested |
| Incident handling and who to call | [[incident-and-rca-runbook-v1.0]] | Written, untested |
| Where student data sits, who sees it | 08 Legal and Governance | Answered |
| Accessibility standard | This document, §2 | **Answered** |
| Failure and refund path | 08 policy, 06 terms | Answered |
| References | Not available | **Until first cohort completes** |

**5.1 The gap that remains is evidence, not documentation.** Everything is now written. Nothing has been tested with a real cohort, and the honest answer to a procurement team is "these are our standards; our first cohort completes in [month]; here is the test plan."

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-26 | Created. Five-stage journey, twelve WCAG 2.2 AA requirements with the check for each, five-person usability cadence, content rules, and the evidence pack. |
