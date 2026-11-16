---
title: "Quintuple Academy Completion and Production-Live Plan"
type: plan
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod, engineer]
related:
  - "[[vault-renaming-and-organisation-plan-v1.0]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[Academy-Auth-Migration-Plan-Cognito-v1.0]]"
  - "[[RESULTS-RDS-COGNITO-FOUNDER-ACCEPTANCE-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/07_Operations/Project-Tracking/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0.md"
tags: [quintuple-academy, completion-plan, production-live, rds, cognito, fde, backend-first]
---

# Quintuple Academy Completion and Production-Live Plan

> **Execution authority.** This is the controlling delivery sequence for completing and taking
> Quintuple Academy live from the current mainline baseline. It replaces ad-hoc ordering across
> earlier brainstorms and plans. It does not erase their historically accurate records or their
> detailed technical specifications. Where an earlier technical/security specification is
> stricter, the stricter control applies.
>
> **Change rule.** No activity may be added, reordered, skipped, widened, or treated as complete
> without a Founder-approved amendment recorded in this plan or a linked execution record. A
> successful command alone is not completion: its stated acceptance evidence is required.
>
> **Amendment A1 — 2026-11-13, Founder direction.** Pre-generated, segment/block-aligned
> tutor voice-over assets are a governed product-delivery requirement for the production-live
> plan. The authoritative batch manifest is prepared at
> `quintuple_academy_tts_batch/` in this Vault; external engineering owns the ongoing audio
> generation. This amendment adds the cross-gate voice-over delivery track in §6.2. It does not
> authorize AWS TTS serving, GPU creation, a live voice tutor, public S3 objects, direct frontend
> S3 access, or learner-facing voice-over implementation before its named gate dependencies are
> met.
>
> **Amendment A2 — 2026-11-13, Founder approval.** The safe read-only live-Aurora catalog and
> migration-ledger audit remains mandatory before any production database migration, deployment,
> or production-compatibility acceptance. It is not a blocker for bounded, source-only Arena 2
> implementation in the applicable current gate. Arena 2 may create reviewable source-only PRs
> and run local tests; it remains prohibited from AWS changes, RDS access, production deployment,
> migration execution, secret access, and any claim of live-RDS compatibility until the audit
> evidence is recorded.
>
> **Amendment A3 — 2026-11-13, Founder approval.** For the bounded G1/P3-E1 Platform PR-CI
> test-isolation work only, normal GitHub Actions PR infrastructure may use GitHub's automatically
> injected ephemeral checkout credential solely for repository checkout. The workflow must use
> `permissions: contents: read` and `actions/checkout` with `persist-credentials: false`; it may
> not print, export, persist, inspect, or pass that credential to application or test code. GitHub
> Secrets, OIDC, AWS/RDS, `.env`, database connections, migrations, Docker databases, deployment
> commands, workflow dispatch, and external runtime calls remain prohibited. The default PR test
> command may run only the isolated static/unit analytics path and may not invoke `npm test`,
> dotenv, a database-integration test, or environment-dependent configuration.

## 1. Naming and scope

The current product name is **Quintuple Academy** (formerly **MindFleet Academy Platform**).
The two programmes are **AI Governance** and **Forward Deployed Engineer (FDE)**.

Existing repository, folder, host, migration, and historical-document names may continue to use
`academy-*`, `MindFleet`, or prior terminology until the separately deferred vault-renaming plan
is executed. This plan changes no vault paths, historical records, code repository names, or
production hostnames merely for branding. It uses current naming in new operational material and
uses “formerly” where continuity matters.

## 2. Delivery operating model

| Plane | Authority and allowed work | Explicitly excluded |
|---|---|---|
| **Arena 1** | Vault planning, decisions, inventories, build packets, evidence records, review, and acceptance tracking | Application implementation, AWS CLI deployment, production writes except through Founder-operated local terminal packets |
| **Arena 2** | Bounded implementation in the assigned code repository/lane, from approved GitHub `main` baseline; tests and reviewable commits/PRs | AWS CLI use, production deployment, production database writes, unapproved scope expansion |
| **Founder local terminal** | AWS CLI, SSH, production deployment, RDS write packets, runtime verification, and rollback operations | Unreviewed source edits, blind scripts, secret disclosure, bulk user communication without gate approval |

Every implementation slice follows this chain:

```text
Arena 1 packet and acceptance contract
        → Arena 2 repository implementation and tests
        → GitHub PR/mainline merge
        → Founder local-terminal deployment packet
        → read-only production acceptance evidence
        → Arena 1 result record and gate disposition
```

No Arena account is a production deployment channel.

## 3. Mainline baseline — locked before implementation

