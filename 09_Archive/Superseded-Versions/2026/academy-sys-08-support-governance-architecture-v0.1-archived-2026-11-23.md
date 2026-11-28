---
title: "Academy — Support and Governance Review System Architecture"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-system-component-tracker-v0.1]]", "[[academy-system-and-component-architecture-v0.1]]", "[[academy-sys-08-support-governance-specification-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/System-Designs/academy-sys-08-support-governance-architecture-v0.1.md"
tags: [academy, architecture, system, draft]
---

# SYS-08 — Support and Governance Review: System Architecture

> **Draft for review.** A logical responsibility boundary derived from [[academy-product-scope-and-first-release-boundary-v0.4]] and the [[academy-system-and-component-architecture-v0.1|A11 map]]. It is not approval of an individual system, deployment, provider, data schema, API, persona charter, implementation or release. Distinct logical components need not be distinct services.

## Purpose and components

| Tracker ID | Logical component | Responsibility and boundary |
|---|---|---|
| CMP-18 | Human support and Orbi | Route user support requests and authorised routine Orbi responses without requiring users to exhaust AI first. |
| CMP-19 | Pris and Nex review | Scope Pris advice to approved tasks and route every denied persona request to Nex for Founder decision. |

## Architectural responsibilities and safeguards

1. Orbi may use approved support information and task-relevant authorised account facts; it does not automatically issue refunds or change accounts.
2. Free Orbi support has a daily limit whose quantity and reset remain undecided; when exhausted explain the limit and preserve a direct human request route.
3. Pris advises on designated disclosures and authorised purpose- and lesson-scoped audits; independent controls enforce decisions and private conversations are not blanket-monitored.
4. All denied persona requests remain blocked pending Founder review through Nex; approvals are request-specific and cannot bypass applicable consent, privacy or organisation checks.
5. Confirm request status and provide only supportable response windows; urgent matters may route to authorised humans without granting the denied access.

## Dependencies, failures and human authority

Every protected request requires current identity, purpose and independently enforced authority at the relevant boundary; apply this where the component accesses protected data or acts. Required unavailable permission or trace controls block affected work; do not invent a bypass. Design minimised linked evidence and an appropriate human support or review route. This is a conceptual responsibility, not a claim all operations are automatically logged by infrastructure.

- Free limit, reset, routing, capacity, response windows and denial queue recovery remain open; no safe alternative is currently approved.

## Downstream specification

[[academy-sys-08-support-governance-specification-v0.1|SYS-08 draft specification]] expresses observable requirements and candidate checks; requirements, data models and contracts remain subject to review, and no test has been run. Source conflicts require controlled reconciliation.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted logical system architecture and boundaries from approved sources. |
