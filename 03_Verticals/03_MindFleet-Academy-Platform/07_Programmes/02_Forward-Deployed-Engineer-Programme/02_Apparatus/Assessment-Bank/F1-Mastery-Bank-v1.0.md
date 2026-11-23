---
title: "F1 Mastery Bank — Foundations and Core Engineering"
type: assessment-bank
programme: fde
strand: F1
strand_title: "Foundations and Core Engineering"
units: ["U1", "U2"]
doc_kind: fde-apparatus
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-29
owner: Founder
classification: internal
agent_scope: internal-exclude
apparatus_type: mastery-bank
item_counts:
  mcq: 36
  sa: 12
  per_unit: {mcq: 18, sa: 6}
mastery_gate: 0.95
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Assessment-Bank/F1-Mastery-Bank-v1.0.md"
tags:
  - fde-apparatus
  - assessment-bank
  - strand-F1
  - mcq
  - short-answer
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F1-Strand-Register-v1.0]]"
---

# F1 Mastery Bank — Foundations and Core Engineering

> **`agent_scope: internal-exclude`.** This document contains answer keys. It must never enter the Tutor's C3 index. The Assessment Engine strips `correct_option` and `canonical_answer` before delivery (AE-D5); nothing in this file is student-visible in raw form.
>
> **Coverage:** Strand F1, Units U1 and U2 — 36 MCQ (18 per unit) and 12 SA (6 per unit), per Blueprint §4.3. Mastery gate: 95% per unit, best-attempt-per-item, unlimited retries (ADR-P-005 / AE-D2).

---

## §1 — Item Convention

| Field | Rule |
|---|---|
| `item_id` | `F{strand}-U{unit}-{MCQ\|SA}-{nn}` — zero-padded, stable, never reused |
| `type` | `mcq` \| `sa` |
| Distractors | Every MCQ distractor must be a *plausible* misreading of the lesson, not filler. A distractor no one selects measures nothing |
| Answer distribution | Balanced across A–D per unit (see §4) |
| SA | Formative only. `canonical_answer` revealed post-submit for self-assessment (AE-D4); never auto-graded |
| Leakage | `correct_option` and `canonical_answer` are stripped at delivery. Their presence here is correct and required |

Items are written to the **distinction the lesson taught**, not to its vocabulary. An item answerable by recognising a phrase has not tested comprehension.

---

## §2 — Unit U1 — Lessons F1.1.1, F1.1.2, F1.1.3

### §2.1 MCQ — 18 items

**F1-U1-MCQ-01** — A handler receives `{"amount": "1500"}` where the schema requires a number. In Python it is stored without error because `"1500"` is a valid `str`. What was actually missing?

- A. A runtime type check at the boundary — Python's annotations are not enforced at runtime
- B. A try/except block
- C. A docstring describing the expected type
- D. A database constraint

`correct_option: A` — Type hints are inert metadata; nothing validates them at runtime. The failure is a boundary-validation gap, not error handling.

**F1-U1-MCQ-02** — Which statement about Python's `float` is correct and operationally relevant?

- A. `float` is exact for monetary values as long as two decimals are used
- B. `float` is binary floating point and cannot represent `0.1` exactly
- C. `float` and `Decimal` are interchangeable for arithmetic
- D. `float` errors only appear above one million

`correct_option: B` — Binary floating point cannot represent most decimal fractions exactly, which is why monetary arithmetic belongs in `Decimal` or integer minor units.

**F1-U1-MCQ-03** — A normaliser receives a nested record with a missing optional key. What is the correct behaviour?

- A. Raise, so the caller knows data is imperfect
- B. Substitute a sentinel such as `"N/A"` so downstream code never sees `None`
- C. Return `None` for the absent key and handle absence explicitly downstream
- D. Drop the record

`correct_option: C` — `"N/A"` is a fabricated value that behaves like data. Explicit `None` preserves the distinction between absent and present-but-empty.

**F1-U1-MCQ-04** — Why is a pure normalisation function easier to test than one that reads a file and writes to a database?

- A. It runs faster
- B. It uses fewer lines
- C. It needs no type hints
- D. Its output depends only on its input, so a test can assert on a value rather than on the state of the world

`correct_option: D` — Purity makes the test a comparison of input to output; side effects make the test depend on setup and teardown state.

**F1-U1-MCQ-05** — An integration script must call an external command. Which is the primary risk of `subprocess` with `shell=True`?

