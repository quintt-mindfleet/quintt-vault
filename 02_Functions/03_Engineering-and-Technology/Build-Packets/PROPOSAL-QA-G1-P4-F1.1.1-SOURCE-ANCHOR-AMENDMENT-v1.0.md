---
title: "Proposal — P4 F1.1.1 Assessment Source-Anchor Amendment"
type: amendment-proposal
status: superseded-by-approved-source-only-amendment-result
version: v1.0
date: 2026-11-13
gate: G1
work_item: P4
owner: Arena 1
review_owner: Anand Ganesan (Founder & MD; named SME for existing FDE content)
classification: internal
related:
  - "[[RESULTS-QA-G1-P4-FDE-ASSESSMENT-BINDING-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P4-P5-FOUNDER-SME-APPROVAL-INTAKE-v1.0]]"
  - "[[BUILD-QA-G1-P4-P5-PLATFORM-IMPLEMENTATION-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-CAS-Addendum-v1.0]]"
tags: [proposal, amendment, quintuple-academy, G1, P4, fde, assessment, source-anchor]
---

# Proposal — P4 F1.1.1 Assessment Source-Anchor Amendment

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


## 1. Status and authority

This document was prepared as a **review proposal** after the deterministic P4 binding check
identified two existing assessment items with no exact chapter-contained source quote. The Founder,
who is the named SME for the existing FDE content, subsequently approved both candidates. The
source-only implementation and validation record is
`[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]`.

This proposal remains the historical review target. It did not authorize and the approved amendment
did not make any assessment-bank, answer-key, rationale, score, learning-outcome, or learner-claim
change. The original audited assessment/capstone apparatus set remains identified by:

```text
FDE_APPARATUS_MANIFEST_SHA256=f0382bf10d6cb324a081b5e41b3e5243952e77f273e3ab7a49368a6401703d56
```

The two original item IDs are no longer held: the approved learner-source anchors let the regenerated
technical manifest verify 336 exact chapter-contained quotes. Their assessment content is unchanged.

## 2. Bounded problem statement

The existing source-isolated F1.1.1 ingest tool establishes that current learner content has no exact
chapter-contained support passage for either held item. The technical binding manifest correctly
refuses to substitute a merely tangential learner quote. This proposal addresses only the missing
learner-source anchors; it does not propose any assessment-bank edit or density change.

## 3. Candidate canon-only insertion for Founder/named-SME review

**Target canonical source:**
`03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.1_Python-as-an-Integration-Language.md`

**Target learner derivative:**
`03_Verticals/09_FDE-Programme/04_Learner-Pack/F1-Foundations-and-Core-Engineering/F1.1.1_Python-as-an-Integration-Language.pack.md`

The following text is proposed for content review. It is not an instruction to apply it and must not be
copied into either target until the explicit receipt in §5 is complete.

### Candidate A — numeric representation anchor

**Proposed location:** in `## Type Hints and Their Limits`, immediately after the existing paragraph
ending “The annotation said int. Python ignored it. The result is a string. Nothing raised.”

> **Numeric representation is a separate runtime contract.** Python `float` uses binary floating
> point, so many decimal fractions, including `0.1`, cannot be represented exactly. For monetary
> arithmetic, use `Decimal` or integer minor units and make the representation rule explicit at the
> boundary.

**Purpose if approved:** provides a direct source anchor for the existing F1-U1-MCQ-02 concept without
changing that item, its answer key, its difficulty, or its scoring.

### Candidate B — external-command boundary anchor

**Proposed location:** in `## Python as the Integration Layer`, after the existing three rules for
integration code and before the adapter-folder example.

> **An external command is another boundary.** With `subprocess`, `shell=True` asks a command shell to
> parse the command string, so untrusted text can become shell syntax. Pass arguments as a list with
> `shell=False`, the default, rather than constructing a shell command.

**Purpose if approved:** provides a direct source anchor for the existing F1-U1-MCQ-05 concept without
changing that item, its answer key, its difficulty, or its scoring.