The following GitHub `main` heads were independently verified clean, synchronized, and free of
ahead/behind drift on 2026-11-13. Arena 2 begins only from these baselines or their approved
successors.

| Repository | GitHub `main` baseline | State |
|---|---|---|
| `quintt-vault` | `68ac195` at verification; this plan becomes the next approved Vault successor | synchronized |
| `academy-platform` | `d2dec2a` | synchronized; includes canonical `20261115000009_identity_links.sql` |
| `academy-api` | `6c84d44` | synchronized; immutable strict-TLS/dual-issuer release |
| `academy-tutor` | `a62a033` | synchronized |
| `academy-infra` | `c0a98f9` | synchronized |
| `academy-frontend` | `7d4e176` | synchronized; not a production-frontend deployment approval |

The completed consolidation gate is:

```text
ALL_ACADEMY_REPOSITORIES_MAINLINE_CONSOLIDATION_PASS
```

Future code work must be one coherent repository slice at a time. It must not carry unrelated
local files, environment files, credentials, bulk formatting, or speculative infrastructure.

### 3.1 Authority, active-state register, and legacy records

This plan is the **active scope, sequence, and gate authority** from the baseline in §3. Its
Gate/ID tables and the evidence register in §6.1 are the sole status control for new work.
Allowed active states are:

| State | Meaning |
|---|---|
| `NOT_STARTED` | No approved Arena 1 packet exists. |
| `PACKET_APPROVED` | Arena 1 has issued a bounded packet with entry/exit tests and an exact source baseline. |
| `IMPLEMENTED_MAIN` | Arena 2 implementation is merged to the named repository's GitHub `main`; it is not production proof. |
| `FOUNDER_DEPLOYED` | Founder local-terminal packet completed without invoking a stop condition; production acceptance still required. |
| `PASS` / `BLOCKED` | Required result record establishes the gate passed, or records the blocker, owner, safe next action, and unchanged rollback posture. |

`Academy-Phase2-Execution-Plan-v1.0.md`,
`academy-platform-completion-tracker.md`, and the Cognito plan remain historically valuable
requirements/evidence sources. Their former status language and legacy IDs must not be rewritten
to make them appear current. In particular, legacy rows such as N-590–N-616 (including FDE B1–B6
and N-597 commerce) are cross-reference labels, **not** permission to resume stale ordering.

When a legacy item becomes active, the Arena 1 packet must map it to exactly one current
Gate/ID, record the prior evidence it relies on, and record its new state in the result artefact.
The new status is maintained here and in linked packets/results—not by retroactively normalising
old trackers. Historical records retain historically accurate product names and facts.

## 4. Verified foundation — do not repeat

The following are closed foundation facts. They are inputs to later work, not work to rerun.

| Foundation item | Recorded outcome |
|---|---|
| Aurora recovery | Encrypted manual recovery anchor `academy-prod-pre-cutover-20261115-140652` is available |
| RDS reconciliation | Approved closed reconciliation packet committed; known operational deltas reconciled; selected RDS overlays retained intentionally |
| FDE preservation | Sealed content contract intact: 63 rows, 12 modules, 36 lessons, two rubrics; SHA-256 `63da0303ed485a76ba33d82be679cd1603e9c9b6a4114cff51014a511ee5a0fc` |
| RDS/local verification | Canonical data, organisation/member chain, entitlements, and live progress keysets verified after reconciliation |
| Cognito roster | 43 approved substantive principals created; seven isolated public-user artifacts and the Auth-only source record remain intentionally excluded |
| Identity links | Exactly 43 canonical Cognito `sub` → `public.identity_links` mappings committed |
| SES/Cognito mail | Approved SES developer sender and branded founder-only reset path verified; no learner/bulk message sent |
| API release | API runs immutable `6c84d44` release on official Aurora hostname, strict TLS, and intended dual issuer mode |
| Founder API acceptance | Real Cognito access token resolved to canonical founder UUID, admin role, tenant, profile/progress/org/B2B access; founder has 8 completed and 4 in-progress stored lesson records |
| Founder B2B continuity | One additive claimed `org_admin` membership inserted; original Cognito-linked student membership preserved |

### 4.1 Runtime auth posture that must remain unchanged

```text
AUTH_ACCEPTED_ISSUERS=supabase,cognito
COGNITO_REQUIRE_IDENTITY_LINK=true
LAZY_PROFILE_PROVISIONING=false
```

Supabase issuer acceptance is rollback protection. It must stay enabled until the frontend
Cognito canary, founder browser acceptance, learner pilot, observation period, and an explicit
Supabase-retirement decision all pass.

