---
title: FDE-F1.1.3 — Git, Tests and Repeatability — Tutor Script
lesson_id: FDE-F1.1.3
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 3
language: en
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 1, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.3_Git-Tests-and-Repeatability.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.1.3: Git, Tests and Repeatability

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 1, Lesson 3 — Git, Tests and Repeatability. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Repository as an Argument

In the last two lessons, we built two parsers — a Python normaliser and a TypeScript safe parser. They work. You tested them locally. But here's the question that matters in the real world: could a stranger, given only your repository, reproduce your work? Could they clone it, follow your README, run your tests, and get the same result you got?

That's what this lesson is about. Not Git as a tool for saving code. Not Git as a way to track changes. Git as a way to turn code into an argument — a record that another engineer can read, understand, verify, and trust.

Because here's the hard truth: an engineer's work is only as good as another engineer's ability to verify it. That's not a soft statement about collaboration. It's a hard statement about what counts as a deliverable. If someone clones your repository and your tests fail — or your README is incomplete, or your dependencies are unpinned — nothing else you present will be read charitably. Because the first thing they tried did not work.

[BRANCH: "I already know Git. What's there to learn beyond basic commits?"]
→ Alternative 1: Analogy

### Commits Are Arguments, Not Savepoints

Let me start with something most people get wrong about Git. A commit is not a savepoint. It's not a snapshot of "where I am right now." A commit is an argument — a unit of reasoning that says "I made this change, for this reason, and here's what changed."

Here's the difference. When you commit with a message like "updates" or "fix bugs," you've saved your code but you've written no argument. The diff tells you what happened — which lines changed. But only the commit message tells you why. Six months later, when someone is reviewing your history, the diff is still there. But without a message that explains the reasoning, the diff is a mystery.

A good commit message has two parts. The subject line states the change. The body states the reason.

```text
Subject: Fix zero-amount case rejection in normalise_case

The normaliser used `if amount:` to check whether an amount was
present. This is falsy for the value 0, which is a legitimate
amount. Cases with amount=0 were being treated as if no amount
was provided, causing downstream reports to undercount.

Changed the check to `if amount is not None:` to distinguish
between "no amount provided" and "amount is zero."
```

That commit tells a stranger exactly what changed and why. They can read the subject, understand the change. They can read the body, understand the reasoning. They don't need to ask you — the commit answers the question.

The rule: one coherent change per commit. If a commit contains three changes, it has three reasons, and no single message can explain all three. Split it.

### The Diff Is the Review Surface

When another engineer reviews your code, they don't read your full file. They read the diff — the changed lines. That's the review surface. And the quality of that surface depends on your commit discipline.

Small commits are reviewable. Large commits are not. A commit that changes 400 lines across 15 files is a commit that gets a "LGTM" without actually being read. A commit that changes 20 lines in 2 files is a commit that gets a real review, because the reviewer can actually understand what changed.

And here's the rule nobody wants to hear: never mix a reformat with a behaviour change. If you're changing the logic of a function, don't also rename variables, reformat the spacing, and update the imports in the same commit. That's three changes in one commit, and it makes the diff impossible to review. The reviewer can't tell which of the changes is the behaviour change.

Three commits, three reasons. The diff is the surface. Small, clean, reviewable.

### Tests That Survive Change

Now let's talk about tests. Not "write tests" — everyone says that. Let's talk about what makes a test worth writing.

A test should assert what the code promises, not how it happens to be written today. Here's the difference:

```python
# Behaviour — survives a refactor
def test_rejects_non_numeric_amount():
    with pytest.raises(ValueError, match="amount"):
        normalise_case({"case_id": "A-1", "amount": "twelve"})

# Implementation — breaks when the code improves
def test_calls_parse_float():
    with patch("normalise.parse_float") as m:
        normalise_case({"case_id": "A-1", "amount": "12.50"})
        m.assert_called_once_with("12.50")
```

The first test checks the promise: "this function rejects non-numeric amounts." If you rewrite the parser entirely — if you switch from `parse_float` to a completely different validation strategy — that test still passes, as long as the promise holds.

The second test checks the implementation: "this function calls `parse_float` with the right argument." That test passes today. But the moment you improve the code — the moment you replace `parse_float` with a better method — the test breaks. And the test breaking teaches you to stop improving the code. That's the opposite of what tests should do.

Assert the promise, not the implementation.

### The Test Matrix

There's a specific set of test cases that every boundary function should cover. It's the same matrix you used in F1.1.1 and F1.1.2, and you'll reuse it in the capstone. Worth memorising, because it's a checklist you can apply to any function in any language.

| Category | Example | Why it earns its place |
|---|---|---|
| Happy path | A fully valid record | Proves the function works at all |
| Absent optional field | No `amount` | Proves the default is what you claimed |
| Present but invalid | `amount: "twelve"` | Proves rejection, not silent coercion |
| Wrong type | `case_id: 1007` | Proves you did not coerce |
| Empty / degenerate | `case_id: ""` | Proves "present" is not the same as "meaningful" |
| Boundary | `amount: 0` | Zero is legitimate and is falsy in most languages |
| Structural | `null`, `[]`, a bare string | Proves the guard runs before field access |
| Batch partial failure | Three bad records in ten | Proves one failure does not abort the run |

Eight categories. Every boundary function. And two of them are the ones everybody forgets.

**The zero case.** `if amount:` is false for `0`. Zero is a legitimate amount and treating it as absent is a bug that survives every happy-path test. If you don't test for zero, your test suite has a blind spot that will be discovered in production.

