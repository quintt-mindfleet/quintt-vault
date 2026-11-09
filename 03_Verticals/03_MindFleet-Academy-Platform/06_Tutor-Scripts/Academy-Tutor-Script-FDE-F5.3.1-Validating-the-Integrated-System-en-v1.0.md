---
title: FDE-F5.3.1 — Validating the Integrated System — Tutor Script
lesson_id: FDE-F5.3.1
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 1
language: en
version: v1.0
status: draft
tutor_style: conversational
includes_code_walkthrough: true
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.1_Validating-the-Integrated-System.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F5.3.1: Validating the Integrated System

> **What this script does:** Voice tutor teaching FDE Strand F5, Unit 12, Lesson 1 — Validating the Integrated System. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Fifty-Three Tests Passed, and Nobody Could Log In

The release was covered. Fifty-three of fifty-three tests passed. The deployment went out, and within minutes every administrator and every student on the platform received a server error.

The cause was not exotic. An upstream dependency returned the authentication payload in a **wrapped** shape rather than the **bare** shape the code expected. Nothing inside the application was wrong. The boundary was wrong — the shape of a response crossing into the system from outside it — and the boundary was, by construction, the one place the test suite could not see, because the tests supplied the shape the code expected.

Three things about the incident are worth keeping. **The tests were not badly written.** They tested what a unit test can test, and they did it thoroughly. The defect lived at a seam, and a seam is what a unit test replaces with a stand-in.

**A hypothesis was generated and then rejected by measurement.** The immediate suspicion was a migration that had gone out with the release. Reading production read-only showed the migration was not the cause. That rejection prevented a repair that would have changed a good system in response to a wrong theory — and it is only possible if someone looks before acting.

**The fix took less than an hour; the release was versioned.** The corrected API build was deployed as a successor, with the prior deployment recorded as the rollback target. The rollback was available because it had been decided in advance, not because anyone improvised it under pressure.

And one thing did not happen, which is the most useful part: **the access-granting path was left unverified.** It appeared to work. Nobody had tested it twice. That single line in the record is a better indicator of a mature delivery than the fifty-three passing tests, because it is the honest residue of a validation that knew its own boundary.

> **Validation is not the act of proving the system works. It is the act of establishing what was tested, in what environment, against which version — and stating what remains unverified in the same document.**

[BRANCH: "What's the difference between a seam and a bug?"]
→ Alternative 1: Analogy

### Three Levels and the Seams Between Them

Validation happens at three levels, and each answers a different question. A delivery that does only the first is the hook:

| Level | The question | Who runs it | What it cannot see |
|---|---|---|---|
| **Unit and component** | Does this piece behave as specified in isolation? | Engineers, on every change | Anything about the seam to the next piece |
| **Integration and system** | Do the pieces work together, on real data, through the whole path? | Delivery, on a deployed environment | Whether a real person will use it |
| **Acceptance** | Does it satisfy the criteria the customer agreed? | Delivery and customer together | Whether the outcome moved — that is F5.2.3 |

The middle level is the one this chapter is about, and it is the level most often replaced by an assumption. The assumption's form is always the same: *the components are tested, therefore the system is tested.* The hook is what that assumption costs when the seam is a third-party payload shape.

### Why defects concentrate at seams

A seam is any place where one system's output becomes another's input. Seams fail disproportionately for four reasons, and each suggests a specific check:

| Seam property | Why it fails | The check |
|---|---|---|
| **Shape is assumed** | The payload's structure is what the consumer expects, not what the producer sends | Assert on the real payload, captured from the real dependency |
| **Ownership is split** | Neither side's tests cover the boundary, because it is nobody's unit | One named owner for each seam, with a contract test |
| **Configuration differs** | It works in the environment where configuration was supplied by hand | Compare configuration between environments, explicitly |
| **Failure is silent** | The seam degrades gracefully into a wrong answer rather than an error | Test the failure path: what does the consumer do when the producer misbehaves |

The fourth is the most dangerous and the least often tested. An error is a signal. A seam that returns an empty list instead of raising, or a default value instead of failing, produces a system that works — on the wrong data — and the discovery comes from a user who trusted the number.

> **Test the seam against the shape the producer actually sends, and test what the consumer does when the producer sends something else.**

### Real data, real configuration, real volume

