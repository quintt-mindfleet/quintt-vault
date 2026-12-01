---
title: "Academy Source-to-Design Trace T02-15 — Controlled lesson and asset publication"
version: "0.1"
status: draft
---

# T02-15 — Controlled lesson and asset publication

**Controlled source:** [[academy-programme-and-content-architecture-v1.3|Programme/content v1.3 §§5, 7–8]]. **Existing design evidence:** [[academy-build-content-version-retrieval-detail-v0.1|Content and retrieval detail]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`PublishContentVersion` identifies source, exact lesson version, approval, programme, affected scripts/translations/audio/assessment and publication mapping. Substantive change requires Founder or expressly delegated content-authority approval.

## Permission and data boundary
Author, reviewer and publisher each need current scoped authority; uploaded asset or team audio quality control is not approval of an underlying teaching change.

## Failure and recovery design
Mismatched approval/version, unknown rights or missing publisher authority prevents publication. Record impact assessment; do not automatically regenerate every asset or transfer enrolled learners to a new version.

## Verification example — unexecuted
Review approves draft v1, then author revises to v2: publication of v2 cannot rely on the v1 approval.

## Remaining dependencies
Authority delegation, publication mechanism, quality evidence, learner notice and version-transition policy remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
