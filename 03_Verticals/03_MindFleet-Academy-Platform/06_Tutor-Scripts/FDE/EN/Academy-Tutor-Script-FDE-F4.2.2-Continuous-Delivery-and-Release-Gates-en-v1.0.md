---
title: FDE-F4.2.2 — Continuous Delivery and Release Gates — Tutor Script
lesson_id: FDE-F4.2.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 5
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.2_Continuous-Delivery-and-Release-Gates.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F4.2.2: Continuous Delivery and Release Gates

> **What this script does:** Voice tutor teaching F D E Strand F4, Unit 9, Lesson 2 — Continuous Delivery and Release Gates. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Ticket That Closed Itself

A support ticket reports that a learner's completed lesson does not show as complete. The cause is found in an hour and fixed in twenty minutes. The change is merged, pushed to main, and the ticket is marked resolved with a link to the commit.

The learner replies, two days later, that it still does not work.

The investigation finds three things, in this order:

**The deployment never ran.** The pipeline triggered, failed on a lint step nobody was watching because the notification went to a channel that had been muted during an unrelated incident, and the running release was now eleven commits behind main.

**The commit was not the release.** What ran in production was an image built from a commit twelve hours earlier, and the relationship between "merged" and "serving customers" had never been anything but an assumption.

**The rollback target had drifted.** The last known-good release had been superseded twice during the outage window, so the version anyone would have named as "the previous one" no longer existed in the registry.

None of the three is exotic; each is a normal consequence of a delivery process that is a pipeline plus a habit. The habit — "when I push, it deploys" — is accurate 95% of the time, and the 5% is composed of exactly the moments when accuracy matters: incidents, freezes, partial failures, and the end of a long day.

> **A `git push` is not evidence of deployment. Only the runtime artefact's identity is evidence, and only if you checked it.**

Two consequences organise this chapter. **First**, a release must have an identity that can be verified from outside the pipeline — a commit and a digest, confirmed against what is actually serving. **Second**, the way back must exist before the way forward is taken, because a release without a verified rollback target is not a release; it is a one-way door with a progress bar.

[BRANCH: "What's the difference between a deployment and a release? I keep hearing them used as the same word."]
→ Alternative 1: Analogy

### A Release Is an Identity, Not an Event

Every release must be able to answer four questions, and a process that cannot answer all four is not a delivery process — it is a hope with automation.

| # | Question | Evidence required |
|---|---|---|
| 1 | **What am I shipping?** | An exact commit, and an immutable artefact digest |
| 2 | **Did it pass?** | Gate results bound to *that* artefact, not to a similar one |
| 3 | **What is running now?** | The runtime's own report of its version, not the pipeline's belief |
| 4 | **What is my way back?** | A named, verified, still-present prior release |

Question 3 is the one that gets skipped, and it is the one the hook turns on. A pipeline that reports success is reporting on its own execution. A service that reports its version at a health endpoint is reporting on reality. **The two must be compared, and the comparison is the act that converts a deployment into a verified release.**

Question 4 is a precondition, not a contingency. The way back has to be established *before* the way forward is attempted, because the moments when it is needed are the moments when establishing it is hardest.

### Identity, in three layers

| Layer | Artefact | Property |
|---|---|---|
| **Source** | Commit SHA | Immutable, but does not determine the build |
| **Build** | Image digest | Content-addressed, so it identifies exactly what runs |
| **Runtime** | Reported version at a health surface | The only one that describes the customer's experience |

The relationship between the layers is what F3.2.2 established: build once, promote by digest, never rebuild per environment. The addition here is the third layer — **the runtime must be able to state its own identity**, because that is the only claim that can be verified rather than trusted. A system that cannot report its own version forces every incident to begin with an archaeological question.

### Coordinated releases: the partial state problem

Once a system has more than one deployable, a release is a set of versions, and the set does not change atomically. The consequence is a window in which the versions disagree, and the number of possible disagreements grows with the number of components.

| Change touching | Requires | If released independently |
|---|---|---|
| A request contract | Frontend and A P I released together | One side sends a field the other cannot parse |
| A schema | Migration before the code that needs it | The code queries a column that does not exist |
| A model or prompt | The evaluation gate re-run for the new pair | The gate certified a combination nobody is running |
| An authentication claim | Both the issuer and the verifier | Valid tokens are rejected, or invalid ones accepted |

The rule is not "always release together" — it is **identify the changes that cannot be safely separated, and treat them as one release unit with one identity**. Everything else may proceed independently, and should.

Migrations deserve their own sentence, because they are the most common irreversible element. A migration applied before the code that expects it is compatible, in the additive direction, with the previous code. A migration that drops or renames is not, and it must be sequenced as an expand-then-contract pair across two releases. **A destructive migration in the same release as the code that stops using a column gives you a release you cannot roll back.**

### The gate set, and the ordering rule

Gates answer question 2, and a complete set covers four distinct risks:

