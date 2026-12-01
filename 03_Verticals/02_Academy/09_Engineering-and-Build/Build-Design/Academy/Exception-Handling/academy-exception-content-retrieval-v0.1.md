---
title: "Academy Exception Handling — Content, retrieval and protected-source exceptions"
version: "0.1"
status: draft
---

# Content, retrieval and protected-source exceptions

**Selected operational design, not a live process.** Sources: [[academy-handoff-source-retrieval-v0.1]]; [[academy-corpus-and-persona-knowledge-boundary-v1.2]]; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves selected handoff details at working scope only. Existing controlled policies prevail.

| Trigger | Safe immediate treatment | Information to affected people | Ownership and evidence / open work |
|---|---|---|---|
| Published source is materially wrong | An authorised human approves a correction or withdrawal; do not silently rewrite from a persona suggestion. | Affected users receive only approved information about the applicable version and any later-notification decision. | Content owner keeps source, decision and version lineage; assess scripts, audio, enrolled versions and affected learners. |
| Index contains withdrawn or unapproved material | Do not treat a search hit as authority; verify current source/version and user/persona purpose before use. | If approved material cannot be verified, present a truthful unavailable or pending state without protected content. | Source/index owners track propagation status; reindex strategy, cache invalidation and enrolled continuity remain open. |
| User or persona requests protected material outside scope | Block the protected action independently at database, file and tool boundaries as applicable. | Avoid exposing assessment keys, private assessor guidance or another organisation’s data. | Actual persona denial is retained and routed through Nex to Founder; an index match or prompt is not permission. |
| Provider/model or source is unavailable | Do not fabricate Academy policy or transmit protected information to an unapproved fallback. | Explain the limited availability and any separately approved alternative. | Operations records the outage and recovery evidence; fallback model/provider, data handling and escalation remain open. |

## Boundaries

These are draft logical treatments, not a promise of response time, a complete incident catalogue, notification templates or permission to access personal data. Role names describe functional ownership, not pre-approved individuals or blanket rights. Final human authority, escalation, retention and user experience require approval; examples remain unexecuted. No development or deployment is authorised.
