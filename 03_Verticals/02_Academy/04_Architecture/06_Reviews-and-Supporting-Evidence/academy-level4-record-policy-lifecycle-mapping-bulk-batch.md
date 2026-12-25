---
title: "Academy — Level 4 record policy and lifecycle mapping bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-record-policy-lifecycle-mapping-bulk-batch]]"
---

# Level 4 bulk batch: candidate record policy and lifecycle mapping

## Authority and limits

D-535 records Founder approval of the [[academy-level4-field-disclosure-communications-bulk-batch|field disclosure and communications extraction]] at its stated scope. This Founder-approved working map (D-536) connects all 39 existing domain-record candidates and four shared candidates from the [[academy-level4-data-fields-lifecycle-bulk-batch|approved data-field extraction]] to **candidate** logical policy-class and lifecycle leads. It complements the [[academy-level4-action-resource-boundaries-bulk-batch|59-action resource map]]; it does not select an exhaustive record schema, create grants, implement policies or prove field-level legal disclosure. Onboarding remains deferred. Earlier timing and other decision options remain unselected.

EP references below point to [[academy-postgresql-enforcement-policy-design|policy classes EP-01–12]], not completed SQL/RLS. Named read/write routes are shorthand **subject to the exact approved source action cells, current actor, scope, purpose, restrictions, exceptions, assignment, entitlement, privacy and other conditions**; where there is no action-specific authority, no new permission is inferred. A candidate policy lead is not a security test or proof of sufficiency. Database, file/audio/object, service, provider and tool controls must be checked independently; proposed record references are not authority. Lifecycle/legal basis/retention, human operational capacity, applicable field approval and physical mapping remain open.

## 1. Candidate record → scope/action/policy mapping

The source field list, keys, conditionality and source constraints remain in the linked data-field extraction and underlying controlled proposals; this map does not rewrite them. Rows have one resource-policy mapping per candidate, not one row per legal permission or atomic requirement.

