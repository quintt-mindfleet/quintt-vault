---
title: "Academy Contract Pack — 05 — Removal and programme-credit contract pack"
version: "0.1"
status: draft
---

# 05 — Removal and programme-credit contract pack

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-entitlement-credit-operation-record-policy-trace-v0.1]], [[academy-four-programme-credit-weight-proposals-v1.2]], [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Formally remove programme | seat/allocation, programme_ref, authorised reason, idempotency key | organisation authority, paid-progress snapshot, approved weight/source version and original programme expiry | programme entitlement end and eligible programme-specific credit event, or recorded unresolved dependency | suspension is not removal; eligible standard removal credit is automatic, not case-by-case approval |
| Calculate progress band | completed paid unit evidence and approved exact weight fractions | programme version, approved denominator and completion evidence | ≤20% full; >20–50% half; >50% none | snapshot source/version, compare exact fractions not rounded displayed percentages |
| Combine halves | two available fraction references, organisation and programme/pathway scope | individual expiry and original credit provenance | full-credit capability only while both are valid and otherwise eligible | each half retains its original expiry; FQP halves must also be same FQP and same original role pathway |
| Apply credit | available eligible fraction reference(s), target allocation and idempotency key | organisation/programme/pathway, remaining fractions, current eligibility and original expiries | attributable consumption or safe conflict/pending dependency | must prevent simultaneous double consumption; valuation and exact expiry race are not decided |

## Cross-boundary and verification notes

If FQP removal precedes the approved start and no original expiry exists, do not invent it; record the unresolved policy dependency and avoid silently treating a guessed value as an approved credit expiry. Candidate cases: 20/50%, suspension, different half expiries, role-pathway mismatch and concurrent consumption. Special access extension is a separate Founder or Platform Super Admin decision.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
