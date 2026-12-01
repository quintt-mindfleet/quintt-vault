---
title: "Academy Human Assessment — Programme standards and assessment configuration"
version: "0.1"
status: draft
---

# Programme standards and assessment configuration

**Working design, not implementation or release authority.** [[academy-assessment-and-certification-architecture-v1.2|Locked assessment architecture]], [[ag-assessment-complete-content-proposal-v0.1|AG standard]], [[fde-independent-human-decision-standards-v1.0|FDE human standard]] and later decisions prevail. This design proposes operations and evidence, not new assessment rules, privileged access, physical schema, a chosen tool, legal compliance or finished detailed design. Scenarios are synthetic and unexecuted.

## Authoritative sources and configuration contract
Assessment configuration references the exact approved programme/version, defined activity and purpose, relevant standard/version, required evidence components, approved permitted assistance, required pre-activity disclosure, and authorised decision authority. Curriculum owns approved learning/content versions; Assessment owns application of the formal standard; an authorised human approves programme rules before use. An identifier, draft standard, AI output or general faculty qualification is not an approval or an assignment.

| Applicable path | Evidence and standard that must be preserved | Design implication |
|---|---|---|
| AG formal assessment | Applied Project **and** recorded Professional Review considered together; assigned approved human evaluates six non-numeric dimensions and no unresolved material gap. | Both components and exact standard/version are linked; no numeric average, AI pass, or compensation for an entirely missing project or review. |
| FDE formal assessment | Continuing fictional project ZIP and recorded Professional Review considered together; relevant actual run/test evidence; independent human evaluates FC1–FC8. | Bind review to exact ZIP, recording and run/test evidence; a run alone is neither pass nor fail, and a live demonstration is not mandatory. |
| FQP / operational role | Pathway-specific qualification requirements; qualification and role assignment are separate. | Do not reuse AG/FDE learner-completion rules as an unreviewed universal FQP rule; same faculty/assessor/combined pathway distinction remains. |
| Practice / designated session | Practice is not formal by default; a session counts only if programme rules, advance disclosure, explicitly assigned approved assessor and applicable feedback/challenge conditions are satisfied. | Keep purpose and evidence status explicit; ordinary private tutoring is not automatically formal evidence. |

## Operation and negative cases
`PublishAssessmentRule` (logical name) requires authorised review of exact rule and evidence/version; `ResolveApplicableRule` fails safely if the version or authorised publication is unknown. A new version cannot rewrite a submission already bound to another applicable version. Treatment of learners on a withdrawn standard requires a separately approved transition; do not assume migration or automatic invalidation.

**Unexecuted probes:** practice activity mislabelled as formal after completion; AI rating presented as a pass; AG review without a project; FDE test record associated with a different ZIP. **Open:** standard-version lifecycle, review authority, activity disclosures, specific session eligibility and FQP operational rules.
