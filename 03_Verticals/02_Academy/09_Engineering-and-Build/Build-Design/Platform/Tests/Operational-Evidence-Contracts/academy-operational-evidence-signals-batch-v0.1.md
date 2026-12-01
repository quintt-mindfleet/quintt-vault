---
title: "Academy — Operational Evidence and Signal Contracts"
version: "0.1"
status: draft
---

# Operational evidence — 25 candidate signal contracts

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

**Working approval:** [[academy-operational-evidence-signals-approval-v1.0|D-625]] approves this batch at its stated working scope; instrumentation, operational choices and verification remain open.

Following [[academy-data-change-migration-approval-v1.0|D-624]], these contracts refine the Founder-approved [[academy-observability-telemetry-requirements-v1.1|D-467 telemetry requirements]], [[academy-observability-alert-catalog-v1.1|alert catalogue]] and [[academy-operational-recovery-case-batch-v0.1|recovery cases]]. Where an existing ID is cited its controlled meaning prevails; other signals are candidate extensions, not already-approved live alerts. This document selects no monitoring platform, alert, threshold, schedule, personnel or infrastructure. The checks are **unexecuted**; the logical responders are not appointments.

## Common evidence envelope

- **Boundaries:** metrics are aggregates; minimal operational events and mandatory protected interaction trace are separate. Name the authoritative producer and distinguish attempt, durable business fact, remote observation and human decision. No dashboard or alert replaces authorisation, mandatory trace, business truth or individual denial review.
- **Counting:** source events have protected identities for authorised deduplication; never expose those identifiers as metric labels. Retry attempts count separately from unique business outcomes. Snapshot counts require a consistent as-of view, source coverage and a documented freshness/watermark strategy; late events and uncertain state remain explicit. Counter increments and reconstructed source counts require reconciliation, not an assumed exactly-once pipeline.
- **Unknown:** a missing/stale source, missing required inventory, absent or zero denominator, unresolved remote effect or unverified assertion is unknown or not applicable—not healthy zero, false failure, confirmed disclosure or confirmed completion. A metric failure alone is not the same as failed required trace or a policy denial.
- **Privacy:** permitted labels are reviewed bounded categories only; no identities, email, account/organisation/request/payment/case IDs, full IP, URLs with queries, prompts, answers, chats, secrets or raw provider payloads in metrics or routine alerts. Apply approved region, minimisation and access controls; India is the learner-data storage and AI-processing target, with the stated fictional-educational-project exception not a general monitoring export permission. Small-group suppression, processor terms and retention remain open.
- **Response:** thresholds, windows, severity, notification channels, on-call, workload and staffing are undecided. Evaluate timing against applicable duties, not invented SLAs. Authorised operators recheck current facts and rights; resolving a technical alert does not close individual business, privacy or Founder-review obligations. Alerts themselves never perform an unauthorised remedy.

## O16-01 — Policy decision availability

**Source:** [[academy-observability-metrics-platform-v1.1|Source design or controlled requirement]]. **Relationship:** MP-04 / A-01.

- **Candidate measure and boundary:** Count policy evaluation attempts by bounded operation and outcome: allow, actual deny, unavailable or invalid context; a retry is another attempt.
- **Interpretation and unknowns:** For any ratio use the same scoped population and window for all outcomes; absent source or an empty denominator is unknown, not zero failure.
- **Response boundary:** Affected protected action is blocked on unavailable/invalid context; an actual persona denial separately creates its review obligation.
- **Synthetic check — unexecuted:** One deny and one timeout yield one deny plus one unavailable, not two denials or two successful decisions.
- **Remaining gate:** Outcome taxonomy, freshness, thresholds and responder coverage remain open.

## O16-02 — Required trace persistence

**Source:** [[academy-observability-metrics-platform-v1.1|Source design or controlled requirement]]. **Relationship:** MP-05 / A-02.

