---
title: "Academy Human Assessment — Human assessment and formal outcome contract"
version: "0.1"
status: draft
---

# Human assessment and formal outcome contract

**Working design, not implementation or release authority.** [[academy-assessment-and-certification-architecture-v1.2|Locked assessment architecture]], [[ag-assessment-complete-content-proposal-v0.1|AG standard]], [[fde-independent-human-decision-standards-v1.0|FDE human standard]] and later decisions prevail. This design proposes operations and evidence, not new assessment rules, privileged access, physical schema, a chosen tool, legal compliance or finished detailed design. Scenarios are synthetic and unexecuted.

## Proposed decision operation
A formal outcome request must identify the assessment, assigned approved human, programme/standard version and exact submitted evidence versions. The server derives current actor and scope and checks current assignment and eligibility. For AG, the human considers Applied Project and actual relevant Professional Review together against each of six non-numeric dimensions, identifying evidence and any unresolved material gap. For FDE the human considers ZIP and recorded Professional Review together against FC1–FC8 with evidence of at least one relevant actual run/test. Failed or limited execution is evidence for human interpretation, not an automatic pass/fail.

Record the human's actual decision, rationale and limitations with protected references to evidence and standard, decision time and attribution. AI observations and numeric technical audit suggestions remain advisory and separately attributable. Do not calculate an automatic average, require a live demo, issue a certificate or assign a role as a side effect of an AI response. If relevant material, run evidence, assigned human or required authority is missing, record pending/unable-to-assess or another permitted exception, not an unsupported pass or automatic failure. The exact allowed outcome vocabulary follows approved programme rules and remains to be mapped.

## Concurrency and correction
Bind the review to the precise evidence presented. If submission version or assignment changes before commitment, stop and require a human to evaluate the applicable state; do not silently attach an earlier decision to a newer version. A duplicate authorised command returns the prior fact without issuing two outcomes; an operation ID reused for changed intent conflicts. A later authorised correction or challenge is a separate attributable decision linked to the earlier fact, under approved procedure; never silently overwrite the historical rationale. Outcome publication and communications do not prove certificate issuance or delivery.

**Unexecuted probes:** FDE recording present but ZIP missing; relevant run/test missing; reviewer revocation races decision; AG decision references five rather than six dimensions; AI verdict submitted as human decision. **Open:** outcome taxonomy, assessor guidance/access, rationale content, conflict and correction policy, transaction enforcement and evidence retention.
