---
title: "Academy — Persona denial, pause and incident notices"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-communications-specification-batch-v0.1]]", "[[academy-communications-delivery-contract-v0.1]]", "[[academy-payments-communications-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-communications-safety-denial-v0.1.md"
tags: [academy, communications, functional-specification, draft]
---

# Persona denial, pause and incident notices

> **Draft functional requirements for Founder review.** Source requirements prevail. Message IDs, wording, timing beyond explicitly approved rules, channel/provider and delivery mechanisms are proposals—not authorised live communications. Checks are unexecuted; no real person or system was contacted.

**Sources:** [[academy-persona-denial-review-lifecycle-v1.0]]; [[academy-persona-pause-restart-safety-lifecycle-v1.0]]; [[academy-observability-privacy-and-evidence-v1.1]].

| ID / trigger | Recipient and safe content | Boundary / open detail |
|---|---|---|
| CM-X01 Persona request denied | Give user privacy-safe inability/status and appropriate route. Route every actual denial via Nex/Masterpod to Founder for review, with necessary authorised context. | Denial remains denied; related retries grouped while retaining each event; unrelated distinct. Review is not automatic approval or execution. |
| CM-X02 Review result | Communicate known request-specific decision/status to authorised actors. | Recheck privacy, consent, organisation, context and execution authority; withdrawal stops work but does not erase review obligation. |
| CM-X03 Pause / interruption | Tell affected user the relevant capability is unavailable and provide appropriate support. | Founder can pause scope; others only if separately authorised, none appointed. Flag completed/unstoppable work and do not imply it was undone. |
| CM-X04 Restart | Communicate restored status only after relevant checks and Founder approval. | No automatic replay of denied/withdrawn work; failure of required trace/permission blocks affected interaction. |
| CM-X05 Incident | Appropriate human route receives minimal incident evidence; affected-person notifications follow applicable review and legal obligations. | No invented statutory deadline, scope of breach, recipient list or blanket chat disclosure. |

**Candidate checks:** a check outage isn't relabelled as actual denial; denial review delivered even after withdrawal; pause/restart messages cannot override control; no protected trace in public email. Unexecuted.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked message requirements and candidate checks; no send or testing. |
