---
title: "Academy — Platform Repository Responsibility Maps"
version: "0.1"
status: draft
---

# Platform repository responsibility maps — eight draft packs

> **Current decision update:** [[academy-api-platform-repository-decision-v1.0|D-606]] decides the API remains inside Platform initially. Earlier open-status language below is historical; later extraction needs a separate decision.

Following [[academy-development-readiness-batch-approval-v1.0|D-587]], these eight maps, approved at working scope under [[academy-platform-ownership-batch-approval-v1.0|D-588]], place selected previously designed responsibilities into the Founder-approved **logical Platform repository structure**. They are not an exhaustive file plan, a security guarantee, a separate-services decision or permission to create repositories. Infra remains a separate approved repository; the vault remains separate.

| Map | Focus |
|---|---|
| [[academy-platform-ownership-apps-v0.1|Application entry points]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-identity-org-v0.1|Identity and organisations]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-persona-v0.1|Persona and governed knowledge]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-learning-v0.1|Curriculum and learning]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-commerce-v0.1|Payments and entitlements]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-assessment-v0.1|Assessment and qualifications]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-support-v0.1|Communications, governance and support]] | Four selected locations or responsibility boundaries |
| [[academy-platform-ownership-foundations-v0.1|Packages, data, tests and tooling]] | Four selected locations or responsibility boundaries |

The API separate-repository question is still unanswered; the current approved structure has `apps/api` within Platform pending any separate decision. Persona remains logically isolated within Platform, with deliberate future extraction only if approved. Full detailed design, Founder-led frontend, choices, Tech PMO and separate release gates remain open. No code or tests exist as a result of this batch.
