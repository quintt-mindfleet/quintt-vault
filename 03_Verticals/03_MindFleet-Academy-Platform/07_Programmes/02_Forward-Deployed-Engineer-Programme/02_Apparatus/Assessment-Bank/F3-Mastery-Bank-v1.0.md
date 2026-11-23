---
title: "F3 Mastery Bank — Enterprise Integration and Architecture"
type: assessment-bank
programme: fde
strand: F3
strand_title: "Enterprise Integration and Architecture"
units: ["U6", "U7"]
doc_kind: fde-apparatus
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
apparatus_type: mastery-bank
item_counts:
  mcq: 54
  sa: 18
  per_unit: {mcq: 27, sa: 9}
  per_chapter: {mcq: 9, sa: 3}
mastery_gate: 0.95
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Assessment-Bank/F3-Mastery-Bank-v1.0.md"
tags:
  - fde-apparatus
  - assessment-bank
  - strand-F3
  - mcq
  - short-answer
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F3-Strand-Register-v1.0]]"
---

# F3 Mastery Bank — Enterprise Integration and Architecture

> **`agent_scope: internal-exclude`.** This document contains answer keys and must never enter the Tutor's C3 index. The Assessment Engine strips `correct_option` and `canonical_answer` before delivery.
>
> **Coverage:** Strand F3, Units U6 and U7 — 54 MCQ (27 per unit, 9 per chapter) and 18 SA (9 per unit, 3 per chapter), per Blueprint §4.3. Mastery gate 95% per unit, best-attempt-per-item, unlimited retries.

---

## §1 — Item Convention

| Field | Rule |
|---|---|
| `item_id` | `F3-U{unit}-{MCQ\|SA}-{nn}` — zero-padded, stable, never reused |
| Distractors | Each must be a plausible misreading of the chapter, not filler |
| Answer distribution | Balanced at authoring by measured permutation, not asserted afterwards |
| SA | Formative only; `canonical_answer` revealed post-submit (AE-D4) |
| Positional language | Never used in a rationale — see the note below |

**Two authoring notes carried forward, both from defects that actually happened.**

*First, the answer-clustering defect.* It occurred in Strand F1's bank (31 of 36 on option B) and recurred in F2's first draft (51 of 54 on B), in both cases because the items were written with the correct answer first and the key was never rebalanced. This bank was written with the key at A and then permuted to a **pre-declared letter sequence**, so the distribution is a consequence of the plan rather than of habit. §5 states the measured result.

*Second, positional prose.* The F2 repair found an item whose rationale said "the first two … the third", which the permutation silently falsified. Every rationale below names concepts rather than positions, and the finished file was scanned for positional references before commit. **A permutation that is not followed by a positional scan produces a bank that contradicts itself.**

**Strand-specific note.** F3 is a demonstration-and-design strand (Blueprint §8.2). Items therefore test judgement about checkable claims — appraisal of a design, a manifest, a plan — rather than recall of syntax. Where an item asks for a number, it asks for the number that makes a claim testable, not a value to be memorised.

---

## §2 — Unit U6 — Jurisdiction, Duplication, Authority

### §2.1 MCQ — 27 items

**F3-U6-MCQ-01** — A team adds a synchronous call from their order service to a tax calculation service, replacing a nightly batch. Which pair of consequences is inherent to that change rather than to the implementation?

- A. The order service's availability becomes bounded by the tax service's, and end-to-end latency becomes the sum of both
- B. The order service becomes slower to deploy and the tax service needs more storage
- C. The two services now need a shared database and a shared deployment pipeline
- D. The batch report becomes unavailable and the tax service needs a message broker

`correct_option: A` — Synchrony multiplies availability (both must be up) and sums latency. The other options describe incidental implementation choices, not properties of the coupling decision.

**F3-U6-MCQ-02** — An integration must not lose a payment confirmation, and the provider guarantees at-least-once delivery. What does the receiving system have to supply that the provider cannot?

- A. A deduplication mechanism keyed on the provider's retry count
- B. A stable identity for the intent plus a consequence that is idempotent on that identity
- C. A synchronous acknowledgement before the provider's timeout
- D. A dead-letter queue with manual review

`correct_option: B` — At-least-once guarantees delivery, not singularity. Exactly-once has to be constructed at the receiver as *effect* idempotency over a stable intent identity. Retry counts are attempt-derived and change between deliveries, so keying on them does not deduplicate.

**F3-U6-MCQ-03** — Under DPDPA 2023 §16, cross-border transfer is permitted except to countries the Central Government notifies as restricted. What architectural consequence follows?

- A. Transfers are prohibited by default and each destination needs an exemption
- B. All personal data must be stored in India
- C. Destinations must be a configuration value that can change without a code change, and monitored
- D. Transfers are unrestricted because the list is empty

`correct_option: C` — An open list with a negative exception means the lawful set of destinations can change by notification. That makes routing a configuration property subject to ongoing monitoring, not a constant compiled into the code.

**F3-U6-MCQ-04** — Which statement about RBI's payment-system-data direction is accurate?

- A. Payment system data may be stored abroad if the primary processing stays in India
- B. The direction applies to all customer data regardless of type
- C. The direction was superseded by DPDPA 2023 and no longer binds
- D. Payment system data must be stored only in India, and the Master Direction adds governance, audit and outsourcing obligations on top

`correct_option: D` — The 2018 direction requires payment system data to be stored only in India; the 2023 Master Direction layers governance and outsourcing obligations. DPDPA governs a different class and does not displace it — the two stack.