- A. The command string is interpreted by a shell, so untrusted input can inject additional commands
- B. It is slower than `shell=False`
- C. It cannot return an exit code
- D. It fails on Windows only

`correct_option: A` — Shell interpretation turns data into executable syntax. Pass an argument list with `shell=False`.

**F1-U1-MCQ-06** — A colleague writes `try: parse(x) except Exception: pass` around a parser. What has been lost?

- A. Performance
- B. The distinction between "this input is invalid" and "the parser is broken", so a real defect becomes invisible
- C. Type safety
- D. Nothing; this is defensive programming

`correct_option: B` — Catching everything and continuing converts a bug into silence. Catch the specific failure you can act on.

**F1-U1-MCQ-07** — In TypeScript, why is `unknown` preferred to `any` at a JSON boundary?

- A. `unknown` is faster at runtime
- B. `any` is deprecated
- C. `unknown` forces a narrowing check before use, whereas `any` disables checking and propagates unsafety silently
- D. `unknown` allows more operations

`correct_option: C` — `any` opts the value out of the type system entirely; `unknown` accepts anything but requires proof before use.

**F1-U1-MCQ-08** — What does a type assertion (`value as Contract`) actually do in TypeScript?

- A. Validates the value at runtime and throws if it does not match
- B. Coerces the value into the declared shape
- C. Performs a deep clone into the contract
- D. Tells the compiler to trust the developer — it emits no runtime check

`correct_option: D` — An assertion is a statement of faith. If the wire data disagrees, the failure surfaces later, far from the assertion.

**F1-U1-MCQ-09** — Which of these JSON payloads would most likely break a naive `JSON.parse` follow-on that assumes all declared fields exist?

- A. `{"id": 2}` where the consumer reads `record.tags.length`
- B. `{"id": 1, "tags": []}`
- C. `{"id": null, "tags": []}`
- D. `{"id": 3, "tags": ["a"]}`

`correct_option: A` — The parse succeeds; the *access* throws. Absence of a field is not a parse error, which is why schema validation is separate from parsing.

**F1-U1-MCQ-10** — A service starts sending `"amount": 1500` where it previously sent `"amount": "1500"`. Which failure class is this?

- A. Missing field
- B. Type drift
- C. Extra field
- D. Encoding error

`correct_option: B` — The field is present but its type changed. This is the class that passes parsing and fails arithmetic downstream.

**F1-U1-MCQ-11** — An API response begins including a new `metadata` object nobody asked for. Why is this still worth testing for?

- A. Because extra fields are always errors
- B. Because it increases payload size
- C. Because a strict parser may reject the payload, and a permissive one may now carry fields into storage that were never reviewed
- D. It is not worth testing for

`correct_option: C` — Extra fields are a real failure mode at both ends: rejection by strict schemas, and unreviewed data reaching persistence under permissive ones.

**F1-U1-MCQ-12** — Why is deriving a schema from observed payloads generally safer than writing interfaces from imagination?

- A. It is faster to type
- B. TypeScript requires derivation
- C. Interfaces cannot express nullability
- D. Observed shapes contain the real quirks — optional fields, unions, nulls — that invented interfaces omit

`correct_option: D` — Interfaces written from belief encode what the developer expects; derivation encodes what the wire actually carries.

**F1-U1-MCQ-13** — A repository has one commit reading "final final version" containing 40 files of unrelated change. What has been lost?

- A. The ability to review, bisect or revert any single change independently
- B. Disk space
- C. Compilation speed
- D. Nothing if the tests pass

`correct_option: A` — Commit granularity is a reviewability and recoverability property, not a tidiness preference.

**F1-U1-MCQ-14** — What makes a test suite genuinely repeatable from a clean checkout?

- A. Tests pass on the author's machine
- B. Dependencies are pinned, setup is scripted, and the suite needs no manual preconditions
- C. The suite runs quickly
- D. Tests are written in the same language as the code

`correct_option: B` — Reproducibility is the property that a fresh environment yields the same result without undocumented steps.

**F1-U1-MCQ-15** — A test asserts on a timestamp generated at run time. Which property of a good test does this violate?

- A. Speed
- B. Coverage
- C. Determinism — the assertion depends on the environment rather than on the code under test
- D. Naming

`correct_option: C` — Non-deterministic assertions produce intermittent failures, and intermittent tests are eventually ignored.

