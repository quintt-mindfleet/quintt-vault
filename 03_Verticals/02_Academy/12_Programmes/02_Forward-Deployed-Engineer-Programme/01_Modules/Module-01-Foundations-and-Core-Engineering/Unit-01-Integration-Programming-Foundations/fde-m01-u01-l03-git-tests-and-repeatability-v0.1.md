---
title: "FDE M1 U1 L3 — Git, Tests and Repeatability"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m01-module-overview-v0.1]]"
  - "[[fde-m01-source-and-lesson-review-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.1.3_Git-Tests-and-Repeatability]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-01-Foundations-and-Core-Engineering/Unit-01-Integration-Programming-Foundations/fde-m01-u01-l03-git-tests-and-repeatability-v0.1.md"
tags: [academy, fde, foundations, learner-lesson, locked]
---

# Git, Tests and Repeatability

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-approved and locked F1 content.** The Founder reviewed and approved F1. Earlier references to draft review describe the pre-approval stage; technical/source checks, practice authoring, tutor scripts, audio and learner-release gates remain separate.


**Founder-approved English master.** Adapted from [the existing lesson](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.3_Git-Tests-and-Repeatability.md); source remains in place. Ordered steps are working content identities, not a final database or frontend schema. Duration requires validation. Prepared audio, the coding environment, external agents and learner release are not authorised or assumed.

## Step 01 — It worked yesterday | Opening

A fictional application works on one laptop but fails when another person tries it. The files, dependency versions and setup instructions were never recorded. A useful application needs a way to understand what changed and reproduce results—not merely a successful demonstration once.

## Step 02 — What you will learn | Purpose

Explain a repository, commit, branch and diff; distinguish a test of behaviour from a test of implementation detail; and describe how instructions, dependencies and secret handling help another person reproduce a result. Coding agents can assist with each step, but learners inspect changes and make decisions.

## Step 03 — Git as a record of change | Concept

A **repository** is a project and its version history. **Git** records changes locally; a hosting service such as GitHub can hold a remote copy and support collaboration. A **commit** records a selected change with a message. A **branch** lets work progress separately, and a **diff** shows what changed. They are not interchangeable: a GitHub account is not the same thing as Git, and saving a file is not automatically a commit.

Prefer small coherent changes with an honest message explaining why they were made. Before approving a coding agent's change, inspect the diff: are the intended files changed, has unrelated code disappeared, and did it add a dependency or permission? A commit can document work, but it does not prove the code was tested or safe.

## Step 04 — Tests describe behaviour | Concept

A **test** checks an expectation. A behaviour test asks, “Does an empty case ID produce the specified rejection?” A brittle implementation test may insist on an internal helper name even though a different implementation meets the same contract. Both can have a place, but external behaviour should not be confused with how an implementation happens to work.

Useful cases include a normal input; missing optional data; a supplied invalid value; wrong type; empty value; a boundary such as zero; a wrong structure such as `null` or an array; and a mixed batch. Agree expected results before running. A green test only proves that those checks passed in that run; it does not establish production security or cover every situation. Test the test: would it fail if the application returned the wrong result?

## Step 05 — Reproducibility and secrets | Concept

A README explains what the project does, prerequisites and how to run and test it. Record relevant dependency and runtime versions; pinned versions can improve repeatability, but do not guarantee security or the same result on every machine. A clean checkout or equivalent isolated copy can expose an undocumented setup step. Never promise a specific completion time without testing.

Keep passwords, API keys, private records and `.env` files containing secrets out of the repository. `.gitignore` helps prevent accidental staging but does not erase a secret already in history; exposed credentials require prompt rotation or revocation and appropriate support. Example configuration should contain placeholders, not real values. Inspect a coding agent's suggested commands and external dependencies before running them.

### A reviewable sequence of changes

Suppose an agent proposes changing the input check. First compare the diff to your instruction. Second, predict what a test for an empty ID should do. Third, run the appropriate test in an authorised environment and inspect its result. Fourth, record the change with a clear message such as “Reject empty case IDs at the boundary.” The message describes intent; the test records a specific expectation. Neither replaces the other.

A README should identify the required interpreter or runtime, setup and test steps, and any limitations. Python and TypeScript may need different installation and test commands. Do not copy an agent's command without understanding what it installs, whether it changes files and whether it connects to an external service. A project with a passing test on one laptop may still fail elsewhere because versions, configuration or permissions differ.

## Step 06 — Repository exercise | Formative practice

Use the fictional Python normaliser and TypeScript parser from lessons 1 and 2 as conceptual inputs. Ask an agent to propose a repository layout with **separate Python and TypeScript files**, relevant tests and documented runtime/setup instructions. Explain why treating the TypeScript parser as a Python `parse.py` file would be inconsistent. A simple arrangement may have Python and TypeScript folders, each with its own tests; exact tools depend on the approved environment.

Propose three honest changes: add the Python portion, add the TypeScript portion, and document a real fix or the setup. Predict what a diff should contain. In an authorised environment, inspect changes, run the relevant tests, record actual results and review the README from a fresh copy where feasible. Do not fabricate a defect or imply the Academy already provides GitHub access. The continuing fictional programme project and its repository will be specified separately.

## Step 07 — Continue or revisit | Understanding check

What does a commit tell you that a passing test does not? Why is an empty optional value different from an invalid supplied value? If a secret is committed, why is deleting it from the latest file not enough? Ask the tutor for a different example if needed. HTTP service basics come next.

## Source and release notes

The original chapter and its cited technical sources are retained for attribution and review. Verify currency, rights, accessibility and technical accuracy before learner release. The practice below uses fictional data and is formative; the separately authored continuing project and GitHub workflow are not yet specified. A tutor script and audio must be authored and reviewed separately after written-lesson approval.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted the existing technical lesson into explicit ordered steps for beginners and coding-agent-assisted learning; no implementation or learner release. |
| v0.1 | 2026-11-23 | Founder reviewed and approved F1; learner release and operational gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
