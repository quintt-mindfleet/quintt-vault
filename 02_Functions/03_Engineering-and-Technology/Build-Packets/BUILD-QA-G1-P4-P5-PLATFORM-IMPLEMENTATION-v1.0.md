---
title: "BUILD-QA-G1 — P4/P5 Platform Implementation Activation"
type: build-packet
status: packet-approved-source-only
version: v1.0
date: 2026-11-13
gate: G1
work_items: [P4, P5]
implementation_owner: Arena 2 / Academy Platform
review_owner: Arena 1
classification: internal
related:
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[RESULTS-QA-G1-P4-P5-FDE-APPARATUS-AUDIT-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P4-P5-FOUNDER-SME-APPROVAL-INTAKE-v1.0]]"
  - "[[RESULTS-QA-G1-P4-SOURCE-INVENTORY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P4-FDE-ASSESSMENT-BINDING-2026-11-13-v1.0]]"
  - "[[PROPOSAL-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-v1.0]]"
  - "[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P5-CAPSTONE-CERTIFICATE-SOURCE-INVENTORY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P4-P5-FDE-SOURCE-IMPLEMENTATION-2026-11-13-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P4, P5, implementation, platform, production-live]
---

# BUILD-QA-G1 — P4/P5 Platform Implementation Activation

## 1. Authority and priority

Amendment A7 makes platform development and production-live evidence the sole active Arena objective.
This packet activates the next product-development slice: source-only Academy Platform implementation
for P4 assessment delivery and P5 capstone/viva workflow. It replaces further standalone P4/P5
governance investigation with implementation work.

The current Arena checkout is the Vault only. Source implementation must occur in a clean, dedicated
Academy Platform worktree under the Arena 2 code lane; no Platform source is to be copied, fabricated,
or edited in this Vault repository.

## 2. Bounded product scope

### P4 — FDE assessment delivery and mastery progression

Implement the existing, ratified FDE assessment package as a reviewable Platform source slice:

1. bind the 36 canonical FDE chapters and 12 unit gates to the ratified assessment-bank material;
2. preserve answer-key isolation: correct MCQ options and SA canonical answers remain server-side and
   are never returned in an ordinary learner item-delivery response;
3. implement or complete deterministic MCQ attempts, best-attempt mastery, unlimited retry, and the
   95% unit-progression rule using the approved Platform model; and
4. make the FDE coverage/data path reviewable and testable without inventing, changing, or silently
   dropping the ratified assessment content.

The ratified existing apparatus fingerprint is:

```text
FDE_APPARATUS_MANIFEST_SHA256=f0382bf10d6cb324a081b5e41b3e5243952e77f273e3ab7a49368a6401703d56
```

### P5 — FDE capstone and viva workflow

Implement the existing, ratified FDE capstone/viva apparatus as a reviewable Platform source slice:

1. versioned capstone submission with required AI-use disclosure;
2. assessor-assignment scope and recorded viva result flow;
3. rubric-linked score/result persistence, including `pass`, `referred`, and `fail`; and
4. learner-safe result/status presentation contracts without exposing assessor-only apparatus.

**Certificate rule:** certificate issuance, public verification claim, revocation/correction policy,
and appeal flow are not part of this implementation slice. The selected policy bundle is
`ADR-P-005+SPEC-AE-001` at
`c7582d82404d155403279b4682f1249bd828a4877670e61b18f4630c59de5c08`; its remaining policy gaps are
deliberately deferred. The FDE certificate path must remain unavailable/disabled rather than inferred
or implemented by analogy.

## 3. Execution sequence

1. **Dedicated source-worktree preflight.** Start from the approved Platform `main` successor of
   `0845f4167b9251c6e6143f7141e2032becc5572d`, clean and separate from the preserved P3 branch.
   Identify the existing assessment tables/contracts, capstone/viva primitives, migrations, API
   ownership boundary, and isolated static-test style. This is a source read only; it must not use
   environment/configuration values, secrets, services, a database, cloud, or learner data.
### 3.1 Preflight command — Founder local terminal

**Machine / terminal:** Founder Mac, fresh non-production code terminal; not an AWS, RDS, `psql`,
Docker, service, or secret/configuration terminal.

**Source checkout to preserve:**

```zsh
/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform-p4-fde-manifest
```

**Dedicated implementation checkout created by this command:**

```zsh
/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform-p4-p5-implementation
```

**Correction:** the ready source checkout is correctly on
`feat/p4-fde-lesson-universe-manifest`, not `main`; it must remain untouched. Also, zsh reserves
`status`, so this command uses `source_state` and `implementation_state` instead. It creates a
separate detached worktree from the locally available `origin/main` only after proving the approved
P4 merge baseline is an ancestor. It changes no tracked source file and makes no network request.

**Purpose:** create the dedicated source checkout and return only source-path names for existing
P4/P5 primitives. It reads no configuration values or source lines; it does not run Node/npm, a test,
migration, service, database, cloud, or network command.

