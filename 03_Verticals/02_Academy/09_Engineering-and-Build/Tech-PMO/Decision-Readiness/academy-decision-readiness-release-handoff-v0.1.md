---
title: "Academy Decision Readiness — Evidence, change control and release"
version: "0.1"
status: draft
---

# Evidence, change control and release

**Purpose:** decision-preparation draft for DT-01, DT-18, DT-19, DT-20, DT-21; expands [[academy-tech-pmo-task-packs-index-v0.1|approved working task packs]] and does not itself decide the open matters. Sources: [[academy-tech-pmo-authoring-and-delivery-register-v0.1]]; [[academy-tech-task-pack-experience-integration-release-v0.1]].

**Decision boundary.** Agree who can approve ADRs, evidence retention/location, environments, production access, operational ownership, rollback and applicable launch authority. The Founder approves the completed Tech PMO before development and makes applicable release decisions separately.

**Recommended evaluation design.** Each eventual task handoff should cite approved scope and dependencies, actual repo commits/configuration, reproducible commands and synthetic fixtures, observed results, failure and reviewer. Founder relays approved instructions to OpenCode/Codify in a new development chat and reports results; assistant independently validates against vault decisions. Track exceptions and re-test evidence; material changes to approved decisions or sequence go through agreed ADR control, not routine fixes automatically.

**Required evidence before selection.** Environment/access design, security/privacy and accessibility gates, backup restore test, incident and support ownership, scoped monitoring, rollback/recovery and legal duties. Failure of a required control blocks the affected release. Optional external assurance remains deferred under D-550; required independent human assessment remains. **Owner:** Founder selects accountable operators and decides applicable release; assistant prepares a complete evidence package. **Dependencies:** cross-journey integration and required verification before release, not merely a successful build.

## Decision record to complete later

Record the exact question and scope, options and trade-offs, evidence/date, dependencies, recommendation, deciding authority and approval, affected vault sources, test implications and any controlled amendment. Until then the item remains open. Nothing here authorises development, testing, physical schema, infrastructure deployment or release.
