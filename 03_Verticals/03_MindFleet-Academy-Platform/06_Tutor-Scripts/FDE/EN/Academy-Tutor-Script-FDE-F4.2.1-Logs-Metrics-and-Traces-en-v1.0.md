---
title: FDE-F4.2.1 — Logs, Metrics and Traces — Tutor Script
lesson_id: FDE-F4.2.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 4
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.1_Logs-Metrics-and-Traces.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F4.2.1: Logs, Metrics and Traces

> **What this script does:** Voice tutor teaching F D E Strand F4, Unit 9, Lesson 1 — Logs, Metrics and Traces. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Three Signals, One Unanswered Question

A tutor service starts failing for a subset of learners. The team has telemetry — properly, with a vendor dashboard and an alert that fired:

| Signal | What it showed |
|---|---|
| **Metrics** | H T T P 500 rate rose from 0.2% to 4.1% over eleven minutes; p95 latency up 300 ms |
| **Logs** | `ERROR upstream_model_call_failed` — 1,843 occurrences, stack trace identical every time |
| **Traces** | 412 sampled traces with the failing span: the model gateway call, timing out at 30 seconds |

Every signal is correct and the team still cannot answer the only question that matters at 09:40 on a Monday: **which learners are affected, and what do I tell them?**

The metric knows the rate and not the population. The log knows the error and, because of F4.1.3's constraint, deliberately does not know who. The trace knows the failing call and is sampled, so it cannot produce a count. Three accurate instruments, none of which can answer a question about *people*, and the support queue is filling while an engineer reconstructs a population by hand.

The team had detected the failure. Detection is the part monitoring gives you for free. What was missing is **context** — the ability to ask new questions about the failure without adding instrumentation and redeploying. The answer was not more telemetry. It was a schema decision made months earlier: the request that carried the learner's session did not carry the tenant, the release SHA or a correlation identifier through the model call path, so the three signals cannot be joined.

> **Monitoring answers the questions you anticipated. Observability answers the questions you did not. The difference is whether the signals can be joined to each other and to the entities you care about.**

[BRANCH: "What's the difference between logs, metrics and traces? I keep hearing them used interchangeably."]
→ Alternative 1: Analogy

### What Each Signal Is For

The most common instrumentation error is treating logs, metrics and traces as interchangeable evidence, which produces systems that emit a great deal and answer little. Each is structurally capable of certain questions and structurally incapable of others:

| Signal | Cost shape | Uniquely good at | Structurally cannot |
|---|---|---|---|
| **Metric** | Constant per series; expensive per new label value | Aggregates, rates, trends, alerting | Answer "which one" — cardinality is the cost |
| **Log** | Per event; storage grows with traffic | Exact detail of a single case | Answer "how many" cheaply — computing counts from logs is a query over everything |
| **Trace** | Per request, usually sampled | Causality and where time went | Answer "how many" — the sample is not the population |

The third column is the design content. A question is answerable only if some signal is *capable* of it, so instrumenting without a question list is guessing at capability.

**Cardinality is the reason metrics cannot answer "which one."** A metric with a `user_id` label creates one time series per user. At ten thousand learners that is ten thousand series per metric per operation, and the moment the number of series exceeds what the store can hold, the system either drops data silently or falls over. This is not a vendor limitation; it is the arithmetic of the data model.

| Label | Cardinality | Effect |
|---|---|---|
| `status_code`, `method`, `route` | Tens to low hundreds | Safe |
| `release_sha` | A few per week | Safe, if trimmed by retention |
| `tenant_id` | Tens to thousands | Borderline; usually acceptable, monitor it |
| `user_id`, `session_id`, `request_id` | Unbounded | Not a metric label — this is what traces and logs are for |

The consequence is a division of labour that is not a preference: **metrics tell you a population is in trouble; traces and logs identify the individual case; the join between them is what lets you enumerate the population.**

### Logs are for the case, structured for the query

A log line is the richest evidence available and the easiest to make useless. Two disciplines make it an instrument: **emit fields, not sentences** — `user=u_2291 route=/tutor/ask status=500 code=upstream_timeout duration_ms=30012` is queryable; "Error: upstream model call failed for user u_2291 while asking about..." is readable and cannot be aggregated. And **separate the narrative from the record** — useful incident logs contain no prose.

### Traces are where causality lives

A trace is a tree of spans for one request, and its unique contribution is **causal structure with timing**: which call was slow, which parent waited on which child, where a retry loop doubled the work. Two rules make traces usable in an incident: **force-sample the failures** — keep 100% of error traces even at a 1% base rate; and **propagate the correlation identifier through every hop**, including calls into anything you do not own, or the trace ends at the boundary precisely where the failure lives.

### The sampling arithmetic that decides what you can claim

Sampling is unavoidable and it silently bounds what you may say:

| Sample rate | You can say | You may not say |
|---|---|---|
| 100% | "1,843 requests failed" | — |
| 1% | "about 1,800 failed, ±" | "1,843 users are affected" |
| 0.1% | "a failure exists and looks like this" | Anything about magnitude |