Three substitutions turn an integration pass into an integration assumption:

| Substitution | What it hides | The version that reveals it |
|---|---|---|
| Representative sample for real data | Every value that is null, malformed, duplicated or in a legacy format | One full slice of production-shaped data, including its worst records |
| Local configuration for deployed configuration | Environment variables, secrets, hosts, feature flags | A comparison of configuration between the two environments, item by item |
| Small volume for expected volume | Queues, batch windows, rate limits, timeouts | One run at expected peak, with the criterion defined before the run |

The third has a specific trap: a load test whose failure counter was read from the wrong field produced a failure rate that looked catastrophic and was not, and whose apparent ceiling was a **request-rate setting** rather than a capacity limit. Both errors were in the *reading* of the measurement, not in the system. **A performance test's pass criterion is as much of a deliverable as its result**, and it must be written before the run.

### The evidence rule

Every validation produces an artefact or it did not happen. The artefact has four fields, and the fourth is the one that makes it usable later:

| Field | Content |
|---|---|
| **What was run** | The check, in one sentence, with its expected result |
| **Where** | The environment, and the version or digest of what was deployed |
| **Result** | Pass, fail, or not run — "not run" is a permitted and valuable outcome |
| **Who and when** | A person's name and a date |

A result without the deployed version is not evidence, because it cannot be reproduced and cannot be attributed to the thing that shipped. This is the same discipline as F4's rule that the runtime-reported version is the only verifiable identity: **the artefact bound to a digest is evidence; a message saying "verified" is a claim about the past by someone who may not remember which build they were looking at.**

### The Seven-Point Integration Pass

Seven checks, in this order, on a deployed environment with real configuration:

| # | Check | The specific question |
|---|---|---|
| 1 | **The whole path, as a user** | From first contact to last state change, with a real account, in one sitting, without anyone helping |
| 2 | **Seam inventory** | Every external boundary named, its owner named, and its real payload shape captured |
| 3 | **Configuration parity** | Every setting compared between environments; every difference explained or eliminated |
| 4 | **First-run and empty state** | What a brand-new account with no data sees, and whether it is a correct empty state or a broken one |
| 5 | **Failure paths** | What happens when each dependency is slow, unavailable, or returns something malformed |
| 6 | **Repeat and idempotency** | The same action performed twice: same result, or a duplicate? |
| 7 | **Rollback rehearsal** | The way back, performed, timed, and recorded — not planned |

Why the order matters. The first check comes first because it is the only one that resembles the customer's experience, and because it is surprisingly effective: a person who is not the author, using the system without assistance, finds in twenty minutes what a week of component testing did not. The rule is that **the person walking the path may not be the person who built it** — the author unconsciously supplies the missing step.

The sixth check exists because the hook's one unverified item was exactly this: an access-granting path that worked, whose second invocation was never tried. Idempotency is not an optimisation; it is the property that decides whether a retry, a double-click or a network timeout creates a duplicate record, a double credit, or a second email to a customer.

The seventh exists because a rollback that has not been performed is a plan. The rehearsal's outputs are three: **how long it takes**, **whether the data written since the release is compatible with the earlier version** (frequently it is not), and **who has the authority to call it**.

### Code walkthrough: assert on the real payload, not the assumed one

The seam check from check 2 is a small piece of code. The failure in the hook was a payload shape — wrapped versus bare. Here is how you turn that assumption into an assertion on the real producer's output:

```python
def assert_seam_shape(auth_response, expected_shape):
    """
    Seam check: assert the REAL payload the producer sends,
    not the shape the consumer assumes.
    A wrapped payload where a bare one is expected is the hook.
    """
    # Normalise first, then assert — the shape is the contract.
    user = auth_response.get("user", auth_response.get("data", {}).get("user"))
    if user is None:
        raise AssertionError(
            f"Seam violated: payload shape {list(auth_response)} "
            f"has no user; expected {expected_shape}"
        )
    # A silent seam would return {} here and pass. An empty
    # list is not an error — it is a wrong answer the consumer trusts.
    if not user.get("token"):
        raise AssertionError("Seam violated: missing token in real payload")
    return user["token"]

# Pass a payload captured from the REAL dependency:
assert_seam_shape({"user": {"token": "t_123"}}, "bare")
# Wrapped, not bare — the hook's defect:
assert_seam_shape({"data": {"user": {"token": "t_123"}}}, "bare")  # passes the assert? No.
```

