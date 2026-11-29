---
title: "Academy — Component specification — payment, notices, storage and operations (CMP-22–25)"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-component-spec-payments-operations-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-payments-communications-detailed-specification-v1.1]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]", "[[academy-cross-system-service-contracts-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/System-Specifications/academy-component-spec-payments-operations-v1.0.md"
tags: [academy, developer-requirements, component-specification, locked]
---

# Component specification — payment, notices, storage and operations (CMP-22–25)

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Operations and obligations

| Operation | Required inputs and independently checked outcome | Failure and unresolved detail |
|---|---|---|
| Verify payment | Trusted provider evidence or authorised manual invoice verification; establish payment fact separately from entitlement, completion or qualification. | Forged client success does not grant access; prevent duplicate financial/access effects; reconcile uncertainty and do not demand repeat payment merely for delayed access. PC-03–05; SC-05. |
| Send notice | Purpose, authorised recipient/account, current active address and minimum permitted content. Record factual attempt/status. | Ordinary mail targets active address; secondary only under approved verification/renewal/recovery exceptions. Queued is not delivered; no unsupported service time. PC-08–12; SC-11. |
| Enforce storage/model boundary | PostgreSQL enforces applicable policies for protected data held there; files, service actions and tools have independent checks. Evaluate approved provider/task, purpose and data location separately. | AWS-first and S3 intended do not select a production topology; India learner-data storage/AI processing direction and fictional-project exception remain. IO-01–06. |
| Monitor and recover | Authorised operations actor and purpose, scoped resource, event/outcome and necessary evidence. Backups, restore, incident and safety procedures need controlled review. | Backup is not proven recoverability; no resource inventory, migration, restore or release claimed. Avoid full-chat monitoring and indefinite retention. IO-07–14. |

Razorpay is a direction, not proof of integration or an approved pricing schedule. The recorded AWS credits are historical financial evidence, not evidence of running resources or a budget.

## Candidate checks — not executed

1. Duplicate payment notifications → retain attempts but no duplicated financial or access effect; reconcile uncertain result (SC-T06).
2. Ordinary notice targets inactive secondary → do not send under ordinary flow (SC-T12).
3. Database read is authorised but file access is not → file boundary independently blocks it (SC-T02).
4. Backup exists without restore evidence → do not claim recoverability or gate passage (IO-T08).


## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
