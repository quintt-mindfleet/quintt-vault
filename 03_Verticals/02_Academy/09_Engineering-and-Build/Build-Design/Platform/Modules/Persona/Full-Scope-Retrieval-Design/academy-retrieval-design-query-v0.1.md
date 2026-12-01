---
title: "Academy Full-Scope Retrieval — Authorised retrieval and live fact flow"
version: "0.1"
status: draft
---

# Authorised retrieval and live fact flow

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

## Proposed operation
1. Establish initiating authenticated human or other permitted actor, persona/service identity, task and purpose, applicable programme and organisation context. Delegation is bounded; a lead does not transfer privileges. Determine whether a current structured fact or approved source material is needed; a mutable operational fact goes to its owner rather than relying on a stale index.
2. Ask policy and source owners for an enforceable candidate scope before search. Do not search broadly then rely only on an LLM to filter results. If the search engine cannot enforce the required scope before candidates and metadata are exposed to the processing component, use a suitably isolated, independently authorised path or do not perform the search. Labels and similarity alone are not a boundary.
3. For each candidate, independently verify current source state, exact authorised version, admission for this purpose, initiating actor, persona, relationship and object access. Filter also snippets, counts, titles, identifiers, scores and citations; even their existence can be sensitive. Policy outage or indeterminate status means no disclosure. Preserve actual persona denial and route through Nex/Masterpod to Founder; retries may group but each event remains attributable.
4. Fetch the minimum bounded text or object through its owner and recheck before material is delivered to a model, tool or user. For a separately authorised output, validate provenance, permissible scope and current source/permission again prior to release. If a required recheck cannot be made, suppress affected output. A reference, model statement or citation is not authority.
5. If authority is revoked after data has already reached a provider, there is no technical recall of what was already disclosed; stop further processing where possible and apply approved incident/contractual procedures. A pre-send check reduces, but cannot eliminate, the race without an enforceable coordinated mechanism. Do not claim absolute instantaneous revocation.

## Result semantics
Return permitted, no permitted result, denied, source stale/withdrawn, policy unavailable or processing failure as appropriate to internal authorised operations; externally avoid distinguishing secret object existence. No result is not proof a fact is false. Model output must distinguish approved curriculum, user-supplied input, general explanation and inference; lack of suitable evidence means uncertainty or a suitable human route rather than invented policy.

**Unexecuted probes:** cross-organisation query with revealing title; policy fails during result creation; user authority revoked between retrieval and model send; a withdrawn lesson ranks first; current payment is requested from an old embedding. None may cause unauthorised disclosure or an invented current status.

**Open:** consistent evaluation and revocation mechanism, external error shape, search technique, pagination, ranking and handling in-flight provider calls.
