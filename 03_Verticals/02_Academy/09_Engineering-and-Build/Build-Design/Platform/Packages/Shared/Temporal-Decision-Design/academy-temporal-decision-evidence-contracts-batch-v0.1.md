---
title: "Academy — Temporal Decision and Evidence Contracts"
version: "0.1"
status: draft
---

# Temporal decisions and evidence — 25 scoped contracts

**Working approval:** [[academy-temporal-decision-evidence-contracts-approval-v1.0|D-641]] approves this batch at its stated working scope; actual commit proof and recovery remain open; [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] later decides the D-604 calendar, and [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption.

Following [[academy-database-concurrency-schedules-approval-v1.0|D-640]], these contracts refine [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-database-concurrency-schedules-batch-v0.1|C31 concurrency schedules]]. Each distinguishes the event whose time matters from observations, specifies a proposed decision rule, an unexecuted boundary example and unresolved gates. They are working design, not a change to controlled policy, selected clock or database, executed test, financial terms, reservation approval or development authority.

## Time and proof model

The exact authoritative event and clock must be defined per decision, not inferred from a client request or provider notification. For a commit-sensitive decision let `C` be the actual authorised commit instant and `E_i` each contributor's expiry. D-605 requires `C < E_i` for **every** contributor. A trustworthy evidence interval `[L,U]` must contain the actual `C`, with sound causal ordering, correct transaction identity, valid clock bounds and reviewed durability semantics. `U < min(E_i)` is sufficient to prove the time condition; `L ≥ min(E_i)` proves a late commit; otherwise the available interval does not decide the condition. The proof is conditional on all underlying assumptions and does not establish commercial eligibility, authority, non-duplication or a permitted settlement.

A server-observed durable-commit acknowledgement followed by a trusted bounded clock reading is a **candidate sufficient upper bound**, not a selected design or a generic guarantee: confirm the actual database/provider configuration, what the acknowledgement means under crash/failover, causal ordering and secure evidence. Failure to obtain such evidence does not prove no commit. The PostgreSQL source evidence in [[academy-database-concurrency-schedules-batch-v0.1|C31]] shows why a pre-commit read or recorded transaction-stop timestamp alone cannot establish the required durable-completion bound. A post-commit observation after expiry may be inconclusive, even if the actual commit occurred earlier.

No provisional row, lock, request or reservation is automatically an approved redemption. How to obtain the necessary evidence **without permitting an invalid committed business effect**, how to handle an unknown outcome, and whether any provisional/reservation mechanism is lawful and permitted remain open design/business/legal gates. A subsequent confirmation must not silently redefine what D-605 means by committed redemption. No payment, access or remote side effect may be represented as established by a proof that has not actually been obtained. The same issue must be assessed separately for invitation acceptance; its 168-hour rule is not the D-603 programme calendar.

## Common verification and safety

Examples use synthetic clocks and data and are **unexecuted**. After separately authorised development, capture exact event identities, source revisions, clock source/uncertainty, time precision, safe evidence and actual committed result under the selected topology; test the boundary, races, crash and failover. Simulated clocks test comparisons, not real durable commit guarantees. Missing required authority, mandatory trace or trusted timing evidence blocks affected protected work or yields indeterminate; do not fabricate an actual persona denial. Existing independent privacy, legal, human assessment and Nex-to-Founder denial-review duties remain.

## T32-01 — Authoritative clock and uncertainty

