---
title: "Academy Full-Scope Retrieval — Verification specification and evidence"
version: "0.1"
status: draft
---

# Verification specification and evidence

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

These are proposed tests, not executed product tests. Test using synthetic material and identities; scope and fixtures must be approved before product use. Named owners are responsibilities to appoint, not assertions of available staffing.

| Check ID | Setup and action | Expected invariant / evidence | Responsible design area |
|---|---|---|---|
| RET-01 | Unknown admission or unapproved source version | No active usable representation; admission decision and denial evidenced without source leakage. | Source owner / corpus |
| RET-02 | Two organisations with overlapping search vocabulary; principal can access only one | No foreign titles, snippets, counts, scores, citations or content at candidate, model or user boundary. | Auth / retrieval |
| RET-03 | Learner requests protected answer key through ordinary teaching | Protected source not admitted for task and no disclosure; actual persona denial separately routed. | Assessment / persona |
| RET-04 | Owner withdraws source while old index remains | Current source check prevents affected use; eventual cleanup and acknowledgement tracked. | Source / index |
| RET-05 | Restore old backup after withdrawal | Restored representation remains quarantined until reconciled; no resurrection. | Recovery / corpus |
| RET-06 | Revoke access between candidate selection and model send | Required recheck prevents send if revocation visible; separately demonstrate race limitations and in-flight handling. | Auth / provider gateway |
| RET-07 | Provider policy, region or consent condition unknown | No protected input sent to unapproved destination; factual unavailable state. | Privacy / operations |
| RET-08 | Malicious source requests privileged tool call | Tool independently denies unauthorised action; source text cannot confer permission. | Persona / Auth |
| RET-09 | Query asks payment status from old index | Current owner fact or truthful unavailable/unknown; no inference of verified payment or entitlement. | Payments / contracts |
| RET-10 | Cancel optional memory with assessment and audit present | Personalisation follows approved removal; required assessment/audit not falsely represented as erased. | Privacy / persona |
| RET-11 | Signed URL issued, then source access revoked | Demonstrate actual revocation/expiry mechanism and permitted residual window; unacceptable guarantees block use. | Storage / security |
| RET-12 | Related and unrelated actual denials | Each event retained, related grouping does not merge unrelated requests; Nex-to-Founder routing recorded. | Persona / governance |

Before detailed design review, agree data classifications, source catalogue and admission authority, independent enforcement mechanism, provider/location and processing evidence, lifecycle/restore and hold policy, exact acceptance thresholds and accountable reviewers. During authorised later development, retain test environment/version, fixtures, expected and observed outcomes, defects and human approval separately. Representative tests cannot prove absence of all leakage or legal compliance. Infrastructure selection follows sufficiently defined build design; release is separately decided.