```zsh
source_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform-p4-fde-manifest'
implementation_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform-p4-p5-implementation'
baseline='0845f4167b9251c6e6143f7141e2032becc5572d'

cd "$source_root" 2>/dev/null
source_branch="$(git branch --show-current 2>/dev/null)"
source_state="$(git status --porcelain 2>/dev/null)"

if [ -n "$source_branch" ] \
  && [ -z "$source_state" ] \
  && git cat-file -e "${baseline}^{commit}" 2>/dev/null \
  && git merge-base --is-ancestor "$baseline" origin/main 2>/dev/null \
  && [ ! -e "$implementation_root" ]; then
  if git worktree add --detach "$implementation_root" origin/main; then
    cd "$implementation_root" 2>/dev/null
    implementation_state="$(git status --porcelain 2>/dev/null)"

    if [ -z "$implementation_state" ] \
      && git merge-base --is-ancestor "$baseline" HEAD 2>/dev/null; then
      printf '%s\n' 'P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_BEGIN'
      printf 'SOURCE_BRANCH_PRESERVED=%s\n' "$source_branch"
      printf 'BASELINE=%s\n' "$(git rev-parse HEAD)"

      git grep -l -E \
        'assessment_items|assessment_item_keys|mastery_state_cached|capstone_submissions|viva_records|assessor_assignments|ai_use_disclosure|certificates' \
        -- . 2>/dev/null | sort | sed -n '1,240p'

      git ls-files -- contracts tests supabase/migrations src app | \
        grep -E '(^|/)(assessment|capstone|viva|rubric|certificate|completion|migration|contract|test)' | \
        sort | sed -n '1,240p'

      printf '%s\n' 'P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_CAPTURED'
    else
      printf '%s\n' 'P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_STOP'
    fi
  else
    printf '%s\n' 'P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_STOP'
  fi
else
  printf '%s\n' 'P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_STOP'
fi

unset source_root implementation_root baseline source_branch source_state implementation_state
```

**Expected result:** `P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_CAPTURED`, the preserved source-branch
name, exact detached current Platform commit, and path names only. The capture becomes the direct
input to P4 implementation; there is no further standalone inventory/governance lane.

**Stop condition:** `P4_P5_PLATFORM_IMPLEMENTATION_PREFLIGHT_STOP`, a dirty source checkout,
missing baseline, missing/unsuitable local `origin/main`, pre-existing implementation directory, or
unexpected output. Return only the marker/current SHA/path names already printed. Do not alter the
preserved feature branch, delete/reset a worktree, pull/fetch, edit source, run tests, inspect
configuration, or contact an external service.

2. **P4 binding input (captured and quote-complete).** Consume
   `[[RESULTS-QA-G1-P4-FDE-ASSESSMENT-BINDING-2026-11-13-v1.0]]` and its deterministic Vault
   manifest (`SHA-256 86621717af89fb3d09ed70d53decfe610a6d06766cd6e0a07407179a4aaa964f`). It binds all
   336 existing item IDs across all 36 chapters, preserves their ratified 6+2 or 9+3 chapter density,
   and has 336 exact chapter-contained source quotes. The Founder/named-SME-approved bounded F1.1.1
   anchor amendment is recorded in
   `[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]`; it changes no assessment
   question, key, score, policy, density, or learner claim.
3. **P4 implementation first.** Make the smallest coherent source change that materialises the
   ratified FDE banks and validates FDE coverage/key isolation/progression contract. Keep content
   representation deterministic and reviewable. Use the FDE binding manifest's per-chapter density
   contract rather than an unmodified generic 15-MCQ loader. The loader must re-check every source
   quote against the loaded chapter content and reject any future missing/mismatched binding rather
   than silently omitting, substituting, or renumbering an item.
4. **P5 implementation second.** Build the capstone/viva flow on actual discovered Platform
   primitives. Add an explicit FDE certificate-path guard/unavailable state; do not create policy.
5. **Reviewable source proof.** Run only source-isolated tests that do not import application pools,
   configuration, environment, databases, cloud services, Docker, or external services. Record exact
   file list, baseline, static-test result, and stop conditions in a result artefact.
6. **Normal review/merge path.** Commit and open reviewable source PRs only after source proof passes.
   A merge, deployment, migration execution, CI rerun, or production validation is a later gate and
   is not authorized by this packet.

## 4. Non-negotiable limits

- Do not author, paraphrase, or alter assessment questions, keys, rubric dimensions, scores,
  capstone criteria, certificate eligibility, or learner claims.
- Do not access or print credentials, `.env`, connection strings, certificates, secrets,
  learner/application data, or configuration values.
- Do not execute migrations, access AWS/RDS/Supabase, deploy, call a service, use Docker, rerun broad
  CI, or claim production compatibility.
- Do not merge/reopen/rerun P3 PR #20 or Platform PR #22. Their normal review path remains separate.
- Stop rather than infer a schema/API/content mapping or reuse generic machinery without proving its
  FDE-safe contract from source.

## 5. Source-only acceptance and stop conditions

The implementation lane may report `SOURCE_PROOF_PASS` only when all are true:

- exact approved Platform baseline and changed-file list are recorded;
- every changed content binding traces to the ratified apparatus manifest, without content mutation;
- all 36 chapter and 12 unit coverage obligations are mechanically asserted;
- learner delivery cannot serialise MCQ keys or SA canonical answers except through the explicitly
  approved post-submit SA self-assessment result boundary;
- P4 mastery/progression and P5 capstone/viva result contracts are statically tested in isolation;
- the FDE certificate path is explicitly unavailable; and
- no prohibited resource/configuration/production action occurred.

Stop and return a compact source finding if the clean dedicated Platform worktree, required primitive,
coverage/content binding, isolation proof, or isolated test boundary is unavailable. Do not replace a
missing contract with a guessed implementation.

## 6. Current disposition

```text
P4_PLATFORM_IMPLEMENTATION: SOURCE-ONLY IMPLEMENTED / PR #24 OPEN / CI PASS / SOURCE REVIEW COMPLETE / MERGE GATE PENDING / NOT PASS
P5_CAPSTONE_VIVA_IMPLEMENTATION: SOURCE-ONLY IMPLEMENTED / CERTIFICATE UNAVAILABLE / PR #24 OPEN / CI PASS / SOURCE REVIEW COMPLETE / MERGE GATE PENDING / NOT PASS
P3: PR REVIEW PENDING — NO MERGE
G1: BLOCKED — P3, P4, P5 NORMAL REVIEW AND LATER ACCEPTANCE
```
