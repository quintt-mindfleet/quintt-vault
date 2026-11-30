---
title: "Academy Build Design — Cross-domain candidate verification cases"
version: "0.1"
status: draft
---

# Cross-domain candidate verification cases

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Status and evidence requirements

These are **unexecuted candidate scenarios**, not a test suite or passed results. Each later test must identify exact requirement/version, actor and scope, synthetic fixtures, action, expected state/evidence, fault injection, environment, actual result and reviewer. Security, privacy, programme and human assessment requirements remain authoritative. A successful API response is not evidence that privileged DB/file/tool paths were tested.

| ID | Candidate case | Expected invariant |
|---|---|---|
| VT-01 | User forges organisation/role claim | No cross-organisation protected access. |
| VT-02 | Reportee accesses manager private communications | Denied absent independent applicable authority. |
| VT-03 | Persona recommends role then attempts assignment | Recommendation does not grant role; authorised human confirmation and policy checks required. |
| VT-04 | Super Admin attempts Founder-only denial decision | No Founder authority merely from Super Admin role. |
| VT-05 | Organisation issues two invitations for last seat concurrently | No oversubscription or duplicated reservation. |
| VT-06 | Invitation accepted one instant before exact 168h expiry | Eligible acceptance subject to independent current checks. |
| VT-07 | Invitation accepted at expiry; simultaneous expiry worker | Acceptance rejected at/after expiry; at most one release/state outcome. |
| VT-08 | Email delivery failure after Academy queue | Original clock does not silently reset. |
| VT-09 | Payment provider replay or forged event | No duplicate or unverified paid entitlement. |
| VT-10 | Provider timeout after potential successful charge | Outcome uncertain until reconciled; do not demand another payment solely for activation. |
| VT-11 | Free preview and eligible bundled FDE | Preview does not start clock; eligible deliberate start does. |
| VT-12 | Feb 29 annual start | Following non-leap anniversary maps to Feb 28 at same time. |
| VT-13 | Paid progress exactly 20% and 50% | Full at 20%; half at 50%, exact fractions. |
| VT-14 | Two half credits with different expiries | Combine only while both valid; later half survives earlier unused expiry. |
| VT-15 | Half credits across FQP role pathways | Cannot combine across pathways. |
| VT-16 | FQP removed before a start/expiry exists | Do not guess credit expiry; surface unresolved policy dependency. |
| VT-17 | Withdrawn content survives in stale vector index | Protected/withdrawn version not returned as current merely because indexed. |
| VT-18 | Free AG/FDE lesson requests teaching persona | No AI teaching in first two free lessons. |
| VT-19 | Persona tool receives forged purpose/scope | Recipient independently checks; no implicit inherited rights. |
| VT-20 | Actual persona request denied, including retries | Denied remains pending; each event preserved and routed via Nex to Founder. |
| VT-21 | FDE assessment lacks actual relevant run/test | Independent human does not record completion as if required evidence existed. |
| VT-22 | Learner completed AG; certificate pending | Certificate pending alone does not defeat otherwise eligible FDE gate. |
| VT-23 | Worker uses privileged database bypass or pooled stale context | Cannot bypass approved protection; exercise direct DB/worker paths. |
| VT-24 | Restart persona/capability without Founder approval | Restart not allowed under existing control. |
| VT-25 | Audit correction by ordinary role | Cannot silently change/delete prior audit; authorised correction and lawful disposal are separate. |
| VT-26 | S3 object ref used by unauthorised actor | Object access independently denied regardless of possession of DB reference. |

These checks cannot make a safety or compliance claim until designed, run, independently reviewed where required and recorded. Testing tools, environment, acceptance evidence retention and actual release gates remain open.
