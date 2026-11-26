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
  - "[[fde-legacy-removal-and-history-index-v0.1|FDE-Programme-Blueprint-v1.0]]"
  - "[[Academy-Auth-Migration-Plan-Cognito-v1.0]]"
  - "[[RESULTS-RDS-COGNITO-FOUNDER-ACCEPTANCE-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/07_Operations/Project-Tracking/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0.md"
tags: [quintuple-academy, completion-plan, production-live, rds, cognito, fde, backend-first]
---

# Quintuple Academy Completion and Production-Live Plan

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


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
> **Founder delivery directive — completion over process, effective immediately.** The Platform
> launch is overdue against the Founder-stated 15 November target. The controlling objective is
> complete Platform delivery, not incremental documentation. Work must run in delivery mode:
> source implementation, relevant tests/CI, prompt clean merge, then the next dependency. Gates
> are acceptance checkpoints and do not impose a serial documentation queue or prevent parallel
> source/CI work across G1–G7. Do not create or update a standalone governance/result/design record
> for a discovery, branch operation, review acknowledgement, static-test checkpoint, or other
> intermediate step. Update this single tracker only after a whole work item is materially complete
> (for example P3), after a material CI/implementation blocker requires a decision, or at a final
> release/prod-evidence boundary; batch related outcomes in that update. This directive supersedes
> any contrary pacing or documentation convention, but not security controls, explicit scope
> boundaries, or the current source-and-CI-only authorization boundary.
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
>
> **Amendment A4 — 2026-11-13, Founder approval.** Voice Tutor is progressive pre-generated,
> segment-aligned instructional narration, not live or learner-specific interaction. The frontend
> always displays the Voice Tutor feature. It plays lesson-specific audio only after a validated
> asset is `READY`; otherwise it shows a clear text-first unavailable state. A separately
> validated common availability cue may play as a non-substitute fallback. Learner progression,
> AI Governance completion, and FDE unlock never depend on voice availability. Audio may arrive
> incrementally in private S3 and becomes learner-visible only after manifest validation and
> authorized API delivery. Public objects, direct frontend S3 access, browser credentials, live
> TTS, and unrestricted S3 listing remain prohibited.
>
> **Amendment A5 — 2026-11-13, Founder direction.** No production password, database master or
> role credential, service credential, or other secret may be reset, rotated, replaced, or
> propagated without the Founder's contemporaneous, explicit approval of the named production
> packet. An archived, future-dated, or historical runbook/record is not current execution
> evidence and does not authorize a credential change or prove which credential is current. Secret
> discovery from containers, environment files, local configuration, or cloud secret stores remains
> prohibited. Every approved future rotation must define Founder-controlled custody before the
> change, private entry outside chat, dependent-service convergence, verification, and cleanup;
> secret values must never enter the Vault, chat, source control, or an unencrypted local note.
>
> **Amendment A6 — 2026-11-13, Founder execution cadence.** Once a Founder-authorized production
> track is underway, Arena advances sequential read-only checks, source/preparation work, and
> secret-free validation commands on their recorded success markers without seeking a separate
> approval for each line, packet, or safe stage. The Founder need only be asked at the actual point
> of a new irreversible production mutation (for example, a schema/data migration, deployment,
> topology/security change, or a new credential change) or when an authoritative decision is
> missing. Open authenticated terminals may remain active across related sequential steps; do not
> require a close/reopen cycle solely for procedural convenience.
>
> **Amendment A7 — 2026-11-13, Founder delivery priority.** Completing Quintuple Academy platform
> development and obtaining production-live evidence is Arena's sole core objective. Active work must
> advance the G1–G7 product-delivery sequence: bounded source implementation, review/merge,
> deployment preparation, Founder-controlled deployment, and measured production/pilot acceptance.
> Governance, inventories, tracker maintenance, and evidence records are allowed only when they are
> a direct, minimal prerequisite or result of a current platform gate; they must never substitute for
> platform implementation or become an independent workstream. Commercialisation, business
> development, growth, general operational activities, and other non-platform initiatives are
> explicitly sequenced **after** production-live completion and are out of Arena's active scope until
> the Founder records that exit.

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
| `academy-platform` | `d94db116` | synchronized; Founder local-terminal remote-main check confirmed this approved successor on 2026-11-13; includes Platform PR #21 and canonical `20261115000009_identity_links.sql` |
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

