---
title: "BUILD-AWS-010 Step 1 — census results, and four stop conditions adjudicated"
type: audit
status: locked
version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-AWS-010-Step1-Results-2026-10-30-v1.0.md"
tags: [build-packet, aws, migration, results, census, academy-infra]
related:
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"
---

# BUILD-AWS-010 Step 1 — census results

Run 30 October 2026 in opencode, one window, all five repositories. `academy-infra` at `1f0ddf8`. Read-only. No changes made, nothing to commit — correct, and the packet's blanket "commit every step" line was wrong about that.

The step found four things. **Two are the packet's fault, and both are corrected here.** One is a scope decision that this document takes. One is a genuine blocker with a five-minute fix.

## §1 What the census established

### academy-infra

```
HEAD 1f0ddf8  fix: rewrite litellm config for fresh Bedrock Mantle credentials, drop inline secrets

deploy/litellm/Dockerfile
deploy/litellm/fly.toml
deploy/metabase/Dockerfile
deploy/metabase/fly.toml
```

**No AWS artefacts.** AWS references appear only in `deploy/litellm/config.yaml` (Bedrock Mantle as an inference provider) and in runbooks. The infrastructure repository is Fly-native and contains nothing reusable for EC2, ECR, ALB or SSM except the two Dockerfiles, which are.

### Dockerfile and fly.toml, per service

| Service | Dockerfile | fly.toml | Where |
|---|---|---|---|
| api | **yes** (533 B) | yes | `academy-api/` |
| frontend | **yes** (1331 B) | yes | `academy-frontend/` |
| tutor | **yes** (174 B) | yes | `academy-tutor/` |
| litellm | **yes** | yes | `academy-infra/deploy/litellm/` |
| **embeddings** | **no** | **no** | absent from every repository |
| **website** | **no** | **no** | `quintt-official-website` — sixth repo, not in this window |

`academy-platform` has neither, and that is correct: it is the migrations repository, not a service. `academy-infra/deploy/metabase` exists but was not in the six-app inventory.

**Three of the four Dockerfiles are minimal** — 174 B for the tutor means `FROM` plus a copy, not a tuned image. That is good news for lift-and-shift: there is nothing to preserve beyond the base.

**This settles R-9.** The founder believed the Dockerfiles existed. They exist for **four of six**, and the two that do not exist are not a packaging gap — see §2 and §3.

### Fly

```
fly apps list → Error: no access token available. Please login with 'flyctl auth login'
```

Not authenticated, for each of the six apps. **The 6-app / 13-machine / all-`sin` inventory of 29 October is therefore unverified in this run.** It is not contradicted — the app names above came from the census script's own list, not from Fly — but the machine counts, the regions and the embeddings image identity are all unconfirmed.

### R-1 — and a correction to this programme

```
chain head:        supabase/migrations/0099_global_item_binding.sql
0100 in any branch: none
production ledger:  unreachable — PROD_DATABASE_URL not set
```

**Two corrections.**

1. **The chain head is `0099`, not `0100`.** Earlier programme documents — the roadmap, `ADR-ENG-002`, this packet, the linkage registry — all stated `0100`. They were wrong. `0099_global_item_binding.sql` is head on `main` at `2825eb9` after platform PR #16, and no `0100` exists in any branch. The error is corrected everywhere it appeared rather than only where it was noticed.

2. **The production ledger figure of `0061` is now unverified too.** It was measured in an earlier session and cannot be reached today because `PROD_DATABASE_URL` is not set in this environment. The *gap* is not in doubt — the chain has 38 migrations the ledger has not seen if `0061` is right — but the number should be re-measured before anyone acts on it.

**R-1 is unchanged in substance:** the production database is far behind the chain, and nothing new is deployable until that is reconciled. Only the stated numbers were wrong.

## §2 Stop condition 1 — embeddings has no Dockerfile. This is not a packaging gap.

`academy-embeddings` appeared in the 29 October inventory as one machine with a 5 GB volume. It has no Dockerfile, no `fly.toml`, and no source tree. Something that runs a container and owns a 5 GB volume must exist somewhere.

**The explanation is almost certainly that it was never built here.** A Fly app with a volume and no Dockerfile is the signature of `fly deploy --image <upstream>`: an off-the-shelf embedding server — text-embeddings-inference, or a Nomic model image — deployed as-is, with the volume holding a model cache. That is a normal and sensible way to run an embedding server, and it means **there is nothing to build for AWS either.** The compose stanza runs the same upstream image with a volume in the same place.