| Candidate | Candidate EP leads | Scope to establish | Selected source-backed action boundary | Independent condition / unresolved boundary |
|---|---|---|---|---|
| `account` | EP-01 | Actual account and actor; direct vs sponsored. | Self-scoped read; controlled account-state change. | Same person cannot bridge accounts; recheck current scope. |
| `address_association` | EP-01/09 | Account + associated address. | Own approved address action; current active address for ordinary messages. | Uniqueness, proof eligibility, privacy-safe conflicts and no old-history transfer. |
| `organisation` | EP-02 | Organisation + actual actor/action. | Source role and scope govern profile and verification status. | Verified organisation does not prove actor authority; sensitive billing needs independent checks. |
| `org_verification` | EP-02/09 | Organisation + registrant + evidence/reviewer. | Authorised registrant status and separately authorised human decision. | Evidence is not public profile; no timed auto-approval or automatic PAN/GST. |
| `role_assignment` | EP-01/02/08 | Actual actor + current scope + effective assignment. | Approved action-specific appointment/revocation authority. | Revoke stops dependent access; no peer/self-promotion or assumed ownership transfer. |
| `address_proof` | EP-01/09 | Account, proof phase and eligible address. | Authorised proof operation; current A first before B. | No plain proof secret in trace; expiry/attempts/security remain undecided. |
| `account_request` | EP-01/09 | Account + verified requester + request type. | Own request; separately authorised human review/execution. | No automatic release or erasure; lawful retention and rights review. |
| `invitation` | EP-02/03 | Organisation + learner + invitation state. | Owner/admin or specifically delegated coordinator issues; learner accepts own. | One seat, selected programmes, seven-day rule; protect address enumeration and race. |
| `invitation_programme` | EP-02/03 | Invitation + selected programme. | Invitation-authorised selection and separately scoped status. | Selection is not entitlement activation or permission to study. |
| `seat_allocation` | EP-02/03/09 | Organisation + seat + invitation/account. | Action-specific allocation/removal and scoped status. | One learner seat may carry several programme entitlements; protect last-seat race. |
| `programme_entitlement` | EP-03/09 | Account + programme + optional sponsored seat. | Own status and independently authorised management/action. | General management is not paid activation; verified payment/prerequisites independently checked. |
| `completion_verification` | EP-03/05 | Account + programme + verifier/evidence. | Human-authorised verification; minimum permitted status to prerequisite consumer. | Verified AG completion distinct from certificate, progress or outside credential. |
| `credit_event` | EP-02/03/09 | Organisation + programme + formal removal. | Owner/admin authorised removal, separately scoped credit/finance handling. | Suspension not removal; weights, precision and financial terms open. |
| `payment_record` | EP-09 | Purchase + actual buyer/org + verifier. | Trusted verification or authorised manual verifier; permitted status view. | Browser assertion is not proof; independent activation action and privacy. |
| `payment_attempt` | EP-09/08 | Payment + individual provider/reconciliation attempt. | Trusted adapter/reviewer and independently scoped evidence view. | Preserve attempts, prevent duplicate effects; uncertain external outcome needs reconciliation. |
| `programme_version` | EP-04 | Programme + approved version + source. | Authorised programme change/publish; learner only permitted access. | Approval, publication and entitlement distinct; no silent enrolled-version migration. |
| `lesson_version` | EP-03/04 | Programme version + lesson + revision. | Approved publisher; authorised learner/persona content access. | Preview vs paid/sequence/prerequisite and protected content checks. |
| `script_version` | EP-04/07 | Lesson + approved script/version. | Authorised script approval and separately scoped persona/delivery access. | Source conflict and rights reviewed; later script not automatic authority. |
| `audio_revision` | EP-04 | Script + audio/QC/approval + object. | Authorised QC/publish and independent object read. | A planned key is not an uploaded object; file permission independent. |
| `learning_progress` | EP-03/08 | Account + lesson version + activity. | Own permitted progress; scoped approved sponsor report; authorised correction. | Not a formal pass; no cross-account copy, trace correction and credit impact. |
| `learning_preference` | EP-06 | Account + optional purpose + programme context. | Own inspection/correction/removal and independently authorised optional use. | No default sensitive circumstances, full chat or account/persona transfer. |
| `preference_control` | EP-06 | Account + purpose. | Own applicable preference action and separately authorised enforcement. | Stopping optional use does not delete required assessment, progress or audit. |
| `assessment_case` | EP-05 | Learner account + programme version + standard. | Own permitted case; specifically authorised assigned human review. | Progress or AI advice not a formal decision; sponsor only approved status. |
| `submission` | EP-05 | Case + revision + evidence object. | Own submission; current assigned authorised assessor access. | File access independently checked; preserve valid pre-expiry receipt and protected answers. |
| `review_assignment` | EP-05/08 | Case + human reviewer + scope. | Quintuple-authorised assignment and current scoped use. | Faculty alone insufficient; no self-assessment; recheck revocation at action. |
| `assessment_decision` | EP-05/08 | Case + current assignment + human decision. | Assigned independent human decision; controlled correction/challenge. | AI ratings advisory; decision distinct from verification/issuance. |
| `fqp_candidate_path` | EP-10 | Candidate account + programme/pathway/role. | Candidate own permitted facts and authorised qualification reviewer. | AG FQP and experienced FDE entry gates differ; qualification is not assignment. |
| `fqp_evidence` | EP-10 | Candidate path + task/version + evidence. | Candidate own permitted submission; authorised reviewer and object check. | Fictional pre-check, observed work and AI interpretation must not be conflated. |
| `supervised_demo` | EP-11 | Candidate + role + learner case + safeguards/supervisor. | Independently authorised bounded case, purpose and current supervision. | Stop affected access when required safeguards withdrawn; learner decision remains separate. |
| `certificate` | EP-05/08 | Account + programme/version + decision. | Own earned access; separately authorised issuance/correction/revocation. | Status view does not issue; earned B2B certificate separately retainable. |
| `challenge` | EP-05/08 | Subject + requester + scoped human reviewer. | Eligible subject request and authorised conflict-managed review. | No automatic revocation; controlled reasons, notice and review. |
| `persona_charter` | EP-07/08 | Named persona + approved charter version. | Human-controlled approval/review; independently scoped access. | Charter not runtime grant; persona cannot self-modify authority. |
| `task_request` | EP-07/12 | Persona/service/human + purpose + task + applicable account/org. | Independently authorised request and minimum result. | No inferred tenant or inherited privilege; missing required context blocks. |
| `handoff` | EP-07/12 | Task + sender + recipient + purpose. | Independent recipient/action and separately permitted minimal context. | No default full conversation transfer; disclosure/learner approval as required. |
| `trace_event` | EP-08/12 | Actual actor + purpose + event + scoped review. | Authorised minimal event write, scoped review and controlled correction/disposal. | No persona self-edit; default no full transcript; legal retention open. |
| `denial_event` | EP-08/12 | Actual denied persona request + each event. | Enforcement captures and routes each to Founder via Nex/Masterpod. | Related retries may group but individual events remain; outage not automatically denial. |
| `denial_review` | EP-08/12 | Specific denied request + current context/withdrawal. | Authenticated Founder decision with independently scoped evidence. | More info not approval; approval not automatic execution; withdrawal stops work. |
| `support_request` | EP-09/12 | Own requester + account/case + purpose. | Own appropriate status; authorised human/support scope and sharing. | No blanket chat export, support override, staffing guarantee or response deadline. |
| `safety_pause` | EP-08/12 | Scope + actual authorised pause/restart actor. | Founder or separately authorised pause; Founder-approved restart. | Flag in-flight results; no automatic replay, live switch or appointed operator inferred. |
| `actor_identity` | EP-01/07 | Distinct human/persona/service actor. | Authenticated actor and separately controlled identity operations. | Actor identifier or model is not a credential or grant. |
| `object_reference` | EP-04/05/07 | Object category + owner scope + purpose/version. | Independently authorised category-specific storage access. | Opaque reference is not download permission; no credentials in reference. |
| `operation_receipt` | EP-08/09 | Actual actor + operation + scope + retry key. | Authorised state-changing operation and independently checked prior result. | Fingerprint excludes secret/full content; null-scope uniqueness and retention open. |
| `dispatch_intent` | EP-08/09 | Source event + purpose + current authorised recipient. | Separately authorised send and scoped factual delivery status. | No inference of queue durability or delivery; communications requirements remain draft. |

