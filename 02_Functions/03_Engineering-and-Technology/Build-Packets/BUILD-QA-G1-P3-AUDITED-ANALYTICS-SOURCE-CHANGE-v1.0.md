---
title: "BUILD-QA-G1-P3 — audited analytics source change"
type: build-packet
status: source-change-preflight-pass-test-contract-validation-active
version: v1.0
date: 2026-11-13
gate: G1
work_item: P3
implementation_owner: OpenCode source-only lane
review_owner: Arena 1
classification: internal
related:
  - "[[RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0]]"
  - "[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]"
  - "[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [build-packet, quintuple-academy, G1, P3, analytics, audit, source-only]
---

# BUILD-QA-G1-P3 — audited analytics source change

## 1. Authority and scope

`RESULTS-QA-G1-P3-SOURCE-OWNER-DISCOVERY-2026-11-13-v1.0` maps `academy-api` as the durable
source-system owner for existing tenant-scoped Tutor audit and payment/audit events. P3 remains
incomplete because its Platform aggregate contract may not read JSON payloads and the current action
taxonomy does not safely distinguish every required Tutor usage/failure measure or commerce
transition.

This packet authorizes **source-only preflight and preparation** for a bounded cross-repository
implementation. OpenCode may inspect and implement non-frontend source only. It must not access
AWS/RDS, Supabase cloud, a deployed service, secrets, configuration/environment values, learner or
application data, execute migrations, deploy, or claim live-RDS compatibility.

## 2. Required bounded source delta

Subject to S1 preflight/test discovery and review, the implementation must:

1. **Academy API — Tutor audit action taxonomy**
   - emit one aggregate-safe action per audited Tutor outcome—`TUTOR_RELAY_ANSWER`,
     `TUTOR_RELAY_ABSTAIN`, `TUTOR_RELAY_UNAVAILABLE`, or `TUTOR_RELAY_UPSTREAM_FAILURE`—without
     requiring a query to inspect `audit_log.payload`;
   - add `TUTOR_RELAY_UPSTREAM_FAILURE` as a durable tenant-scoped action before any generic
     upstream-error response is returned; and
   - preserve the existing hard-stop posture: a required audit write failure withholds the normal
     response and is itself operationally recorded. Existing `TUTOR_RELAY` history is retained and
     is not silently reclassified.

2. **Academy API — commerce transition action taxonomy**
   - emit `PAYMENT_PENDING` when the existing pending ledger row is appended and
     `PAYMENT_SUCCEEDED` when the existing succeeded ledger row is appended, retaining the existing
     `PAYMENT_VERIFIED` action in the same transaction as settlement/activation; and
   - not invent or emit actions for refunds, chargebacks, cancellations, or failed transitions until
     a real owning flow exists.

3. **Academy Platform — aggregate-only analytics contract**
   - add tenant-scoped aggregate action-count models/measures over `public.audit_log` for the
     action taxonomy emitted above;
   - retain the source contract's no-payload/no-answer/no-identity/no-payment-reference rule;
   - document exact source ownership, event coverage, and explicitly unrepresented transitions;
   - update static/unit tests to prove tenant binding, aggregate-only SQL, action predicates, and
     prohibited-field absence.

No migration, schema change, new runtime/integration, database test, deployment, external API call,
or frontend work is part of this packet.

## 3. S1 — static test and target-file preflight

**Machine / terminal:** Founder Mac, a new source-only terminal. It reads only package script names
and tracked test/source filenames. It does not execute tests, open configuration, or mutate source.

```zsh
api_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
platform_root='/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'

if [ -d "$api_root/.git" ]; then
  cd "$api_root"
  api_status="$(git status --porcelain 2>/dev/null)"
  printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_BEGIN'
  git rev-parse HEAD
  printf '%s\n' "$api_status"
  if [ -z "$api_status" ]; then
    api_scripts="$(node -e 'const p=require("./package.json"); for (const k of Object.keys(p.scripts||{}).sort()) console.log(k)' 2>/dev/null)"
    api_scripts_rc=$?
    if [ "$api_scripts_rc" -eq 0 ]; then
      printf '%s\n' "$api_scripts" | sed -n '1,160p'
      git grep -l -i -E 'relay|TUTOR_RELAY|appendAuditLog|PAYMENT_VERIFIED|appendPayment|verifyPayment' -- \
        src/routes src/repositories tests 2>/dev/null | sed -n '1,200p'
      printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_END'
    else
      printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_STOP'
    fi
  else
    printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_STOP'
  fi
else
  printf '%s\n' 'P3_API_SOURCE_CHANGE_PREFLIGHT_STOP'
fi

if [ -d "$platform_root/.git" ]; then
  cd "$platform_root"
  platform_status="$(git status --porcelain 2>/dev/null)"
  printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_BEGIN'
  git rev-parse HEAD
  printf '%s\n' "$platform_status"
  if [ -z "$platform_status" ]; then
    platform_scripts="$(node -e 'const p=require("./package.json"); for (const k of Object.keys(p.scripts||{}).sort()) console.log(k)' 2>/dev/null)"
    platform_scripts_rc=$?
    if [ "$platform_scripts_rc" -eq 0 ]; then
      printf '%s\n' "$platform_scripts" | sed -n '1,160p'
      git grep -l -i -E 'analyticsReadModels|audit_events|audit_log|payments|tenant' -- \
        contracts/analytics package.json 2>/dev/null | sed -n '1,160p'
      printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_END'
    else
      printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_STOP'
    fi
  else
    printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_STOP'
  fi
else
  printf '%s\n' 'P3_PLATFORM_SOURCE_CHANGE_PREFLIGHT_STOP'
fi

unset api_root platform_root api_status platform_status api_scripts api_scripts_rc platform_scripts platform_scripts_rc
```