**F3-U6-MCQ-05** — Why does the IndiaAI Mission create no obligations a private firm must satisfy?

- A. Because its outlay is too small to bind anyone
- B. Because it is an executive scheme, not a statute — it funds and coordinates rather than legislating
- C. Because it was superseded by the DPDPA
- D. Because it applies only to government departments

`correct_option: B` — IndiaAI is a CCEA-approved scheme with a stated outlay; it creates no legal obligation on private entities. Treating a funding programme as a regulator is a category error with practical consequences for what you tell a client.

**F3-U6-MCQ-06** — A design fetches identity documents from DigiLocker and stores a copy of each document in its own database "for convenience". What has it got wrong?

- A. Nothing; DigiLocker permits storage for convenience
- B. It should have cached the document in memory instead
- C. It has converted a reference into a copy, taking on the retention, consent and liability obligations attached to holding the document
- D. It should have stored only the metadata

`correct_option: C` — DigiLocker's pattern is reference-not-copy. Storing the artefact moves the data into your retention and consent scope, which is precisely the obligation the reference pattern avoids.

**F3-U6-MCQ-07** — Where must consent for an Account Aggregator data fetch be enforced for the design to be sound?

- A. In the requesting application, before it calls the provider
- B. In the user interface, as a checkbox
- C. In the audit log, recorded after the fetch
- D. At the provider, so the caller cannot fetch without a valid consent artefact

`correct_option: D` — A control in the caller is a promise; enforcement at the data holder is a boundary. This is the same structure as tenancy: the check must live where skipping it is impossible.

**F3-U6-MCQ-08** — Which ordering of a legal stack correctly distinguishes binding force?

- A. Statute, then regulator direction, then executive scheme — decreasing binding force on a private entity
- B. Executive scheme, then statute, then regulator direction
- C. Regulator direction, then executive scheme, then statute
- D. All three bind identically because all are government instruments

`correct_option: A` — A statute binds; a regulator's direction binds within its remit; a funding scheme binds no one outside government. The distinction matters because "there is no law about this" and "there is no obligation" are different claims.

**F3-U6-MCQ-09** — A GSTN integration is designed as a request-response call issued at the moment an invoice is raised. What will go wrong?

- A. Nothing; GSTN supports synchronous submission
- B. The invoice will be rejected because the schema is different
- C. GSTN operates on deadline-driven batch submission, so the design must handle acceptance-versus-processing and late acknowledgement
- D. The call will fail because GSTN requires the taxpayer's consent artefact

`correct_option: C` — The surface's timing model is batch-with-deadlines. Designing it as synchronous confuses acknowledgement of receipt with completion of processing, and leaves the system with no answer for a submission whose outcome arrives hours later.

**F3-U6-MCQ-10** — A dispatch approval times out. The client retries and the warehouse confirms twice. Which three causes must be separated to fix it properly?

- A. Timeout too short, network unreliable, warehouse slow
- B. Missing load balancer, missing queue, missing cache
- C. Bad error handling, poor logging, insufficient testing
- D. No stable identity for the request, no version check on the record, and a non-idempotent consequence

`correct_option: D` — Each of the three is a distinct defect with a distinct remedy: an idempotency key, optimistic concurrency, and an effect that can be re-applied safely. Fixing only the timeout leaves the duplication possible.

**F3-U6-MCQ-11** — An API returns `409 Conflict` on a version mismatch. Why must a client never blind-retry it?

- A. Because the conflict signals that the state the caller acted on has changed, so the correct response is to re-read and re-decide, not to re-send
- B. Because 409 is a permanent error
- C. Because retrying a 409 always causes duplication
- D. Because 409 means the caller is unauthorised

`correct_option: A` — The 409 is a governance control: it says the assumption behind the write is no longer true. Re-sending reasserts a stale assumption. Re-reading and re-deciding is the point of the check.

**F3-U6-MCQ-12** — What does "exactly once" actually describe?

- A. A transport guarantee a provider can offer
- B. A property of the effect, constructed from at-least-once delivery plus idempotent application keyed on intent
- C. A database isolation level
- D. A guarantee that no retry will ever occur

`correct_option: B` — Delivery is at-least-once at best. Singularity of effect is built at the receiver, and it is only true if the key is derived from intent rather than from the attempt.

**F3-U6-MCQ-13** — Why is the idempotency key written **atomically with the effect**, rather than after it?

- A. For performance, since one transaction is cheaper than two
- B. Because the key must be human-readable for audit
- C. Because the database cannot store a key before the effect exists
- D. Because a crash between the effect and the key write leaves a committed effect that a retry will duplicate

`correct_option: D` — The failure window is the whole argument: if the effect commits and the key does not, the retry cannot tell that the work was done. Atomicity closes the window in both directions.

**F3-U6-MCQ-14** — Why must a financial ledger hold immutable decisions rather than updated deltas?

- A. Because replay and reconciliation require what was decided, not only what the total currently is
- B. It is cheaper to store
- C. Because accounting regulations forbid updates
- D. Because immutability improves query speed

`correct_option: A` — A mutable total cannot answer "what did we believe on 21 October". An immutable decision log can be replayed, reconciled and disputed. This is what makes a correction attributable rather than a silent change.

**F3-U6-MCQ-15** — A caller requests a record belonging to another tenant. What should a well-designed API return, and why?