Quintuple Academy launches with the existing 24/7 text Tutor and, under Amendments A1 and A4, a
separate publicly surfaced **Voice Tutor** capability for pre-generated instructional narration.
Voice Tutor is an approved product-delivery track, not a live Tutor modality, not learner-specific
interaction, and not a replacement for canonical lesson text.

The authoritative voice asset manifest is prepared in the Vault at
`quintuple_academy_tts_batch/`. External engineering owns audio generation against that manifest.
Each approved asset must remain bound to durable lesson/chapter/block or segment identity, script
version, audio version, language, voice, duration, format, and integrity hash. Display titles and
filenames are not durable bindings.

The delivery posture is progressive and availability-driven:

- approved base narration is reusable for eligible learners and contains no learner-specific data;
- an uploaded object is not learner-visible merely because it exists in S3: manifest validation
  must verify durable segment identity, language, script/audio version, format, duration, and
  integrity hash before an availability record becomes `READY`;
- audio objects are private, versioned, encrypted, and delivered only through approved API/edge
  authorization; the frontend never lists/probes S3 or receives S3 credentials;
- RDS stores governed metadata/manifest references and availability state, never audio blobs;
- the frontend always displays Voice Tutor: for a `READY` segment it provides accessible,
  authorized playback; otherwise it shows a text-first unavailable state and may offer only a
  separately validated common availability cue, never a substitute lesson narration;
- canonical text, lesson completion, AI Governance completion, and FDE unlock remain fully
  functional regardless of audio availability; and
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
| G1 | G0 `PASS`; a Platform-only packet starts from `d94db116` or an approved successor | P1–P5 acceptance is met and `RESULTS-QA-G1-PLATFORM-CONTRACTS-YYYY-MM-DD-v1.0.md` is approved |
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

**State: `BLOCKED` for G1 exit; source-only implementation authorized for the remaining items.** P1 is `PASS` by `[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]`; P2 is `PASS` by `[[RESULTS-QA-G1-P2-AURORA-HARDENING-REMEDIATION-2026-11-13-v1.0]]`, which records the reviewed source correction, atomic Aurora apply, and independent read-only catalog/ledger evidence; P3 is `IMPLEMENTED_MAIN` at Academy Platform `main` merge `d94db11` with one automatic check passed by `[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]`; the Founder directed source-only validation in `[[BUILD-QA-G1-P3-GAP-SOURCE-OWNER-DISPOSITION-v1.0]]`; candidate contexts identified a potential Tutor-to-API audit handoff and API payment/audit persistence path; Academy API is now source-mapped for its audited Tutor and currently represented payment events; generic upstream Tutor failures remain un-audited and no additional payment taxonomy was found. Platform contract alignment confirms a bounded action-coded source delta, and `[[BUILD-QA-G1-P3-AUDITED-ANALYTICS-SOURCE-CHANGE-v1.0]]` has passed source-only preflight/test-contract classification and static review in both working trees: Platform's isolated contract test passed 5/5 and API's isolated source assertion passed 3/3 with build pass/lint zero errors; the reviewed changes are now committed on dedicated non-main branches and source PRs are open—API `b938bae` / PR #20 and Platform `683c096` / PR #22; Platform CI passed but API CI `build-and-test` failed at run `44096612227`; annotations identify existing broad integration/profile HTTP-500 and coupon/missing-column failures rather than a displayed P3 static-test failure; fixed API baseline `6c84d444` is also CI-red and matches the displayed integration/coupon annotation subset, but Founder GitHub CI review found additional profile-names failures outside the truncated transcript; targeted profile-names annotations are empty at both heads, exhausting the prior metadata-only provenance path; Founder directed the new source-only discovery lane `[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]`; its S1 filename capture, S2 profile context capture, S3 validation context capture, and S4 schema/enrollment/type context capture passed; the displayed profile test is rejected as DB/app/env-dependent, the source establishes a validation/profile JSON-body double-read chain, and the four-file repair/static-test contract passed at API `8b6ab0d` (Node 5/5, lint zero errors, build pass) while P3 source merge remains stopped; P4 has Founder/named-SME ratification of the existing Vault content package recorded in `[[RESULTS-QA-G1-P4-P5-FDE-APPARATUS-AUDIT-2026-11-13-v1.0]]`; Amendment A7 now activates its source-only assessment-delivery implementation through `[[BUILD-QA-G1-P4-P5-PLATFORM-IMPLEMENTATION-v1.0]]`. P5 source inventory is recorded in `[[RESULTS-QA-G1-P5-CAPSTONE-CERTIFICATE-SOURCE-INVENTORY-2026-11-13-v1.0]]`: all six approved capstone/viva/rubric/assessor/certificate/completion path classifiers returned zero at merged main `0845f41`; its source-only capstone/viva implementation is also activated by that packet, while the selected `ADR-P-005+SPEC-AE-001` policy bundle's revocation, appeal, and exact-claim gaps keep the FDE certificate path unavailable. No content re-supply is required. Under Amendments A2–A3, a bounded Arena 2 source-only packet for P3–P5 may proceed with local tests and a reviewable PR, but it must not access or change AWS/RDS, execute a migration, deploy, access secrets, or claim live-RDS compatibility. G1 cannot pass until every P1–P5 result is complete; P3–P5 remain outstanding.