Do not re-run RDS reconciliation, Cognito seeding, identity-link insertion, generic Cognito user
purges, or learner/bulk messaging.

## 5. Binding architectural rulings

### R1 — Analytics is governed Platform/API functionality

The historical Fly.io Metabase host is decommissioned and must not be treated as a live analytics
surface. Quintuple Academy will not restore Metabase as a prerequisite for the present delivery
plan. Metabase may not be restored or substituted back into the launch path absent a
Founder-approved amendment to this plan.

Instead:

1. `academy-platform` defines safe, aggregate, tenant-aware analytics read models/views;
2. `academy-api` exposes admin-gated analytics contracts over those models;
3. the final frontend phase renders Analytics & Ops against those APIs;
4. a future BI product, if required, consumes approved read models rather than becoming an
   alternative source of truth.

Raw RDS access, broad profile/learner data, and credentials are not frontend analytics contracts.

### R2 — Tutor is Mantle-only and text-first

The Tutor stays on the established Mantle path using the agreed IAM/SDK integration. No second
model provider is introduced in this plan.

The Tutor must:

- use the official Aurora hostname and strict certificate/hostname validation;
- keep the retrieval/citation and fail-closed posture;
- use IAM instance-role access, not static AWS credentials;
- receive a bounded real text canary after any configuration/deployment change;
- add FDE-specific refusal handling before FDE lessons enter the Tutor corpus.

### R3 — Pre-generated voice-over assets are governed; live voice tutor remains out of scope

Quintuple Academy launches with the existing 24/7 text Tutor and, under Amendment A1, a separate
pre-generated tutor voice-over playback capability. The voice-over capability is an approved
product-delivery track, not a new live Tutor modality and not a replacement for canonical lesson
text.

The authoritative voice asset manifest is prepared in the Vault at
`quintuple_academy_tts_batch/`. External engineering owns audio generation against that manifest.
Each approved asset must remain bound to durable lesson/chapter/block or segment identity, script
version, audio version, language, voice, duration, format, and integrity hash. Display titles and
filenames are not durable bindings.

The delivery posture is:

- approved base narration is reusable for eligible learners and contains no learner-specific data;
- audio objects are private, versioned, encrypted, and delivered only through approved API/edge
  authorization;
- RDS stores governed metadata/manifest references, never audio blobs;
- the frontend renders canonical text first and provides accessible, authorized segment playback;
- learner-specific recommendations, speed, language, resume state, or later supplemental tutoring
  are separate API/Tutor concerns and may not rewrite canonical source narration without approval.

The cross-gate acceptance sequence is controlled in §6.2. External audio generation may continue
in parallel, but no learner-facing S3/API/frontend integration is complete merely because files
exist.

This plan continues to exclude:

- AWS GPU creation;
- AWS-hosted or live TTS model serving;
- live voice-tutor interaction;
- public S3 buckets/objects or direct frontend S3 access;
- learner-specific audio generation/storage without a separate approved privacy and retention
  contract.

### R4 — FDE v1 uses client-side learning sandboxes

The governing FDE Blueprint locks the following posture:

| Need | FDE v1 mechanism |
|---|---|
| Python exercises | Pyodide in the learner browser, or learner-local Python |
| TypeScript exercise | Browser TypeScript environment, or learner-local Node/`tsc` |
| Git/tests | Learner-local repository/workflow |
| F2 toy retrieval/agent work | Client-side small corpus, fixtures, and toy loops |
| F3 integration/deployment work | Mock APIs, fixtures, manifests, architecture/design review |
| F4 evaluation work | Client-side exercises and supplied artefacts |
| F5 delivery work | Artefact/role-play work; no runtime required |

Server-side learner-code execution, Judge0, Docker compilation in API, arbitrary container
execution, and a generic code-runner service are explicitly out of scope. Academy API and Tutor
never execute learner code. Only a Founder-approved formal amendment to both the governing FDE
curriculum scope and this plan may alter this ruling; an implementation PR, a technical
preference, or a later packet cannot do so.

The Tutor may read/reason about learner-supplied code, but must never execute it. Operational
exploit, guardrail-bypass, sandbox-escape, and attack-recipe requests require an explicit FDE
refusal class before FDE corpus activation.

### R5 — Frontend is the final implementation phase

Platform, API, Tutor, and required infrastructure contracts close first. The frontend phase then
consumes stable APIs and consists of:

- validating/deploying the existing Cognito frontend path as a founder canary;
- client-side Pyodide and browser-TypeScript lesson components in Web Workers;
- explicit artefact/evidence submission rather than automatic code upload;
- Analytics & Ops UI over governed API contracts;
- private, authorized voice-over manifest consumption and accessible segment/block playback only
  after the §6.2 voice track reaches its applicable dependencies;
