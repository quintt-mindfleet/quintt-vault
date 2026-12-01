---
title: "Academy Calculation Specification — Half-credit eligibility and consumption"
version: "0.1"
status: draft
---

# Half-credit eligibility and consumption

**Working calculation/operation specification.** Controlled sources: [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0]]; [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]]. Later controlled amendments prevail. Examples are synthetic and unexecuted; this document does not settle marked open decisions, select technology, authorise implementation or define frontend interactions.

## Rule
Two eligible half credits may supply a full same-programme credit only while **both remain valid**. Each retains the originating learner's original expiry for that same programme; if the earlier expires unused, the later remains eligible until its own expiry. For FQP, the same FQP and original faculty-only, assessor-only or combined pathway must also match. No automatic cross-programme/pathway exchange or cash value follows.

## Proposed application contract
Request identifies the target programme/pathway, both distinct source fractions, authorised scope and operation identity. Determine each fraction's origin, current unused status and validity from authoritative records and current rule. Under the chosen transactional design, claim all contributing fractions together or none; a concurrent second consumption must not reuse one. Persist each source fraction and expiry as provenance. If request outcome is lost, reconcile the same operation before any repeat. Do not decide expiry-at-commit boundary, reservation policy or redemption value here; those remain genuine policy decisions.

## Synthetic specification — unexecuted
Two AG halves A and B, expiring 1 June and 1 August respectively, can combine before both expiries if all independent conditions hold. If A expires unused, B is not erased or extended; its own expiry stays 1 August. Two AG FQP faculty halves can combine while valid; AG FQP faculty plus assessor, AG FQP plus FDE FQP, or faculty plus combined cannot. Concurrent attempts involving A must result in no double-consumption. Exact instant at expiry is deliberately not asserted; the programme-credit boundary remains unresolved.
