---
title: "Academy Calculation Specification — Half-credit eligibility and consumption"
version: "0.1"
status: draft
---

# Half-credit eligibility and consumption

> **Current decision update:** D-605 decides validity strictly before expiry and at committed redemption; historical open-boundary wording below is superseded. Reservation and valuation remain open. [[academy-credit-redemption-boundary-decision-v1.0|Current decision]].

**Working calculation/operation specification.** Controlled sources: [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0]]; [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Rule
Two eligible half credits may supply a full same-programme credit only while **both remain valid**. Each retains the originating learner's original expiry for that same programme; if the earlier expires unused, the later remains eligible until its own expiry. For FQP, the same FQP and original faculty-only, assessor-only or combined pathway must also match. No automatic cross-programme/pathway exchange or cash value follows.

## Proposed application contract
Request identifies the target programme/pathway, both distinct source fractions, authorised scope and operation identity. Determine each fraction's origin, current unused status and validity from authoritative records and current rule. Under the chosen transactional design, claim all contributing fractions together or none; a concurrent second consumption must not reuse one. Persist each source fraction and expiry as provenance. If request outcome is lost, reconcile the same operation before any repeat. Under [[academy-credit-redemption-boundary-decision-v1.0|D-605]], each fraction must be valid strictly before expiry at committed redemption. Reservation policy and redemption value remain open and cannot override that rule by assumption.

## Synthetic specification — unexecuted
Two AG halves A and B, expiring 1 June and 1 August respectively, can combine before both expiries if all independent conditions hold. If A expires unused, B is not erased or extended; its own expiry stays 1 August. Two AG FQP faculty halves can combine while valid; AG FQP faculty plus assessor, AG FQP plus FDE FQP, or faculty plus combined cannot. Concurrent attempts involving A must result in no double-consumption. At the exact expiry instant A is not valid; B remains unused if still valid.

## Current D-605 validity-at-commit specification

A full credit or each half is valid strictly before its own expiry, and must be valid at the committed redemption instant. Claim all eligible fractions atomically or none under a later-selected transaction mechanism; record the authoritative decision instant and each contributing origin. A request or tentative hold is not a committed redemption. If a half expires unused while a request is pending, it cannot be consumed at or after expiry; a still-valid unused partner remains independent. Reservation policy and valuation remain open, and no reservation can override D-605 by assumption.

**Unexecuted fixture:** half A expires 1 June 10:00 IST, half B 1 August 10:00 IST. At `1 June 09:59:59 IST`, both may be consumed if otherwise eligible and the redemption actually commits then; at `1 June 10:00 IST`, A is invalid and B remains unused. The one-second gap illustrates the rule, not a selected system precision. Concurrent requests sharing A must not both succeed.