## 2. Resource and action completeness boundaries

1. **Source role cells:** the Identity matrix has 59 source actions, with exact cells/conditions in the approved action map. This record-oriented map does not repeat them or assert every action can operate on every related record. In particular L3I-17 management does not override L3L-52 paid activation; L3J-26 report view and L3J-27 export differ; L3K-36/37/38 protect raw answers, private conversations and private notes.
2. **Protected file, external service and privileged paths:** a PostgreSQL row policy cannot by itself secure object storage, audio, model provider, tool, email or administrative service path. A `object_reference`, chat link or audio key does not confer access. Explicitly design current context, owner/superuser/`BYPASSRLS`, maintenance, background and pooled connection controls; no SQL or mechanism has been selected.
3. **Lifecycle-specific facts:** required vs conditional proposal fields vary by state. An approved org review, verified payment, individual learner start, receipt of evidence, authorised human outcome and actual delivery are different facts. Selection of table keys, state enumerations, operation atomicity and legal retention is unresolved.
4. **Privacy and communication:** approved role action and source condition are not blanket approval of all candidate fields. Actual report field list, purpose, legal basis and independently authorised output remain to be decided. Existing communications catalogue, common delivery contract and messages remain drafts, not approved or operational.
5. **People and control:** persona, human, model and service identities are separate. Every actual denied persona request remains denied and routes to Founder via Nex/Masterpod; related retries retain individual events. Missing context or unavailable checks differ from an actual denial. Failed mandatory trace/permission stops affected work absent separately approved alternative; no queue durability or kill switch is claimed.

## 3. Candidate cross-family positive/negative verification — unexecuted

| Case | Intended boundary |
|---|---|
| One person, two separate accounts, authorised own direct read and sponsored role attempt to read direct history | Own action may proceed only within current account; sponsored role does not transfer/read personal history. |
| Verified organisation, specifically delegated coordinator and final available seat | Conditional action checks delegation, payment, address and seat; prevent competing duplicate reservation. |
| Super Admin manages entitlements and learner sees own status | Apply both distinct source actions and all conditions; general management does not establish payment or activate by itself. |
| Sponsor sees approved progress/outcome but requests raw submission or private Tutor conversation | Apply separately scoped L3K-33/34 vs L3K-36/37; no sponsor grant under protected information rows. |
| Assigned human assessor's assignment expires before protected file download or decision | Independently check current assignment at affected database, file and decision boundaries; block when absent and preserve trace. |
| Candidate demo loses supervision | Stop affected protected learner-case access; FQP status/qualification alone is not a safeguard or learner-assessor assignment. |
| Persona handoff or tool executor after actor revocation | Each recipient, tool and current action checked independently; no inherited sender privilege or blanket chat. |
| Actual denial, trace outage, later withdrawal and Founder decision | Do not claim failed trace durable; preserve review obligation and block affected work; no automatic execution after withdrawal. |
| Queued ordinary message, then active address changes | Recheck current authorised recipient at send; preserve approved narrow B exceptions; distinguish send/accepted/delivered/unknown. |
| Correction/disposal request for assessment or trace | Apply independently authorised process and legal retention; preserve necessary historical evidence, without assuming immutability forever or automatic erasure. |

## 4. Outstanding design and specialist review

Next work is actual source-linked policy/operation coverage for non-matrix persona, support and file flows; precise resource/field and state-specific constraints; current reporting-field and communications approval; programme/version linkage and transaction clocks; qualified privacy, financial and security review; and human operating/capacity decisions. Not every item needs a Founder decision, and discussion options have not been selected. This draft does not establish full Level 4 completion, a 43-table production schema, implemented controls, tested behaviour or release authority.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
