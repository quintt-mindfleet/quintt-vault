---
title: "BUILD-QA-G1 — P4/P5 Founder and named-SME approval intake"
type: governance-intake
status: approval-material-requested
version: v1.0
date: 2026-11-13
gate: G1
work_items: [P4, P5]
owner: Anand Ganesan (Founder & MD)
classification: internal
related:
  - "[[RESULTS-QA-G1-P4-SOURCE-INVENTORY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P5-CAPSTONE-CERTIFICATE-SOURCE-INVENTORY-2026-11-13-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [governance, approval-intake, quintuple-academy, G1, P4, P5, fde]
---

# BUILD-QA-G1 — P4/P5 Founder and named-SME approval intake

## 1. Purpose and authority

The Founder selected **provide approved P4 package** and **provide approved P5 criteria**. This
intake records what must be supplied before Arena may propose a bounded source implementation. It is
not approval material, does not contain any assessment/capstone content, and does not authorize an
implementation, learner claim, test, runtime, database/cloud action, deployment, or G1/P4/P5 `PASS`.

Only the Founder and a named subject-matter expert (SME) may complete the approval sections. Do not
include credentials, learner data, configuration, secrets, or production information.

## 2. Shared approval receipt

Supply all fields below for each P4/P5 package:

| Required field | Founder / named SME must supply |
|---|---|
| Package identifier and immutable version/digest | A unique content/version identifier and SHA-256 or equivalent immutable digest |
| Founder approval | Named Founder, date, and explicit approval statement for the exact package identifier/digest |
| Named SME approval | SME full name, professional role/domain expertise, date, and explicit approval statement for the exact package identifier/digest |
| Scope | Exact FDE lesson/capstone/certificate population covered and explicit exclusions |
| Content custody | Approved secure repository/path or attachment reference; no credentials in this intake |
| Change rule | Founder and named SME reapproval required if any approved content or scoring/eligibility rule changes |

A generic title, an unnamed “SME”, a verbal approval, a source link without a version/digest, or an
unapproved draft does not satisfy this receipt.

## 3. P4 — FDE assessment-bank approval package

The Founder and named SME must supply an approved content package covering all 36 canonical FDE
lesson chapter IDs. The package must contain, for each chapter, the approved assessment item(s),
expected answer/key or evaluator guidance, the approved source/evidence basis where applicable,
scoring/passing rule if applicable, and an explicit learner/API answer-key exposure boundary.

The package must also supply:

1. a 36-row coverage matrix binding each FDE `chapter_id` to its approved assessment item identifier;
2. approval of any required source quotation/citation policy and content provenance; and
3. acceptance criteria for validation, reviewer workflow, accessibility, retry/remediation, and
   learner-facing completion/assessment claims.

**No Arena action permitted until received:** do not write an item bank, question, key, quote, score,
validator, API endpoint, learner UI, or approval claim.

## 4. P5 — capstone/rubric/viva/certificate approval package

The Founder and named SME must supply an approved FDE summative package covering:

1. capstone purpose, permitted artefact formats, scope, and submission requirements;
2. rubric dimensions, observable criteria, weights/thresholds, assessor guidance, and moderation/
   appeal expectations;
3. viva purpose, scheduling/assessor controls, evidence expectations, and pass/fail/escalation rules;
4. certificate eligibility conditions, issuance authority, revocation/correction policy, and the exact
   learner-facing claim; and
5. mapping from the P4 assessment/completion evidence to any P5 eligibility condition.

The package must state any content or policy deliberately deferred. It must not rely on a generic
existing certificate/capstone feature as proof of FDE readiness.

**No Arena action permitted until received:** do not create a capstone, rubric, viva flow,
certificate rule, eligibility calculation, learner claim, schema, API/frontend change, or test.

## 5. Return format

Return only the completed shared receipt and the two approved package references/version digests:

```text
P4_APPROVED_PACKAGE_ID=<identifier>
P4_APPROVED_PACKAGE_SHA256=<digest>
P4_FOUNDER_APPROVAL=<name and date>
P4_NAMED_SME_APPROVAL=<name, role, and date>

P5_APPROVED_PACKAGE_ID=<identifier>
P5_APPROVED_PACKAGE_SHA256=<digest>
P5_FOUNDER_APPROVAL=<name and date>
P5_NAMED_SME_APPROVAL=<name, role, and date>
```

Arena will then record the receipt and propose—not automatically implement—the smallest source-only
contract required by the approved materials.

## 6. Current disposition

```text
P4_ASSESSMENT_CONTENT: APPROVAL MATERIAL REQUESTED — NOT YET RECEIVED
P5_CAPSTONE_RUBRIC_CRITERIA: APPROVAL MATERIAL REQUESTED — NOT YET RECEIVED
P4: BLOCKED — NOT PASS
P5: BLOCKED — NOT PASS
G1: BLOCKED — P3, P4, P5
```