**F1-U1-MCQ-16** — Your lab has three commits, and the third honestly records "this approach did not work; reverted". A reviewer objects that the history looks untidy. What is the correct response?

- A. Squash the commits so the history looks clean
- B. Rewrite the commit messages
- C. Delete the repository and start again
- D. Keep it — an accurate history of the attempt is more useful than a manufactured one, and it shows what was tried and why it failed

`correct_option: D` — History's purpose is to record what happened. Manufacturing a tidier history destroys the reasoning that a future reader needs.

**F1-U1-MCQ-17** — Which is the strongest evidence that a change is safe to merge?

- A. A clean checkout installs, builds and passes the suite, and the diff is reviewable in isolation
- B. The author states it works
- C. The CI badge is green on an older commit
- D. No one has reported a bug

`correct_option: A` — The claim must be reproducible by someone who did not write it.

**F1-U1-MCQ-18** — Why does a test that asserts nothing still count as a defect rather than a harmless placeholder?

- A. It slows the suite
- B. It reports green while verifying nothing, so the suite's pass signal becomes untrustworthy
- C. It fails on CI
- D. It cannot be collected by the runner

`correct_option: B` — The harm is to the signal, not the runtime. A green suite you cannot trust is worse than no suite.

### §2.2 SA — 6 items

**F1-U1-SA-01**
*Stem:* Explain why Python type hints do not prevent the defect of a string arriving where a number was expected, and name the mechanism that does.
*canonical_answer:* Annotations are stored as metadata and are not enforced when the function runs, so a `str` reaches arithmetic and fails there rather than at entry. Prevention requires explicit runtime validation at the boundary — a check that inspects and either rejects or coerces, raising a specific error naming the field.
*Marking note:* Full credit requires both the inertness of annotations and the boundary mechanism. Naming a library alone is partial.

**F1-U1-SA-02**
*Stem:* A normaliser returns `"N/A"` for a missing amount. State two distinct harms this causes downstream.
*canonical_answer:* First, absence becomes indistinguishable from a genuine value, so aggregates, filters and totals treat it as data. Second, downstream comparisons and arithmetic either crash later, far from the source, or silently propagate a wrong result. Correct behaviour is `None` with explicit handling.
*Marking note:* Two distinct harms required. "It looks bad" is not a harm.

**F1-U1-SA-03**
*Stem:* Describe the three JSON failure classes a boundary schema must detect, and explain why parsing alone catches none of them reliably.
*canonical_answer:* Missing field, type drift, extra field. `JSON.parse`/`json.loads` verifies only that the text is well-formed JSON; it has no knowledge of the expected shape. A missing field parses, a retyped field parses, and an extra field parses. Only schema validation against declared types and required keys detects these, and it must run before any consumer touches the value.
*Marking note:* All three named, plus the parse-versus-validate distinction.

**F1-U1-SA-04**
*Stem:* Why does `unknown` at a TypeScript boundary produce safer code than `any`, even when both accept the same input? Refer to what the compiler can prove.
*canonical_answer:* `any` suspends checking for that value and every value derived from it, so no proof is required before use and errors surface at runtime. `unknown` accepts the value but permits no operation until narrowing establishes a type, so the compiler forces the developer to prove the shape before use. The input set is identical; the obligations are not.
*Marking note:* Credit requires the propagation difference, not merely "unknown is stricter".

**F1-U1-SA-05**
*Stem:* An auditor asks you to demonstrate that a deployed change is what you say it is. Describe the evidence chain you would produce and why commit history alone is insufficient.
*canonical_answer:* Commit history shows what was changed and by whom but not that it behaves correctly. The chain is: the commit (reviewable diff, attributable author), the test suite at that commit (behaviour demonstrated, not asserted), and a clean-checkout run proving the result is reproducible from the repository without local state. History alone is a claim; the test result at that commit is evidence.
*Marking note:* Must include reproducibility from clean state.

**F1-U1-SA-06**
*Stem:* A teammate proposes squashing three commits into one so the pull request "looks professional". Give the strongest argument against, and the condition under which squashing is appropriate.
*canonical_answer:* The argument is that history exists to preserve reasoning, and an honest record of a failed approach followed by a correction carries information a future reader needs — particularly during incident investigation or when the same approach is proposed again. Squashing is appropriate when the individual commits are genuinely noise (typo fixes, wip checkpoints) and no commit boundary carries a decision worth preserving.
*Marking note:* Both halves required.