- A. `403 Forbidden`, because the record exists but is not theirs
- B. The same `404 Not Found` as a genuinely nonexistent record, because distinguishing them forms an enumeration oracle
- C. `401 Unauthorized`, because the request must be re-authenticated
- D. `200 OK` with an empty body

`correct_option: B` — Identical absence removes the ability to learn whether an identifier is real. The cost is diagnostic clarity for legitimate users; that is the trade the design accepts deliberately.

**F3-U6-MCQ-16** — Which best describes the "deterministic core, advisory edge" arrangement?

- A. The core is written in a stricter language and the edge in Python
- B. Model calls are cached so their outputs become deterministic
- C. Decisions are made in code that can be tested and replayed; model output may advise but cannot decide
- D. Only the core is deployed to production and the edge runs in staging

`correct_option: C` — Placing consequences in a deterministic core is what makes aggressive degradation possible elsewhere: an advisory component can fail by offering nothing, while a deciding component cannot fail safely at all.

**F3-U6-MCQ-17** — Why is reconciliation described as a feature rather than an apology?

- A. Because two systems will disagree — that is a premise, not a defect — so the mechanism that finds and resolves disagreement is part of the design
- B. Because regulators require reconciliation reports
- C. Because it replaces the need for idempotency
- D. Because it runs nightly and therefore costs nothing

`correct_option: A` — If divergence is guaranteed by the architecture, then a defined process for detecting and resolving it is a requirement. A system without one does not avoid disagreement; it merely does not notice it.

**F3-U6-MCQ-18** — Four contract clauses are named as the minimum for a reliable integration. Which set is correct?

- A. Authentication, rate limit, SLA and error code
- B. Schema, timeout, retry and logging
- C. Identity, versioning, idempotency and outcome envelope
- D. Consent, retention, residency and audit

`correct_option: C` — Identity says which object; versioning says which understanding; idempotency says whether this is a repeat; the outcome envelope says what happened. The others are important but do not decide whether an effect can be safely re-attempted.

**F3-U6-MCQ-19** — An endpoint authenticates the caller, then reads the record, then compares the record's tenant to the caller's. Which defect is the most serious?

- A. The comparison should happen in the database, but this still prevents leakage
- B. The record is read before permission is decided, so another tenant's data has already entered the process
- C. The authentication step is unnecessary if the tenant check is present
- D. The error code will be wrong

`correct_option: B` — The ordering is the defect: there exists a code path in which foreign data was loaded on the strength of a check that had not yet run. Every later defect on that path is then a leak rather than a denial.

**F3-U6-MCQ-20** — What is wrong with a JWT claim `role: admin` being treated as the authorization decision?

- A. Nothing; a signed claim is authoritative
- B. JWTs cannot carry roles
- C. The claim should be encrypted rather than signed
- D. The claim states what was true when the token was minted, not whether this action on this resource is permitted now

`correct_option: D` — Authentication is evidence about the past; authorization is a decision about the present, and the present includes the resource, the action and the current policy.

**F3-U6-MCQ-21** — In a multi-tenant system, which mechanism best ensures that a newly added endpoint cannot leak another tenant's rows?

- A. A code review checklist for tenant filtering
- B. A shared helper function that every handler must call
- C. A row-level policy in the database, bound to a server-resolved tenant context
- D. Per-tenant deployments

`correct_option: C` — The store catches the endpoint nobody reviewed, because there is no path to the data that bypasses the engine. The other options depend on being applied, which is the property that fails with codebase size.

**F3-U6-MCQ-22** — A store query runs with no tenant context bound. What must it return, and what is the property called?

- A. All rows, because no filter was requested — permissive default
- B. The last used tenant's rows — session default
- C. An error, and never data — fail-fast
- D. No rows — fail-closed

`correct_option: D` — Fail-closed is the only safe default: absent context must yield nothing. This is a behaviour to test, not to assume, because a policy written with the wrong default returns everything while appearing correct.

**F3-U6-MCQ-23** — Which pair of authorization models is correctly matched to its use?

- A. RBAC for the coarse gate, attributes or relationships for the fine-grained decision
- B. ABAC for the coarse gate, RBAC for every fine decision
- C. RBAC for fine-grained decisions, because roles can be specific
- D. Only relationship-based models scale in tenancy

`correct_option: A` — A role says "may read invoices"; the attribute or relationship says "and only their own, in an open period". In tenancy the coarse answer is always yes and the fine answer decides everything.

**F3-U6-MCQ-24** — Which set of fields makes an authorization audit record useful?

- A. Timestamp, status code and duration
- B. Subject, action, resource, decision, the rule evaluated and the tenant context
- C. Request body, response body and headers
- D. Model version and prompt hash

`correct_option: B` — A denial needs the rule that produced it to be investigable, and an allowance needs the subject to be attributable. Bodies and durations do not answer either question.

**F3-U6-MCQ-25** — Which is genuinely a limit of a store-enforced tenancy boundary?

- A. It does not follow data that leaves the store — exports, caches, logs and backups need their own control
- B. It cannot be expressed as a schema artefact
- C. It cannot be tested
- D. It cannot be applied to more than one tenant

`correct_option: A` — The policy governs what the engine returns. Anything extracted from the engine has crossed the boundary and carries its own obligations.

**F3-U6-MCQ-26** — A tenant's data exists but the requesting subject lacks access. An engineer argues for `403` for better diagnostics. What is the strongest counter-argument?

- A. `403` is deprecated in HTTP
- B. Differing responses let a caller distinguish existence from inaccessibility, which is exactly the knowledge a cross-tenant attacker needs
- C. `403` leaks the record body
- D. Diagnostics should come from logs, not responses

