---
title: "Academy Decision Case — Secondary address withdrawal and recovery"
version: "0.1"
status: draft
---

# Secondary address withdrawal and recovery

**Decision-preparation draft, not a decision or implementation authority.** The stated recommendation is for review, not an approved default. Controlled sources and later amendments prevail. Examples are synthetic and unexecuted; dates, amounts and actors are illustrative. Business choices need the authorised decision-maker, and privacy/legal matters require appropriate qualified input. No package, provider, development, product test or release is authorised.

## Locked baseline
[[academy-auth-detail-recovery-v0.1|Auth recovery design]] records active A/inactive B and narrow recovery via an eligible verified B; if neither usable proof is accessible, refer to the email provider/organisation and do not add a support bypass. B2B secondary address approval/withdrawal remains scoped to the organisation's authorised decision. The active/only-accessible address withdrawal case and separately authorised certificate access remain unresolved.

**Question:** when an organisation withdraws approval for B and B is active or the learner's only accessible address, how should the system prevent future unauthorised use without stranding the learner or exposing organisational data? Identify which exact actions the organisation may take under the controlled authority matrix; this packet creates no new authority.

| Candidate | Benefit | Risk / outstanding rule |
|---|---|---|
| Mark withdrawal pending while learner receives a bounded transition route, subject to continued lawful access and separate authorisation (recommend examining) | Can preserve a fair opportunity to establish an eligible address. | Cannot extend an expired/withdrawn access grant or bypass security/consent. Timing, eligible address, sponsor relationship and whether a pending period is permissible need explicit decisions. |
| Immediately disallow B for the affected sponsored context, without deleting an otherwise permitted account or earned certificate | Limits further use where withdrawal is effective. | Could leave no accessible sign-in; independent recovery and certificate route must be designed. Do not assume the sponsor can revoke unrelated personal account rights. |
| Operator-administered replacement by support | Could appear convenient. | Reject as a bypass unless separately authorised proof consistent with locked rules exists; support does not inherit identity or persona permissions. |

**Cases:** B inactive and A accessible; B active and A inaccessible; A and B both inaccessible; B2B sponsorship ends but a certificate was earned; a caller tries address enumeration. Preserve account, organisation access and independently verifiable certificate as separate questions; no automatic transfer or certificate deletion.

**Owner/dependencies:** Founder/product authority and Auth/organisation owner, privacy/security and qualified legal input as needed. Need address proof, effective withdrawal timing, lawful processing, user notice and certificate retrieval policy before affected design is complete.
