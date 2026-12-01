---
title: "Academy Logical Record and Operation Contract — Removal determination and credit facts"
version: "0.1"
status: draft
---

# Removal determination and credit facts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Items:** BD-M06, BD-F01. Source: [[academy-logical-record-progress-credit-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Removal | learner, organisation, programme, authorised actor, removal event/time | Organisation/Entitlements; suspension is not removal. |
| Progress basis | learner/programme/version, qualifying completed units, numerator/denominator, weight version and evidence references | Learning supplies facts; Entitlements applies approved credit bands. |
| Determination | removal, basis version, threshold result and credit outcome | Entitlements; ≤20% full, >20–50% half, >50% none. |
| Credit fraction | origin/removal, programme, applicable expiry/rule, quantity/status, FQP pathway if applicable | Each origin and expiry stays distinct; the D-604 ([[academy-prestart-sponsored-credit-decision-v1.0]]) exception uses one year after removal in its specified scope, not a fictitious programme start. |
| Consumption | authorised request, each contributing fraction, target programme/pathway and outcome | Entitlements; guard concurrent consumption and preserve evidence of each contributor. |

## Operations and recovery

**Determine.** Bind a formal authorised removal to an exact weighted basis and applicable published weight version, calculating thresholds without rounding across the boundary. Record the standard eligible credit automatically when its prerequisites and applicable expiry are established; exception extensions require separate authority. For the specified eligible paid sponsored pre-start case, [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] grants full same-programme credit expiring one year after removal; precise calendar calculation remains open. Other unstarted cases require their applicable rules, not a fabricated expiry or automatic denial. Establish whether correction of the source changes already issued credit through controlled policy.

**Consume.** In one protected transaction verify current eligibility and availability of every fraction. Only combine same-programme halves while both valid; later-expiring unused half survives the earlier expiry. FQP also matches the same FQP and original faculty, assessor or combined pathway. Concurrent use cannot consume a fraction twice; [[academy-credit-redemption-boundary-decision-v1.0|D-605]] requires each credit to be valid strictly before its expiry at committed redemption. Reservation, value and payment combinations remain open. Unexecuted: exact bands, expired and later half, mismatch, simultaneous redemption and lost response.