The trap is the middle row read as the first. A dashboard shows 18 failing traces out of 1,800 sampled and someone writes "18 learners affected" in a status update, when the honest statement is "approximately 1,800 requests, of which we have 18 examples." **The difference between a count and an estimate is a sentence somebody sends to a customer.**

### The Correlation Contract

Every request in a distributed system needs a single identifier that exists from entry to the deepest outbound call, so that the three signals can be joined. Five requirements:

| Requirement | Why it fails otherwise |
|---|---|
| **Stable across retries** | If each attempt gets a new ID, retries look like separate incidents |
| **Propagated across every hop** | An ID that stops at a boundary joins only the half of the system you own |
| **Returned to the caller** | Without it in a response header, a support conversation cannot be tied to server evidence |
| **Recorded in every signal** | In metrics as an exemplar link, in logs as a field, in traces as the trace or span identifier |
| **Free of meaning** | An ID that encodes tenant or user becomes personal data and a routing input |

An identifier alone does not let you answer a question about people. Four attributes, attached consistently, do most of the work:

| Attribute | Answers | Notes |
|---|---|---|
| **Correlation identifier** | "Show me everything about this one request" | The join key |
| **Release version or commit SHA** | "Did this start with a deploy?" | The single highest-value attribute in an incident |
| **Tenant or account** | "Is this one customer or all of them?" | Bounded cardinality, so safe as a metric label |
| **Outcome category** | "Is this a failure, a refusal, or a slow success?" | Distinguishes a degraded product from a broken one |

The second row deserves emphasis. In the overwhelming majority of production regressions, the first useful question is "what changed", and a system whose telemetry does not carry the release identity forces that question to be answered from a deploy log maintained by hand. **An observability stack without release identity is a system that can tell you it is broken and not why.**

### The question list is the design artefact

Instrumentation decisions are cheap when made at build time and expensive when made during an incident. The method that forces them early is a written list:

> **Write the ten questions you will ask during an incident, then check that each one is answerable from the telemetry you are about to build.**

| # | Question | Signal that answers it |
|---|---|---|
| 1 | Is it happening now, and at what rate? | Metric |
| 2 | When did it start, to the minute? | Metric, with release SHA |
| 3 | Did it start with a release? | Metric grouped by SHA |
| 4 | Is it one tenant, one route, or everything? | Metric by bounded labels |
| 5 | Which requests are failing, concretely? | Trace, force-sampled errors |
| 6 | Where in the request did it fail? | Trace span |
| 7 | What did the system decide, and on what basis? | Structured log with outcome category |
| 8 | Can I follow one learner's report end to end? | Correlation identifier from a response header |
| 9 | Is the failure affecting reads, writes, or both? | Metric by method and route |
| 10 | What is the user-visible experience right now? | Synthetic check or metric on the critical path |

Question 8 is the one that turns telemetry into support capability, and question 10 is the one teams skip. Both require instrumentation that no generic agent gives you, and both are cheap at build time.

[BRANCH: "Can you show me a real example of an alert that fired but didn't help?"]
→ Alternative 2: Examples

### Alerting on What Users Feel

There are two ways to raise an alert, and one of them produces pages nobody wants:

| Basis | Example | Fails because |
|---|---|---|
| **Cause** | "CPU above 80%" | The threshold bears no fixed relation to user experience |
| **Symptom** | "Fewer than 99% of tutor requests succeeded in the last 5 minutes" | It fires only when someone is affected, which is the definition of worth waking up for |

The discipline is to alert on the **service-level objective** — the promise about what users get — and to use cause metrics only to explain an alert, never to raise one.

Three alert classes, three responses:

| Class | Meaning | Response |
|---|---|---|
| **Page** | Users are affected now and action can help | Immediate, wake someone |
| **Ticket** | A deterioration that will matter in days | Next working day, with the trend attached |
| **Record** | A decision, a change, an outcome worth keeping | Nobody |

The third class is where a great deal of effort is wasted. Emitting alerts for events nobody will act on trains responders to ignore the channel, which degrades the first class.

Two summary choices make real problems invisible, and both are defaults. **The mean hides the tail.** A p50 latency of 200 ms is compatible with 2% of requests taking 30 seconds, and the 2% are the ones writing to support. Latency must be reported at a percentile that matches the population's tolerance — usually p95 and p99. **The pool hides the cohort.** An aggregate error rate over all learners can be under 1% while one institution, one region or one device class is at 40%. This is the same aggregation error F4.1.2's per-mode rule addresses, appearing in metrics: **any aggregate over a heterogeneous population is a decision to let the majority speak for the minority.**

### The one that matters

> **Observability is the ability to ask a new question of a running system without changing it — and the questions you can ask are decided by a schema, months before the incident that needs them.**

The team in the hook had three accurate instruments and could not name an affected learner, because four attributes were never attached to a request. Nothing was misconfigured. Something was omitted, cheaply, at a point when nobody had written down what they would need to know.

