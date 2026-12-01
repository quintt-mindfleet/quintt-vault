---
title: "Academy Auth Detailed Design — Secondary address verification and expiry"
version: "0.1"
status: draft
---

# Secondary address verification and expiry

**Focused working design for BD-M01 / Auth.** Sources: [[academy-authorization-architecture-v1.6]]; [[academy-communications-event-detail-account-verification-v0.1]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Required facts and transitions
For a secondary B, the current active A must be verified first; only then may B be added and receive its own proof. B2B organisation approval is required where applicable. The verified organisation owner may approve policy and delegate defined access; re-verification of an already approved B needs no new organisation approval while the existing approval is still valid. One active/default address receives normal Academy messages.

## Proposed operation sequence
1. Receive an add-B request from an authorised secure session. Check active A, account capacity, applicable organisation approval and address association without disclosing another account’s existence.
2. Record successful proof of A; only then initiate B proof. Record B as verified only from its own valid evidence; a sent code is not verification. Exact proof method, pending reservation and proof validity remain open.
3. Track the secondary’s last qualifying use and verification; approved direction says unused secondary loses verification after 30 days. Sign-in, recovery or another defined verification action can qualify; precise events and clock boundary remain to be decided.
4. Show an in-app reminder five days before expiry and retain it until re-verification. On expiry display notice and email active A. During the approved 15-day post-expiry renewal period B can receive its own renewal verification directly; after that verify via active A first. The period is for renewal, not extended verified status.

## Consequences and independent checks
Only independently authorised recipients see status; a queued message is not delivery or proof. Expired B cannot recover until reverified. Switching between verified A and B while securely signed in needs no new code for every ordinary switch; secure-session/inactivity timing remains open. When B becomes active, A becomes inactive and its 30-day period follows its last qualifying use.

## Review criteria and unresolved decisions
Synthetic checks: A proof not completed; B proof absent; B2B approval withdrawn; reminder/expiry/15-day boundary; retry after queued-but-undelivered notice. No test has run. **Needs decision:** exact time boundary, qualifying events, session lifetime, verification provider and active/only-address withdrawal handling.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