**Latest P3 API handoff result:** Fresh API PR [#21](https://github.com/quintt-ai/academy-api/pull/21)
(`feat/p3-analytics-handoff-contract`, head `8bf2031`) has isolated P3 proof passing 5/5 and a
separate CI-storage-fixture source proof passing 4/4. The earlier stale migration reference was
corrected at API `2685345`; the subsequent CI stop established an absent `storage.buckets` prerequisite.
The temporary CI-only compatibility fixture at API `8bf2031` progressed initialization through
`20261106120000_me_analytics_foundations.sql`, but automatic CI then stopped before tests because
the next migration expects absent `supabase_migrations.schema_migrations` (`42P01`). The
Founder-authorized read-only discovery maps the first failing migration to Platform 105/115 and
establishes a temporary CI-only ledger relation (`version`, `name`) as the minimal precondition. The
Founder instead selected `[[BUILD-QA-G1-P3-AWS-ONLY-MIGRATION-LEDGER-REPLACEMENT-PLAN-v1.0]]`:
AWS-only runner/ledger, RDS, S3, and Cognito replacement must be planned before further
compatibility-fixture expansion. W1 migration-runner source discovery has passed: it establishes the
actual API CI/Platform deployment/local runner paths, nine Supabase-ledger writing migrations, and
unresolved target-ledger design decisions for schema, checksums, locking, atomicity, retro records,
rollback, and RDS reconciliation. The Founder accepted
`[[DESIGN-QA-G1-P3-AWS-RDS-MIGRATION-RUNNER-LEDGER-CONTRACT-v1.0]]`; its bounded source-only
Platform implementation passed 9/9 isolated Node assertions and is pushed at `9bdb1c6` on
`feat/aws-rds-migration-runner-contract`. GitHub comparison confirms it stacks on open Platform PR
[#22](https://github.com/quintt-ai/academy-platform/pull/22), so its isolated review PR targets
`feat/p3-audited-analytics-contract`, not `main`: stacked Platform PR
[#25](https://github.com/quintt-ai/academy-platform/pull/25) is open, conflict-free, and shows one
commit/three changed files with 686 additions but zero displayed checks. Founder-reported human source
review is complete with no concerns; no CI result is claimed and the PR remains unmerged. Supabase is
to be decommissioned; database, compute, identity, and supporting infrastructure must be AWS-only. Empty target S3
avatar/certificate buckets have been reported in `ap-south-1`, with security/versioning/encryption
verification pending. PR #21 remains open and unmerged; no migration/decommission action is
authorized. See
`[[RESULTS-QA-G1-P3-API-ANALYTICS-HANDOFF-PR-21-CI-2026-11-13-v1.0]]`.

| ID | Deliverable | Acceptance evidence |
|---|---|---|
| P1 | FDE runtime metadata contract — **PASS** | `[[RESULTS-QA-G1-P1-FDE-RUNTIME-METADATA-2026-11-13-v1.0]]` reconciles the sealed 36-lesson pack and existing Aurora apply evidence: canonical `sandbox_required` values only; no server-runner contract; no new implementation or production action |
| P2 | FDE activity/evidence contract — **PASS — source contract and live production evidence** | `[[RESULTS-QA-G1-P2-SOURCE-CONTRACT-2026-11-13-v1.0]]` proves the exact Platform `main` source carries bounded, durable, data-only FDE evidence handling and no learner-code runner path. `[[RESULTS-QA-G1-P2-LIVE-AURORA-PREFLIGHT-2026-11-13-v1.0]]` records that the Founder terminal's private route previously reached PostgreSQL authentication but the then-held local credential did not authenticate; no database session or query occurred in that prior attempt. `[[RESULTS-QA-OPS-AURORA-ROTATION-PREFLIGHT-2026-11-13-v1.0]]` records the prior separate Founder-only credential-recovery preflight: its Stage 1A AWS target preflight passed, but Stage 1B returned `AURORA_ROTATION_CONVERGENCE_STOP` without secret-bearing diagnostics; no rotation, service change, or database action occurred under that earlier packet. The Founder then directly authorized `[[BUILD-QA-OPS-AURORA-DIRECT-MASTER-RESET-AND-CONVERGENCE-v1.0]]`: reset the verified Aurora master credential first through a private no-echo prompt, then manually converge API and Tutor. `[[RESULTS-QA-OPS-AURORA-DIRECT-MASTER-RESET-2026-11-13-v1.0]]` records the initial terminal attempt (`AURORA_MASTER_PASSWORD_RESET_STOP`), its subsequent availability/login results, and the Founder-reported direct AWS Console modification success. The cluster and writer instance are `Available` in the RDS Console, and the Founder reached an authenticated private TLS `psql` prompt using the Founder-held candidate; the master reset is proven active. The attempted blind API/Tutor convergence returned `AURORA_ROTATION_SERVICE_STOP`; its no-password runtime proof returned API/Tutor/aggregate `STOP`, and the value-free convergence diagnostic then found API environment shape `STOP` while both services' container/image/health markers and Tutor environment shape passed. API's one `DATABASE_URL` then classified as a non-URI (scheme/user/password/authority all absent), while Tutor retained expected master-URI shape. The Founder-authorized Tutor-template repair derived an updated URI privately, applied it to both services with the Founder-held candidate, and produced API/Tutor healthy in-container PostgreSQL `SELECT 1` proofs. API, Tutor, and aggregate password-free public-health markers now pass; the credential recovery/convergence packet is `PASS`. This does not satisfy the distinct P2 catalog/ledger audit. No old password is required or exposed. This credential-recovery packet is not P2 audit evidence and cannot authorize a migration/deployment. `academy-api` is proven to use the Platform migration chain as RDS schema input. `[[RESULTS-QA-G1-P2-LIVE-AURORA-CATALOG-PREFLIGHT-2026-11-13-v1.0]]` records the first authenticated, transaction-read-only P2 preflight in `academy_production`: the migration ledger and `activity_submissions` relation are present, but required zero-argument `public.activity_submissions_fde_enforce()` returned absent. The mandatory stop condition prevented the remaining catalog/ledger/aggregate queries; no alternative signature/function or other live requirement is inferred. `[[RESULTS-QA-G1-P2-LIVE-AURORA-FUNCTION-CATALOG-2026-11-13-v1.0]]` records the Founder-approved, transaction-read-only function/trigger/ledger diagnostic: only the pre-hardening update-touch function/trigger is live and target migration version `20261116000000` has zero ledger entries. The FDE hardening function/trigger is not applied. Closed/unmerged PR #20 is forensic input only. `[[BUILD-QA-G1-P2-AURORA-HARDENING-REMEDIATION-v1.0]]` is the staged remediation packet. Its R1 source preflight passed at the locked Platform baseline, but R1.1 rejected both checked-in execution candidates: `db:migrate` drops/recreates the entire `public` schema and the GitHub workflow deploys through prohibited Supabase tooling. Complete R1.2 source confirms the transactional forward migration, guarded rollback, and that its fixture-creating test is excluded from production; R1.3 ledger metadata confirms a version/name-only record. The single Founder R3 attempt generated the bounded atomic SQL but stopped inside its explicit transaction at source line 150 (`invalid input syntax for type integer: "id"`), before `COMMIT` or a pass marker. R1.4 has since proved rollback in a transaction-read-only check: target ledger remains `0`, and the `activity_id` column, zero-argument enforcement function, and enforcement trigger remain absent. R1.5 then identified the exact forward-source defect at lines 131/400: the unparenthesized `jsonb` key-removal chain is parsed as an integer subtraction attempt. The bounded correction makes the JSON object grouping and `text` key explicit in both checks. R1.6 confirmed the complete affected set: two forward hash expressions and one guarded-rollback key removal, with no test instance. R1.7 review has passed the fixture-validated, three-line local Platform source correction: only the expected forward/rollback paths changed and their new SHA-256 values are recorded. R1.8 has passed: local Platform `main` commit `33794c9f3984236b8e6b2ce75f5634ac81bfd44f` holds only the reviewed three-line correction and the checkout is clean. R1.9a verified source publication: local and remote `main` are both `33794c9f3984236b8e6b2ce75f5634ac81bfd44f`; an extra historical remote ref explained the earlier non-unique comparison. R1.10 passed its local-only, disposable PostgreSQL parser/semantics probe. It neither pulled an image nor accessed production, staging, Supabase cloud, secrets, application data, or a persistent local database. The corrected atomic executor passed its ready/hash-stop unit paths and then R3b committed the corrected source migration atomically in `academy_production`: 36 FDE activities updated, the expected schema/function/trigger artifacts created, and one target ledger row inserted. R4 then independently confirmed in a transaction-read-only catalog/ledger audit: the named ledger record; zero-argument `plpgsql` `SECURITY DEFINER` enforcement function with pinned search path and public execute revoked; `activity_id` column; named check constraint; named partial unique index; and enabled FDE enforcement trigger. `[[RESULTS-QA-G1-P2-AURORA-HARDENING-REMEDIATION-2026-11-13-v1.0]]` is the durable P2 result. P2 is `PASS`; G1 remains blocked only by its independent P3–P5 acceptance items. The completed P2 evidence authorizes neither unrelated RDS change nor deployment. |
| P3 | Analytics read-model contract — **IMPLEMENTED_MAIN / SOURCE-OWNER MAPPING PASS / API PROFILE-NAMES STATIC PROOF PASS / PLATFORM CI PASS / NORMAL REVIEW PENDING / NO MERGE** | `[[RESULTS-QA-G1-P3-IMPLEMENTED-MAIN-2026-11-13-v1.0]]` records Platform PR [#21](https://github.com/quintt-ai/academy-platform/pull/21) merged into `main` at user-reported merge `d94db11`, with its one automatic check passed. The merged source-only contract retains A3-authorized GitHub checkout plus `env -i PATH="$PATH" node --test contracts/analytics/read-models.test.mjs`; the local static/unit test passed 4/4. This is implementation-main evidence, not P3 `PASS` or a G1 exit: Tutor-attributed usage/failure and commerce transition-history source gaps remain explicitly unresolved. S2 at the fixed clean API/Platform heads returned both expected markers: it rejects the API global Vitest suite because the displayed payment-activation test is database/environment-dependent and rejects the unrelated Platform RLS suite/uninspected nested build; the locked source-only proof set is the new API Node source assertion plus API lint/build and the existing Platform Node analytics test. The Platform working-tree delta has passed static review and its Node contract test 5/5. The linked API working-tree delta has also passed static review: its Node source assertion passed 3/3, TypeScript build passed, lint had zero errors with no new warnings, and its diff check was clean. Both deltas are now committed on dedicated non-main branches and source PRs are open—Academy API `b938bae` / PR #20 and Academy Platform `683c096` / PR #22. Platform CI passed and is `CLEAN`; API CI `build-and-test` failed at run `44096612227` and is `UNSTABLE`. Read-only metadata identifies the failed Test step #12, and annotations show existing integration/profile HTTP-500 plus coupon/missing-`granted_by` failures rather than a displayed P3 static-test assertion. Fixed API baseline `6c84d444` is also CI-red and matches the displayed integration/coupon annotation subset. However, Founder GitHub CI review identified additional `tests/profile-names.test.ts` failures in PR #20, and the earlier transcript was display-truncated. Targeted profile-names annotations are empty for both PR and baseline checks, so the metadata-only diagnostic path is exhausted. Founder directed `[[BUILD-QA-G1-P3-API-PROFILE-NAMES-CI-ROOT-CAUSE-v1.0]]` to perform the next static source-discovery stage only. Its S1 candidate filename capture, S2 profile test/route/repository/utility context capture, S3 validation context capture, and S4 schema/enrollment/type context capture passed. The displayed profile test is rejected as DB/app/env-dependent; the source establishes a validation/profile JSON-body double-read chain, and the four-file source-only repair/static-test contract was completed and pushed as Academy API `8b6ab0d`. Its permitted Node static test passed 5/5, lint had zero errors, and the TypeScript build passed; no global test, database, cloud, configuration/environment, container, migration, deployment, raw-log, or manual-CI-rerun action occurred. The new PR-head CI state was not retrieved or claimed. Normal PR review remains pending; no CI exception or merge may occur. Neither is deployment, runtime, or P3 `PASS` evidence. The tenant-safe aggregate contract still must cover completion, enrolment/entitlement, commerce, assessment, Tutor usage/failures, and operational/audit summaries without answer-key or unnecessary PII exposure. P2 production evidence is now `PASS`; it does not resolve P3's independent source gaps or authorize an unrelated production migration, deployment, or live-compatibility claim. |
| P4 | FDE assessment bank — **PACKET APPROVED — SOURCE-ONLY IMPLEMENTATION / NOT PASS** | `[[RESULTS-QA-G1-P4-SOURCE-INVENTORY-2026-11-13-v1.0]]` establishes the committed 36-lesson FDE source universe and the completed lesson-universe control: the consumed one-run `S3g-OC` capture structurally verified 72 FDE documents, 36 canonical chapters, 36 explicit lesson inserts/assertions, and 36 chapter-to-`lessons.id` mappings at pinned baseline `d94db116`; canonical mapping SHA-256 is `2df177c2cd99f5cb107539da7594c93e24e1608dab015f836ae3795b4bdfb38a`. The isolated Node static test passed 2/2, and the authorized two-file source control was merged to Platform `main` at `0845f41` (parents `33794c9`, `854770e`). `[[RESULTS-QA-G1-P4-P5-FDE-APPARATUS-AUDIT-2026-11-13-v1.0]]` corrects the former absence-of-content premise: five Founder-created Vault mastery banks are present, with 36 canonical-chapter coverage rows, 252 MCQ keys, and 84 SA answer/guidance entries. They remain `draft`; Founder/named-SME ratification accepts their 15 aggregate-count / 21 unit-local-range coverage forms and F3/F4 density variance for the existing content package. No content re-supply or re-authoring is requested. `[[RESULTS-QA-G1-P4-FDE-ASSESSMENT-BINDING-2026-11-13-v1.0]]` now provides the deterministic technical binding input: all 336 IDs map to the 36 chapters at their ratified density and all 336 have exact chapter-contained source quotes. `[[RESULTS-QA-G1-P4-F1.1.1-SOURCE-ANCHOR-AMENDMENT-2026-11-13-v1.0]]` records the Founder/named-SME approval and bounded source-only F1.1.1 amendment that resolved the two former anchor gaps without changing assessment content, scoring, policy, or density. `[[BUILD-QA-G1-P4-P5-PLATFORM-IMPLEMENTATION-v1.0]]` authorizes only the direct source-only assessment-delivery implementation slice; it does not authorize runtime/database/cloud/configuration/CI action. `[[RESULTS-QA-G1-P4-P5-FDE-SOURCE-IMPLEMENTATION-2026-11-13-v1.0]]` records the concrete P4 source contract committed locally at `0fc2dfe`: two `contracts/fde/` files, isolated Node static proof 5/5, and clean diff check. The combined P4/P5 10-assertion static proof passed and review branch `feat/p4-p5-fde-contracts` was PR [#24](https://github.com/quintt-ai/academy-platform/pull/24) against `main`; its one Platform CI check passed in 28 seconds with no conflicts, Founder source review completed, and the authorized normal merge landed at Platform `main` commit `cfb148cb989baa10c4fe723447138fea4cc0e89e` on 2026-11-17. This is not runtime or P4 `PASS` evidence. The governance record is in `[[BUILD-QA-G1-P4-P5-FOUNDER-SME-APPROVAL-INTAKE-v1.0]]`. |
| P5 | FDE capstone/viva workflow — **PACKET APPROVED — SOURCE-ONLY / CERTIFICATE UNAVAILABLE / NOT PASS** | `[[RESULTS-QA-G1-P5-CAPSTONE-CERTIFICATE-SOURCE-INVENTORY-2026-11-13-v1.0]]` records zero matches for the six approved path classifiers at merged main `0845f41`; this cannot prove generic machinery absence or FDE readiness. `[[RESULTS-QA-G1-P4-P5-FDE-APPARATUS-AUDIT-2026-11-13-v1.0]]` confirms existing Founder-created FDE capstone brief, capstone rubric, viva rubric, and assessor/exception protocol in the Vault. They are `draft`; Founder/named-SME ratification is recorded for the existing Vault content package, and the `ADR-P-005+SPEC-AE-001` bundle is the confirmed P5 policy reference. Its documented revocation, appeal, and exact learner-claim gaps are deliberately deferred in `[[RESULTS-QA-G1-P4-P5-FDE-APPARATUS-AUDIT-2026-11-13-v1.0]]`. `[[BUILD-QA-G1-P4-P5-PLATFORM-IMPLEMENTATION-v1.0]]` authorizes source-only capstone/viva implementation with the FDE certificate path unavailable. `[[RESULTS-QA-G1-P4-P5-FDE-SOURCE-IMPLEMENTATION-2026-11-13-v1.0]]` records the concrete P5 source contract committed locally at `ac04662`: two `contracts/fde/` files, isolated Node static proof 5/5, certificate-unavailable guard, and clean diff check. The combined P4/P5 10-assertion static proof passed and review branch `feat/p4-p5-fde-contracts` was PR [#24](https://github.com/quintt-ai/academy-platform/pull/24) against `main`; its one Platform CI check passed in 28 seconds with no conflicts, Founder source review completed, and the authorized normal merge landed at Platform `main` commit `cfb148cb989baa10c4fe723447138fea4cc0e89e` on 2026-11-17. This is not runtime or P5 `PASS` evidence. No content re-supply, invention, learner claim, certificate issuance, or production implementation is authorized. |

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
| A6 | Voice Tutor delivery API | Tenant/entitlement-aware API contract returns a versioned lesson/block availability manifest: only `READY` assets receive a short-lived authorized delivery path; unavailable assets receive status only. It never exposes unrestricted S3 keys, credentials, or cross-tenant assets |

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
| I5 | Private progressive Voice Tutor delivery foundation | Approved pre-generated assets are stored in private encrypted/versioned S3 storage. Ingestion validates manifest identity and integrity before availability becomes `READY`; delivery occurs only through approved API/edge authorization. No public objects, browser credentials, direct frontend bucket access, or unrestricted S3 listing is permitted |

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
6. the declared Voice Tutor launch cohort has manifest-validated `READY` availability, private
   delivery foundation, authorized API playback, and correct unavailable-state dependencies under
   §6.2;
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
| F5 | Voice Tutor playback and unavailable state | Learner-facing lesson text remains canonical while frontend always displays Voice Tutor and consumes only the authorized API availability/playback manifest; `READY` block/segment controls, captions/transcript access, clear text-first unavailable state, any common-cue non-substitute fallback, and no-direct-S3 boundary are founder-browser verified |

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
| L4 | Verify authorized Voice Tutor playback for `READY` assets and clear text-first unavailable state for missing assets, correct language/segment binding, any common-cue non-substitute boundary, and no direct S3 exposure for each named pilot learner where voice assets are in scope |
| L5 | Observe API/Tutor/analytics/voice-delivery failures and rollback readiness before expanding cohort |
| L6 | Authorize broader learner rollout only from pilot evidence |
| L7 | Consider Supabase Auth retirement only after full migration, observation period, and separate Founder approval |

### 6.2 Progressive Voice Tutor asset delivery readiness track

This cross-gate track governs progressive delivery of approved pre-generated Voice Tutor assets.
It does not create a live voice tutor, alter the text-first Tutor ruling, or permit direct access
to S3. V0 may progress externally in parallel; every other implementation item follows the
governing gate dependencies in §6.1. Completion of the global asset manifest is not a
production-live prerequisite: each declared launch cohort must meet V1–V6, while unavailable
segments remain text-first and clearly report Voice Tutor unavailability.

| ID | Deliverable and current state | Acceptance evidence / dependency |
|---|---|---|
| V0 | Voice manifest — **PASS**; external batch generation — **in progress outside Arena** | The authoritative manifest exists at `quintuple_academy_tts_batch/` in this Vault. External engineering maintains expected/generated counts, missing or duplicate durable IDs, format, duration, script/audio version, and integrity hash. The initial declared launch cohort is validated English AI Governance Tier 1 segment narration; audio generation for other lessons/languages may continue independently. Generation files alone are not learner-delivery acceptance. |
| V1 | Progressive asset validation and availability — **NOT_STARTED** | Every accepted ingestion batch validates each asset against V0 before its durable segment/language/version availability record becomes `READY`; mismatched, corrupt, duplicate, or unmanifested objects remain unavailable. A global 1,581-asset completion count is not required. A common availability cue, if used, is a separately manifested and validated asset. |
| V2 | Platform voice mapping and availability contract — **NOT_STARTED** | After G1 Platform contracts are `PASS` and V1 passes for a cohort, durable lesson/chapter/block or segment identity maps to approved versioned audio metadata and `READY`/unavailable state. RDS stores references, metadata, and availability state only, never audio blobs. Text/course completion and AI Governance/FDE progression have no audio-availability dependency. |
| V3 | Authorized API Voice Tutor manifest — **NOT_STARTED** | After G2 API contracts are `PASS`, API enforces learner/tenant/entitlement access and returns Voice Tutor state plus versioned metadata and an approved short-lived delivery path only for `READY` assets. For unavailable assets it returns no S3 key, credential, or unrestricted path. |
| V4 | Private progressive asset-delivery foundation — **NOT_STARTED** | After applicable G4 infrastructure controls and V1 pass, private encrypted/versioned S3 ingestion validates objects before publishing availability metadata. Delivery is only through approved API/edge authorization; public objects, browser credentials, direct frontend bucket access, and unrestricted S3 listing are excluded. |
| V5 | Frontend Voice Tutor playback and unavailable state — **NOT_STARTED** | After G5 backend acceptance plus V2–V4, frontend always displays Voice Tutor. It renders text-first accessible segment playback for `READY` assets; otherwise it displays a clear unavailable state and may offer a separately validated common cue only as a non-substitute, learner-initiated fallback. It has no direct-S3 access and never blocks lesson completion. |
| V6 | Founder and pilot progressive voice acceptance — **NOT_STARTED** | F5 and V5 founder-browser evidence must prove the declared launch cohort plays only validated, authorized assets and that unavailable segments remain text-first with correct Voice Tutor status. G7 pilot evidence verifies ready/unavailable behaviour, language/segment binding, common-cue boundary if present, and no direct S3 exposure. G7 production-live declaration is blocked until this cohort-level V6 passes; later validated assets may become visible without a frontend release. |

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
6. where Voice Tutor is in launch scope, V0–V6 pass for the Founder-declared launch cohort:
   manifest-validated `READY` assets are privately delivered through authorized API/edge paths,
   unavailable segments remain text-first with correct Voice Tutor status, and founder/pilot
   acceptance passes; completion of later audio cohorts is not required for this declaration;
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
| v1.0 / A4 | 2026-11-13 | Founder approval: adopts progressive pre-generated Voice Tutor rollout. Voice Tutor is always visible but plays only manifest-validated `READY` segment narration; unavailable segments remain text-first, may use a separately validated common availability cue, and never block learner progression or FDE unlock. Assets may become learner-visible incrementally after private-S3 validation and authorized API delivery; full-manifest completion is not a launch prerequisite. |
| v1.0 / A5 | 2026-11-13 | Founder direction: no production credential reset, rotation, replacement, or propagation without contemporaneous explicit approval of a named production packet. Historical or future-dated records cannot establish current credential state or authorize action. Secret discovery is prohibited; every future approved rotation requires Founder-controlled custody, private local entry, service convergence, verification, cleanup, and no secret value in Vault/chat/source control/unencrypted local storage. |
| v1.0 / A6 | 2026-11-13 | Founder execution-cadence clarification: after an authorized production track begins, Arena proceeds through sequential read-only checks, preparation, and secret-free validation on recorded success markers without a per-line/per-packet reapproval or forced terminal close/reopen. Founder approval remains required only at a new irreversible production mutation or missing-authority decision. |
| v1.0 / A7 | 2026-11-13 | Founder delivery-priority direction: platform development and production-live evidence are Arena's sole core objective. Governance is strictly a minimal gate prerequisite/result, never a substitute for implementation; commercialisation, business development, general operations, and other non-platform activities follow the recorded production-live exit. |
| v1.0 | 2026-11-13 | P2 remediation closed `PASS`: the reviewed Platform source correction was published, parser-validated in an isolated disposable PostgreSQL container, applied atomically to Aurora by the Founder, and independently confirmed through a transaction-read-only catalog/ledger audit. P2 no longer blocks G1; P3–P5 remain outstanding. |

| v1.0 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