- **Candidate measure and boundary:** Count required trace write attempts at persistence boundary by durable, failed or unknown; use protected reference only inside the authorised evidence store.
- **Interpretation and unknowns:** A timed-out write remains unknown until reconciled; a metric cannot prove the trace exists and missing sink data is not a zero.
- **Response boundary:** Block the protected action when required trace cannot be established; recover against actual trace evidence and current policy.
- **Synthetic check — unexecuted:** Required trace times out after possible commit: record unknown and do not claim a durable trace without confirmation.
- **Remaining gate:** Atomicity, sink availability, evidence access and recovery procedures remain open.

## O16-03 — Collector coverage and freshness

**Source:** [[academy-observability-telemetry-requirements-v1.1|Source design or controlled requirement]]. **Relationship:** MP-06 / MP-07 / A-04.

- **Candidate measure and boundary:** For each configured bounded source category, observe heartbeat age in seconds and count discarded operational measurements by bounded reason.
- **Interpretation and unknowns:** An unconfigured, missing or stale expected source is unknown; no heartbeat implies neither zero activity nor service failure count.
- **Response boundary:** Investigate telemetry health separately; ordinary metric loss alone is not a policy denial or missing mandatory trace.
- **Synthetic check — unexecuted:** A collector stops while a service is busy: dashboard shows unknown coverage rather than a healthy zero.
- **Remaining gate:** Expected-source inventory, heartbeat cadence, detection windows and escalation remain open.

## O16-04 — Suspected scope isolation

**Source:** [[academy-observability-alert-catalog-v1.1|Source design or controlled requirement]]. **Relationship:** A-03.

- **Candidate measure and boundary:** Count confirmed isolation incidents only from an authorised incident determination; separately count reports under review and indeterminate cases by bounded status.
- **Interpretation and unknowns:** An anomaly in policy checks or shared identifier is not independently confirmed disclosure; incomplete evidence cannot establish affected population.
- **Response boundary:** Contain the affected capability under authorised incident procedure; qualified privacy/legal review determines notification duties.
- **Synthetic check — unexecuted:** A denial spike with no verified cross-scope access stays a signal for investigation, not a confirmed disclosure count.
- **Remaining gate:** Evidence standard, incident ownership, legal obligations and classification remain open.

## O16-05 — Protected request outcomes

**Source:** [[academy-observability-metrics-platform-v1.1|Source design or controlled requirement]]. **Relationship:** MP-01 / MP-02 / MP-03.

- **Candidate measure and boundary:** Count server request attempts and terminal outcomes separately; record monotonic elapsed milliseconds per terminal attempt, including timeout/unknown.
- **Interpretation and unknowns:** Compare like operation, environment and window; lack of a terminal result is not success. No account, path query or request ID appears in labels.
- **Response boundary:** Investigate elevated failed or unknown attempts without inferring unique users or committed business outcomes.
- **Synthetic check — unexecuted:** A request is retried after timeout and second attempt succeeds: two attempts and their distinct outcomes are retained.
- **Remaining gate:** Operation taxonomy, histograms, timeout classification and query window remain open.

## O16-06 — Database transaction contention

**Source:** [[academy-observability-metrics-platform-v1.1|Source design or controlled requirement]]. **Relationship:** MP-08 / MP-09 / A-11.

- **Candidate measure and boundary:** Count database transaction outcomes by bounded result, including conflict/deadlock; measure active pool connections and capacity separately.
- **Interpretation and unknowns:** Pool usage is active divided by positive configured capacity; missing capacity, zero capacity or stale measurements are unknown, not normal load.
- **Response boundary:** Investigate contention without elevated bypass; a retry or transaction failure does not reveal sensitive SQL or business payloads.
- **Synthetic check — unexecuted:** Configured capacity is zero or unknown: no valid utilisation percentage is reported.
- **Remaining gate:** Pool ownership, sampling, transaction taxonomy and capacity thresholds remain open.

## O16-07 — Invitation state and expiry

**Source:** [[academy-worker-candidate-invitation-expiry-v0.1|Source design or controlled requirement]]. **Relationship:** Organisations / candidate integrity signal (not an existing alert).

