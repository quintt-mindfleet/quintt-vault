---
title: "Academy — Founder clock, credit and exception decisions"
version: "1.0"
status: locked
---

# Founder-approved clock, credit and exception decisions

## Decision and scope — D-549

The Founder approved the following business rules after the first critical-requirements discussion and clarified sponsored credit versus learner access. This amendment operates with [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]], [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] and [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]]. It supersedes conflicting earlier wording only at the stated scope. No technical mechanism, production access, test or release is approved.

| Topic | Approved rule | Preserved boundary / unresolved detail |
|---|---|---|
| Invitation acceptance boundary | An invitation is valid **before** its expiry instant; it is expired **at or after** that instant. Expiry remains 168 elapsed hours from Academy issue/queue. | Trusted issue and acceptance evidence, concurrency, timezone display, delivery status, support and exception procedures need design. Queueing does not prove delivery. |
| One-year programme calculation | The programme expiry instant is the same calendar date and time in the following year; a start on 29 February expires on 28 February in a non-leap following year. | The authoritative calendar/timezone representation and treatment of daylight changes, timestamp evidence and exact programme-expiry edge still need design; no one-year = 365-days shortcut is selected. D-541/D-546 anchors remain. |
| Direct AG purchase evidence | Use the actual purchase time supported by trustworthy payment evidence, not a later confirmation timestamp. Until the purchase time and payment are verified, report a truthful pending/review state; do not trust a browser success alone or request payment again solely for delayed activation. | Evidence types, provider and manual verification procedure, financial disputes and timestamp corrections remain to design. Verified payment and separate access/activation authority remain distinct. |
| Invitation delivery failure | Do not silently reset an existing invitation. An authorised representative may issue a **new** invitation with fresh availability, authority, payment, address and entitlement checks under existing cancellation/expiry and resend rules. | Failure does not imply delivery, cancellation or automatic extension; an early replacement needs a separately authorised cancellation/other applicable rule. Recovery and message details remain open. |
| Programme access and bundles | Each learner programme retains its separately anchored one-year period. Direct AG starts at purchase; sponsored AG at the learner’s invitation acceptance; FDE in either AG + FDE bundle begins on the eligible learner’s deliberate FDE start. | No single shared year from joining replaces the approved AG/FDE clocks. Free preview and independently retainable earned certificates remain subject to existing rules, not automatically erased. Complimentary and FQP validity are not newly decided here. |
| Exceptional access extension | On a special request, the Founder or Platform Super Admin may approve a programme-access extension case by case; no request is automatically approved. | Only this specific extension authority is selected; preserve traceable decision, reasons, applicable privacy and access checks. Duration, conditions, notice and technical mechanism remain open. It does not create an automatic renewal or an authority to issue discretionary credits. |
| Normal organisation removal credit | The approved progress thresholds remain: at or below 20% full programme credit; above 20% through 50% half; above 50% none. When the existing conditions are met, the eligible full/half credit is issued under the rules rather than requiring additional case-by-case approval. | Programme weights must be approved before sale; thresholds are not a cash refund. Suspension remains distinct from formal removal; programme-specific credits and existing eligibility conditions apply. Special credit requests outside normal rules require separately defined authority and policy. |
| Unused organisation credit expiry | An unused programme credit expires at the **removed learner's original expiry instant for that same programme**, not one year after the credit is issued. | This is distinct from a new learner's access and from an approved access extension. Handling different-expiry half credits, expiry/consumption race, credits calculated at/after the original expiry, correction or dispute and retrospective applicability require explicit policy. No automatic extension, monetary value or refund is implied. |

The Founder requested source-based **weight proposals for AG, FDE, AG FQP and FDE FQP**; that is authority to prepare drafts, not approval of the weights, a decision that existing AG/FDE removal-credit rules automatically apply to FQP, or a decision of FQP validity start. The Founder also requested a business-event communications requirements batch; its underlying messages, templates, delivery contract and channels remain draft pending separate review.

## Candidate examples — not executed

1. Invitation issue Monday 15:00 → expiry the following Monday 15:00; acceptance just before the instant is within time, at or after is expired, subject to trustworthy event and race handling.
2. A 29 February programme start uses 28 February of the following non-leap year at the same time under the selected annual rule; authoritative timezone and edge semantics remain to design.
3. A purchase occurs at 10:00 and trusted confirmation arrives later; use the actual purchase time if supported, without granting access from an unsupported client claim.
4. Email delivery fails: the existing issue clock is not reset; any new invitation follows the applicable cancellation/expiry and fresh-check rules.
5. Sponsored AG and FDE validity do not collapse into one clock. A special access extension is considered individually by Founder or Platform Super Admin; rejection is possible.
6. An eligible formal removal generates credit according to the approved programme-specific band; unused credit expires at that learner's original programme expiry. Treatment of combinations, late determination and disputes is not selected.

No candidate example is an executed test, legal conclusion, live communication or implementation.