The point of the exercise is the last line. The normalisation above would *tolerate* the wrapped shape — which is what made the assertion useless in the hook. A seam check has to fail loudly on the mismatch, not silently accommodate it, because the consumer then works on the wrong shape and the discovery comes from a user, not from the test.

```python
# The robust form: reject the unknown shape explicitly.
def strict_seam(auth_response, expected):
    if list(auth_response) != [expected]:
        raise AssertionError(
            f"Seam shape changed: got {list(auth_response)}, "
            f"expected [{expected}]. Someone changed the producer."
        )
    return auth_response["user"]["token"]
```

That is the shape of a contract test at a seam: a named owner, an explicit expected shape, and a failure that names the producer. It is the check a unit test cannot make, because a unit test supplies the stand-in.

### The unverified list, kept

The pass produces two documents, not one: the results, and the **unverified list**. The list is not a failure of validation; it is its output. Items arrive on it from three directions: a check that could not be run in the available environment; a path that works but whose edges were not exercised; a property that is believed on reasoning rather than on measurement. Each entry carries what would close it, and when.

> **A validation report with an empty unverified list is not a thorough report. It is a report written by someone who did not look hard enough, or who decided the list would be read as a confession.**

### What validation cannot establish

A validation report is more credible when it states its boundary than when it is exhaustive, and four questions are outside it:

| The question | Why the pass cannot answer it | Where it is answered |
|---|---|---|
| Will people use it? | Adoption is a behaviour, not a property | The adoption criterion, measured over weeks (F5.1.3) |
| Did the outcome move? | Requires the baseline and counterfactual | The realization review (F5.2.3) |
| Will it hold at ten times the volume? | Peak testing is a sample of one condition | Instrumented measurement under real load, over time |
| Is it secure against an adversary? | The pass tests behaviour, not resistance | A separate assessment with a different discipline |

The distinction that keeps a report honest is between **"it worked when we tried it"** and **"it works"**. The first is a fact about an occasion; the second is a claim about a population of occasions. Only the second can be made responsibly, and only about paths that were exercised under conditions resembling the ones that will actually occur.

### The assurance trap

There is a specific failure mode worth naming because it is invisible while it happens: **the accumulation of green.** Hundreds of passing checks produce a feeling of confidence that is not proportional to coverage. The feeling is not evidence, and it has a characteristic symptom — when asked whether a specific path is verified, the answer is drawn from the general feeling rather than from the record: "yes, we tested all of that."

The remedy is mechanical and it is the reason the unverified list exists. **The list is the only part of the report that grows more precise as the work improves.** A team whose unverified list is getting shorter and more specific is validating. A team with no list is not.

### The one sentence to carry into a demonstration

Everything in this chapter compresses to a sentence that any delivery must be able to complete, about any path, without looking anything up:

> **"That path is verified, on build X, on this date, by this check — or it is on the unverified list."**

A delivery that can complete that sentence is ready to be demonstrated, because it cannot be surprised by its own system. A delivery that cannot is about to discover something in front of a sponsor, which is the most expensive possible moment and the subject of the next chapter.

### The one that matters

> **A report with an empty unverified list is not a thorough report. It is a report by someone who did not look, or who decided the list would read as a confession.**

The incident in the hook was repaired in under an hour and the release was recoverable, because the way back had been decided before anyone needed it. What it left behind was one line about an untested repeat — and that line is the mark of a delivery that understood its own boundary.

### Closing — What to Think About Before F5.3.2

Three questions:

1. Why do defects concentrate at seams, and why does a unit test by construction miss them?
2. The seventh check is "rollback rehearsal." Why is a rollback that has not been performed merely a plan?
3. What is the assurance trap, and why is an empty unverified list a sign of poor validation rather than thorough validation?

**Next: F5.3.2 — Demonstration and Executive Narrative**, where a validated system is shown to the people who will decide what happens to it, and the narrative has to survive a question nobody prepared for.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between a seam and a bug? They sound the same."
> **Purpose:** Explain seam vs bug using a plumbing analogy.
> **duration:** ~2 min

Think of it this way. Imagine a plumbing system. Each pipe is tested in isolation — the water flows, the joint is tight, the valve opens. That's a unit test.