- **Candidate measure and boundary:** At an authoritative snapshot count distinct pending invitations with verified original issue/queue time at or after 168 elapsed hours, separated from unknown-time records.
- **Interpretation and unknowns:** Count pending state as of the same snapshot and deduplicate per invitation; incomplete or stale inventory makes the measure unknown.
- **Response boundary:** Request guarded expiry/reconciliation only under current authority; never reset clocks on delivery failure or release an accepted seat.
- **Synthetic check — unexecuted:** One pending invitation is exactly 168 hours old and one accepted earlier: only the pending one is due.
- **Remaining gate:** Clock precision, snapshot method, evaluation cadence and responder remain open.

## O16-08 — Seat reservation consistency

**Source:** [[academy-physical-proposal-organisation-v0.1|Source design or controlled requirement]]. **Relationship:** Organisations / candidate integrity signal.

- **Candidate measure and boundary:** Count distinct seat pools with a verified conflict between authoritative capacity and current reservations/allocations, not the number of invitation send attempts.
- **Interpretation and unknowns:** Compare the same pool revision and state snapshot; unknown capacity or concurrent unobserved changes are unknown rather than a confirmed excess.
- **Response boundary:** Hold affected allocation decisions and reconcile claims with Organisations; do not release a learner’s seat merely to reduce the metric.
- **Synthetic check — unexecuted:** Two concurrent claims exceed one verified capacity unit: one affected pool is signalled without exposing organisation identity.
- **Remaining gate:** Capacity adjustments, snapshot semantics, aggregation privacy and conflict repair remain open.

## O16-09 — Programme clock evidence

**Source:** [[academy-calculation-ag-start-v0.1|Source design or controlled requirement]]. **Relationship:** Entitlements / candidate integrity signal.

- **Candidate measure and boundary:** Count distinct programme entitlements whose required original start evidence is absent or conflicts with recorded expiry, by bounded programme category if approved.
- **Interpretation and unknowns:** Derive expected expiry only with verified source start and D-603 Asia/Kolkata anniversary rule; incomplete timestamps or inventory are unknown, not mismatch-free.
- **Response boundary:** Route scoped records for authorised reconciliation; never reset a programme year or grant access from the metric.
- **Synthetic check — unexecuted:** A verified Feb 29 start and Feb 28 same-local-time expiry is not a mismatch; import time is irrelevant.
- **Remaining gate:** Clock precision, calendar implementation, scope and correction authority remain open.

## O16-10 — Payment verification outcomes

**Source:** [[academy-observability-metrics-learning-payment-v1.1|Source design or controlled requirement]]. **Relationship:** ML-06 / A-07.

- **Candidate measure and boundary:** Count trusted payment verification attempts as verified, rejected, uncertain or error; a repeated callback may create another attempt but not another confirmed settlement.
- **Interpretation and unknowns:** Payment verification attempts are not distinct charges or fulfilments. Missing provider evidence remains uncertain; no merchant, transaction or customer identifiers in labels.
- **Response boundary:** Payments reconciles against trusted provider records; never request another payment solely because of a timeout.
- **Synthetic check — unexecuted:** A forged browser success event does not count as verified payment; duplicate verified callbacks do not imply two purchases.
- **Remaining gate:** Provider authenticity, outcome mapping, unique-event handling and query cadence remain open.

## O16-11 — Unresolved payment backlog

**Source:** [[academy-observability-metrics-learning-payment-v1.1|Source design or controlled requirement]]. **Relationship:** ML-07 / A-07.

- **Candidate measure and boundary:** Gauge unique uncertain payment cases from an authorised as-of snapshot, deduplicated by protected case reference before aggregation.
- **Interpretation and unknowns:** Include cases while unresolved; distinguish source freshness and inventory coverage. Unknown source means unknown backlog, not zero.
- **Response boundary:** Route to authorised finance/Payments reconciliation; a reduced gauge is not evidence of safe retry or successful fulfilment.
- **Synthetic check — unexecuted:** Two observations of one unresolved payment case produce one backlog case; a source outage yields unknown.
- **Remaining gate:** Case creation/closure criteria, protected lookup, ageing buckets and staffing remain open.

## O16-12 — Paid but unfulfilled access