- founder browser acceptance, then learner pilot.

The frontend must not query RDS directly, receive API/admin credentials, execute learner code on
the server, access S3 objects directly, or trigger learner reset/bulk messaging before the stated
gates.

## 6. Delivery sequence and gates

### 6.1 Critical path, gate control, and evidence register

The critical path is deliberately backend-first:

```text
G0 clean mains
 → G1 Platform contracts/data (including governed analytics read models)
 → G2 API auth/submission/analytics contracts
 → G3 Tutor strict-TLS, Mantle, FDE safety/corpus
 → G4 infrastructure/operational controls
 → G5 backend canary and acceptance
 → G6 frontend canary and browser acceptance
 → G7 learner pilot and production-live declaration

V0–V6 governed pre-generated voice-over delivery track (§6.2) runs only at its
named dependencies and must reach its stated acceptance before production-live declaration.
```

Work inside a gate may run in parallel only if its packet names the dependency and proves that it
does not alter the critical path, database preservation, auth controls, or another lane's source
contract. No later gate begins implementation before the preceding gate is `PASS`. A blocked
production-acceptance item within the current gate does not prevent a Founder-authorized,
bounded source-only Arena 2 packet in that same gate, provided it makes no AWS/RDS connection or
change, executes no migration, performs no deployment, accesses no secret, and makes no
live-compatibility claim. Read-only inventory needed to prepare a packet is allowed but is not
implementation.

| Gate | Measurable entry | Measurable exit / named result artefact |
|---|---|---|
| G0 | All five Academy repositories are clean and synchronized to the exact §3 SHAs | Existing `ALL_ACADEMY_REPOSITORIES_MAINLINE_CONSOLIDATION_PASS` evidence; status `PASS` |
| G1 | G0 `PASS`; a Platform-only packet starts from `d2dec2a` or an approved successor | P1–P5 acceptance is met and `RESULTS-QA-G1-PLATFORM-CONTRACTS-YYYY-MM-DD-v1.0.md` is approved |
| G2 | G1 `PASS`; an API-only packet starts from the then-current approved API `main` | A1–A5 acceptance is met and `RESULTS-QA-G2-API-CONTRACTS-YYYY-MM-DD-v1.0.md` is approved |
| G3 | G2 `PASS`; baseline, topology, and no-write canary are explicit | T1–T5 acceptance is met and `RESULTS-QA-G3-TUTOR-FDE-READINESS-YYYY-MM-DD-v1.0.md` is approved |
| G4 | G3 `PASS`; infra change list and rollback are Founder-reviewed | I1–I4 acceptance is met and `RESULTS-QA-G4-INFRA-OPERATIONS-YYYY-MM-DD-v1.0.md` is approved |
| G5 | G1–G4 `PASS`; exact merged deployment SHAs and rollback configuration are known | Eight backend acceptance checks, including applicable voice-over delivery dependencies, pass in `RESULTS-QA-G5-BACKEND-CANARY-YYYY-MM-DD-v1.0.md` |
| G6 | G5 `PASS`; frontend packet starts from the then-current approved frontend `main` | F1–F4 founder-browser evidence is recorded in `RESULTS-QA-G6-FOUNDER-BROWSER-ACCEPTANCE-YYYY-MM-DD-v1.0.md` |
| G7 | G6 `PASS`; Founder approves a named, small pilot cohort and support observation window | L1–L5 evidence is recorded in `RESULTS-QA-G7-LEARNER-PILOT-YYYY-MM-DD-v1.0.md`; only then may Founder declare production-live |

`YYYY-MM-DD` is the execution date, not a future-dated placeholder. Packets and results are
stored under `02_Functions/03_Engineering-and-Technology/Build-Packets/`. The existing
`RESULTS-RDS-COGNITO-FOUNDER-ACCEPTANCE-2026-11-13-v1.0.md` is preserved as historical
production-foundation evidence alongside G0; it is not a substitute for a later gate result.

Every result artefact names: source and deployed SHAs; gate IDs; environment; actor/authority;
preflight and postflight commands or test cases with secret-free outcomes; known exceptions;
rollback readiness; and the resulting active state. Evidence must be reproducible, read-only
where possible, and must never contain credentials, reset codes, access tokens, or learner PII.

### Gate 0 — Mainline control

**State: PASS.** The repository consolidation marker in §3 is the prerequisite for all remaining
implementation work.

### Gate 1 — Platform contracts

**Owner:** Arena 2 in `academy-platform`; Arena 1 supplies packet/review; Founder local terminal
applies any approved migration.