`correct_option: B` — The oracle is the argument. Diagnostic convenience for legitimate users is real but smaller than the ability to enumerate which identifiers exist.

**F3-U6-MCQ-27** — Which statement best captures why controls belong in infrastructure rather than in code conventions?

- A. Infrastructure tools are better tested than application code
- B. Code conventions are slower at runtime
- C. A control that can be skipped will eventually be skipped; a structural control makes skipping impossible rather than discouraged
- D. Application developers should not handle security

`correct_option: C` — The progression from remembered to structural is the whole claim, and it is a claim about probability compounding with codebase size, not about the competence of developers.

### §2.2 SA — 9 items

**F3-U6-SA-01**
*Stem:* An integration is moving from a nightly batch to a synchronous call. Name the two properties that change by necessity, and one property that changes only as an implementation choice.
*canonical_answer:* Availability becomes the product of the two services — either being down fails the operation — and end-to-end latency becomes the sum of both plus the network. What changes only by choice is everything about the plumbing: whether a shared database, queue or retry mechanism is introduced. The coupling decision forces the first two; the rest is design.
*Marking note:* Both necessary properties plus a correctly identified contingent one.

**F3-U6-SA-02**
*Stem:* A provider guarantees at-least-once delivery. Explain what the receiver must build, and why the key must derive from intent rather than from the delivery attempt.
*canonical_answer:* The receiver must make the consequence idempotent on a stable identity and write that key atomically with the effect. A key derived from the attempt — a retry counter, a delivery timestamp, a transport message id that changes on redelivery — differs between deliveries of the same intent, so the second delivery looks new and the effect is applied twice. Only an identity that the sender and receiver both derive from the intent itself is stable across retries.
*Marking note:* Requires atomicity and the intent-versus-attempt distinction with a reason.

**F3-U6-SA-03**
*Stem:* Explain the three-layer legal stack for an Indian enterprise integration and why collapsing two layers produces a wrong engineering answer.
*canonical_answer:* Statute (DPDPA 2023) creates obligations directly; a regulator direction (RBI on payment system data) creates additional obligations within its remit and stacks rather than replaces; an executive scheme (IndiaAI Mission) funds and coordinates but binds no private entity. Collapsing statute and scheme leads an engineer to treat a funding programme as a source of legal duty, inventing compliance work; collapsing statute and regulator leads the reverse, assuming one regime's rule covers a data class the other governs more strictly.
*Marking note:* All three layers with their binding force, plus one concrete consequence of a collapse.

**F3-U6-SA-04**
*Stem:* A dispatch approval times out and is retried, producing two confirmations. Name the three independent causes and the fix for each.
*canonical_answer:* First, the request has no stable identity, so the retry is indistinguishable from a new request — fixed by an idempotency key derived from the intent. Second, no version check protects the record, so a stale assumption is applied — fixed by optimistic concurrency, where a version conflict returns `409` and is never blind-retried. Third, the consequence itself is not idempotent, so applying it twice changes state twice — fixed by making the effect re-applicable, for example by recording an immutable decision rather than incrementing a counter.
*Marking note:* All three causes with a matching fix; partial credit only if two are distinguished.

**F3-U6-SA-05**
*Stem:* Why is "exactly once" a property of the effect rather than of the transport, and what does that imply for a designer?
*canonical_answer:* No transport can guarantee singular delivery across failures without unbounded coordination; what can be guaranteed is at-least-once. Singularity of consequence is therefore constructed at the receiver by making the effect idempotent on a stable identity written atomically with the effect. The implication is that the designer's obligation is to define what "this same intent" means for every consequential operation, and to record it — not to select a transport that claims to prevent duplicates.
*Marking note:* The construction plus the designer's obligation.

**F3-U6-SA-06**
*Stem:* Name the four defects in an endpoint that fetches a record and then compares its tenant to the caller's, and say which is hardest to see in review.
*canonical_answer:* The record is read before permission is decided; the differing error responses form an existence oracle; the check is a statement one call site can omit; and the query carries no tenant predicate. The fourth is hardest to see, because the code reads as correct — the comparison is present and the branch is present — and the missing predicate is an absence, so there is nothing on the line to notice.
*Marking note:* All four, with a defensible reason for the fourth being least visible.

**F3-U6-SA-07**
*Stem:* What problem does a `403`-versus-`404` distinction create, and what does the system give up by closing it?
*canonical_answer:* The pair reveals whether an identifier exists to a caller not entitled to know, which is an enumeration oracle: an attacker can determine which records are real, and therefore which identifiers are worth attacking or guessing. Closing it means a legitimate user cannot distinguish "you lack access" from "this does not exist", which costs some diagnostic clarity and some self-service troubleshooting. The trade is accepted deliberately because the information is not the user's to have.
*Marking note:* The oracle plus the specific cost accepted.

**F3-U6-SA-08**
*Stem:* A team wants authorization enforced "at the edge, once per request". Give the two situations in which that fails and the layer that catches each.
*canonical_answer:* First, a valid token for the wrong tenant passes the edge — authentication succeeded and authority was never decided — which is caught by the application's policy check and, decisively, by the data layer's tenant predicate. Second, a code path that does not pass through the edge at all, such as a job, a script or a replica read, is never checked — which only the data layer catches, because it is the last thing every read must pass through.
*Marking note:* Both situations with the catching layer named; the data layer is the required answer for the second.

