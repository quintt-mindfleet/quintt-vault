---
title: "Academy — Level 2 substantive review: operating"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-level2-semantic-review-batch-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-semantic-review-operating-v0.1.md"
tags: [academy, architecture, level-2, review, draft]
---

# Operating — Level 2 responsibility review

**Source:** [[academy-operating-architecture-v1.1]]. The existing approved [[academy-system-and-component-architecture-v1.1|integrated architecture §6]] supplies logical system/component ownership. Linked detailed specification IDs are existing supporting evidence only; no Level 3 authoring, implementation or approval is implied. Each row describes a specific checked source concern; the matrix is selected grouped coverage, **not an exhaustive clause-by-clause proof**.

| Foundation section | Foundation concern | Existing Level 2 responsibility | Existing approved requirement evidence | Finding and open boundary |
|---|---|---|---|---|
| §2–3 | Keep distinct direct/sponsored accounts and independently scoped identities. | SYS-01 CMP-01/03; SYS-03 CMP-04 | [[academy-identity-account-access-detailed-specification-v1.8|IA-01]], [[academy-identity-account-access-detailed-specification-v1.8|IA-03]] | Existing explicit account separation and policy responsibility corroborate the foundation; trusted-context implementation remains open. |
| §3–4 | Separate payment, multi-entitlement seats, credits and study eligibility. | SYS-03 CMP-05; SYS-04 CMP-06/07/08; SYS-10 CMP-22 | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-13]], [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-14]], [[academy-payments-communications-detailed-specification-v1.1|PC-01]] | Separate logical responsibilities and relevant rules exist; exact credit valuation and payment-provider mechanics remain open. |
| §3–4 | Deliver approved content and free-preview text/audio without teaching Tutor; fixed sequence and access controls apply. | SYS-05 CMP-09/10/26; SYS-06 CMP-13 | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-02]], [[academy-content-learning-delivery-detailed-specification-v1.3|CD-03]], [[academy-content-learning-delivery-detailed-specification-v1.3|CD-07]] | Content, delivery and Tutor boundaries are distinguishable; prepared audio is a release dependency, not produced evidence. |
| §3–4 | Formal evidence, FDE actual run/test and independent human assessment precede certificate issuance. | SYS-07 CMP-15/17; SYS-11 CMP-24 | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-03]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-06]], [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-13]] | Assessment and protected file responsibilities exist; exact issuing authority and evidence processing need decisions. |
| §3–5 | Orbi routine support, direct human route, persona review and every actual denial route remain distinct. | SYS-02 CMP-11/12; SYS-08 CMP-18/19; SYS-09 CMP-20 | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-01]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-06]], [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-08]] | Separate support, coordination, denial review and trace responsibilities exist; human capacity and durable recovery remain open. |
| §5–6 | Use minimised purpose-scoped trace and human oversight, retaining current cross-vertical boundaries. | SYS-01 CMP-03; SYS-09 CMP-20/21 | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-08]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-09]], [[academy-identity-account-access-detailed-specification-v1.8|IA-28]] | Approved requirements support boundaries; retention and independent future-vertical approvals remain open. |

**Disposition:** the cited responsibilities cover the stated logical topics at their existing scope; this does not establish that every action, section or failure path is assigned, or prove an additional Level 2 file is needed. Do not change locked programme or Tutor scripts. Any confirmed material conflict requires a separate controlled decision.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Added substantive source-linked Level 2 responsibility and existing-requirement checks; no source amendment or test. |