| Class | What it protects | Examples |
|---|---|---|
| **Correctness** | The code does what it says | Unit and integration tests, type checking |
| **Contract** | Components still agree | Schema and A P I conformance, drift as a build failure |
| **Quality** | The system is still good at its purpose | The evaluation gate with its thresholds and per-mode floors |
| **Constraint** | Legal and safety obligations hold | No payloads in telemetry, residency assertion, dependency policy |

The ordering rule is economic: **run the cheapest and most likely-to-fail gate first.** A lint failure should not consume twenty minutes of evaluation compute, and an evaluation failure should not be discovered after a staging deploy.

The binding rule is more important than the ordering: **a gate must be bound to the artefact being shipped.** A gate that ran on a rebuild of the same commit has measured a sibling, not the release. This is F3.2.2's build-once-promote rule wearing a different hat, and the failure it prevents is subtle — everything is green and the certified artefact is not the deployed one.

### Gates That Refuse

A gate is a refusal, not a report:

| A report | A gate |
|---|---|
| Surfaces a number | Fails the build |
| Can be scrolled past | Blocks the pipeline |
| Has an audience | Has an owner |
| Trends over time | Holds a threshold |

The test of whether something is a gate is whether it has ever stopped a release that someone wanted to ship. A quality check that has passed for eleven months and never blocked anything is either very good or not connected to the pipeline, and the second is more likely.

Three ways gates decay:

| Decay | How it happens | Tell |
|---|---|---|
| **Threshold drift** | The number is lowered each time it is inconvenient, "temporarily" | The threshold's history is a record of exceptions |
| **Scope narrowing** | Failing cases are excluded from the set rather than fixed | The evaluated item count falls without a recorded reason |
| **Silent detachment** | The check runs but its failure does not block | A red result in a green pipeline |

A gate result has three outcomes, not two, and collapsing them is a governance error:

| Outcome | Meaning | Required action |
|---|---|---|
| **Pass** | Threshold cleared on the shipped artefact | None |
| **Fail** | Threshold missed | Fix, or invoke a recorded exception |
| **Invalid** | The gate could not evaluate — missing eval data, unreachable dependency | Treat as fail; never as pass |

The third outcome is where systems quietly break. A gate whose eval set failed to load, whose judge timed out, or whose fixture was absent will frequently report a pass, because the absence of a failure is not a failure in most code. **An unevaluated release is not a passing release**, and the rule that protects it is fail-closed.

### The exception path is part of the gate

Every real system ships something that failed a gate at some point, and the difference between a responsible system and a decaying one is whether that is a recorded decision.

| Element | Why |
|---|---|
| A named approver with the authority to accept the risk | Otherwise the exception is taken by whoever is on call |
| A written statement of the risk accepted | The sentence that will be read aloud if it goes wrong |
| An expiry | Exceptions without expiry become the new threshold |
| A follow-up item with an owner | The debt is tracked rather than absorbed |

The third row is the one that decides whether a gate survives a year. An exception that is permanent is not an exception; it is a threshold change that was never documented.

[BRANCH: "Can you show me a real example of a rollback that failed because the target didn't exist?"]
→ Alternative 2: Examples

### Deploy Is Not Release

Deploying is putting an artefact into an environment. Releasing is letting users be affected by it. Conflating them forces every change to be both at once, which means every rollback is a redeploy and every experiment is a release.

| Mechanism | Deploy | Release | Rollback |
|---|---|---|---|
| Redeploy previous version | Needed | Automatic | Slow, and coarse |
| Feature flag | Once | At the flag | Immediate, and surgical |
| Traffic shift | Once | At the router | Immediate |

The flag row is the one that changes the risk profile, and it carries its own obligations: **a flag is a decision with a default, an owner and a removal date.** The failure mode is well documented and boring — flags accumulate, their defaults are forgotten, and a system's behaviour becomes a function of a configuration nobody can enumerate.

### Batch size is the variable that actually matters

A gate protects against the defects it can see. Batch size determines how many defects are invisible to it and how hard the diagnosis is when one gets through.

| Batch | When a defect is found | Cost |
|---|---|---|
| One change | Immediately, attributable | The overhead of the pipeline, per change |
| Twenty changes | At the end, by bisection or guesswork | Debugging a set, not a change |
| A quarter's work | In production, at a customer | The whole release becomes a forensic exercise |

This is why the release cadence question is not primarily a velocity question. **Small releases are safer because they are diagnosable**, and the gate's value depends on the change being small enough that a failure names its cause.

### What gates cannot do

Three limits, stated because a chapter that ends on automation would be misleading. **A gate measures the artefact against the eval set, not the world.** **A gate cannot detect the absence of a requirement.** If nobody wrote a test for tenant isolation, no gate will fail for its absence. **A gate cannot make a decision that belongs to a person.** Shipping on a Friday, accepting a known risk — these are judgement calls. The gate's job is to make the judgement *explicit and recorded*, not to remove it.