**F3-U6-SA-09**
*Stem:* State the three honest limits of a store-enforced boundary and one control for each.
*canonical_answer:* Data leaving the store — exports, caches, logs, message payloads and backups — carries no policy with it, so each needs its own control, such as scoped export permissions and log redaction. Policy correctness is outside the boundary's reach, since a perfectly enforced wrong policy is a wrong answer, so the control is governance: who may read what, reviewed and recorded. Human bypass access — support tooling, consoles, direct database access — is the most common real-world exposure, so the control is a named, audited break-glass path with access review.
*Marking note:* All three limits, each with a control that addresses it rather than restating it.

---

## §3 — Unit U7 — Shape, Substrate, Rebuild

### §3.1 MCQ — 27 items

**F3-U7-MCQ-01** — A proposal splits a system into seven services. Which question most efficiently tests whether the boundaries are justified?

- A. Whether each service is smaller than a thousand lines
- B. Which of independent change, scaling, failure or ownership each boundary buys, and which of the six costs it accepts
- C. Whether each service has its own database
- D. Whether the team has Kubernetes experience

`correct_option: B` — The four forces are the only returns a boundary offers; the six costs are what it charges. No force means no boundary, regardless of how modern the shape looks.

**F3-U7-MCQ-02** — Which decomposition criterion is being applied when a pricing engine that changes monthly is separated from a content pipeline that changes quarterly?

- A. Separation by noun
- B. Separation by layer
- C. Separation by team size
- D. Separation by rate of change, so each side's interface hides what varies behind it

`correct_option: D` — The boundary is drawn where the rates differ, so a change on one side does not force a release of the other. This is Parnas's criterion, and it survives because it is about what changes rather than what the thing is called.

**F3-U7-MCQ-03** — What is the specific cost of splitting a transaction across two service boundaries?

- A. Atomicity is lost, so the system must supply sagas, compensations, outboxes and reconciliation permanently
- B. Both services must use the same database
- C. One service becomes synchronous
- D. Latency doubles

`correct_option: A` — The database's atomicity does not cross a boundary. Replacing it by hand is not a rare event but standing infrastructure, which is why the accounting must show the boundary buying something worth it.

**F3-U7-MCQ-04** — What distinguishes a modular monolith whose modules are genuinely independent from one that only claims to be?

- A. The modules are in separate directories
- B. The codebase has a documented architecture
- C. Module boundaries are enforced in CI, so one module cannot import another's internals or reach into its tables
- D. The modules have separate test suites

`correct_option: C` — Enforcement is the entire value. A modular monolith whose modules import each other freely is a monolith with extra folders.

**F3-U7-MCQ-05** — A design's deployment diagram does not state the region of its vector store. What is the correct review finding?

- A. A documentation omission to note for later
- B. Irrelevant unless the store holds payment data
- C. Acceptable if the store is encrypted
- D. A blocking defect, because the design cannot be assessed for residency without it

`correct_option: D` — Residency is satisfied or violated at provisioning, so a diagram that omits region is not reviewable against the obligation. Encryption is not a jurisdiction.

**F3-U7-MCQ-06** — Why must a region declaration be asserted by a check rather than trusted to a review?

- A. Because it is a config value with legal consequence and low change friction — it can be edited in seconds by anyone with deploy rights, with no test failing
- B. Because reviewers are unreliable
- C. Because regions are frequently renamed
- D. Because configuration drift is impossible to prevent

`correct_option: A` — The profile that demands a check is high consequence plus low friction. A one-line change that can violate a residency obligation is precisely that, so the build should fail on a mismatch against a per-class allowlist.

**F3-U7-MCQ-07** — A model gateway centralises all outbound model calls. Which statement is accurate about what that buys and costs?

- A. It buys redundancy and costs observability
- B. It buys residency enforcement and costs nothing if replicated
- C. It buys observability, provider swappability and residency enforcement; it costs a shared failure domain for everything model-dependent
- D. It buys lower latency and costs provable residency

`correct_option: C` — One exit point means one place to observe, swap and enforce — and one place whose outage is every feature's outage. The single point of compliance and the single point of failure are the same decision.

**F3-U7-MCQ-08** — Which availability claim is stated properly?

- A. "The system is highly available"
- B. "Two instances behind a load balancer in separate zones, so one process or zone failure is survivable; a region failure is not"
- C. "Availability exceeds 99.9%"
- D. "Redundant by design"

`correct_option: B` — An availability claim is a statement about specific redundancy and its limits. Adjectives and percentages without a mechanism are not auditable and usually overstate what exists.

**F3-U7-MCQ-09** — A system holding India-only payment data proposes cross-region replication for disaster recovery. What is the correct architectural judgement?

- A. Reject it as designed: cross-region replication of that data class is a compliance violation, and the resilience answer must be a standby inside the jurisdiction with a correspondingly longer RTO
- B. Accept it, because availability outranks residency
- C. Accept it if the replica is encrypted
- D. Accept it if the replica is read-only

`correct_option: A` — Where resilience and residency conflict, residency wins, and the honest consequence is a longer recovery time stated in the requirement rather than discovered in the disaster.

**F3-U7-MCQ-10** — Retrieval is unavailable and the assistant answers from parametric memory, fluently and without citing anything. Which property has failed?

- A. Latency budget
- B. Caching efficiency
- C. Designed degradation: an unavailable dependency must never produce a confident answer
- D. Model selection

`correct_option: C` — The dangerous failure is not the outage but the outage the system papers over. Abstention is only honest if each dependency reports its own condition into the response.