**Expected:** clean source heads, package script names, and candidate tracked test/source filenames.
**Stop:** if a checkout is missing/dirty or package script listing fails, return the markers and safe
filenames only. Do not run a script, inspect configuration, access runtime/cloud/database, or edit
source. Arena uses the result to define exact source tests and changed files before OpenCode work.

### S1 outcome and S2 static test-contract discovery (authorized, no mutation)

S1 passed cleanly at the mapped source heads. The API exposes `test`, `lint`, `build`, and `dev`
script names and has exact relay/payment-activation test candidates. Platform exposes the
`contracts/analytics` static contract/test files plus a `test` script; `db:migrate` is present but
remains categorically prohibited for this work.

S2 reads only the values of the named package scripts and narrow tracked test/contract contexts. It
does not run Node/npm, execute a test, read configuration, start a database, apply a migration, or
change any source. This determines whether an isolated static/unit command exists and establishes
the assertions that must change before OpenCode implementation.

**Machine / terminal:** Founder Mac, same clean source-only terminal.

```zsh
cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-api'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '6c84d444211e07495154bc76d26aa6f3c3f73d41' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  node -e 'const p=require("./package.json"); for (const k of ["test","lint","build"]) console.log(`${k}=${(p.scripts||{})[k]||"<absent>"}`)' 2>/dev/null
  git grep -n -i -C 4 -E 'TUTOR_RELAY|appendAuditLog|audit|upstream|failure|PAYMENT_VERIFIED|appendPayment|verifyPayment|pending|succeeded' -- \
    tests/relay.test.ts \
    tests/payment-activation.test.ts \
    src/routes/relay.ts \
    src/repositories/PaymentRepository.ts 2>/dev/null | sed -n '1,520p'
  printf '%s\n' 'P3_API_TEST_CONTRACT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_API_TEST_CONTRACT_CONTEXT_STOP'
fi

cd '/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-platform'
if [ "$(git rev-parse HEAD 2>/dev/null)" = '33794c9f3984236b8e6b2ce75f5634ac81bfd44f' ] \
  && [ -z "$(git status --porcelain 2>/dev/null)" ]; then
  node -e 'const p=require("./package.json"); for (const k of ["test","build:contracts","db:migrate"]) console.log(`${k}=${(p.scripts||{})[k]||"<absent>"}`)' 2>/dev/null
  git grep -n -i -C 4 -E 'audit_events|audit_log|payments|status|tenant|prohibited|payload|action' -- \
    contracts/analytics/read-models.mjs \
    contracts/analytics/read-models.test.mjs \
    contracts/analytics/README.md 2>/dev/null | sed -n '1,520p'
  printf '%s\n' 'P3_PLATFORM_TEST_CONTRACT_CONTEXT_CAPTURED'
else
  printf '%s\n' 'P3_PLATFORM_TEST_CONTRACT_CONTEXT_STOP'
fi
```

**Expected:** script text and selected static source/test context, followed by both capture markers.
**Stop:** on a stop marker, a script that starts a database or an environment-dependent test, do not
run it or substitute another command. Return the safe source-only output so Arena can constrain or
reject the proposed implementation path.

## 4. Acceptance and stop conditions

A future source implementation must prove by static/unit tests only:

- action taxonomy is tenant-scoped, aggregate-safe, and does not require payload inspection;
- generic upstream Tutor failures receive the same durable audit discipline as other audited Tutor
  outcomes;
- commerce actions correspond only to actually represented transitions;
- Platform queries remain one-relation, aggregate-only, parameter-bound, and exclude all prohibited
  fields; and
- no database, migration, cloud, secret, deployment, or frontend action occurred.

Stop rather than improvise if the static source proves an action cannot be emitted in the same
transaction, an event would require a new schema/runtime integration, or the existing test command
starts a database or contacts an environment.

## 5. Current disposition

```text
P3_SOURCE_OWNER_MAPPING: PASS
P3_SOURCE_CHANGE: PREFLIGHT PASS / STATIC TEST-CONTRACT VALIDATION ACTIVE
P3: IMPLEMENTED_MAIN — NOT PASS
G1: BLOCKED — P3, P4, P5
```

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial bounded source-only API/Platform proposal after source discovery mapped Academy API audit/payment persistence and identified the action-coded analytics delta needed for P3. |
| v1.0 | 2026-11-13 | S1 passed cleanly at API `6c84d444` and Platform `33794c9`; it identified exact relay/payment-activation and analytics static-test candidates. S2 reads only script text and narrow source/test context; it does not execute a command or access an environment. |
