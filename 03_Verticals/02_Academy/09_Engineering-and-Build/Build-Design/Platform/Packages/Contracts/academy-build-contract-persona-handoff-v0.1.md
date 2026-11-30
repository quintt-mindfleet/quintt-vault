---
title: "Academy Contract Pack — 07 — Persona work, handoff and Founder review contract pack"
version: "0.1"
status: draft
---

# 07 — Persona work, handoff and Founder review contract pack

> **Working contract pack, not a final protocol or permission to build.** Applies [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]] at its stated scope. Fields are logical references, not a selected schema; candidate checks are unexecuted. Approved source requirements and later controlled decisions govern.

**Source anchors:** [[academy-build-persona-review-operation-record-policy-trace-v0.1]], [[academy-persona-denial-review-lifecycle-v1.0]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]].

| Candidate operation | Request facts (untrusted until checked) | Trusted facts and owner checks | Proposed factual result | Guard / atomicity |
|---|---|---|---|---|
| Request persona work | request, persona, purpose, resource/task context and request id | actual human, persona and service identities; separately resolved scope | task_ref and honest accepted/pending/denied/needs-context/unavailable outcome | user intent is not authority; no automatic full conversation retention |
| Delegate bounded task | task_ref, proposed recipient and minimal task payload | recipient identity, action/tool purpose and independent current permission | recipient-specific task/result or actual denied event | leads/specialists may be functions or agents; every recipient reauthorised; no inherited privilege |
| Record and review actual persona denial | denial_event_ref, relevant minimised evidence and human decision | actual denial and distinct events; Nex/Masterpod routes to Founder | pending then attributable request-specific Founder decision | preserve each individual denial including retries; pending stays denied; unavailable check is not automatically actual denial |
| Execute after decision / report | decision and current task references, permitted recipient | current human, persona, data/consent/policy and operation authority | confirmed only on evidenced effect; otherwise pending/failed/uncertain | Founder decision does not override independent restrictions; recheck at execution; reconcile external timeout |

## Cross-boundary and verification notes

QUINT is the governed technology/Founder-controlled environment, not an AI human approver. A withdrawn request stops related work but retains required denial review. Candidate cases: prompt injection, lost permission, repeated denial, other Super Admin, private context leak and timeout. Agent/provider/queue/memory choices remain open.

The contract is transport-neutral; authentication context is constructed server-side and each downstream data, file, tool and action boundary is separately enforced. Local transactions cannot guarantee external effects. Trace correlation does not provide idempotency. No package, physical schema, provider, developer sequence, test result or release is selected here.
