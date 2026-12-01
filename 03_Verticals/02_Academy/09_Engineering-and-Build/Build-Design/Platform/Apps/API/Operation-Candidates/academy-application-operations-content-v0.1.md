---
title: "Academy Application Operation Candidates — Curriculum and learner access operations"
version: "0.1"
status: draft
---

# Curriculum and learner access operations

**Logical owner(s):** Curriculum / Learning / Persona. Sources: [[academy-logical-record-content-v0.1]]; [[academy-handoff-source-retrieval-v0.1]]; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope. Controlled source decisions and prior contract packs prevail.

| Candidate operation | Request facts (not a wire schema) | Trusted owner checks | Factual outcome / evidence | Important boundary |
|---|---|---|---|---|
| Resolve published lesson | Learner/programme/lesson request, active context and intended purpose. | Current entitlement, approved source/version and independent database/asset permissions. | Return the minimum authorised published content reference or an appropriate pending/denied/unavailable result. | Draft, withdrawn, direct object link or index match is not itself permission. |
| Record authorised learning progress | Authenticated learner, programme/version and actual permitted learning activity. | Current access, authoritative lesson/version and permitted progression. | Record attributable progress or an honest pending/unknown outcome. | Progress is distinct from formal assessment; corrections/version continuity remain open. |
| Publish or withdraw content | Source/version and requested change by the permitted human reviewer. | Review authority, source lineage and applicable publication/correction rules. | Record human decision and source/version state with dependent update intent. | A persona suggestion cannot silently rewrite content; database and index/object propagation are not one atomic transaction. |
| Retrieve knowledge for persona task | Identified persona, user, purpose, current context and bounded source query. | Approved source admission/version, independent user/persona/resource/tool permission and current policy. | Return minimum authorised source or safe unavailable/denied outcome. | General model knowledge is not Academy policy; actual persona denial remains blocked and routes via Nex to Founder. |

**Design boundary:** This is a logical application operation catalogue, not approved endpoint paths, HTTP verbs, field types, database schema or an access grant. Actor, resource, purpose and current policy must be independently enforced. Exact protocol, errors, operation ownership, idempotency, retention and evidence are open. Examples are unexecuted; no development, real data access or release is authorised.
