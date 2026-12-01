---
title: "Academy Human Assessment — Readiness and formal submission lifecycle"
version: "0.1"
status: draft
---

# Readiness and formal submission lifecycle

**Working design, not implementation or release authority.** [[academy-assessment-and-certification-architecture-v1.2|Locked assessment architecture]], [[ag-assessment-complete-content-proposal-v0.1|AG standard]], [[fde-independent-human-decision-standards-v1.0|FDE human standard]] and later decisions prevail. This design proposes operations and evidence, not new assessment rules, privileged access, physical schema, a chosen tool, legal compliance or finished detailed design. Scenarios are synthetic and unexecuted.

## Candidate states and transitions
The labels below describe logical information, not a mandatory physical state enum or an invented business deadline. Distinguish authorisation/readiness, upload state, formally accepted submission, incomplete/unknown outcome, and human review status. A saved file or draft is not a formal receipt.

| Operation | Preconditions and atomic result | Safe exception |
|---|---|---|
| Check readiness | Resolve learner, programme and exact applicable assessment; independently check current entitlement and prerequisite facts. Return factual complete/outstanding/unknown information and permitted next step. | Unknown policy or required fact gives pending/unavailable, not permission or a pass. |
| Initiate evidence | Authorise learner and specific activity; create bounded upload intent with allowed evidence purpose and version references. | Invalid scope or unavailable storage does not create a submission. |
| Prepare evidence | File owner separately controls upload, validation and malware/scanning policy; record safe object/version references. | Partial/unsafe/unknown files stay unavailable and subject to approved reconciliation. |
| Finalise submission | Verify exact required evidence and current applicable conditions, trusted submission time and activity rules; commit version references, receipt and local review-ready intent coherently. | Concurrent expiry, revoked permission, unresolved evidence or failed commit cannot produce a false accepted receipt. Exact validity and cutoff rules still need decision. |
| Repeat/reconcile | Same authorised intent and operation identity return the committed factual result; changed intent conflicts. | A file already stored with no confirmed submission is a restricted orphan, not an automatically accepted submission. |

A timely valid submission may be reviewed and its outcome communicated after entitlement expiry under approved rules; this does **not** reopen general study access or automatically extend submission/reassessment deadlines. When start or entitlement has been separately extended, apply the authorised scope of that extension without altering the original credit expiry by assumption. D-603 defines access before programme expiry; operational criteria for a valid formal submission still need explicit approval.

**Unexecuted probes:** upload succeeded but finalisation response lost; two simultaneous finalisations; required recording missing; access expires during an unfinished submission; pre-expiry valid submission reviewed later. **Open:** evidence formats/size, scan mechanism, exact acceptance and resubmission rules, file retention, receipt wording and safe orphan cleanup.