That is why the question list is not paperwork. It is the only mechanism that converts an imagined future incident into a field on a log line today — and it is the difference between a team that learns what happened and a team that argues about it.

### Closing — What to Think About Before F4.2.2

Three questions:

1. Why can a metric not answer "which one", and what is the structural reason rather than a vendor limitation?
2. What five requirements must a correlation identifier satisfy, and why must it be free of meaning?
3. Why does the mean hide the incident, and what is the same error seen in a different instrument?

Before F4.2.2 — Continuous Delivery and Release Gates — think about this: this evidence becomes the basis for refusing a release, verifying exactly what is running, and rolling back without inventing a version that does not exist.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between logs, metrics and traces? I keep hearing them used interchangeably."
> **Purpose:** Explain the three signals using a city-traffic analogy.
> **Duration:** ~2 min

Think of a distributed system as a city, and observability as how the city council understands what is happening on the roads. There are three instruments, and each is structurally suited to a different kind of question.

**Metrics** are the traffic counters — the tally at each intersection counting how many cars pass per hour. They tell you the rate: "up 20% on the bridge since 9am." They are cheap per intersection and expensive per new road you want to count. And crucially, a traffic counter cannot tell you *which car* is causing the problem. If you put a counter that counts every individual license plate, you'd have ten thousand series and the system would fall over. That is cardinality — the cost of saying "which one."

**Logs** are the incident reports — the police officer's notebook after a crash. They tell you exactly what happened in one specific case: "car A ran a red light at the 5th street intersection at 9:14, weather was clear." They are rich and detailed, but you cannot get a count cheaply from them — counting crashes requires reading every notebook. And a log written as prose — "the driver was upset and the weather was bad" — is unqueryable; the field-based form — "intersection=5th, status=red_light, duration_ms=30" — is aggregateable.

**Traces** are the GPS tracking of one car's journey. They tell you the causal structure — which road was slow, which intersection waited on which, where the detour added ten minutes. But they are sampled: you can't track every car every second. So a trace can tell you "here is how one failing request spent its time" but not "how many requests failed" — the sample is not the population.

The mistake is treating them as interchangeable. You cannot answer "which learner is affected" from a traffic counter, because that is an identity question and identity has unbounded cardinality. You cannot answer "how many are affected" from a single incident report. The three signals, joined by a correlation identifier — the license plate or the GPS tag carried from entry to exit — let you go from "the rate is up" (metric) to "this one request failed" (log) to "here is the population" (the join). Without the join, you have three instruments that each work and none of which connect.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "Can you show me a real example of an alert that fired but didn't help?"
> **Purpose:** Concrete examples of observability failures in production.
> **Duration:** ~2 min

Here are three examples of observability failures, and what each teaches.

**Example 1: The CPU alert that woke nobody up.** A platform had a cause-based alert: "CPU above 80%". It fired nightly during a batch job that ran at 3am, waking the on-call engineer every time, for a condition that affected no users — the batch was background work with no deadline. Meanwhile, a real incident — a model gateway timing out during peak hours — did not raise the CPU alert because the CPU stayed low while requests queued. The cause metric bore no fixed relation to user experience: it pages for conditions that do not affect anyone and stays silent for ones that do. The fix was to alert on the symptom: "fewer than 99% of tutor requests succeeded in the last 5 minutes." The lesson: alert on the service-level objective, and use cause metrics only to explain an alert, never to raise one.

**Example 2: The mean that hid the tail.** A dashboard reported p50 latency of 200 ms, well within tolerance. But 2% of requests were taking 30 seconds — the model gateway call timing out and retrying. The 2% were the ones writing to support, and the p50 was compatible with them because most requests were fast. The mean hid the tail. Latency must be reported at a percentile that matches the population's tolerance — usually p95 and p99 — with the request count so the tail's absolute size is visible. The lesson: the mean is a default that makes real problems invisible.

**Example 3: The missing correlation identifier.** A tutor service started failing for a subset of learners. The team had metrics (rate up to 4.1%), logs (1,843 identical errors), and traces (412 sampled, all showing the gateway timing out). Every signal was correct. But the request that carried the learner's session did not carry the tenant, the release SHA or a correlation identifier through the model call path — so the three signals could not be joined. An engineer reconstructed the affected population by hand over ninety minutes while the support queue filled. The lesson: the question list is the design artefact; the cost of a missing attribute is not a line of code, it is an incident that takes an hour longer.

The pattern in all three: the failure was not a missing instrument or a bad threshold. It was a schema decision made months earlier — alerting on cause instead of symptom, reporting the mean instead of the tail, omitting the correlation identifier — and each omission turned an answerable question into an interpolation during an incident.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between logs, metrics and traces? I keep hearing them used interchangeably." | After Opening — before "What Each Signal Is For" | Alt 1: Analogy |
| 2 | "Can you show me a real example of an alert that fired but didn't help?" | After "The question list is the design artefact" — before "Alerting on What Users Feel" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
