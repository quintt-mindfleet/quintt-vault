---
title: "Academy Logical Record and Operation Contract — Removal determination and credit facts"
version: "0.1"
status: draft
---

# Removal determination and credit facts

**Items:** BD-M06, BD-F01. Source: [[academy-logical-record-progress-credit-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Removal | learner, organisation, programme, authorised actor, removal event/time | Organisation/Entitlements; suspension is not removal. |
| Progress basis | learner/programme/version, qualifying completed units, numerator/denominator, weight version and evidence references | Learning supplies facts; Entitlements applies approved credit bands. |
| Determination | removal, basis version, threshold result and credit outcome | Entitlements; ≤20% full, >20–50% half, >50% none. |
| Credit fraction | origin/removal, programme, original same-programme expiry, quantity/status, FQP pathway if applicable | Each origin and expiry stays distinct; no expiry is invented for an unstarted programme. |
| Consumption | authorised request, each contributing fraction, target programme/pathway and outcome | Entitlements; guard concurrent consumption and preserve evidence of each contributor. |

## Operations and recovery

**Determine.** Bind a formal authorised removal to an exact weighted basis and applicable published weight version, calculating thresholds without rounding across the boundary. Record the standard eligible credit automatically when its prerequisites and applicable expiry are established; exception extensions require separate authority. A not-started programme with no known original expiry stays for policy resolution rather than fabricated expiry or automatic denial. Establish whether correction of the source changes already issued credit through controlled policy.

**Consume.** In one protected transaction verify current eligibility and availability of every fraction. Only combine same-programme halves while both valid; later-expiring unused half survives the earlier expiry. FQP also matches the same FQP and original faculty, assessor or combined pathway. Concurrent use cannot consume a fraction twice; expiry-at-commit boundary and value/payment combinations require decision rather than a made-up rule. Unexecuted: exact bands, expired and later half, mismatch, simultaneous redemption and lost response.
