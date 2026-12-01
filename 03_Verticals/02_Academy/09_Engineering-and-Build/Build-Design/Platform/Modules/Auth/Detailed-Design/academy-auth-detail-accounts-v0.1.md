---
title: "Academy Auth Detailed Design — Separate accounts and identity ownership"
version: "0.1"
status: draft
---

# Separate accounts and identity ownership

**Focused working design for BD-M01 / Auth.** Sources: [[academy-authorization-architecture-v1.6]]; [[academy-data-lifecycle-identity-v0.1]]; [[academy-non-frontend-authoring-workflow-decision-v1.0|D-589]] records the Founder’s authoring direction. [[academy-authorization-architecture-v1.6|Locked Authorization v1.6]] and other applicable controlled authorities prevail.

## Boundary and factual model
A person’s direct B2C relationship and each sponsored B2B relationship use separate Academy accounts and different email addresses; accounts, activity and history are not merged or transferred. An account has at most two associated email addresses and one active/default at a time. An address can belong to only one Academy account, including B2C and B2B. Account, address association, proof/verification, organisational relationship and permission are separate logical facts; a claimed address is not a verified identity.

## Proposed operation sequence
1. On an account or address request, establish the trustworthy actor (where an existing account is involved), proposed account context and authoritative existing association without disclosing whether an address belongs elsewhere to an unauthorised requester.
2. Apply the approved uniqueness and association rules before committing an association; do not infer organisational permission from an email domain. The exact reservation period for pending or never-verified addresses is unresolved and must not be fabricated.
3. When a user works in an account, derive identity and relationship from trusted sources. A user-selected account is a context choice, not a policy grant; permitted programme and role scope is evaluated independently.
4. Preserve original account and evidence lineage on correction or address release. A released address may later be used for a new account only under controlled release; it must not grant access to the previous account’s information.

## Ownership and independent protections
Auth owns the account/address association and proof state; Organisations owns B2B approval/membership facts; protected domain data remains with its owner. Database enforcement must prevent invalid cross-account associations under concurrent requests without treating UI validation as authority. Exact schema, trusted transaction and retention are open.

## Review criteria and unresolved decisions
Synthetic checks: one address attempted on two accounts concurrently; separate B2C and two B2B accounts; unauthorised account-existence probe; released address used for a new account without inherited history. No check has run. **Needs decision:** pending-address reservation duration/release, personal-data retention and lawful disposition, real identity provider and physical uniqueness enforcement. Locked account-separation rules are not reopened.

## Scope and safety

No physical schema, provider, code, repository, policy grant or real data processing is approved by this draft. Candidate checks are unexecuted; Founder approval of the completed Tech PMO remains required before development in a separate chat, and release remains separate.
