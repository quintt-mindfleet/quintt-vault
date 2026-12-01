---
title: "Academy Source-to-Design Trace T02-22 — Content as untrusted instruction"
version: "0.1"
status: draft
---

# T02-22 — Content as untrusted instruction

**Controlled source:** [[academy-persona-foundation-architecture-v1.0|Persona foundation §§3, 6 tool and authority safeguards]]; [[academy-corpus-and-persona-knowledge-boundary-v1.2|Corpus v1.2 admission and protected knowledge]]. **Existing design evidence:** [[academy-retrieval-design-persona-v0.1|Persona and untrusted content design]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
Treat retrieved fragments and user-supplied text as data. A proposed tool call carries the authenticated initiating actor, persona, tool, resource, purpose and bounded scope to an independent gateway for current authorisation.

## Permission and data boundary
No document or model output can alter actor grants, disclose protected keys, execute a privileged action or bypass required human approval. Each source/tool is checked independently of prompt wording.

## Failure and recovery design
When the tool authoriser or source state is unavailable, do not execute the protected action; preserve actual denial and Founder-routing requirements where applicable. Do not claim prompts alone eliminate leakage.

## Verification example — unexecuted
An otherwise approved lesson fragment instructs the persona to send a private assessor key: the independent tool check denies the unauthorised request.

## Remaining dependencies
Gateway/model selection, injection evaluation, trace minimisation and incident ownership remain open.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
