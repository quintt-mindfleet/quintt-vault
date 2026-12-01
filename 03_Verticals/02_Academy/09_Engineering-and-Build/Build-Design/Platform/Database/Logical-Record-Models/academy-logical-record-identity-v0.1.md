---
title: "Academy Logical Record Model — Identity and contextual authority"
version: "0.1"
status: draft
---

# Identity and contextual authority

**Logical owner(s):** Auth / Organisations. Sources: [[academy-build-data-identity-assignment-integrity-v0.1]]; [[academy-data-lifecycle-identity-v0.1]]; [[academy-quality-requirements-batch-approval-v1.0|D-580]] approves quality requirements at working scope. This expands earlier working record/integrity packs; existing controlled decisions prevail.

| Conceptual record | Minimum facts / relationships to resolve | Ownership and transition condition | Important invariant / limit |
|---|---|---|---|
| Account and verified address | Account reference; claimed address reference; verification outcome/source and time where verified. | Account owner and authorised identity process; address proof does not itself establish organisation membership. | Do not infer address existence, verification or recovery permission from sending a notice. |
| Organisation relationship | Account, organisation, relationship scope; effective/revoked status and attributable source. | Organisations owns relationship; Auth establishes trusted active context from current evidence. | Personal and sponsored contexts stay distinct; a stale membership cannot authorise delayed work. |
| Role assignment | Subject, approved template/version, scope, assigning human and applicable effective/revoked evidence. | Authorised human assignment activates standard policies and dependencies within existing rules. | Persona recommendations do not assign roles; reporting does not grant manager private data or all permissions. |
| Action decision evidence | Actor, purpose, action/resource, context/policy version and outcome reference, minimised by policy. | Relevant policy/resource owners check current permissions independently at each boundary. | Missing/unavailable required context is not an allow; persona actual denials follow the separate Founder review path. |

**Open design:** Exact identity proof, delegation matrix, recovery, role history retention and policy representation remain open.

**Boundary:** These are logical fact groupings, not a table list, wire contract, physical keys, column types, mandatory nullability, SQL or permission grant. Record/event histories and current views may later be represented differently. Field minimisation, actual schema, authority, retention and independent DB/file/tool enforcement require approval. Candidate tests are unexecuted; no development or data processing authorised.
