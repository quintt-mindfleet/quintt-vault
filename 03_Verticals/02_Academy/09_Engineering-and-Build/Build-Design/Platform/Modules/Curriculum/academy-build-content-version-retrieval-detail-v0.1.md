---
title: "Academy Detailed Build Design — 5. Curriculum publishing, retrieval and learning state"
version: "0.1"
status: draft
---

# 5. Curriculum publishing, retrieval and learning state

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-data-design-content-learning-v1.1]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]], [[academy-user-experience-and-journeys-v0.5]].

### Candidate records and responsibilities
Curriculum owns authoritative DB lesson content, programme/lesson structure, source lineage, review and publication references; Learning owns separate account/version progress, practice and completion evidence. Candidate content version facts: programme and lesson identifiers, version, source reference, review evidence, state, allowed access classification and publication/withdrawal time. Asset records reference separately secured objects; possession of a reference is not authority. Personas access only independently authorised content relevant to their purpose.

### Operations
| Operation | Preconditions and required effect |
|---|---|
| Draft or revise content | Authorised writer creates a version without silently changing an existing published learning version. |
| Review and publish | Authorised review approves the exact source/version; authorised publication records the effective version and evidence. UI, roles and transition details remain open. |
| Retrieve learning content | Verify current account, programme, lesson/version, eligibility and permitted purpose before returning minimal authorised material; free first two AG/FDE lessons require verified email and have no teaching persona. |
| Update progress | Authorised learner activity against same account and programme version; progress and formal assessment remain distinct. Trace corrections separately. |
| Persona retrieval | Independently evaluate persona, user, programme, resource and purpose; permitted relevant content only. Search/index results cannot grant access or override withdrawn versions. |
| Withdraw/correct version | Authorised, traceable action; protect dependent learners and evidence; version transition/rollback policy requires design. |

### Verification and dependencies
Exercise cross-org/role retrieval, stale search results, unauthorized assessment keys, free-to-paid progress, revoked entitlement, correction and withdrawn content. Test file access separately from database access and treat retrieved material as data, not instructions. All checks unexecuted. pgvector, embedding models, index-ready behaviour, source admission/withdrawal mechanics, exact current version policy and asset storage implementation remain open.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