**Source:** [[academy-commercial-operation-contracts-batch-v0.1|Source design or controlled requirement]]. **Relationship:** Payments / Entitlements / candidate reconciliation signal.

- **Candidate measure and boundary:** At a common reconciliation point count distinct verified paid fulfilment intents without a confirmed eligible entitlement result; include a separate unknown-state count.
- **Interpretation and unknowns:** Do not count orders, unverified callbacks or merely requested activation as verified paid or fulfilled; account for in-flight and late observations.
- **Response boundary:** Keep payment and access states separate, inspect original fulfilment before retry and avoid duplicate entitlement or repeat charge.
- **Synthetic check — unexecuted:** Confirmed payment with failed activation appears as pending fulfilment, not payment failure.
- **Remaining gate:** Cross-domain watermark, acceptable settling interval, responsibility and exception closure remain open.

## O16-13 — Credit redemption integrity

**Source:** [[academy-transaction-invariant-contracts-batch-v0.1|Source design or controlled requirement]]. **Relationship:** Entitlements / candidate integrity signal.

- **Candidate measure and boundary:** Count distinct committed redemptions with independently verified invariant conflicts, such as a reused fraction, wrong same-programme/pathway or contributor invalid at commit.
- **Interpretation and unknowns:** Evaluate each original fraction and expiry at actual commit time; missing time, rule or value is indeterminate, not a proven violation.
- **Response boundary:** Block further affected consumption and route to authorised commercial review; no automatic refund or value calculation.
- **Synthetic check — unexecuted:** A second request using an already consumed half signals a conflict without creating another redemption.
- **Remaining gate:** Transaction evidence, D-604 calendar detail, valuation and authorised correction remain open.

## O16-14 — Progress save outcomes

**Source:** [[academy-observability-metrics-learning-payment-v1.1|Source design or controlled requirement]]. **Relationship:** ML-03 / A-05.

- **Candidate measure and boundary:** Count progress write attempts by durable, error or unknown at Learning’s persistence boundary, with retries counted as attempts.
- **Interpretation and unknowns:** A durable save is not formal completion; response loss after commit remains unknown until source state is checked.
- **Response boundary:** Preserve learner work and reconcile the original attempt before retry; do not infer missing study time or change programme expiry.
- **Synthetic check — unexecuted:** A save commits but reply is lost: count an unknown response until its durable source result is established.
- **Remaining gate:** Durable receipt, permitted dimensions, repair and service-level targets remain open.

## O16-15 — Assessment submission outcomes

**Source:** [[academy-observability-metrics-learning-payment-v1.1|Source design or controlled requirement]]. **Relationship:** ML-04 / A-06.

- **Candidate measure and boundary:** Count formal submission attempts by durable, error or unknown at Assessment’s finalisation boundary, not at file upload.
- **Interpretation and unknowns:** An uploaded object or recorded AI activity alone is not a finalised submission; unknown finalisation stays unknown without an authoritative receipt.
- **Response boundary:** Preserve relevant evidence and reconcile the same attempt; do not invent an acceptance timestamp or automatic failure.
- **Synthetic check — unexecuted:** Upload succeeds but finalisation times out: the uploaded file is not reported as a confirmed submission.
- **Remaining gate:** Receipt definition, cutoff precision, evidence linkage and case ownership remain open.

## O16-16 — Human review backlog

**Source:** [[academy-observability-metrics-learning-payment-v1.1|Source design or controlled requirement]]. **Relationship:** ML-05 / A-06.

- **Candidate measure and boundary:** Gauge distinct eligible submitted assessments awaiting assigned human review in an authoritative snapshot; preserve separately scoped underlying case references.
- **Interpretation and unknowns:** Do not silently count unassigned or ineligible items as assigned-review backlog; separately track their unresolved state if supported. Missing assignment source makes coverage unknown.
- **Response boundary:** Route to authorised assignment/review owner; pending review never auto-fails and eligible timely evidence may be reviewed after expiry.
- **Synthetic check — unexecuted:** One assigned eligible submission and one unassigned submission are not reported as two assigned-review items.
- **Remaining gate:** Assignment readiness, capacity, ageing buckets, aggregation and escalation remain open.