---

## §3 — Unit U2 — Lessons F1.2.1, F1.2.2, F1.2.3

### §3.1 MCQ — 18 items

**F1-U2-MCQ-01** — A request body is syntactically valid JSON but omits a required field. Which status code is correct?

- A. `422`
- B. `400`
- C. `404`
- D. `500`

`correct_option: A` — The body parsed; it is semantically incomplete. `400` would send the caller to debug their JSON, which is not the problem.

**F1-U2-MCQ-02** — A model provider is unreachable and the service cannot produce an answer. Which response is correct?

- A. `200` with a best-effort generated answer
- B. `503` with `retryable: true`
- C. `200` with an empty string
- D. `500`

`correct_option: B` — Dependency failure is `503` and is retryable. Fabricating content is the failure this programme treats as central; `500` misattributes a dependency problem to your code.

**F1-U2-MCQ-03** — Why must a `500` handler never return `str(exc)` to the caller?

- A. It is too long
- B. It breaks JSON encoding
- C. It can disclose internal structure, file paths and library versions, and it is unnecessary because a `request_id` supports diagnosis
- D. It is slower

`correct_option: C` — Disclosure is the risk; `request_id` plus server-side logging delivers diagnosability without it.

**F1-U2-MCQ-04** — Which ordering is correct for an endpoint that reads a protected record?

- A. Read the record, then check permission, then validate
- B. Check permission, act, then validate
- C. Act, then log the outcome
- D. Validate input, establish identity, check permission, then act

`correct_option: D` — Reading before authorising leaks existence; validating last wastes work on malformed input.

**F1-U2-MCQ-05** — What distinguishes a handler from a service from a provider adapter?

- A. Each has one reason to change: the API contract, the business rule, the external dependency respectively
- B. Their file sizes
- C. They use different languages
- D. Handlers are async, services are not

`correct_option: A` — The separation is defined by the axis of change, and it is what makes a model swap a configuration change.

**F1-U2-MCQ-06** — A caller receives `503` and retries immediately. What is wrong with that policy, given the lesson's guidance?

- A. Nothing
- B. Unbounded immediate retries add load to a dependency that is already failing, which can prevent recovery
- C. `503` should never be retried
- D. Retries should be sequential only

`correct_option: B` — Retry storms are the mechanism by which a degraded dependency becomes a total outage.

**F1-U2-MCQ-07** — Which pair of concepts does the event loop illustrate?

- A. Parallelism and threading
- B. Caching and paging
- C. Concurrency — overlapping waiting — versus parallelism, which adds computing capacity
- D. Synchronous and blocking I/O

`correct_option: C` — Async overlaps latency; it does not add cores.

**F1-U2-MCQ-08** — An async handler calls `time.sleep(2)`. What happens in a single-threaded event loop?

- A. Other requests continue normally
- B. The coroutine is cancelled
- C. The call is automatically made asynchronous
- D. The loop is blocked for the duration, so every other pending coroutine waits

`correct_option: D` — Blocking calls must be replaced with their async equivalents; the event loop cannot preempt.

**F1-U2-MCQ-09** — Which failure should **not** be retried?

- A. `422` validation failure
- B. Connection reset
- C. `429` after the indicated delay
- D. `503`

`correct_option: A` — The request is wrong and will be wrong again. Retrying wastes capacity and delays the real fix.

**F1-U2-MCQ-10** — Why add jitter to exponential backoff?

- A. To make logs more readable
- B. To decorrelate retries so clients do not synchronise into a thundering herd against a recovering dependency
- C. To reduce total attempts
- D. To satisfy rate limits

`correct_option: B` — Synchronised retries recreate the overload at each interval; jitter spreads them.

**F1-U2-MCQ-11** — A `POST` times out waiting for the response. Why is retrying it unsafe without an idempotency key?

- A. `POST` is always rejected
- B. The response is cached
- C. The server may have performed the write; a retry can create a duplicate that the caller never sees
- D. Timeouts always mean the request was not received

`correct_option: C` — A read timeout proves nothing about whether the effect occurred.

**F1-U2-MCQ-12** — What does an idempotency key guarantee?

- A. The request is authenticated
- B. The request is encrypted
- C. The operation is faster on retry
- D. A repeat of the same logical operation returns the original result instead of performing the effect again