**F3-U7-MCQ-11** — What is a landing zone?

- A. A region where the provider has the most zones
- B. The pre-provisioned, policy-bound environment hierarchy into which workloads are deployed, defined before the first workload lands
- C. A container registry
- D. The network segment containing the load balancer

`correct_option: B` — Hierarchy, network, identity and guardrails decided in advance. Made late, each becomes a migration; made early, each is a reviewable line of configuration.

**F3-U7-MCQ-12** — Why is an account boundary stronger than a network boundary?

- A. Accounts are cheaper
- B. Networks cannot be segmented
- C. Accounts have better logging
- D. The account boundary is enforced by the provider's control plane and cannot be crossed by a misconfiguration inside a workload, whereas a network rule can be changed from inside the account

`correct_option: D` — The question is what can defeat the boundary from the inside. That is the same test F3.1.3 applied to tenancy, and it produces the same conclusion: prefer the boundary the enclosed component cannot reconfigure.

**F3-U7-MCQ-13** — A team first writes a default-deny egress allowlist. What do they typically learn from it?

- A. That their design is fully documented
- B. That egress control slows the system down
- C. That it is the first complete list of the system's external dependencies, including two or three they had forgotten
- D. That allowlists are unnecessary once the network is segmented

`correct_option: C` — An allowlist is not a restriction on a known design; it is the mechanism by which the design's true dependency graph becomes known.

**F3-U7-MCQ-14** — Why does a system without a spending ceiling have an unbounded failure mode?

- A. Because costs always increase
- B. Because a runaway loop or retry storm can consume a period's budget with no mechanism to stop it, so the failure's magnitude is set by how long nobody notices
- C. Because providers raise prices without notice
- D. Because budgets are legally required

`correct_option: B` — A quota with an automatic action bounds a failure you did not anticipate. An alert bounds how quickly you learn, which is a different property.

**F3-U7-MCQ-15** — Which property of a long-lived API key is the strongest argument for workload identity?

- A. It is longer than a token
- B. It is harder to encrypt
- C. It requires a key rotation service
- D. It cannot be attributed to a workload and does not expire, so "who did this" has no answer and offboarding is a checklist rather than an action

`correct_option: D` — Attribution and expiry are the two properties that matter. A shared key serves many purposes and records which key, not which workload.

**F3-U7-MCQ-16** — What does the principle "a workload should prove what it is, not what it knows" mean in practice?

- A. The platform issues a scoped, expiring credential to a workload it can verify, replacing a shared static secret
- B. Workloads should store more secrets
- C. Workloads should authenticate users themselves
- D. Credentials should be rotated daily

`correct_option: A` — Identity issued to the workload is verifiable and attributable; a shared secret is knowledge, and knowledge can be copied without the copier becoming the workload.

**F3-U7-MCQ-17** — In federated deploy identity, what does the CI system present instead of a stored cloud key?

- A. An administrator password
- B. A signed token asserting its own identity, which the cloud trusts for a specific repository and branch in exchange for a short-lived session
- C. A shared service-role key
- D. A certificate pinned to the runner's IP

`correct_option: B` — The trust is scoped to the issuer and the claims, so the leak surface moves from a stored key to the CI platform itself, which is smaller and more defensible.

**F3-U7-MCQ-18** — Why is a documented, audited break-glass path necessary even in a strong identity model?

- A. Without it, people build workarounds that are worse — undocumented, unaudited and permanent
- B. It removes the need for role scoping
- C. Providers require it in their terms
- D. It replaces the audit log

`correct_option: A` — Every organisation with strong identity discipline still has an emergency path; the difference is that theirs is logged, reviewed and rare rather than being how work normally gets done.

**F3-U7-MCQ-19** — Which is a genuine limitation of containers as an isolation mechanism?

- A. They cannot be versioned
- B. They cannot run untrusted code at all
- C. They lose state on restart
- D. They share a host kernel, so a privileged container, a mounted host path or a kernel vulnerability collapses the separation

`correct_option: D` — The shared kernel is the boundary's weakness. Containers are for reproducibility and density; isolation belongs to accounts and networks.

**F3-U7-MCQ-20** — Why pin a container image by digest rather than by tag?

- A. Digests are shorter
- B. Tags are not supported in production
- C. A tag can be repointed to different content, so a tag does not identify what actually runs; a digest is content-addressed and cannot
- D. Digests improve pull speed

`correct_option: C` — A tag is a mutable pointer. Pinning by digest is what makes "the image staging tested" a checkable statement about production.

**F3-U7-MCQ-21** — Why does rebuilding an image per environment undermine the value of staging?

- A. It is slower
- B. It uses more registry storage
- C. It cannot be done with containers
- D. Staging tested a different artefact from the one production runs, so its evidence is about a sibling rather than about the release

`correct_option: D` — Build once and promote by digest. The purpose of an intermediate environment depends entirely on both environments running the same bytes.

**F3-U7-MCQ-22** — Which control makes an image's assembly trustworthy rather than merely described?

- A. A README stating the base image
- B. A naming convention for images
- C. A provenance attestation recording which pipeline built the image from which commit
- D. A private registry

`correct_option: C` — Without provenance, "we scan our images" is a claim about a process. With it, the claim is about a specific digest that can be audited.

**F3-U7-MCQ-23** — Why should a request-serving workload and a background workload be deployed as different shapes?