## O16-17 — Credential issuance and delivery

**Source:** [[academy-human-assessment-credential-v0.1|Source design or controlled requirement]]. **Relationship:** Qualifications / Communications / candidate handoff signal.

- **Candidate measure and boundary:** Count unique issued credential records separately from delivery attempts and provider-verified deliveries, each at its owning boundary.
- **Interpretation and unknowns:** Compare only explicitly linked credential intents; provider acceptance is not delivery and a notification attempt is not a new issuance.
- **Response boundary:** Reconcile uncertain delivery against existing issuance; do not issue a duplicate or expose private assessment details.
- **Synthetic check — unexecuted:** One credential with two delivery attempts and no verified receipt remains one issued, two attempts, zero verified delivery observations.
- **Remaining gate:** Delivery evidence, event linkage and approved disclosure fields remain open.

## O16-18 — Communication delivery

**Source:** [[academy-observability-metrics-learning-payment-v1.1|Source design or controlled requirement]]. **Relationship:** ML-08.

- **Candidate measure and boundary:** Count queued intent, external attempts, provider acceptance, verified delivery, failure and unknown as separately defined stage observations; keep unique notice and attempt concepts distinct.
- **Interpretation and unknowns:** Stages are not mutually exclusive terminal outcomes of one attempt: define separate stage series or explicit event semantics, and deduplicate callbacks by actual observation identity.
- **Response boundary:** Communications reconciles uncertain sends before unsafe repetition; do not restart an invitation clock or claim recipient read.
- **Synthetic check — unexecuted:** One provider acceptance without delivery evidence increments acceptance, not delivered or read.
- **Remaining gate:** Provider contracts, event correlation, callback verification and stage metric schema remain open.

## O16-19 — Persona actual denials

**Source:** [[academy-observability-metrics-persona-safety-v1.1|Source design or controlled requirement]]. **Relationship:** MS-02 / MS-03 / A-08.

- **Candidate measure and boundary:** Count every recorded actual denial event, and gauge pending Founder review groups alongside separately counted underlying pending events.
- **Interpretation and unknowns:** Only related retries may group for display; distinct events retain separate obligations. Permission unavailability or missing context is not an actual denial.
- **Response boundary:** Keep denied actions blocked and route each obligation through Nex to Founder; withdrawal does not remove review.
- **Synthetic check — unexecuted:** Three related and one unrelated denial give four events even if shown as two review groups.
- **Remaining gate:** Group criteria, event durability, privacy and review staffing remain open.

## O16-20 — Denial routing and human review

**Source:** [[academy-observability-metrics-persona-safety-v1.1|Source design or controlled requirement]]. **Relationship:** MS-04 / A-08.

- **Candidate measure and boundary:** Count Nex routing attempts by accepted, failed or unknown; compare distinct denial obligations with evidenced current routing/review state in a protected reconciliation.
- **Interpretation and unknowns:** Queue acceptance is not Founder review. An incomplete routing inventory or delayed observation means unknown coverage, not zero missing routes.
- **Response boundary:** Keep individual obligations pending and escalate the outage without granting the denied action; preserve attributed human decisions separately.
- **Synthetic check — unexecuted:** Accepted route with no Founder decision stays pending human review.
- **Remaining gate:** Routing evidence, reconciliation delay, case ownership and human capacity remain open.

## O16-21 — Paused actions and uncertain effects

**Source:** [[academy-observability-metrics-persona-safety-v1.1|Source design or controlled requirement]]. **Relationship:** MS-06 / MS-07 / A-09.

- **Candidate measure and boundary:** Read current pause state from the control authority and count affected action outcomes as stopped, completed, unstoppable or unknown at the factual boundary.
- **Interpretation and unknowns:** No control response means unknown, not unpaused; a completed or unstoppable remote action is not undone by recording a pause.
- **Response boundary:** Prevent affected work as required and reconcile outstanding effects; restart requires Founder approval and fresh checks.
- **Synthetic check — unexecuted:** Remote tool times out during pause: it is unknown, not reported stopped or automatically replayed.
- **Remaining gate:** Scope mapping, cancellation evidence, authorised responders and alert timing remain open.

