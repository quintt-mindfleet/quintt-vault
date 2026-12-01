---
title: "Academy Source-to-Design Trace T02-03 — Organisation owner transfer"
version: "0.1"
status: draft
---

# T02-03 — Organisation owner transfer

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §4.3 organisation administration]]. **Existing design evidence:** [[academy-build-organisation-invitation-transitions-v0.1|Organisation lifecycle design]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`TransferOwner` checks current verified owner, requested organisation and verified recipient acceptance, then records ownership change and attributable audit evidence. Delegated organisation access is not itself a transfer.

## Permission and data boundary
Owner-only authority is scoped to the organisation; an Organisation Admin or Coordinator cannot self-transfer ownership. Platform assistance requires its own separate authority and controlled support process.

## Failure and recovery design
If owner or recipient proof is absent, retain the current owner and route through the authorised recovery process. An unavailable owner requires Quintuple verification before a replacement decision, not an automatic takeover.

## Verification example — unexecuted
Organisation Admin tries to make themselves owner without owner transfer and recipient acceptance: unchanged ownership.

## Remaining dependencies
Owner verification and unavailable-owner recovery procedure, notice and evidence retention remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