**Source:** [[academy-programme-calendar-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** Trusted instant T with an evidence interval [T_lower,T_upper], clock source, uncertainty bound and source-health evidence; no client-supplied current time.
- **Decision / proposed handling:** Compare a bounded clock interval to the governing expiry only if the clock source and bound are valid. If accuracy cannot be established, block the affected protected time decision and record indeterminate.
- **Synthetic boundary example — unexecuted:** A synthetic clock reports 10:00:00 with ±2 seconds: its interval spans an expiry at 10:00:01, so it cannot prove either side.
- **Remaining gate:** Approved clock source, UTC conversion, uncertainty bound, precision, health checks and time correction policy.

## T32-02 — Upper-bound proof for a committed effect

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** For a specific committed transaction, independent evidence of lower and upper UTC bounds [L,U] containing its actual authoritative commit instant C; each contributor has expiry E_i.
- **Decision / proposed handling:** Only if a validated upper bound U < min(E_i) is established can this evidence prove C < each E_i. Evidence U = E_i does not establish strict validity; a late observation alone is not proof of a late commit.
- **Synthetic boundary example — unexecuted:** C is unknown but trusted U is 11:59:59 and both expiries are at least 12:00:00: timing may be proven only if durability, clock bound, identity and all other conditions are independently satisfied.
- **Remaining gate:** Definition of authoritative commit, trusted causal bounds, durable acknowledgement, integrity of evidence and exact precision.

## T32-03 — Lower-bound proof of a late commit

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** The same transaction-bound interval [L,U] and earliest contributing expiry E_min, with a validated lower bound L.
- **Decision / proposed handling:** If L ≥ E_min then C ≥ E_min and the credit-validity condition was not met. If L < E_min ≤ U, the interval straddles the boundary and is indeterminate, not a confirmed invalid or valid commit.
- **Synthetic boundary example — unexecuted:** L=11:59:59, U=12:00:02 and E_min=12:00:00 leaves both earlier and later actual commit possible.
- **Remaining gate:** Ability to establish a trustworthy bound, audit, incident/compensation and legal review for an invalid actual effect.

## T32-04 — Commit acknowledgement as conditional upper bound

**Source:** [[academy-database-concurrency-schedules-batch-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Server receives a successful commit acknowledgement for the exact transaction and reads a trusted bounded clock afterwards; deployment supplies verified durability semantics.
- **Decision / proposed handling:** An upper clock bound after a trustworthy durable-commit acknowledgement can bound the prior commit only if transaction identity, causal order, clock uncertainty, storage/failover semantics and acknowledgement authenticity are independently established. It is not automatically a proof from an arbitrary client/provider response.
- **Synthetic boundary example — unexecuted:** A confirmed durable acknowledgement followed by a healthy clock interval ending one second before E could provide an upper bound; a lost acknowledgement or interval ending at E cannot.
- **Remaining gate:** PostgreSQL version/configuration, synchronous commit and failover durability, transaction binding, trustworthy clock evidence and independent verification.

## T32-05 — Pre-commit check is insufficient

**Source:** [[academy-database-concurrency-schedules-batch-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** A service checks credit expiry while holding fraction locks, then requests COMMIT.
- **Decision / proposed handling:** The check may reject already-expired contributors but cannot by itself prove that the later actual commit occurred before expiry. A clock timestamp assigned during commit processing is not assumed to be a durable-commit timestamp.
- **Synthetic boundary example — unexecuted:** Pause after successful check at 11:59:59; the transaction completes at or after 12:00:00. No compliant redemption can be inferred from the earlier check.
- **Remaining gate:** A credible commit-boundary and evidence design satisfying D-605 under delay and failure.

## T32-06 — Late or lost acknowledgement

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** A commit request was sent before E; acknowledgement is lost or received after E, with no validated bound proving the actual commit was earlier.
- **Decision / proposed handling:** Classify timing as unknown. Query/reconcile authorised source evidence; neither the request time nor a delayed response proves the actual committed result or licenses an unsafe repeat.
- **Synthetic boundary example — unexecuted:** A request at 11:59:58 and response timeout at 12:00:03 is not proof of either an eligible redemption or no commit.
- **Remaining gate:** Durable evidence, retention, escalation, reconciliation and customer-facing uncertainty.

## T32-07 — No premature completion or artificial reservation

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** A draft candidate, attempted transaction or proposed post-commit evidence record is present but the legally meaningful redemption state and timing are not proven.
- **Decision / proposed handling:** Treat candidate designs as unapproved. A proposed provisional row or lock is not completed redemption and must not silently become a reservation or redefine the Founder’s committed-redemption rule; downstream settlement/access cannot assert confirmed redemption on unsupported evidence.
- **Synthetic boundary example — unexecuted:** A candidate row written before expiry with later evidence absent must not be described as a completed redemption merely because it exists.
- **Remaining gate:** Founder-authorised meaning of committed redemption, reservation policy, compensation, settlement and workable implementation.

## T32-08 — Two contributors and earliest expiry

**Source:** [[academy-credit-redemption-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** Two eligible unconsumed half fractions have E1 and E2; their exact programme and original FQP pathway are independently verified.
- **Decision / proposed handling:** For a combined redemption, require actual commit C < E1 AND C < E2, equivalent to C < min(E1,E2). Lock and consume all contributors together or prove an equivalent; a request alone cannot establish either condition.
- **Synthetic boundary example — unexecuted:** E1=12:00 and E2=13:00: a commit at 12:00 cannot combine them; unused second half remains a half until its own expiry.
- **Remaining gate:** Transaction design, authoritative commit proof, actual fraction model and reservation policy.

## T32-09 — Competing redemptions

**Source:** [[academy-commit-boundary-specifications-batch-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Two requests with different operation keys target the same full credit or half fraction; each has distinct authorised purchase intent.
- **Decision / proposed handling:** At most one committed business consumption of any contributor. Scope idempotency per operation and lock/conditional-update all contributing fractions; losing request must not claim success merely because it started early.
- **Synthetic boundary example — unexecuted:** Two simultaneous consumers of the same H1/H2 pair yield no more than one valid redemption; distinguish retry of same key from a new competing operation.
- **Remaining gate:** Isolation, lock ordering, expired/unknown commit recovery and correction.

## T32-10 — Expiry and retries

**Source:** [[academy-reconciliation-playbooks-batch-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** An original redemption attempt has a scoped operation identity and an unknown outcome after E; the same client retries.
- **Decision / proposed handling:** Read the original authoritative operation and any verified commit evidence first. Do not start a fresh consumption or release a disputed contributor based only on timeout; current authority is required even for result disclosure.
- **Synthetic boundary example — unexecuted:** After lost response, a retry at E+1 cannot create a new redemption using an expired contributor or reveal a stored result to a revoked actor.
- **Remaining gate:** Reconciliation authority, protected evidence, hold/correction policy and applicable legal duties.

## T32-11 — Crash and failover evidence

**Source:** [[academy-database-concurrency-schedules-batch-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** An original primary may acknowledge or lose a commit around expiry; failover may expose a different state or timeline.
- **Decision / proposed handling:** Use a transaction-bound, independently checked durability and topology contract; no monotonic timestamp, client retry or mere presence of a row on a new primary alone proves the required commit-before-expiry boundary.
- **Synthetic boundary example — unexecuted:** A primary acknowledges before E but a selected failover lacks that record: treat the durability assumption as violated, do not claim one consistent confirmed result.
- **Remaining gate:** Synchronous replication/durability configuration, trusted receipt, actual provider guarantees, recovery and independent tests.

## T32-12 — Clock correction and monotonic time

**Source:** [[academy-programme-calendar-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** System clock may step or drift while a transaction or deadline timer runs; expiries are absolute instants and intervals may be measured by a monotonic source.
- **Decision / proposed handling:** Use a trusted absolute source for expiry comparison and a monotonic measure for local elapsed durations only when mapping and uncertainty are valid. If clock correction undermines ordering, affected deadline evidence is indeterminate.
- **Synthetic boundary example — unexecuted:** A clock jumps backwards after the last check: do not let that create a new valid period or use a local timer as proof of durable commit.
- **Remaining gate:** Clock synchronization strategy, allowable uncertainty, source monitoring and behavior on steps.

## T32-13 — Programme-year calendar conversion

**Source:** [[academy-programme-calendar-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** An approved programme start instant is represented in Asia/Kolkata; map its local date/time to the following year and retain the corresponding absolute expiry instant.
- **Decision / proposed handling:** For ordinary dates preserve local month/day/time next year. Store original start evidence and computed expiry; display elsewhere may change representation, never the underlying instant.
- **Synthetic boundary example — unexecuted:** 1 March 2027 10:00 Asia/Kolkata expires 1 March 2028 10:00 Asia/Kolkata, not an assumed fixed 365-day duration.
- **Remaining gate:** Timezone database/version, ambiguity policy if other zones arise, precision, correction and source clock.

## T32-14 — Programme leap-day anniversary

**Source:** [[academy-programme-calendar-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** An approved programme starts on 29 February at a specific Asia/Kolkata local time and the following year is not leap.
- **Decision / proposed handling:** Map 29 February to 28 February of the following year at the same local time, then convert to the chosen technical instant. D-646 separately adopts this convention for the specified D-604 pre-start credit.
- **Synthetic boundary example — unexecuted:** 29 February 2024 10:00 Asia/Kolkata → 28 February 2025 10:00 Asia/Kolkata; at that instant original programme access has expired.
- **Remaining gate:** Time library/version, precision and trustworthy time evidence.

## T32-15 — Access expiry and extension

**Source:** [[academy-programme-calendar-boundary-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** Programme has original expiry E and may have a separately authorised extension with its own evidence.
- **Decision / proposed handling:** Original programme-year access is valid only at T < E. At T = E the original period is invalid; a separately authorised extension can govern access but does not automatically alter original expiry for credit.
- **Synthetic boundary example — unexecuted:** At 09:59:59 before E=10:00 an otherwise eligible learner may access; exactly at 10:00 original-period access is not valid without separate extension.
- **Remaining gate:** Extension identity, actor authority, time precision and rechecking long-running access.

## T32-16 — Direct AG purchase anchor

**Source:** [[academy-transaction-programme-start-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Direct AG start source is the actual purchase fact with attributable trusted time; payment/provider observations may arrive later.
- **Decision / proposed handling:** Record the original approved direct-purchase anchor, not email delivery, entitlement-repair time or an inferred browser success. Distinguish a verified paid fact from the time at which it is discovered.
- **Synthetic boundary example — unexecuted:** Payment is verified after a delayed callback: reconciliation must not restart direct AG from callback or activation time.
- **Remaining gate:** Purchase-fact definition, trusted provider evidence, clock attribution and correction.

## T32-17 — Sponsored AG acceptance anchor

**Source:** [[academy-transaction-programme-start-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Sponsored prepaid AG starts at successful invitation acceptance; invite issue, dispatch and delivery are separate earlier/later facts.
- **Decision / proposed handling:** Anchor AG to the actual valid acceptance transition, with coherent invitation and seat claim; never use email delivery or issue as the sponsored AG start.
- **Synthetic boundary example — unexecuted:** Invitation issued Monday, delivered Tuesday, accepted Wednesday within its 168-hour validity: sponsored AG starts at valid acceptance, not the other events.
- **Remaining gate:** Acceptance boundary, cross-owner commit/evidence and exact time precision.

## T32-18 — Bundle FDE initiation anchor

**Source:** [[academy-transaction-programme-start-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Eligible bundle FDE has current entitlement and verified full AG completion; certificate issuance may still be pending.
- **Decision / proposed handling:** Record FDE programme-year start at the learner’s actual deliberate eligible initiation, not bundle purchase, AG start, invitation or preview. Rechecking eligibility at initiation is independent of an earlier eligibility read.
- **Synthetic boundary example — unexecuted:** Verified AG completion on Monday and eligible initiation on Friday start FDE on Friday; certificate pending alone does not invalidate completion.
- **Remaining gate:** Initiation decision/evidence, completion source freshness and correction.

## T32-19 — Paid FQP initiation anchor

**Source:** [[academy-transaction-programme-start-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Paid FQP eligibility, original faculty/assessor/combined pathway and applicable pre-check are established for the exact learner.
- **Decision / proposed handling:** Anchor the paid FQP year to deliberate eligible learner initiation. The rule does not assign an operational role and does not determine complimentary FQP timing.
- **Synthetic boundary example — unexecuted:** Purchase and invitation exist but learner has not initiated: no paid-FQP start is recorded.
- **Remaining gate:** Offer terms, pathway evidence, experienced FDE pre-check and complimentary policy.

## T32-20 — Invitation issue and 168 elapsed hours

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** The Academy’s original issue/queue instant is I; provider send, acceptance and delivery are independently observed.
- **Decision / proposed handling:** Expiry is I plus 168 elapsed hours, not seven local calendar dates and not 168 hours after delivery. Delivery failure or retry does not silently restart that original period.
- **Synthetic boundary example — unexecuted:** I=1 January 2026 00:00 UTC gives expiry 8 January 2026 00:00 UTC; a message delivered 2 January does not change expiry.
- **Remaining gate:** Exact Academy issue/queue instant, time precision, notification and queue ownership.

## T32-21 — Invitation acceptance and expiry race

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** One pending invitation and its seat can be accepted or expired/cancelled; use I and E=I+168 elapsed hours.
- **Decision / proposed handling:** The acceptance boundary is strictly before E; expiry acts at or after E. Transition and seat disposition must have one coherent winner; a pre-commit clock check is not necessarily evidence of actual acceptance at the required boundary.
- **Synthetic boundary example — unexecuted:** Acceptance at E fails; a stale expiry worker after a valid earlier acceptance cannot release its seat. A transaction paused across E needs independently proven boundary evidence.
- **Remaining gate:** Time-of-acceptance and durable-commit semantics, race control, trusted clock and proof.

## T32-22 — Invitation reissue versus delivery retry

**Source:** [[academy-transaction-invitation-seat-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Existing invitation has original I, E and current terminal/pending state; email attempts have separate identities.
- **Decision / proposed handling:** Do not change I or E when a provider retries or delivery fails. A genuinely fresh invitation requires fresh authorised eligibility and capacity checks; its early-reissue and notification policy remain open.
- **Synthetic boundary example — unexecuted:** An email retry at E−1 hour cannot move original E forward; an expired invitation is not revived by a late callback.
- **Remaining gate:** Fresh invitation conditions, early reissue, dedupe identity and communication policy.

## T32-23 — Ordinary removal and credit expiry

**Source:** [[academy-clock-credit-design-reconciliation-approval-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** Formal removal has original same-programme start/expiry and approved progress basis; suspension is not removal.
- **Decision / proposed handling:** Apply applicable ordinary removal bands and the original same-programme expiry rule to eligible started cases; an independently authorised access extension does not automatically extend credit expiry.
- **Synthetic boundary example — unexecuted:** A started programme with a later case-by-case access extension retains its original expiry for credit unless a separate authorised rule says otherwise.
- **Remaining gate:** Eligibility, cutoff, credit issuance identity, correction and any separately approved extension effects.

## T32-24 — Pre-start sponsored credit expiry

**Source:** [[academy-prestart-sponsored-credit-decision-v1.0|Controlling or working evidence]].

- **Facts and temporal anchor:** Paid sponsored FDE bundle or paid sponsored FQP is formally removed before its own start with no paid unit complete; FQP carries original pathway.
- **Decision / proposed handling:** Full same-programme credit expires one India-calendar year after formal removal under D-646; do not invent a start or silently extend D-603. Direct/complimentary cases and paid-unit completion are not automatically covered.
- **Synthetic boundary example — unexecuted:** Qualifying removal on 29 February 2028 at 10:00 India time expires on 28 February 2029 at 10:00 India time, subject to trustworthy removal evidence.
- **Remaining gate:** Authoritative removal time, time precision, offer, pricing, legal review and correction.

## T32-25 — Secondary-address inactivity and renewal

**Source:** [[academy-identity-operation-contracts-batch-v0.1|Controlling or working evidence]].

- **Facts and temporal anchor:** Secondary verification, last qualifying use, reminder and renewal are separate facts. Unused secondary loses verification after 30 days; reminder is five days before expiry and renewal route is 15 days after expiry.
- **Decision / proposed handling:** Do not assume reminder delivery is qualifying use, verified proof or a clock reset. The renewal route is not automatic continued verified recovery; an expired B cannot be used as a verified address until appropriately reverified.
- **Synthetic boundary example — unexecuted:** At expiry B loses verified status; being within a renewal route does not itself restore verified recovery. Missing qualifying-use evidence is investigated rather than silently extended.
- **Remaining gate:** Qualifying use, exact expiry/grace endpoints, trusted clock, proof and reminder delivery.

## Scope and decision boundary

The 25 contracts clarify selected temporal decisions, not an exhaustive time inventory, implemented clock, provider, schema, reservation rule, accounting procedure or completion percentage. D-646 decides the D-604 calendar convention; D-647 holds affected redemption while D-605 actual-commit proof and acceptable recovery of unknowns remain unresolved. India is the target for learner-data storage and AI processing with a narrow fictional-project exception. The 34 provisional Tech PMO items remain in progress. Completed Tech PMO and explicit Founder approval precede development in a separate chat; frontend/onboarding and release remain separate decisions.
