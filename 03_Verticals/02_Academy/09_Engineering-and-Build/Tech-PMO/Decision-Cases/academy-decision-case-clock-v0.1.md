---
title: "Academy Decision Case — Calendar, clock evidence and exact cutoff"
version: "0.1"
status: draft
---

# Calendar, clock evidence and exact cutoff

> **Current decision update:** D-603 selects India business calendar and programme access before expiry. This preparation case is historical for those choices; evidence/precision remain open. [[academy-programme-calendar-boundary-decision-v1.0|Decision]].

**Decision-preparation draft, not a decision or implementation authority.** The stated recommendation is for review, not an approved default. Controlled sources and later amendments prevail. Examples are synthetic and unexecuted; dates, amounts and actors are illustrative. Business choices need the authorised decision-maker, and privacy/legal matters require appropriate qualified input. No package, provider, development, product test or release is authorised.

## Binding rules and question
[[academy-calculation-ag-start-v0.1|AG start]], [[academy-calculation-fde-fqp-start-v0.1|FDE/FQP start]], [[academy-calculation-annual-v0.1|annual anniversary]] and [[academy-calculation-invitation-v0.1|invitation expiry]] preserve the approved anchors. The invitation is strictly before issue/queue + 168 elapsed hours; a programme year is the next calendar anniversary, with 29 February → 28 February in a non-leap following year. Programme timezone, timestamp precision and exact expiry inclusion remain open; invitation rules must not be imported automatically.

**Proposed decision:** for programme anniversary calculations use India Standard Time (`Asia/Kolkata`) as business calendar, record canonical UTC instants and the applied zone/rule version, and treat access as valid strictly before the resulting expiry instant. Use sufficient stored precision and one trusted decision instant for a single state transition, with exact database precision chosen technically. Require independently verifiable source-time evidence; callback time alone is not purchase time. This is a recommendation only and must be reconciled with any existing terms, non-India users and legal requirements.

| Alternative | Benefit | Risk / consequence |
|---|---|---|
| India business calendar, exclusive expiry (recommended for review) | One stable business calendar; an instant at the cutoff has one outcome. | Must disclose/translate clearly for users elsewhere; may differ from a user's local calendar. |
| User or organisation calendar, exclusive expiry | Follows the relevant local calendar. | Calendar changes and daylight-saving ambiguities increase complexity; zone must be frozen at start. |
| Inclusive expiry | May be perceived as more generous at the boundary. | Must define precision and inclusive meaning; greater race risk if systems differ. |

**Cases:** an instant at programme expiry and one immediately before; 29-February start; verified purchase known late; two callbacks with conflicting purchase instants; deliberate start replay. Approved invitation semantics stay unchanged. If evidence conflicts or the calendar is undecided, hold the affected determination for authorised review without changing the underlying approved anchor.

**Decision owner/dependencies:** Founder for business meaning and affected terms, finance/technical input for evidence and clock precision, qualified advice where needed. Affects DT-07/08/11 and terms/communications; no timestamp authority or duration change has been decided.