**The empty collection.** `for item in items:` silently does nothing on an empty list. If the empty case should be an error, the test is what tells you it currently is not.

### Reproducibility from a Clean Checkout

Here's the single highest-value action in this lesson. Five minutes, most engineers never do it, and it's the only honest measure of whether your work is real.

**The clean-checkout test.** Clone your repository fresh. Follow your README exactly — no memory, no assumptions, no "oh I just run this one command." Run the tests. If you have to consult your own memory at any step, the README is incomplete.

Your environment works because you built it incrementally over hours. You installed the right version of Python, you set the right environment variable, you ran the right command to initialise the database. A new environment has none of that scaffolding. The clean-checkout test is what reveals the gaps.

And the README is the contract. It has four sections, in this order:

1. **What this is** — two sentences, no marketing.
2. **How to run it** — exact commands, in order, including environment setup.
3. **How to test it** — the single command.
4. **What it does not do** — the honest limits.

Section 4 is the one engineers omit and readers need most. A README that claims less than the code does is fine. One that claims more is how trust is lost.

[BRANCH: "Can you show me what a real reproducibility failure looks like?"]
→ Alternative 2: Examples

### The One That Matters

Here's the sentence: **reproducibility is not a courtesy to colleagues. It is the evidence that the work is real.**

An engineer's work is only as good as another engineer's ability to verify it. In the capstone, an assessor will clone your repository, follow your README, and run your tests. If that fails, nothing else you present will be read charitably. Because the first thing they tried did not work.

This chapter is the shortest path to not failing that check.

### Closing — What to Think About Before Lesson 4

Three questions:

1. Why is a commit an argument, not a savepoint? What does the diff tell you that the message must also tell you?
2. What's the difference between a behaviour test and an implementation test? Why does the implementation test actively harm you?
3. Name the two test cases everybody forgets. What's the bug in each one?

Before Lesson 4 — HTTP Service Basics — think about this: everything so far has been a function called by you, in your environment. Next it becomes an endpoint called by people you've never met, in conditions you did not choose. The rules change when the caller is a stranger.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "I already know Git. What's there to learn beyond basic commits?"
> **Purpose:** Explain commit discipline as reasoning units using a legal analogy.
> **Duration:** ~2 min

Think of a commit as a paragraph in a legal contract.

A legal contract is not a dump of everything the parties discussed. It's a series of clauses, each one addressing a specific issue, each one with its own reasoning. "Section 3: Payment Terms — the Client agrees to pay within thirty days of invoice because the vendor's cash flow cycle requires predictable remittance." Each clause has a subject — what it says — and a body — why it says it.

A commit is the same. The subject line is the clause heading: "Fix zero-amount case rejection." The body is the reasoning: "the normaliser used `if amount:` which is falsy for zero." Each commit is one clause, addressing one issue, with its own reasoning.

Now imagine a legal contract where every clause is just "something about payments" or "miscellaneous updates." You'd lose the case in court. You couldn't argue from the contract because the contract doesn't argue — it just records that things happened without explaining why.

That's what a commit with a message like "updates" is. It's a contract clause that says "something changed" without saying what or why. The code — the diff — tells you what changed. But only the message tells you why. And without the "why," the repository is a record of changes, not a record of reasoning. It's a history without an argument.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me what a real reproducibility failure looks like?"
> **Purpose:** Concrete examples of reproducibility failures and how to prevent them.
> **Duration:** ~2 min

Here are three real reproducibility failures, all from situations you'll encounter as an FDE.

**Example 1: The unpinned dependency.** A team built a Python service that processed case records. Their `requirements.txt` said `pydantic>=2.0.0`. It worked on the developer's machine, which had Pydantic 2.9.2 installed. But when the QA engineer cloned the repository fresh and ran `pip install -r requirements.txt`, they got Pydantic 2.10.1, which had a breaking change in how it handled optional fields. Thirty percent of their test cases failed. The developer's environment was fine because they had the right version. The QA engineer's environment failed because the dependency was unpinned. The fix: pin exactly — `pydantic==2.9.2` — so a fresh install reproduces the version that was tested.

**Example 2: The missing environment variable.** A team deployed a service that called an internal API. The developer's local setup had `API_URL` set in their shell environment. It worked. The QA engineer cloned the repo, ran the tests, and got a connection error. They spent two hours debugging network issues. The problem: the developer never documented that `API_URL` was required. The README said "run `pytest` to test" but didn't mention that `API_URL` must be set. The fix: the README lists every required environment variable, the `.env.example` file lists each one with a comment, and the code fails loudly at startup if a required variable is missing — rather than failing confusingly in the middle of a test.

**Example 3: The hidden manual step.** A team's test suite required a database to be initialised with a specific schema. The developer's local setup had a script — `init_db.py` — that they ran manually before tests. But they never mentioned it in the README. The QA engineer cloned the repo, followed the README exactly, ran `pytest`, and got 40 test failures — all database-related. They had no idea the database needed initialisation. The fix: the README includes the exact command to initialise the database before running tests. The clean-checkout test — clone, follow README, run tests — reveals this gap immediately.

The pattern: **the developer's environment is a lie.** It works because of scaffolding that isn't in the repository. The clean-checkout test is what reveals the scaffolding. Every place where you needed your own memory — every time you said "oh, just run this extra command" — is a gap the next person will fall into.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "I already know Git. What's there to learn beyond basic commits?" | After Opening — before "Commits Are Arguments, Not Savepoints" | Alt 1: Analogy |
| 2 | "Can you show me what a real reproducibility failure looks like?" | After "Reproducibility from a Clean Checkout" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
