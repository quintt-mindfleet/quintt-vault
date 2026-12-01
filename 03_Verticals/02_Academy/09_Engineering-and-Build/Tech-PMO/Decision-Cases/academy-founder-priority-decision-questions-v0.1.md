---
title: "Academy — Priority Founder Decision Questions"
version: "0.1"
status: draft
---

# Priority Founder decision questions

> **Current decision update:** The Founder answered all four questions: [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]]. The option text below is preserved as the original decision prompt, not the current decision record.

Following [[academy-decision-cases-preparation-approval-v1.0|D-602]], this brief isolates four decisions needed to complete affected design. It does not record answers. Options are proposals; any answer must be recorded as a controlled decision and checked against contractual and legal requirements before implementation. Other unresolved questions remain open.

## 1. Programme calendar and expiry instant

A programme year already ends on the same calendar date and time in the following year, with a 29 February start ending on 28 February if the following year is not a leap year. The programme timezone and whether access is valid at the exact expiry instant remain open. The invitation's 168-hour rule is separate and unchanged.

**Proposed option:** calculate the anniversary using India Standard Time, show the corresponding local time where useful, and end access at the expiry instant (valid before, not at it). For example, a programme starting at 10:00 a.m. India time on 1 March 2027 ends at 10:00 a.m. India time on 1 March 2028. Other calendars or boundaries can be specified. See [[academy-decision-case-clock-v0.1|full case]].

## 2. Sponsored programme removed before its own start

The approved ordinary credit expires at the removed learner's original same-programme expiry. A paid sponsored FDE bundle or paid FQP programme that has never started has no such expiry. Suspension alone is not removal; no change is proposed for programmes that already started.

**Possible policy for Founder decision:** when formal removal occurs before the paid sponsored programme starts and no paid unit has been completed, issue a full credit for that same programme, expiring one year after removal. Apply the existing same-FQP and original faculty/assessor/combined pathway restriction to FQP. This would be a **new exception** to the original-expiry rule, not an existing approval. Actual paid offer, eligible circumstances, terms and qualified legal/finance input still need confirmation. Alternatives include measuring the year from the organisation's purchase or handling the case by individual human decision until a broader policy is agreed. See [[academy-decision-case-prestart-v0.1|full case]].

## 3. Using credits at their expiry

Two eligible half credits already combine only while both are valid; each retains its own expiry and the later one survives if the earlier unused half expires. Same-programme and FQP pathway restrictions are unchanged.

**Proposed option:** a credit is valid strictly before its own expiry, and a full credit or both contributing halves must be valid at the moment the redemption is committed. If a request is still pending when a half expires, it is not consumed and any still-valid other half remains. Do not reserve a credit during an uncertain external payment unless a separate reservation policy is approved. Alternatives can allow a clearly bounded reservation, or specify another cutoff. Valuation and financial terms remain undecided. See [[academy-decision-case-redemption-v0.1|full case]].

## 4. API repository

Two repositories are approved: Platform and Infra; the vault is separate. The logical Platform tree already includes `apps/api`. The separate-API-repository question is still open.

**Proposed option:** retain API inside the Platform repository initially, with modular boundaries and shared contracts; consider a separate repository only after a deliberate later decision. Alternatively choose a separate API repository, which changes the current two-repository direction and adds contract/release coordination. Neither option creates a repository now. See [[academy-decision-case-repositories-v0.1|full case]].

## After answers

Record each decision separately with the exact scope and Founder answer; reconcile controlled source documents and impacted contracts, terms, tests and Tech PMO. A provisional or deferred answer remains open. Do not construe preparation-batch approval as selecting these options. Development and product tests have not started.