**What we do not know, and must not guess:** which image, which tag, which port, and whether the volume is a warm cache (rebuildable) or the only copy of an index (not rebuildable). Those four facts decide whether the AWS equivalent is a five-minute stanza or a migration with data in it.

**Adjudication:** not a scope decision. `BUILD-AWS-010` v1.1 resolves the service contract **without Fly access**, from source — see new Step 2. The image identity is confirmed later, when a token exists, and it changes one line of the compose file.

## §3 Stop condition 2 — the website is a sixth repository, and it is out of this scope

`quintt-official-website` is not one of the five repositories in the relay window. It appeared in the Fly inventory as two machines.

It is the **marketing site**. It is not the demo surface, it is not behind the login, and it serves no learner. Everything the November colleges see runs at `learn.` — api, frontend, tutor, litellm, embeddings.

**Decision:** the website is **out of scope for the AWS cutover** and gets its own packet afterwards. Adding a sixth repository to a migration with a three-to-five-day deadline, for a static site nobody demos, is scope creep during a migration — which is already risk **R-5**.

**The risk this accepts, stated plainly:** if the Fly *account* stops rather than individual apps being destroyed, the marketing site goes down at the same moment as everything else. The mitigation is sequencing, not omission — `learn.` moves first, the website moves immediately after, and the website is trivially portable (a static build; S3 plus CloudFront is about one dollar a month, or it can run as a container on the same instance for nothing).

**Recorded as risk R-10.**

## §4 Stop condition 3 — the Fly CLI has no token. A five-minute fix, and not on the critical path.

`fly auth login` cannot be run here, and no token can be pasted into this chat.

Two ways to fix it on the executing machine, both local:

```bash
fly auth login
# or, non-interactive:
export FLY_API_TOKEN="$(fly tokens create org -x 168h)"   # run once, keep in shell env
```

**What is blocked without it:** the machine and region census, the embeddings image identity, and **Step 9** (decommissioning Fly). **What is not blocked:** Steps 2 through 8. That is the whole reason Step 2 was rewritten rather than deferred.

## §5 Stop condition 4 — the packet's own bug

The census command was written as:

```bash
ls -1 Dockerfile* docker/*.Dockerfile 2>/dev/null || echo "  no Dockerfile"
```

Under **zsh**, an unmatched glob is a fatal error that aborts the command before `ls` runs — so `Dockerfile*` never listed, and the census printed nothing while appearing to have run. Under bash the same line merely passes a literal through. The executor caught it and re-ran with an explicit form.

**This is the third time this session that a verification harness was not self-tested against a known-good input before being issued.** A command that returns nothing for a directory that *has* a Dockerfile is not a weak instrument, it is a broken one — the same defect class as the bag-of-words sweep in `BUILD-CONTENT-008`, which returned 1.0 for every item including three provably ungrounded ones. The rule exists because it keeps being broken: **run the harness against a positive control before shipping it.**

Corrected form, in v1.1:

```bash
for f in Dockerfile Dockerfile.prod Dockerfile.production docker/Dockerfile; do
  [ -f "$f" ] && echo "  Dockerfile: $f ($(wc -c <"$f") B)"
done
[ -f fly.toml ] && echo "  fly.toml: yes" || echo "  fly.toml: no"
```

`[ -f ]` is a test, not a pathname expansion. It cannot abort the shell and it cannot silently return nothing for a file that exists.

## §6 What changed as a result

| Artifact | Change |
|---|---|
| `BUILD-AWS-010` | → **v1.1**. Step 1 marked complete with results cited. Glob bug fixed. Blanket "commit every step" replaced with "commit only if the step writes". Step 2 rewritten to resolve embeddings from source with no Fly access. Compose reduced to five services with an embeddings stanza pending one line. Website explicitly deferred. `0100` → `0099`. |
| Roadmap | → **v1.4**. R-1 numbers corrected; **R-10** (website, sixth repo) added; R-9 closed by measurement. |
| `ADR-ENG-002` | → **v1.2**. `0100` → `0099`. |
| Linkage registry | `0100` → `0099`. |
| Tracker | → **v1.47**. N-84 (Step 1 executed), N-85 (embeddings is an upstream image), N-86 (website deferred). |

## §7 The honest summary

Step 1 did not unblock the migration. It **narrowed** it. Four of six services have Dockerfiles and are liftable today; one is an upstream image that needs one line of configuration rather than a build; one is out of scope on grounds of deadline. No AWS artefact exists in `academy-infra`, which everyone expected and nobody had confirmed.

The two corrections that matter are both to our own documents: **the chain head is `0099`**, and **a shell harness that returns silence was mistaken for one that returns an answer.**