> **Automation does not remove decisions. It moves them earlier, where they are cheap to reverse, and leaves a record of who made them.**

### The one that matters

> **Delivery discipline exists to make two sentences true: "this specific artefact is what your customers are using", and "we can put the previous one back, now."**

The hook's team could say neither, and everything else in the release process was downstream of that. Not the gates, not the tests, not the observability — those were all fine and all indexed to an identity that had not been verified.

Which is the strand's recurring shape, stated one more time: **a claim with an artefact behind it survives review; a claim without one is a promise.** This chapter is where the two sentences above stop being promises and become things you can demonstrate in a meeting, with a digest and a timestamp.

### Closing — What to Think About Before F4.2.3

Three questions:

1. A release must answer four questions. Which one is the hook's failure, and why is it the one that converts deployment into evidence?
2. What three outcomes can a gate return, and why must an invalid gate never pass?
3. Why is batch size the variable that actually matters, rather than cadence?

Before F4.2.3 — Incident Response — think about this: the strand's final chapter is taught from a real resolved incident in which the obvious hypothesis was wrong, the impact had to be scoped surface by surface, and the honest record ends with something still unverified.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between a deployment and a release? I keep hearing them used as the same word."
> **Purpose:** Explain deploy vs release using a restaurant analogy.
> **Duration:** ~2 min

Think of it this way. A deployment is like a chef preparing a new dish in the kitchen and putting it on the pass — the plate is ready, it exists, it is in the building. A release is like the waiter carrying that plate out to a customer and them eating it.

The distinction matters because you can have the first without the second. A dish can be on the pass — prepared, plated, verified by the sous-chef — and never served to anyone. That is a deployment that has not become a release. And a restaurant that conflates them treats every new dish as immediately customer-facing, which means every experiment is a customer experience and every mistake reaches a diner.

The hook's team had the dish on the pass — the commit was merged, the pipeline ran — but the plate never reached the customer, because the deployment step silently failed and nobody checked. The commit was not the release. The runtime — the waiter who actually carries the plate — was serving a dish built twelve hours earlier, not the one that had just been prepared.

And the way back is the same in both worlds. A restaurant without a rollback plan is like a kitchen that has thrown away the previous recipe — if the new dish turns out to be inedible, you cannot go back. The discipline is to keep the previous recipe verified and present *before* you serve the new one. That is what "establish the way back before the way forward" means: the rollback target must be named, verified, and still in the registry, because the moment you need it is the moment you discover whether it survived.

So: deploy is putting the artefact in the environment. Release is letting users be affected by it. A feature flag is the mechanism that separates them — the dish is on the pass (deployed) but the waiter is told not to serve it yet (not released). The flag has a default, an owner and a removal date, because otherwise you end up with a kitchen full of half-served dishes nobody remembers.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "Can you show me a real example of a rollback that failed because the target didn't exist?**
> **Purpose:** Concrete examples of release and rollback failures in production.
> **Duration:** ~2 min

Here are three examples of release and rollback failures, and what each teaches.

**Example 1: The rollback target that had drifted.** A platform had a release that introduced a regression. The on-call engineer followed the runbook and named "the previous release" as the rollback target. The registry had pruned it — the release had been superseded twice during an outage window, and the version named in the runbook no longer existed. The engineer spent ninety minutes finding a still-present artefact that was functionally equivalent, during which users were on the broken release. The lesson: a rollback plan that references a release no longer present is not a plan; the check is cheap — resolve the reference, today, and again before every release.

**Example 2: The gate that returned pass on missing data.** A quality gate ran the evaluation set, but the eval data failed to load silently — a fixture path was wrong. The gate reported pass, because the absence of a failure was not a failure in the code. The release shipped with an unevaluated system. Three days later, a real user hit a defect the gate would have caught. The lesson: a gate that could not evaluate must return invalid, never pass — an unevaluated release is not a passing release, and the fail-closed rule is the same one established for authorization and spending.

**Example 3: The destructive migration in the same release.** A team added a new column, renamed an old one, and dropped the old one — all in one release. The code that used the old column was updated in the same release. When the release regressed, the team tried to roll back, but the rollback would have restored the dropped column and broken the new code, or kept the new column and left the old code pointing at nothing. The release could not be rolled back. The lesson: a destructive migration in the same release as the code that stops using a column gives you a release you cannot roll back — migrations must be sequenced as expand-then-contract across two releases.

The pattern in all three: the failure was not a missing tool or a bad threshold. It was a release process that had not made the way back real — a target that had drifted, a gate that passed on nothing, a migration that closed the door behind it — and each was discovered at the moment the team needed the thing they had assumed existed.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between a deployment and a release? I keep hearing them used as the same word." | After Opening — before "A Release Is an Identity, Not an Event" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a rollback that failed because the target didn't exist?" | After "The exception path is part of the gate" — before "Deploy Is Not Release" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