**A bug is a problem inside one pipe.** The pipe is cracked, or the valve doesn't open. A unit test finds it.

**A seam is the joint where one pipe meets another.** The pipe on one side delivers water in a certain shape, and the pipe on the other expects it in a certain shape. If the joint is misshapen, the water doesn't flow across — and the unit test for each pipe never saw it, because each pipe was tested with a stand-in that matched its expectation. The joint is nobody's unit. Both sides assume the other side is correct, and neither side tests the boundary.

Now here's the hook. The platform had fifty-three tests passing. Every pipe tested. But an upstream dependency — a pipe outside the building — returned the authentication payload in a **wrapped** shape rather than the **bare** shape the application expected. Nothing inside the application was wrong. The joint was wrong. And the joint was, by construction, the one place the test suite could not see, because the tests supplied the shape the code expected.

The analogy explains the four seam failure modes:

**Shape is assumed** — the payload's structure is what the consumer expects, not what the producer sends. Like a joint that expects a two-inch pipe and gets a three-inch one.

**Ownership is split** — neither side's tests cover the boundary, because it is nobody's unit. The left pipe tests to the left, the right pipe tests to the right, and the joint itself is unowned.

**Configuration differs** — it works in the environment where configuration was supplied by hand, but not in the deployed environment where the configuration is set differently.

**Failure is silent** — the joint degrades gracefully into a wrong answer rather than an error. Water flows through, but it's contaminated. The system works — on the wrong data — and the discovery comes from a user who trusted the water.

And the fourth is the most dangerous and the least often tested. An error is a signal. A silent seam is a wrong answer that looks like a success.

So: a bug is a problem inside a pipe, and a unit test finds it. A seam is the joint between pipes, and a unit test replaces it with a stand-in — which is why the seam is where the defect lives. The integration pass is the level that tests the boundary rather than the component.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "Can you show me a real example of a seam failure that unit tests could not catch?
> **purpose:** Concrete examples of seam validation in practice.
> **duration:** ~2 min

Here are three examples of seam failures, and what each teaches.

**Example 1: The wrapped payload.** The platform's release had fifty-three tests passing. Every component tested. The deployment went out, and within minutes every administrator and student received a server error. The cause: an upstream dependency returned the authentication payload in a wrapped shape — `{"data": {"user": ...}}` — rather than the bare shape `{"user": ...}` the code expected. Nothing inside the application was wrong. The boundary was wrong. And the boundary was the one place the test suite could not see, because the tests supplied the shape the code expected. The lesson: **a seam is what a unit test replaces with a stand-in, and the defect lives at the seam.** The fix was a one-line normalisation, but the discipline is the check: assert on the real payload captured from the real dependency, not the assumed shape.

**Example 2: The silent failure.** A reconciliation process returned an empty list when a dependency was unavailable, rather than raising an error. The system "worked" — it processed the empty list and reported success. The numbers were wrong, but nobody noticed until a user trusted the total. The lesson: **a seam that degrades gracefully into a wrong answer rather than an error is the most dangerous and least tested.** An error is a signal. A silent seam produces a system that works — on the wrong data — and the discovery comes from a user who trusted the number. The check: test the failure path — what does the consumer do when the producer is slow, unavailable, or returns something malformed? A wrong answer is the finding.

**Example 3: The misread load test.** A load test produced a failure rate that looked catastrophic. It was not. The failure counter was read from the wrong field. And the apparent capacity ceiling — "the system tops out at 100 requests per minute" — was a request-rate setting, not a capacity limit. Both errors were in the *reading* of the measurement, not in the system. The lesson: **a performance test's pass criterion is as much of a deliverable as its result, and it must be written before the run.** The criterion (what counts as pass) and the reading (which field you look at) are both part of the measurement — and both can be wrong even when the system is fine.

The pattern in all three: validation is not the act of proving the system works. It is the act of establishing what was tested, in what environment, against which version — and stating what remains unverified in the same document. And the sentence to carry into a demonstration: **"that path is verified, on build X, on this date, by this check — or it is on the unverified list."**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between a seam and a bug? They sound the same." | After Opening — before "Three Levels and the Seams Between Them" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a seam failure that unit tests could not catch?" | After "The evidence rule" — before "The Seven-Point Integration Pass" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples + code walkthrough | Arena Agent |