- A. Because a burst of background work would degrade request latency and a deploy would interrupt work in flight, forcing one of the two to be wrong
- B. Because containers cannot run both
- C. Because background work needs no monitoring
- D. Because requests must be synchronous

`correct_option: A` — Requests are answered by many identical processes; work is done by few resumable ones. One shape cannot respect both constraints.

**F3-U7-MCQ-24** — Which is the smallest change that converts an accidental resource into a declared one?

- A. Add it to an inventory spreadsheet
- B. Represent it in the version-controlled definition and verify that applying the definition from scratch produces it
- C. Take a screenshot of its console configuration
- D. Add an alert if it disappears

`correct_option: B` — Declaration means reconstructability, not documentation. The verification step is what distinguishes the two.

**F3-U7-MCQ-25** — After applying infrastructure as code to an empty account, everything comes up green but the system serves no data. What has been misunderstood?

- A. That the plan was wrong
- B. That the database needs more replicas
- C. That the definition must include seed data
- D. That IaC restores the ability to hold data, not the data — source data has a separate recovery mechanism measured by RPO

`correct_option: D` — Green means running, not restored. Infrastructure, configuration, derived data and source data are four layers with four mechanisms and four guarantees.

**F3-U7-MCQ-26** — An engineer fixes an outage by changing a console setting. What must happen before the incident is closed?

- A. Nothing, provided the fix works
- B. The change is written back into the definition, because otherwise the environment has drifted and the next apply will silently revert or destroy it
- C. The console access is revoked
- D. A new ticket is opened for later review

`correct_option: B` — Emergency changes are correct behaviour under pressure; write-back is what stops each one leaving permanent undeclared state. Without it, the definition describes an environment that no longer exists.

**F3-U7-MCQ-27** — A restored replica is mistaken for a backup. What class of failure does the replica fail to protect against?

- A. Deletion, corruption or a bad migration, which propagates to the replica immediately and faithfully
- B. Node failure
- C. Zone failure
- D. Increased read load

`correct_option: A` — Replication protects availability; backup protects correctness. A replica reproduces the mistake in another zone within milliseconds.

### §3.2 SA — 9 items

**F3-U7-SA-01**
*Stem:* A proposal adds five service boundaries to a system that one team owns and deploys together. Give the review's two questions and the likely conclusion.
*canonical_answer:* First, which of the four forces — independent change, scaling, failure or ownership — each boundary buys; if none applies, the boundary is cost without return. Second, which of the six costs it accepts: a versioned contract, a deployment to sequence, a credential, a network hop, a monitor and a runbook, and a new place for the two sides' data to disagree. For a single team deploying together with uniform rates of change, the likely conclusion is that most boundaries should collapse into enforced module seams in one deployable.
*Marking note:* Both questions plus a conclusion that follows from the stated facts.

**F3-U7-SA-02**
*Stem:* Explain why region is described as a compliance decision frozen at deploy time, and name the control that stops it drifting.
*canonical_answer:* The obligations attach to where data rests, and that is determined when a resource is provisioned rather than by any line of application code; once data is in a region, moving it is a migration. Because the setting is a configuration value with legal consequence and almost no friction to change, it must be asserted rather than documented: the declared region for each data class is checked against an allowlist in the build, and a mismatch fails it. A residency rule that lives only in a design document is one a config change can violate.
*Marking note:* The provisioning-time argument, the friction argument, and a CI-style assertion as the control.

**F3-U7-SA-03**
*Stem:* A colleague proposes cross-region replication to improve availability for a system holding payment data. Construct the response.
*canonical_answer:* For that data class, cross-region replication is not a resilience feature but a compliance incident with an uptime justification attached, because the data may be stored only in India. The response is to refuse the design as stated and to answer the resilience question inside the constraint: a standby in the same jurisdiction, or a shorter recovery path within it, with the resulting longer RTO stated in the requirement and accepted by the business. The conflict itself must be surfaced at design time, because discovering it during a disaster converts a long outage into an unlawful one.
*Marking note:* The refusal, the in-jurisdiction alternative, and the stated RTO consequence.

**F3-U7-SA-04**
*Stem:* Why is an account a stronger isolation primitive than a network segment, and what is the minimum partition for a customer-facing system?
*canonical_answer:* An account boundary is enforced by the provider's control plane and cannot be crossed by a misconfiguration made inside a workload; a network rule can be changed by anyone with sufficient privilege inside the same account, so the boundary is only as strong as the weakest allowed change. The minimum partition separates production, non-production, shared services and data or analytics, so that a mistake in a review environment cannot reach customer data by construction rather than by policy.
*Marking note:* The "defeated from inside" distinction plus four partitions with a purpose for each.

**F3-U7-SA-05**
*Stem:* Explain how an egress allowlist functions as design discovery rather than as a restriction, and what that implies for how it should be reviewed.
*canonical_answer:* Default-deny plus an explicit list forces every external dependency to be named, so the list becomes the first complete enumeration of what the system actually talks to — and in practice it surfaces two or three dependencies nobody had recorded. Reviewing a requested addition is therefore reviewing the true dependency graph, an architecture artefact, rather than approving a firewall rule; a destination nobody can justify is a design question, not a networking one.
*Marking note:* The discovery mechanism plus the review implication.

**F3-U7-SA-06**
*Stem:* State what containers do buy and what they do not, and name the layer that supplies what they do not.
*canonical_answer:* They buy reproducibility of the artefact — the same digest runs everywhere — and replaceability of the process, since a stateless container can be killed and restarted at any moment. They do not buy isolation: containers share a host kernel, so a privileged container, a mounted host path or a kernel vulnerability collapses the separation. Isolation is supplied by accounts and network segmentation, which is why a design relying on containers to contain a compromised workload has confused packaging with a boundary.
*Marking note:* Both properties, the shared-kernel limitation, and the correct isolating layer.