`correct_option: D` — It maps a logical operation to a recorded outcome, making retries safe.

**F1-U2-MCQ-13** — Your service succeeds within 30 seconds, but clients give up after 10. What is the consequence?

- A. Capacity is spent producing responses nobody receives, and the client's retries add load
- B. None; the work completes successfully
- C. The client receives a cached answer
- D. Throughput improves

`correct_option: A` — The service's budget must be shorter than its caller's, or it works for ghosts.

**F1-U2-MCQ-14** — A service reports p50 latency of 200 ms and p99 of 8 seconds. Which statement is best supported?

- A. The service is fast
- B. The average conceals a tail that a meaningful share of sessions will hit, and the tail is the user experience
- C. p99 is irrelevant
- D. The measurement must be wrong

`correct_option: B` — A session making twenty calls is likely to encounter the tail at least once.

**F1-U2-MCQ-15** — Liveness and readiness probes are conflated. A dependency is down. What failure follows?

- A. Silent data loss
- B. Requests are served correctly
- C. The platform restarts healthy processes repeatedly without fixing the dependency, while the real state is masked
- D. The load balancer adds capacity

`correct_option: C` — Readiness should route traffic away; liveness should restart only a dead process.

**F1-U2-MCQ-16** — Which is the correct reason to centralise model calls behind a gateway?

- A. It reduces token costs directly
- B. It removes the need for timeouts
- C. It guarantees uptime
- D. A model swap becomes a configuration change with a single audit point, rather than an application code change

`correct_option: D` — Portability and control are the properties. The gateway also becomes a single point of failure, which must then be operated as one.

**F1-U2-MCQ-17** — Which cost figure should drive a model selection decision?

- A. Cost per successful turn, including retries and failed attempts
- B. Price per million input tokens
- C. Monthly subscription fee
- D. Price per million output tokens

`correct_option: A` — A cheap model that fails often can exceed a pricier one that succeeds; only cost per successful outcome compares them.

**F1-U2-MCQ-18** — A candidate model scores far below the incumbent's faithfulness threshold on the golden set but is 80% cheaper. What should happen?

- A. Migrate, because cost dominates
- B. The swap is blocked — the gate requires the candidate to meet the quality threshold, and approval is explicit rather than automatic
- C. Migrate behind a flag
- D. Lower the threshold

`correct_option: B` — The gate exists precisely for this case: a threshold that yields to cost pressure is not a gate.

### §3.2 SA — 6 items

**F1-U2-SA-01**
*Stem:* An endpoint returns a fabricated answer with status `200` when its model provider times out. Explain why this is worse than returning an outage, and state the correct behaviour.
*canonical_answer:* A fabricated answer is invisible: the caller believes it received a valid result and may act on it, so the failure is discovered later by a downstream consequence rather than immediately by the caller. An outage is visible and recoverable — the caller retries or escalates. Correct behaviour is to fail closed: return `503` with `retryable: true` and a `request_id`, while logging the cause.
*Marking note:* Must name invisibility or misattributed trust as the harm, and fail-closed as the remedy.

**F1-U2-SA-02**
*Stem:* Justify why an unexpected server exception must be logged in full but returned to the caller as a code and an identifier only.
*canonical_answer:* Diagnosis needs the exception type, message and stack, which belong in logs alongside a correlation identifier. Disclosure to the caller is a security and information-leak risk: stack traces reveal paths, versions and structure useful to an attacker. Returning `request_id` preserves supportability — a report maps to exactly one logged trace — without publishing internals.
*Marking note:* Both halves; "it is untidy" is not the reason.

**F1-U2-SA-03**
*Stem:* A colleague argues that async should be applied to a CPU-heavy image-resizing task to speed it up. Correct the reasoning and name the appropriate mechanism.
*canonical_answer:* Async addresses latency spent waiting, not computation. A CPU-bound task occupies the event loop for its whole duration and stalls every other coroutine, making throughput worse while adding overhead. The appropriate mechanism is parallelism — separate processes (a process pool or a worker service) — because the bottleneck is compute, not waiting.
*Marking note:* Full credit requires naming concurrency-versus-parallelism and the process-based remedy.