**State: `BLOCKED` for production exit; source-only implementation authorized.** P1 is `PASS` by `[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]`; P2 remains `BLOCKED` pending a safe read-only live-RDS catalog and migration-ledger audit; P3 is `IMPLEMENTED_MAIN` at Academy Platform `main` merge `d94db11` with one automatic check passed by `[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]`; P4–P5 remain `NOT_STARTED`. Under Amendments A2–A3, a bounded Arena 2 source-only packet for P2–P5 may proceed with local tests and a reviewable PR, but it must not access or change AWS/RDS, execute a migration, deploy, access secrets, or claim live-RDS compatibility. G1 cannot pass until every P1–P5 result is complete, including the P2 audit.

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P1 | FDE runtime metadata contract — **PASS** | `[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]` reconciles the sealed 36-lesson pack and existing Aurora apply evidence: canonical `sandbox_required` values only; no server-runner contract; no new implementation or production action |
| P2 | FDE activity/evidence contract — **BLOCKED for production evidence** | The Platform source audit is complete, and `academy-api` is proven to use the Platform migration chain as RDS schema input; however, the active Aurora migration ledger and `activity_submissions` catalog contract remain unverified. Closed/unmerged PR #20 is forensic input only. A bounded read-only RDS catalog audit must determine whether version `20261116000000` is applied and whether live constraints, indexes, triggers, identity binding, lifecycle sealing, and FDE activity IDs satisfy the contract before any production migration, deployment, or live-compatibility acceptance. Under Amendment A2, this audit does not prevent a bounded source-only Arena 2 implementation PR with local tests; it does not authorize RDS access, migration execution, deployment, secret access, or a claim that live Aurora matches the source contract. |
| P3 | Analytics read-model contract — **IMPLEMENTED_MAIN** | `[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]` records Platform PR [#21](https://github.com/quintt-ai/academy-platform/pull/21) merged into `main` at user-reported merge `d94db11`, with its one automatic check passed. The merged source-only contract retains A3-authorized GitHub checkout plus `env -i PATH="$PATH" node --test contracts/analytics/read-models.test.mjs`; the local static/unit test passed 4/4. This is implementation-main evidence, not P3 `PASS` or a G1 exit: Tutor-attributed usage/failure and commerce transition-history source gaps remain explicitly unresolved. The tenant-safe aggregate contract still must cover completion, enrolment/entitlement, commerce, assessment, Tutor usage/failures, and operational/audit summaries without answer-key or unnecessary PII exposure. The P2 live-Aurora audit remains required before any production migration, deployment, or live-compatibility acceptance. |
| P4 | FDE assessment bank — **NOT_STARTED** | Build B2 closes only when every FDE lesson has approved assessment coverage, answer-key isolation, exact source-quote controls, and stated validator/SME evidence |
| P5 | FDE capstone/certificate readiness — **NOT_STARTED** | Existing capstone/viva/certificate machinery is assessed against the FDE rubric/criteria before a learner-facing claim is made |

No Platform migration is executed or deployed merely because it exists in a branch. A
source-only migration definition may be reviewed in an Arena 2 PR under Amendment A2, but each
execution still needs a reviewed packet, local rehearsal where applicable, exact expected pre/post
state, rollback or stop condition, the completed P2 live-Aurora audit, and Founder
local-terminal authorization.

### Gate 2 — API contracts

**Owner:** Arena 2 in `academy-api`.

**State: `NOT_STARTED`; blocked on G1 `PASS`.**

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| A1 | Auth regression contract | Tests prove Supabase rollback-token acceptance, Cognito+identity-link acceptance, unlinked Cognito denial, and disabled lazy provisioning |
| A2 | FDE lesson/activity API contract | API returns FDE runtime/activity metadata, accepts only explicit bounded artefact submissions, and never executes learner code |
| A3 | Governed analytics API | Admin-gated, tenant-safe analytics endpoints consume Platform read models; API responses contain no raw credentials, answer keys, or cross-tenant data |
| A4 | Commerce proof | Controlled test order plus authoritative persisted-state readback prove the FDE enrollment/payment transition before legacy N-597 (FDE enrollment/payments) may be marked complete under this plan |
| A5 | Operational boundary | Health, metrics, gateway scope, tutor routing, error handling, and rollback contracts are documented and tested |
| A6 | Voice asset delivery API | Tenant/entitlement-aware API contract returns a versioned lesson/block playback manifest and short-lived authorized delivery path; it never exposes unrestricted S3 keys, credentials, or cross-tenant assets |

The strict TLS/Cognito work in `6c84d44` is preserved. New API work may not weaken its CA,
hostname, dual-issuer, or identity-link controls.

### Gate 3 — Tutor and FDE corpus

**Owner:** Arena 2 in `academy-tutor`; Founder local terminal deploys/verifies.

**State: `NOT_STARTED`; blocked on G2 `PASS`.**

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| T1 | Read-only Tutor topology audit | Actual DB host, role, CA path, TLS status, service URL, Mantle/IAM configuration, and deployed image are measured without mutation |
| T2 | Strict Aurora Tutor cutover | Tutor uses the official Aurora writer/reader policy approved for it, validates the regional CA and hostname, and does not use Supabase, `db.internal.quintt.co.in`, or no-verify TLS |
| T3 | Mantle text canary | One bounded real text turn succeeds with the established IAM/Mantle route, citations, and fail-closed behaviour |
| T4 | FDE corpus ingestion | FDE lesson material is chunked/embedded and citable; answer keys, assessment banks, trainer-only content, and forbidden attack detail are excluded |
| T5 | FDE Tutor safety | Code is read but not executed; FDE refusal classes are tested for exploit/escape/bypass requests |

No TTS deployment is included in this gate.

### Gate 4 — Infrastructure and operational controls

**Owner:** Arena 2 in `academy-infra`; Founder local terminal deploys/verifies.

**State: `NOT_STARTED`; blocked on G3 `PASS`.**

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| I1 | Tutor route and gateway scope | Canonical public/internal Tutor route, exposed services, rate limits, and failure boundaries are explicitly recorded and tested |
| I2 | IAM and secret posture | Mantle uses instance-role access; no static AWS credential is introduced; RDS/Tutor/API secrets are never logged or committed |
| I3 | Security-group tightening | Least-privilege rules are applied only after all required support/deployment access paths and rollback paths are proven |
| I4 | Observability contract | API/Tutor metrics and governed analytics source data are available without dependency on the retired Metabase host |
| I5 | Private voice-asset delivery foundation | Approved pre-generated assets are stored in private encrypted S3 storage with versioning/lifecycle controls and delivered only through approved API/edge authorization; no public objects, browser credentials, or direct frontend bucket access |

AWS GPU, AWS-hosted/live TTS, and speculative infrastructure are prohibited in this gate. I5 concerns only delivery of approved pre-generated assets.

### Gate 5 — Backend production acceptance

**Owner:** Founder local terminal, using merged and reviewed outputs from Gates 1–4.

**State: `NOT_STARTED`; blocked on G1–G4 `PASS`.**

Before frontend work starts, Founder local-terminal evidence must show:

1. API and Tutor both use approved strict-TLS RDS connectivity;
2. Mantle-only text Tutor passes citation/fail-closed checks;
3. FDE lesson metadata/activity contract and safe corpus boundary are live;
4. governed analytics APIs are available and admin-gated;
5. commerce proof is complete if FDE sales activation is in scope;
6. the approved voice asset manifest, private delivery foundation, and authorized API playback
   contract meet their applicable §6.2 dependencies;
7. rollback image/configuration, snapshot posture, and runtime health are recorded;
8. no learner/bulk Cognito message has been sent.

### Gate 6 — Frontend final phase

**Owner:** Arena 2 in `academy-frontend`; Founder local terminal deploys a founder-only canary.

**State: `NOT_STARTED`; blocked on G5 `PASS`.**

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| F1 | Cognito frontend canary | Founder signs in through browser Cognito path and lands on canonical account, not a newly provisioned identity |
| F2 | FDE client sandbox | Pyodide/browser-TypeScript components run client-side in Web Workers, with pinned assets, bounded output, and explicit submission only |
| F3 | Analytics & Ops UI | UI consumes governed API analytics contracts only; no direct database access |
| F4 | Founder UI acceptance | Admin/profile/org/B2B/progress surfaces, FDE lesson path, sandbox behaviour, Tutor path, and rollback path pass in a real browser |
| F5 | Voice-over playback | Learner-facing lesson text remains canonical while the frontend consumes only the authorized API playback manifest; block/segment controls, captions/transcript access, fallback behaviour, and no-direct-S3 boundary are founder-browser verified |

Production frontend is not changed before this gate. Existing Cognito source on `academy-frontend`
`main` is implementation input, not proof of production readiness.

### Gate 7 — Learner pilot and production-live completion

**Owner:** Founder, with Arena 1 evidence review and Arena 2 defect-only support in an approved lane.

**State: `NOT_STARTED`; blocked on G6 `PASS`.**

| Step | Rule |
|---|---|
| L1 | Founder explicitly approves a small named learner pilot after Gate 6 passes |
| L2 | Send one branded reset at a time; never bulk-reset first |
| L3 | Verify each pilot learner’s canonical link, frontend login, progress, FDE access, and support outcome |
| L4 | Verify authorized voice-over playback, transcript/text fallback, correct segment binding, and no direct S3 exposure for each named pilot learner where voice assets are in scope |
| L5 | Observe API/Tutor/analytics/voice-delivery failures and rollback readiness before expanding cohort |
| L6 | Authorize broader learner rollout only from pilot evidence |
| L7 | Consider Supabase Auth retirement only after full migration, observation period, and separate Founder approval |

### 6.2 Voice-over asset delivery readiness track

This cross-gate track governs delivery of approved pre-generated tutor voice-over assets. It does
not alter the text-first Tutor ruling, create a live voice tutor, or permit direct access to S3.
V0 may progress externally in parallel; every other implementation item follows the governing gate
dependencies in §6.1.

| ID | Deliverable and current state | Acceptance evidence / dependency |
|---|---|---|
| V0 | Voice manifest — **PASS**; external batch generation — **in progress outside Arena** | The authoritative manifest exists at `quintuple_academy_tts_batch/` in this Vault. External engineering must later provide a manifest-conformance receipt: expected/generated count, missing or duplicate durable IDs, format, duration, script/audio version, and integrity hash. Generation files alone are not learner-delivery acceptance. |
| V1 | Asset handover validation — **NOT_STARTED** | Founder-approved conformance receipt validates every accepted asset against V0; no unmanifested file is accepted into learner delivery. |
| V2 | Platform voice mapping contract — **NOT_STARTED** | After G1 Platform contracts are `PASS` and V1 passes, durable lesson/chapter/block or segment identity maps to approved versioned audio metadata. RDS stores references and metadata only, never audio blobs. |
| V3 | Authorized API playback manifest — **NOT_STARTED** | After G2 API contracts are `PASS`, API enforces learner/tenant/entitlement access and returns only versioned playback metadata plus an approved short-lived delivery path; unrestricted S3 keys and credentials are excluded. |
| V4 | Private asset delivery foundation — **NOT_STARTED** | After applicable G4 infrastructure controls and V1 pass, S3 storage is private, encrypted, versioned, lifecycle-governed, and accessible only through approved API/edge authorization. |
| V5 | Frontend playback and accessibility — **NOT_STARTED** | After G5 backend acceptance plus V2–V4, the frontend implements text-first accessible playback, segment controls, speed/resume behaviour, transcript/text fallback, and no-direct-S3 access. |
| V6 | Founder and pilot voice acceptance — **NOT_STARTED** | F5 and V5 founder-browser evidence pass, then G7 pilot evidence verifies authorized delivery and fallback for named learners. G7 production-live declaration is blocked until V6 passes where voice-over is in launch scope. |

## 7. Work explicitly excluded from current completion path

- Re-running completed RDS reconciliation, Cognito roster creation, identity linking, or generic
  Cognito deletion/purge scripts;
- wholesale import of Supabase credentials, password hashes, sessions, MFA, or GoTrue identities;
- deletion of the seven deliberately unlinked public-user artifacts;
- AWS GPU creation, AWS TTS serving, or live voice tutor;
- restoring Metabase merely to recreate the old Fly.io deployment;
- frontend work before Gates 1–5;
- direct production deployment from an Arena account;
- learner/bulk reset mail before Gate 7;
- Supabase issuer removal, lazy profile provisioning, or Supabase Auth decommission before L6.

## 8. Incident, stop, and rollback rules

### 8.1 Non-negotiable stop conditions

The current packet stops immediately—without improvising a repair—if any of these is observed:

- any unexpected RDS/FDE row, relationship, entitlement, progress key, identity link, or
  canonical founder membership changes or is missing;
- a request resolves a Cognito subject to the wrong canonical user, accepts an unlinked Cognito
  subject, enables lazy provisioning, or breaks rollback issuer acceptance;
- TLS hostname/CA validation is weakened, an unofficial database endpoint appears, or a secret is
  printed, committed, or sent to a browser;
- API or Tutor executes learner code, exposes answer-key/trainer-only content, violates tenant
  isolation, or the Tutor gives an unsafe FDE exploit/bypass response;
- production health, required citations, monitoring, or named rollback image/configuration fails;
- a packet differs from its approved write set, source SHA, or expected preflight state.

A stop is a `BLOCKED` outcome, not a failed delivery report. Preserve logs and non-secret
measurements, halt subsequent writes, and create
`INC-QA-YYYY-MM-DD-<short-slug>-v1.0.md` in the Build-Packets directory. The record must state
the triggering invariant, affected gate, exact deployed/source SHA, data-write status, immediate
containment, rollback decision, and Founder decision required to resume.

### 8.2 Rollback authority and sequence

Only the Founder, operating the local terminal, authorizes and performs production rollback.
Arena 1 prepares the reviewed rollback packet and evidence record; Arena 2 supplies source-level
rollback changes only when separately approved.

1. Pause the affected route/release before attempting a data repair or a repeat deployment.
2. Prefer the named previous immutable application image/configuration when the fault is runtime
   only; verify health, canonical identity, TLS, and the affected user path after rollback.
3. Do not restore, overwrite, or rebuild RDS as a general rollback action. Any database write or
   use of the encrypted manual snapshot `academy-prod-pre-cutover-20261115-140652` requires a
   distinct Founder-approved packet with exact scope and post-recovery verification.
4. Keep the seven intentionally unlinked artifacts, canonical 43 Cognito links, existing founder
   student membership, and additive founder `org_admin` membership intact unless a future
   Founder-approved packet explicitly addresses an invariant with proof.
5. Close the incident only through a result record proving the invariant again; never close it by
   deleting evidence, re-seeding identities, or running a blind reconciliation.

## 9. Definition of complete and production live

Quintuple Academy is ready for the planned production-live state only when all of the following
are evidenced:

1. Platform, API, Tutor, and infrastructure Gates 1–5 pass from GitHub-main implementation and
   Founder-operated production acceptance;
2. the text Tutor is Mantle-only, strict-RDS, cited, fail-closed, and FDE-safe;
3. FDE v1 is database-backed, assessment/capstone/certificate/commerce scope is complete to the
   approved launch boundary, and its learner runtime remains client-side only;
4. governed analytics data/API contracts are live, even though the old Metabase host is retired;
5. the frontend Cognito and FDE client-sandbox canary passes for Founder in a real browser;
6. where voice-over is in launch scope, V0–V6 pass: manifest-conformant assets are privately
   delivered through authorized API/edge paths and text-first accessible playback/fallback passes
   founder and pilot acceptance;
7. a learner pilot passes before any broad message or cohort movement;
8. rollback, snapshot, operational evidence, and no-secret discipline are retained throughout.

Supabase retirement is deliberately **not** part of the first production-live declaration. It is a
later controlled decommissioning decision.

## 10. Change-control record

Every Arena 2 implementation PR must identify:

- the gate and ID it serves;
- the exact GitHub `main` baseline it began from;
- files changed and files deliberately not changed;
- tests run and known untested boundaries;
- deployment prerequisites and rollback consequence;
- whether any Founder local-terminal write is required.

Every Founder deployment packet must identify:

- the exact merged source SHA;
- preflight/read-only checks;
- writes, if any, in exact order;
- stop/rollback conditions;
- post-deploy evidence;
- confirmation that no secret value is printed.

An exception requires a dated Founder ruling in this plan or a linked result record before work
continues. Silence, urgency, or an old brainstorm is not an exception.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Initial controlling completion plan. Locks Arena 1/Arena 2/local-terminal roles; records clean GitHub-main baselines; replaces Metabase with governed Platform/API analytics; locks Mantle-only text Tutor and no-voice-TTS scope; applies FDE client-side Pyodide/browser-TypeScript posture; sequences Platform/API/Tutor/Infra before frontend, learner pilot, and later Supabase retirement. |
| v1.0 / A1 | 2026-11-13 | Founder amendment: records the prepared `quintuple_academy_tts_batch/` voice manifest, external audio-generation handoff, V0–V6 pre-generated voice-over delivery track, private S3/API/edge delivery boundary, frontend playback acceptance, and pilot/production-live evidence requirements. Updates P2 from `PACKET_APPROVED` to `BLOCKED` pending safe read-only active-RDS catalog and migration-ledger verification; records `academy-api` as the RDS runtime owner and Platform migration-chain consumer. |
| v1.0 / A2 | 2026-11-13 | Founder approval: preserves the read-only live-Aurora catalog and migration-ledger audit as a mandatory pre-production-migration, deployment, and live-compatibility gate, while authorizing bounded source-only Arena 2 implementation and local tests within the current gate. Prohibits AWS/RDS access or changes, migration execution, deployment, secret access, and live-compatibility claims by Arena 2 until the audit evidence is recorded. |
| v1.0 / A3 | 2026-11-13 | Founder approval: narrowly permits GitHub Actions' ephemeral read-only checkout credential for G1/P3-E1 Platform PR CI only, with `permissions: contents: read` and `persist-credentials: false`. Keeps GitHub Secrets, OIDC, `.env`, environment/runtime calls, database access/migrations, AWS/RDS, deployment, and non-static test paths prohibited. |