**F3-U7-SA-07**
*Stem:* A system's definition produces a green environment that serves nothing. Explain the four layers that must be recovered separately and the guarantee attached to each.
*canonical_answer:* Infrastructure and configuration are reconstructed by applying the definition, measured in minutes and testable continuously. Derived data — indexes, caches, aggregates — is rebuilt from source, also testable, and must actually be tested because a derived store that cannot be reconstructed is not derived. Source data is restored from a backup, and that is the only layer measured by RPO, because it is the only one whose loss is irrecoverable. Green means running, not restored.
*Marking note:* All four layers with mechanism and guarantee, and the RPO distinction.

**F3-U7-SA-08**
*Stem:* An engineer fixes an outage from the console. Give the argument for write-back and the consequence of omitting it over a year.
*canonical_answer:* The console change was correct behaviour under pressure — nobody should be blocked by a pipeline during an incident — but it exists outside the definition, so the environment and its declared state have diverged. Write-back makes the fix part of the permanent record and closes the incident with the two in agreement. Omitted repeatedly, each incident leaves a residue of undeclared state; after a year the definition describes an environment that no longer exists, applying it is no longer safe, and a rebuild discovers the accumulated differences at the worst possible moment.
*Marking note:* The legitimacy of the emergency fix plus the compounding-drift consequence.

**F3-U7-SA-09**
*Stem:* Distinguish replication, backup and rebuild by the failure each protects against, and state why a backup sharing the primary's credentials is not a backup.
*canonical_answer:* Replication protects availability against node or zone loss and propagates deletion or corruption immediately and faithfully. Backup protects correctness — deletion, corruption, ransomware, a bad migration — by holding a point-in-time copy removed from the primary's failure domain. Rebuild protects everything derived, by reconstructing it from an authoritative source. A backup reachable with the primary's credentials shares the primary's risk: a compromised workload or a mistaken script reaches both, so the copy inherits the failure it was meant to survive. Isolation of the recovery path is what makes it a recovery path.
*Marking note:* All three with their failure classes, plus the credential-isolation argument.

---

## §4 — Coverage Map

| Chapter | MCQ items | SA items | Layer |
|---|---|---|---|
| F3.1.1 Integration Patterns | U6-01 to U6-09 | U6-01 to U6-03 | **B** |
| F3.1.2 Reliability and Contracts | U6-10 to U6-18 | U6-04 to U6-06 | **C** |
| F3.1.3 Identity and Authorization | U6-19 to U6-27 | U6-07 to U6-09 | A |
| F3.2.1 Boundaries and Deployment Shape | U7-01 to U7-09 | U7-01 to U7-03 | A |
| F3.2.2 Cloud Landing Zones and Containers | U7-10 to U7-18 | U7-04 to U7-06 | A |
| F3.2.3 Infrastructure as Code and Resilience | U7-19 to U7-27 | U7-07 to U7-09 | A |

**Blueprint §4.3 arithmetic.** 54 MCQ and 18 SA for a six-lesson strand is 9 and 3 per chapter, which preserves the programme's per-lesson density (F1: 6 and 2 over six chapters; F2: 6 and 2 over nine) while keeping the per-unit totals comparable. Per-unit counts are 27 and 9.

---

## §5 — Answer-Key Distribution (measured)

The items were authored with the correct option in the first position and then permuted to a letter sequence declared before writing, so the distribution is a consequence of a plan rather than of an authoring habit.

| Unit | A | B | C | D | Total |
|---|---|---|---|---|---|
| U6 | 7 | 7 | 7 | 6 | 27 |
| U7 | 7 | 7 | 6 | 7 | 27 |
| **Total** | **14** | **14** | **13** | **13** | **54** |

**Why the numbers are stated rather than implied.** This bank's first draft repeated the defect for the third time: **47 of 54 answers were on option B**, with five on A and two on C. Strand F1 had the same defect at 31 of 36, and Strand F2's first draft at 51 of 54. A 95% mastery gate is meaningless if the key is predictable, and no instance of the defect was visible by reading — every one was found by counting.

The repair follows the F2 method, with one change: the permuter captured each item's correct answer text from its original key **before** moving anything, then re-placed that text at a position dictated by a letter sequence declared in advance. Option text was moved, never rewritten, so no answer changed meaning. Verification against the captured text confirmed **54 of 54 blocks** and zero duplicate options.

One formatting cost, recorded because it is the kind of thing that silently degrades a document: the first permutation pass dropped the blank lines between each stem and its options, and between the options and the key line. It was repaired in a second pass and all three spacing rules are now verified — blank after stem, blank before key, blank after key.

The figures above are the output of that verification, not an intention recorded before it.

**Positional-language scan.** After permutation, every rationale was scanned for references to option position ("the first", "the third", "above", "option A") and none was found, because the rationales name concepts instead. This scan exists because the F2 repair found exactly one such reference, which the permutation had silently falsified.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. 54 MCQ and 18 SA across 27 and 9 per unit, 9 and 3 per chapter, covering all six F3 chapters. Written with the key in the first position and permuted to a pre-declared sequence; distribution verified by counting and stated in §5; positional-language scan run after permutation. | masterpod (Strategy & Capital) — for Founder ratification |