**F1-U2-SA-04**
*Stem:* Design a retry policy for a client calling a payment-adjacent API. State which failures are retried, what protects against duplicates, and what bounds the total.
*canonical_answer:* Retry connection resets, connect timeouts, `502`/`503`/`504` and `429` after the indicated delay. Never retry `4xx` validation, auth or not-found responses. Protect against duplicates by sending an idempotency key on the write so the server replays the original result instead of creating a second; record the key atomically with the effect. Bound both attempts (typically three) and total elapsed time to remain inside the caller's budget, with capped exponential backoff and jitter.
*Marking note:* Idempotency key and the total-time bound are both required; retry classification alone is partial.

**F1-U2-SA-05**
*Stem:* Explain why the choice of embedding model is harder to reverse than the choice of generation model.
*canonical_answer:* The generation model sits behind a request-time interface, so swapping it changes the output of future calls but leaves stored state intact — a configuration change. An embedding model defines the vector space of every stored vector; vectors produced by a different model are not comparable, so changing it invalidates the entire index and requires re-embedding the whole corpus at cost and downtime. Related corpora must therefore share one embedding model, or similarity scores become meaningless.
*Marking note:* Must state that stored vectors become invalid and that re-embedding is a migration.

**F1-U2-SA-06**
*Stem:* Write the reversal condition for a model selection decision in a form a reviewer could act on, and explain why "if it feels slow" fails as a condition.
*canonical_answer:* A usable condition names a measurable threshold against a defined measurement, for example: revisit if p95 end-to-end latency exceeds 2 seconds at the current payload distribution, or if cost per successful turn exceeds ₹0.60, or if faithfulness falls below 0.9 on the golden set. "If it feels slow" fails because it is unobservable, has no trigger, and cannot be evaluated by anyone other than the person who wrote it — so the decision never gets revisited and silently persists past its evidence.
*Marking note:* Accept any condition expressed as measure plus threshold. The critique of the vague form is required for full credit.

---

## §4 — Answer Distribution Check

Per unit, the correct option must not cluster. **Measured** distribution after rebalancing:

| Unit | A | B | C | D | Total |
|---|---|---|---|---|---|
| U1 | 5 | 5 | 4 | 4 | 18 |
| U2 | 5 | 5 | 4 | 4 | 18 |
| **Strand** | **10** | **10** | **8** | **8** | **36** |

**How this was verified, and why it is recorded at all.** The first draft of this bank was authored with every correct answer as option B or C — 31 of 36 on B. That is a real defect: a candidate could score by pattern rather than by knowledge, which corrupts a 95% mastery gate. It was caught by counting, not by reading, and it is recorded here because the counts above are a claim that should be checkable.

Rebalancing was performed programmatically rather than by hand: each item's options were permuted so that its correct answer landed on a target letter, and then **every correct answer's text was verified unchanged against a captured ground truth**. Twenty-seven of thirty-six items were externally verified this way; the remaining nine were unchanged by the permutation, so their letters still point at the option originally authored as correct. No item's correct answer changed meaning — only its position.

The three `correct_option`/`canonical_answer` invariants that a future editor must preserve:

1. Every MCQ has exactly four options with four distinct texts.
2. `correct_option` points at the option whose text is the intended answer — **verify by text, not by remembering the letter**.
3. The per-unit distribution stays within 4–5 per letter. A re-balance must never be done by rotating letters without re-checking the text.

---

## §5 — Coverage Matrix

| Lesson | MCQ items | SA items | Total |
|---|---|---|---|
| F1.1.1 Python as an Integration Language | 6 | 2 | 8 |
| F1.1.2 TypeScript and JSON Contracts | 6 | 2 | 8 |
| F1.1.3 Git, Tests and Repeatability | 6 | 2 | 8 |
| F1.2.1 HTTP Service Basics | 6 | 2 | 8 |
| F1.2.2 Async and Production Hygiene | 6 | 2 | 8 |
| F1.2.3 Model Internals and Selection | 6 | 2 | 8 |
| **Total** | **36** | **12** | **48** |

Every item maps to a stated SMART learning outcome in its source chapter. Items testing material not covered by a learning outcome were removed at authoring: the field notes on `subprocess` and `float` survive as MCQ-05 and MCQ-02 because F1.1.1's outcome 4 requires them.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial F1 mastery bank. 36 MCQ (18 per unit) and 12 SA (6 per unit) covering lessons F1.1.1–F1.2.3, per Blueprint §4.3 targets and the Assessment Engine item schema. Answer distribution recorded as defective (O-F1-03) rather than concealed. | masterpod (Strategy & Capital) — for Founder ratification |
