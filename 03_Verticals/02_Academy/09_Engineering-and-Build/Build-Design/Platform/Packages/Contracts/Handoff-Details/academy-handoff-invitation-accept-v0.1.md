---
title: "Academy Handoff Detail — Invitation acceptance to programme clock"
version: "0.1"
status: draft
---

# Invitation acceptance to programme clock

**Logical owner handoff:** Organisations → Entitlements / Communications. Sources: [[academy-build-contract-organisation-invitation-v0.1]]; [[academy-transaction-invitation-seat-v0.1]]; [[academy-technical-options-batch-approval-v1.0|D-573]] approves technical comparison at preparation scope only. The previous [[academy-cross-domain-contract-packs-batch-v0.1|cross-domain contract packs]] and controlled requirements remain authoritative; this draft adds detail without changing their status.

**Purpose and initiating event:** an invited learner accepts an Academy-issued/queued sponsored invitation.

**Required logical facts:** invitation ID and intended recipient; sponsoring organisation and programme; trustworthy Academy issue/queue time; current verified identity, eligibility and available seat; verified acceptance event and time; relevant payment evidence. Delivery status is a different fact.

**Owner obligations:** Organisations validates current invitation and seat; Entitlements records the applicable sponsored prepaid AG start at valid acceptance. Communications may report delivery but cannot reset the clock. Resolve the accepted seat, invitation and relevant clock coherently; no claimed atomicity with remote messaging.

**Outcome and failure:** acceptance strictly before 168 elapsed hours can succeed only when all other checks pass; at or after expiry it cannot. Competing seat/accept/cancel/expire operations must not create duplicate seats or starts. A new invitation requires fresh checks and a new issue/queue event.

**Candidate review:** exact expiry, delayed email, last-seat contention and response loss after successful acceptance. Record factual local outcome and avoid a silent clock reset; exact concurrency/time mechanism and reissue permissions remain open.

## Delivery boundary

Facts are logical information needs, not a physical schema, wire protocol, blanket data-access grant or permission to execute. Versioning, error representation, exact decision points and evidence storage remain to be designed. Examples are unexecuted; the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] and separate release gates remain in force.