## 4. Required content-review checks

Before any source edit, the Founder/named SME must confirm all of the following:

1. both candidate passages are technically correct for the stated Python version/source basis and
   appropriately attributed, including the `decimal` and `subprocess` standard-library sources if
   needed;
2. Candidate B is compatible with F1.1.1's declared boundary: the chapter says it does not teach
   security, while the candidate necessarily addresses shell interpretation. The reviewer must either
   accept it as a narrow external-command coding boundary or decline it; a wider security-scope change
   is not part of this proposal;
3. the proposed placement is pedagogically appropriate for F1.1.1 and does not require a segment,
   duration, activity, scoring, learning-outcome, or assessment-bank change. If the current
   learning-outcome trace needs adjustment, it requires a separate proposal rather than an inference;
4. the existing F1-U1-MCQ-02 and F1-U1-MCQ-05 wording, options, answer keys, rationales, difficulty,
   status, coverage density, and unit mastery policy remain unchanged; and
5. the amendment is limited to the two source anchors and necessary source-attribution metadata.

If any check is declined, no source edit may be inferred. The two records remain held and the Platform
loader/validator must preserve that hold.

## 5. Explicit receipt required before implementation

A valid approval must name the Founder/named SME, role/domain, date, and exact disposition against
this proposal version. It must explicitly approve or decline each candidate separately and state
whether an attribution/frontmatter update is required. It must not be replaced by a generic approval
of the prior apparatus manifest.

```text
F1_1_1_SOURCE_ANCHOR_PROPOSAL_VERSION=v1.0
FOUNDER_NAMED_SME=<name and role>
REVIEW_DATE=<YYYY-MM-DD>
CANDIDATE_A_NUMERIC_REPRESENTATION=<approved | declined>
CANDIDATE_B_EXTERNAL_COMMAND_BOUNDARY=<approved | declined>
ATTRIBUTION_UPDATE_REQUIRED=<yes | no>
ASSESSMENT_BANK_CHANGE_AUTHORIZED=no
SCORING_OR_POLICY_CHANGE_AUTHORIZED=no
```

The completed receipt and its implementation evidence are recorded in
`[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]`.

## 6. Conditional, post-approval implementation boundary

Only after the receipt in §5 is complete may an approved implementation change the canonical chapter,
regenerate only the F1.1.1 learner-pack derivative with the existing deterministic pack tool, and then
regenerate the technical binding manifest. The current explicit two-item hold list may be removed only
if the regenerated verifier proves exact N-60 containment for each approved source anchor.

The post-approval source-only evidence must at minimum show:

```text
FDE_ASSESSMENT_BINDING_MANIFEST_CURRENT_PASS
FDE_ASSESSMENT_BINDING_COVERAGE_PASS chapters=36 units=12 items=336 mcq=252 sa=84
FDE_ASSESSMENT_BINDING_KEY_ISOLATION_PASS manifest_assessment_content_fields=0
FDE_ASSESSMENT_BINDING_QUOTE_INTEGRITY_PASS quote_complete=336 quote_gaps=0
FDE_ASSESSMENT_BINDING_STATIC_VALIDATION_PASS
```

No Platform migration, service/database/cloud access, deployment, learner-data access, broad test,
CI rerun, certificate action, or learner-facing claim is authorized by this proposal.

## 7. Current disposition

```text
F1_1_1_SOURCE_ANCHOR_AMENDMENT: APPROVED / SOURCE-ONLY IMPLEMENTED
F1-U1-MCQ-02: ELIGIBLE FOR PLATFORM INTEGRITY CHECK
F1-U1-MCQ-05: ELIGIBLE FOR PLATFORM INTEGRITY CHECK
P4_PLATFORM_IMPLEMENTATION: SOURCE-ONLY IMPLEMENTATION PENDING / NOT PASS
G1: BLOCKED — P3, P4, P5
```