## O16-22 — Privacy disposition backlog

**Source:** [[academy-privacy-lifecycle-contract-batch-v0.1|Source design or controlled requirement]]. **Relationship:** Data owner / privacy operations / candidate lifecycle signal.

- **Candidate measure and boundary:** Gauge distinct authorised disposition actions pending or unknown by bounded destination category, separately from verified source removal and hold-blocked actions.
- **Interpretation and unknowns:** Do not infer blanket deletion authority from a request; a missing processor acknowledgement is not completion. Backups and holds have separately governed states.
- **Response boundary:** Escalate unresolved actions to authorised privacy/legal operations and actively track applicable duties; do not invent response deadlines.
- **Synthetic check — unexecuted:** Primary object removed but processor response absent: processor action remains pending/unknown.
- **Remaining gate:** Lawful basis, retention, processor evidence, aggregation and human coverage remain open.

## O16-23 — Index withdrawal propagation

**Source:** [[academy-retrieval-design-files-v0.1|Source design or controlled requirement]]. **Relationship:** Retrieval / source owner / candidate integrity signal.

- **Candidate measure and boundary:** Count distinct withdrawn or restricted source versions whose known derived index cleanup remains unverified, using a protected source inventory and consistent snapshot.
- **Interpretation and unknowns:** Index cleanup status and current retrieval enforcement are separate; missing index inventory gives unknown coverage, not zero residual items.
- **Response boundary:** Block use through current source and permission checks even while cleanup is pending; escalate if those checks cannot be made.
- **Synthetic check — unexecuted:** Withdrawn source still has an indexed fragment: retrieval is blocked and cleanup remains pending.
- **Remaining gate:** Inventory, derived-copy coverage, deletion verification and freshness remain open.

## O16-24 — Backup and recovery evidence

**Source:** [[academy-observability-alert-catalog-v1.1|Source design or controlled requirement]]. **Relationship:** A-10.

- **Candidate measure and boundary:** Report factual backup attempt and verification outcomes and last evidenced restore exercise separately, if an approved plan and sources exist; do not count an untested backup as a successful restore.
- **Interpretation and unknowns:** No schedule, missing verification evidence or absent restore record is unknown/not established, never a zero-failure or recoverability claim.
- **Response boundary:** Authorised recovery owner investigates; restored data stays quarantined until current controls and side effects are reconciled.
- **Synthetic check — unexecuted:** Backup file exists but no restore exercise evidence: backup existence is not reported as proven recovery.
- **Remaining gate:** Schedule, RPO/RTO, verification standard, recovery operator and drill plan remain open.

## O16-25 — Telemetry privacy and access

**Source:** [[academy-observability-privacy-and-evidence-v1.1|Source design or controlled requirement]]. **Relationship:** Governance / observability owner / cross-cutting signal.

- **Candidate measure and boundary:** Count confirmed policy-violating telemetry exports or label redaction failures from authorised review; separately count suspected cases and unknown coverage.
- **Interpretation and unknowns:** A missing scan is not a clean result; source correlation IDs remain only in protected stores, never metric labels or ordinary notifications.
- **Response boundary:** Restrict the affected export and route evidence to authorised privacy/security review without reproducing sensitive content in alerts.
- **Synthetic check — unexecuted:** Synthetic secret appears in an alert payload: classify a confirmed redaction failure and do not include the secret in the alert.
- **Remaining gate:** Scan method, storage region, legal basis, suppression and retention remain open.

## Delivery boundary

These contracts do not represent 25 implemented metrics, tested alerts, complete incident coverage, approved operating policies or an overall project-completion percentage. The authoritative source records and current policy remain determinative. D-603 and D-605 apply to their respective programme and credit clocks; D-604 remains limited to its specified exception. Independent human assessment, privacy and mandatory denial routing remain intact. Detailed infrastructure, selected technology, legal duties, staffing, runbooks and actual verification require separate work. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release are separately decided.
