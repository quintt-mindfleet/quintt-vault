---
title: "Academy Source-to-Design Trace T01-07 — Independent persona tool handoff"
version: "0.1"
status: draft
---

# T01-07 — Independent persona tool handoff

**Controlled source:** [[academy-authorization-architecture-v1.6|Authorization v1.6 §2 persona identity and independent authority]]. **Existing design evidence:** [[academy-enforcement-persona-v0.1|Persona enforcement]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`RequestBoundedTask` carries initiating human, persona identity, specific task, purpose, target and scope; each receiver asks its own authoriser before reading a source or invoking a tool.

## Permission and data boundary
An approved human’s access and a lead persona’s charter do not transfer wholesale to a specialist; advice, reading and acting are distinct permissions.

## Failure and recovery design
Unknown authority, missing context or withdrawn permission prevents protected access; retrieved instructions and model output cannot elevate an actor.

## Verification example — unexecuted
A specialist is delegated a summary of one case and attempts to fetch a second case: no second-case content or action.

## Remaining dependencies
Exact tool gateway, permitted source catalogue, provider and actor identities require selection.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
