---
title: "BUILD-AWS-010 — Fly to AWS, lift and shift, without breaking the demo"
type: sop
status: living
version: v1.8
last_updated: 2026-11-02
owner: Founder
classification: internal
agent_scope: internal-exclude
repository: academy-infra
changes_repository: true
estimated_minutes: 480
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-AWS-010-fly-to-aws-v1.0.md"
tags: [build-packet, aws, hosting, migration, ecs-no, ec2, alb, opencode]
related:
  - "[[ADR-ENG-002-AWS-Demo-Hosting-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Build-Packets-Index-v1.0]]"
  - "[[BUILD-AWS-010-Step1-Results-2026-10-30-v1.0]]"
---

# BUILD-AWS-010 — Fly to AWS, lift and shift, without breaking the demo

> **BANNER — v1.8, 2 November 2026: the 5–6 November event runs on `BUILD-AWS-013`, not on this packet.**
>
> This packet remains the **permanent migration plan**. For the founder event on 5 and 6 November, `[[BUILD-AWS-013-event-deploy-v1.0]]` **supersedes steps 4, 6, and the build path of step 3**, for three reasons:
>
> | This packet says | The event does | Why |
> |---|---|---|
> | `t4g.large` 8 GB, **$49/month** | **`t4g.small` 2 GB, $8.18/month** | $49 was **us-east pricing applied to a Mumbai build**; `t4g.large` in `ap-south-1` is **$32.70**, not $49. Inference is remote, so the 8 GB was headroom for services that will not run before the event |
> | ALB + ACM + DNS-validated certificate, **~$18/month** | **Caddy on the box, $0** | An ALB spreads load across availability zones. There is one AZ and one box by mandate. It buys nothing at 20 preview users |
> | GitHub Actions → ECR for every repo | **local `docker build` → ECR → pull** | CI is the highest-variance component of a three-day deploy. It is the right answer by December, not by Thursday |
> | Six services including `tutor`, `litellm`, `embeddings` | **frontend + api + Caddy only** | `VITE_TUTOR_ENABLED=false` for the event, which also dissolves `R-17` |
> | Budget alarm at **$120** | **$50** | Against a real burn of ~$15/month, $120 is not an alarm, it is a receipt |
>
> **Everything else in this packet stands** — the rejected-options list, the DNS shape, the parameter inventory (`R-14`), the `MOCK_RETRIEVAL` warning, and the observability and rollback steps.
>
> **Also corrected in v1.8:** `R-8` was recorded throughout as *"`learn.quintt.co.in` versus `learn.quintt.co.in`"* — **a string compared with itself**, and therefore a question that could never be answered. The real ambiguity was `academy.quintt.co.in` versus `learn.quintt.co.in`, and the live DNS resolves it: `academy` points at `edu-os-frontend.fly.dev`, **a different product**, and `learn` points at the Academy frontend. **`learn.quintt.co.in` is the Academy. `academy.quintt.co.in` is not ours and must not be touched.**

The deadline is Fly, not AWS. Fly deactivates in **three to five days**. Everything below exists to make the platform run somewhere else before that happens, with no refactor and no behavioural change.

Target architecture, decided in `ADR-ENG-002` v1.1 and not open for re-litigation here:

```
Wix DNS:  learn.quintt.co.in  →  CNAME  →  ALB DNS name
             → ACM certificate (DNS-validated via one Wix CNAME)
             → ALB, 80→443 redirect, health checks, target-group swap
             → EC2 t4g.large 8 GB, ap-south-1 (Mumbai), Docker Compose:
                 api · frontend · tutor · litellm · embeddings   (website deferred, R-10)
             → Supabase (unchanged) · ECR · SSM Parameter Store
```

Six services, thirteen Fly machines today, all in `sin`. Roughly **$79/month** on Fly — **but see the banner: the AWS replacement for the event is `~$15/month`, and this figure was never adjusted downward when the architecture shrank.**

**Rejected and not to be re-proposed:** Route53 (the domain is at Wix), NAT Gateway (\$32.85/month per AZ), Fargate (needs NAT), RDS, EKS, Lightsail (no ALB, therefore no zero-downtime deploy), and staying on Fly.

## RULES

1. **One step per turn.** Run the step, paste the output, stop. Do not chain steps.
1a. **Commit only if the step writes.** Steps that only read are supposed to leave the tree clean; a read-only step that produces a commit has done something it was not asked to do. Each step states which it is.
1b. **Commands run under zsh as often as bash.** A bare `ls glob*` aborts the whole command on zsh when nothing matches, and returns nothing on bash — both look like "no files". Use `[ -f ]` tests in census commands, never naked globs.
2. **Lift and shift only.** No refactoring, no dependency upgrades, no renames. If a Dockerfile is broken, fix the Dockerfile — not the application.
3. **Do not modify `academy-api`, `academy-frontend`, `academy-platform` or `academy-tutor` source.** This packet writes to `academy-infra` only. If a missing Dockerfile makes that impossible, **stop and report** — that is a scope decision, not an executor decision.
4. **No secrets in this packet, in chat, or in git.** Everything sensitive goes to SSM Parameter Store as a `SecureString`, referenced by name from the instance.
5. **No production database writes.** Supabase is unchanged by this migration; the connection string moves from a Fly secret to an SSM parameter and nothing else about it changes.
6. **Stop on conflict** rather than improvising. A step whose expectation does not hold is a stop, not a prompt to continue.
7. **Do not delete anything on Fly** until Step 9. Billing on Fly stays live until the AWS stack has served real traffic for 48 hours.

## The one thing that can still stop this

**R-1.** The production migration ledger stops at `0061` while the chain head is `0099`. Nothing new is deployable until that is reconciled.

Read that carefully: it does **not** block Steps 1 to 8. The AWS stack can be built, can run the *currently deployed* images, and can pass every health check while R-1 is open — because lift-and-shift means running the same bytes that run on Fly today, not new bytes.

R-1 blocks **only** the moment it becomes a code deploy. So:

- Steps 1–8: safe with R-1 open.
- Step 8 (cutover): **requires that no new application code is deployed in the same operation.** Same images, different host.
- Any future deploy of new API code: **blocked until R-1 closes.** Confirm state at Step 1 and do not silently proceed.

---

## Step 0 — Preflight. One command. Nothing else runs until it is green.

**Added in v1.3, because Step 3 was blocked by two things that a single command would have found in ten seconds** — and because a missing CLI silently read as success. The ECR loop ended every line with `|| echo "academy-$s exists"`, so with no AWS CLI installed it would have printed `exists` four times and exited zero. A guard that cannot fail is not a guard.

```bash
echo "=== tooling ==="
for c in aws gh git docker jq dig openssl; do
  printf "%-8s " "$c"; command -v "$c" >/dev/null && "$c" --version 2>&1 | head -1 || echo "MISSING"
done

echo "=== aws identity (empty means no credentials) ==="
aws sts get-caller-identity 2>&1 | head -5
aws configure get region 2>/dev/null || echo "no default region"

echo "=== repositories, per repository ==="
for d in /path/to/academy-*; do
  [ -d "$d/.git" ] || continue
  printf "%-28s %s\n" "$(basename "$d")" "$(git -C "$d" remote get-url origin 2>/dev/null || echo 'no remote')"
done
```

**Expect, and each expectation is a stop condition if it fails:**

| Check | Expected | If not |
|---|---|---|
| `aws` | present, v2 | **STOP.** AWS work cannot start. Install the CLI before Step 3 |
| `aws sts get-caller-identity` | an account id and an ARN | **STOP.** No credentials. Steps 3–9 all need them |
| `aws configure get region` | `ap-south-1`, or set it explicitly | set `AWS_REGION=ap-south-1` in the shell |
| remote URLs | all services under **one** owner | record the owner — the packets assumed `quintt-mindfleet` and the services live elsewhere |

### The owner is not what the packets said

Measured 30 October: **the vault is `quintt-mindfleet/quintt-vault`, and the services are `quintt-ai/academy-api`, `quintt-ai/academy-frontend`, `quintt-ai/academy-tutor`.** Every command in v1.0–v1.2 that named `quintt-mindfleet/academy-<svc>` pointed at a repository that does not exist.

**Set `$ORG` once and use it everywhere below.** Do not hardcode an owner anywhere in this packet again.

```bash
export ORG=quintt-ai          # services
export VAULT_ORG=quintt-mindfleet   # this vault
```

---

## Step 1 — Census (COMPLETE, 30 October)

**Result: [[BUILD-AWS-010-Step1-Results-2026-10-30-v1.0]].** Read it before Step 2 — it resolves four stop conditions and corrects two of this packet's own claims.

What the census established, in one table:

| Service | Dockerfile | fly.toml | Disposition |
|---|---|---|---|
| api | yes, 533 B | yes | lift as-is |
| frontend | yes, 1331 B | yes | lift as-is |
| tutor | yes, 174 B | yes | lift as-is |
| litellm | yes | yes | lift as-is (in `academy-infra/deploy/litellm/`) |
| embeddings | **no** | **no** | upstream image, not a build — Step 2 |
| website | — | — | **out of scope, R-10** — sixth repo, deferred |

`academy-infra` contains **no AWS artefacts**; its only reusable assets are the litellm and metabase Dockerfiles. `academy-platform` correctly has neither — it is migrations, not a service.

**Still unverified:** the 6-app / 13-machine / `sin` inventory. The Fly CLI has no token on the executing machine, so nothing from `fly apps list` could be read. Needs `fly auth login` locally — **not** a token pasted into chat. Blocks only the machine census, the embeddings image identity, and Step 9.

**Corrected in v1.1.** The census command used `ls -1 Dockerfile* docker/*.Dockerfile`, which under **zsh** aborts on the unmatched `docker/*.Dockerfile` glob before `ls` runs — so it printed nothing for directories that *did* contain a Dockerfile. Replaced with an explicit `[ -f ]` test.

---

## Step 2 — Resolve embeddings from source, then package five services (COMPLETE, 30 October)

**This step needs no Fly access**, deliberately. The ledger said embeddings has a machine and a 5 GB volume and no Dockerfile — which is the signature of `fly deploy --image <upstream>`, an off-the-shelf embedding server with the volume as a model cache. But "almost certainly" is not a container configuration.

### 2a — What is the service, actually

Four facts decide whether this is a five-minute stanza or a data migration: **which image, which port, whether the volume is a cache (rebuildable) or the only copy of an index, and whether anything calls it at request time.**

```bash
cd /path/to/academy-tutor
echo "=== the provider contract ==="
sed -n '1,80p' src/generation/embedding.provider.ts

echo "=== what it reads from the environment ==="
grep -rnE "EMBEDDINGS?_(URL|HOST|BASE|MODEL|API)|NOMIC|nomic" --include="*.ts" src/ | head -20

echo "=== is it called on the request path, or only at ingest? ==="
grep -rn "embed\|embedding" --include="*.ts" src/ \
  | grep -viE "\.test\.|spec\." | awk -F: '{print $1}' | sort | uniq -c | sort -rn | head -12
```

Then the same question from the **api** side, because that is what a learner actually touches:

```bash
cd /path/to/academy-api
grep -rnE "EMBEDDINGS?_(URL|HOST|BASE)|nomic|embed" --include="*.py" --include="*.ts" . 2>/dev/null \
  | grep -v node_modules | grep -viE "test_|_test|spec\." | head -20
```

And from the infra config, which was written by whoever deployed it:

```bash
cd /path/to/academy-infra
echo "=== does litellm route embeddings through a provider ==="
grep -nE "embedding|nomic|tei|EMBED" deploy/litellm/config.yaml
echo "=== do runbooks name the service ==="
grep -rniE "embedding|nomic|text-embeddings|tei" --include="*.md" . | head -20
```

**Write down, in one sentence each:** (1) the model, (2) the transport (HTTP? which port?), (3) whether the tutor calls it while a learner waits or only when content is ingested, (4) whether the volume holds anything that cannot be rebuilt.

**Then the stop conditions, and they are not hypothetical:**

- **If embeddings is on the request path**, it is a sixth service that must be running before the cutover, and its absence produces an empty tutor — the worst possible demo failure, because the page renders and the answer is blank.
- **If the volume is the only copy of an index**, that volume is a *data migration*, not a compose stanza. Stop and report. Copying 5 GB out of a Fly volume needs Fly access and a decision about downtime.
- **If the embeddings server is called over a private network** (`.internal` on Fly), the AWS equivalent needs the same thing — containers on one host get it from the compose network for free, but only if the tutor reads a hostname it can resolve there. Check for `.internal` and for hardcoded `fly.dev` hostnames.

```bash
cd /path/to/academy-tutor
grep -rn "\.internal\|fly\.dev\|flycast" --include="*.ts" src/ | head
```

### 2b — The compose file, for the services that do exist

Five services plus the embeddings stanza, in `academy-infra`. Copy each Dockerfile **verbatim** — do not modernise a 174-byte tutor image into a multi-stage build. Lift and shift.

```bash
cd /path/to/academy-infra
git switch -c feat/aws-lift-and-shift origin/main
mkdir -p docker/{api,frontend,tutor,litellm}
cp ../academy-api/Dockerfile docker/api/Dockerfile
cp ../academy-frontend/Dockerfile docker/frontend/Dockerfile
cp ../academy-tutor/Dockerfile docker/tutor/Dockerfile
cp deploy/litellm/Dockerfile docker/litellm/Dockerfile
git status --short
```

```yaml
# docker/compose.aws.yml — lift and shift, no behaviour change
# website: deliberately absent. Out of scope, risk R-10. Its own packet.
services:
  api:
    image: ${ECR}/academy-api:${TAG}
    restart: unless-stopped
    env_file: [ /opt/academy/env/api.env ]
    ports: [ "8000:8000" ]
    healthcheck:
      test: ["CMD-SHELL", "curl -fsS http://localhost:8000/health || exit 1"]
      interval: 15s
      timeout: 5s
      retries: 3
      start_period: 40s

  frontend:
    image: ${ECR}/academy-frontend:${TAG}
    restart: unless-stopped
    env_file: [ /opt/academy/env/frontend.env ]
    ports: [ "3000:3000" ]

  tutor:
    image: ${ECR}/academy-tutor:${TAG}
    restart: unless-stopped
    env_file: [ /opt/academy/env/tutor.env ]
    ports: [ "8001:8001" ]

  litellm:
    image: ${ECR}/academy-litellm:${TAG}
    restart: unless-stopped
    env_file: [ /opt/academy/env/litellm.env ]
    ports: [ "4000:4000" ]

  # embeddings — fill from 2a. Two variants, pick one:
  #
  #   (i)  upstream image, volume is a cache:
  # embeddings:
  #   image: <image>:<tag>
  #   restart: unless-stopped
  #   volumes: [ "embedding-cache:/data" ]
  #   ports: [ "8002:8002" ]
  #
  #   (ii) upstream image, volume is the only copy of the index:
  #        STOP. That is a data migration, not a compose stanza.

volumes:
  embedding-cache:
```

**Do not commit a `.env`.** Secrets are referenced by name and written from SSM at boot (Step 4).

**Expect from the 29 October RAM measurement:** api ~200 MB, frontend ~150 MB, tutor ~500 MB, litellm ~300 MB, embeddings 0.5–1 GB → **about 2 GB**, inside 8 GB with room for the OS, Docker, and a second copy of one container during a deploy.

**Commit and push this step** — it writes files:

```bash
git add docker/ && git commit -m "feat(aws): four service Dockerfiles verbatim, compose for lift and shift, website out of scope" && git push -u origin feat/aws-lift-and-shift
```

---

### 2c — RESULT: embeddings is **Ollama**, and it is on the request path

Resolved from source on 30 October. The guess in v1.1 was half right and half wrong, and the half that was wrong matters.

| Fact | Answer |
|---|---|
| Model | **`nomic-embed-text`**, 768-dim |
| Runtime | **Ollama**, HTTP **`/api/embeddings`** on port **11434** |
| On the request path | **Yes** — `academy-tutor/src/api/tutor.controller.ts:128` embeds the learner's query *before* vector and keyword retrieval |
| The 5 GB volume | **Ollama's model cache**, rebuildable with `ollama pull nomic-embed-text`. The retrieval index is in **Supabase pgvector**, so the volume is not the only copy |
| Host switch | **`OLLAMA_HOST`** only. No `.internal`, no `.fly.dev` anywhere in the tutor source |

**v1.1 assumed a text-embeddings-inference server on 8002. It is Ollama on 11434.** Those are different images, different ports and different health semantics. This is why the step said resolve from source rather than from the inventory.

**This is a cutover blocker, not an optional extra.** The embeddings stanza is therefore *required* before Step 9, and the tutor will not answer without it — it will render a page and return nothing, which is the worst failure mode available during a demo because it looks like a slow answer rather than a broken one.

Final stanza, replacing the placeholder:

```yaml
  embeddings:
    image: ollama/ollama:0.5.7        # pin the tag; never :latest in production
    restart: unless-stopped
    volumes: [ "embedding-cache:/root/.ollama" ]
    ports: [ "11434:11434" ]
    healthcheck:
      test: ["CMD-SHELL", "ollama list | grep -q nomic-embed-text || exit 1"]
      interval: 20s
      timeout: 5s
      retries: 3
      start_period: 60s
```

And a one-shot model pull, because a cached volume is only warm if the volume survived:

```yaml
  embeddings-init:
    image: ollama/ollama:0.5.7
    depends_on: [ embeddings ]
    environment: { OLLAMA_HOST: "http://embeddings:11434" }
    entrypoint: ["/bin/sh", "-c", "ollama pull nomic-embed-text"]
    restart: "no"
```

### The two environment values that must not be copied from Fly

**`OLLAMA_HOST` in `tutor.env` must be `http://embeddings:11434`** — the compose service name, resolved on the compose network. A Fly hostname there resolves nowhere on EC2.

**`NOMIC_API_KEY` must be unset in production.** The code supports `nomic-embed-text-v1.5` through Nomic's hosted API when that key is present, and the Master KB records `api.nomic.ai` as globally unreachable from this account. A key inherited from a local `.env` would make the tutor prefer a host it cannot reach — which fails *only at query time*, after login, after the page renders. Leave it out of `tutor.env` deliberately, and say so in a comment.

### The risk this creates, and the check that closes it

**Vectors already stored in pgvector were produced by a specific model build.** If the AWS Ollama serves a different embedding model — a different tag, a re-quantised build, a bumped default — every query embeds into a different space, and retrieval returns *plausible nonsense* rather than an error. Nothing crashes. The tutor answers badly.

**Recorded as risk R-11, and it is the subtlest failure in the whole migration.**

The check runs after Step 5, before the cutover:

```bash
# the dimension must match what pgvector was built with
curl -s http://localhost:11434/api/embeddings \
  -d '{"model":"nomic-embed-text","prompt":"test"}' | jq '.embedding | length'
# expect 768

# and the retrieval must return what it returns on Fly today:
# take three real learner queries, run them through the tutor on BOTH stacks,
# and compare the cited lesson IDs. Same three lessons, or the model is not the same.
```

**If the dimension differs, stop.** A 768-versus-1024 mismatch is a full re-embedding of the corpus, which is a different project and needs its own decision.

---

## Step 3 — ECR, OIDC, and one workflow per repository

**Blocked on credentials as of 30 October** — no AWS CLI, no account. The design below is corrected and ready; the commands run the moment credentials exist.

### What v1.2 got wrong, and the better design it forced

v1.2 had a single workflow in `academy-infra` that checked out the *other* repositories. That needs a `REPO_READ_TOKEN` with read access to three private repositories — a long-lived credential, stored as a secret, doing cross-organization reads. It also would not have worked: the default `GITHUB_TOKEN` is scoped to the repository the workflow runs in.

**Run the build where the source is.** One workflow per repository, each authenticating to AWS with GitHub's OIDC token and pushing one image. No PAT. No cross-repo read. No shared secret at all.

| Repository | Workflow | Image |
|---|---|---|
| `$ORG/academy-api` | `.github/workflows/publish.yml` | `academy-api` |
| `$ORG/academy-frontend` | same file | `academy-frontend` |
| `$ORG/academy-tutor` | same file | `academy-tutor` |
| `$VAULT_ORG/…` — **no** | — | — |
| `academy-infra` (litellm only) | `.github/workflows/publish-litellm.yml` | `academy-litellm` |
| — | none | embeddings runs `ollama/ollama:0.5.7` from Docker Hub |

### 3a — OIDC trust, so no AWS keys are ever stored

One provider, one role, trusted per repository. This is the only step where a long-lived credential would otherwise exist, and it doesn't have to.

```bash
ACCOUNT=$(aws sts get-caller-identity --query Account --output text)

aws iam create-open-id-connect-provider \
  --url https://token.actions.githubusercontent.com \
  --client-id-list sts.amazonaws.com \
  --thumbprint-list 6938fd4d98bab03faadb97b34396831e3780aea1 \
  --region ap-south-1 2>/dev/null || echo "provider exists"

cat > /tmp/trust.json <<JSON
{ "Version": "2012-10-17", "Statement": [ {
  "Effect": "Allow",
  "Principal": { "Federated": "arn:aws:iam::${ACCOUNT}:oidc-provider/token.actions.githubusercontent.com" },
  "Action": "sts:AssumeRoleWithWebIdentity",
  "Condition": {
    "StringEquals": { "token.actions.githubusercontent.com:aud": "sts.amazonaws.com" },
    "StringLike": { "token.actions.githubusercontent.com:sub":
      "repo:${ORG}/academy-*:ref:refs/heads/main" }
  } } ] }
JSON

aws iam create-role --role-name academy-image-push \
  --assume-role-policy-document file:///tmp/trust.json

aws iam put-role-policy --role-name academy-image-push \
  --policy-name ecr-push --policy-document "{\"Version\":\"2012-10-17\",\"Statement\":[{
    \"Effect\":\"Allow\",
    \"Action\":[\"ecr:GetAuthorizationToken\",\"ecr:BatchCheckLayerAvailability\",
                \"ecr:InitiateLayerUpload\",\"ecr:UploadLayerPart\",
                \"ecr:CompleteLayerUpload\",\"ecr:PutImage\"],
    \"Resource\":\"*\"}]}"
```

The `sub` condition allows **only** `main` on `quintt-ai/academy-*`. A pull request from a fork cannot assume it. Say that out loud when you review the policy: a wildcard there is the difference between a build and a supply chain.

### 3b — Repositories and lifecycle

```bash
command -v aws >/dev/null || { echo "STOP: no aws CLI"; exit 1; }
aws sts get-caller-identity >/dev/null 2>&1 || { echo "STOP: no credentials"; exit 1; }

for s in api frontend tutor litellm; do
  if ! aws ecr describe-repositories --repository-names "academy-$s" --region ap-south-1 >/dev/null 2>&1; then
    aws ecr create-repository --repository-name "academy-$s" \
      --image-scanning-configuration scanOnPush=true --region ap-south-1 \
      && echo "academy-$s created" || { echo "FAILED: academy-$s"; exit 1; }
  else
    echo "academy-$s exists"
  fi
done
```

Note the shape: `describe` first, then create, and **`exit 1` on failure**. v1.2 wrote `create ... || echo "exists"`, which turns *every* failure — no CLI, no credentials, wrong region, missing permission — into the word `exists`. Four silent successes that never happened.

```bash
cat > /tmp/lifecycle.json <<'JSON'
{ "rules": [ { "rulePriority": 1, "description": "keep last 10",
  "selection": { "tagStatus": "tagged", "tagPrefixList": ["sha-"], "countType": "imageCountMoreThan", "countNumber": 10 },
  "action": { "type": "expire" } } ] }
JSON
for s in api frontend tutor litellm; do
  aws ecr put-lifecycle-policy --repository-name "academy-$s" \
    --lifecycle-policy-text file:///tmp/lifecycle.json --region ap-south-1 >/dev/null \
    && echo "$s policy ok" || { echo "FAILED: $s"; exit 1; }
done
```

### 3c — The workflow, identical in each service repository

Committed with **`workflow_dispatch` only**. Push-triggered builds are switched on in 3f, after one manual run proves the role works. A push trigger added before the role exists means every commit to `main` produces a red build, and a permanently red pipeline is a pipeline nobody reads.

```yaml
# .github/workflows/publish.yml
name: publish
on:
  workflow_dispatch:            # 3f adds:  push: { branches: [main] }
jobs:
  image:
    runs-on: ubuntu-latest
    permissions: { id-token: write, contents: read }
    steps:
      - uses: actions/checkout@v4
      - uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: arn:aws:iam::<ACCOUNT_ID>:role/academy-image-push
          aws-region: ap-south-1
      - id: ecr
        uses: aws-actions/amazon-ecr-login@v2
      - run: |
          IMG="${{ steps.ecr.outputs.registry }}/academy-${GITHUB_REPOSITORY##*/}:sha-${GITHUB_SHA::7}"
          IMG="${IMG/academy-academy-/academy-}"
          docker build -t "$IMG" .
          docker push "$IMG"
          echo "pushed $IMG"
```

That name mangling is ugly, so write it plainly instead — one literal per repository:

```yaml
      - run: |
          IMG="${{ steps.ecr.outputs.registry }}/academy-api:sha-${GITHUB_SHA::7}"
          docker build -t "$IMG" . && docker push "$IMG"
```

`academy-infra` gets its own, and the only difference is the context:

```yaml
# academy-infra/.github/workflows/publish-litellm.yml   (same job, these lines differ)
      - run: |
          IMG="${{ steps.ecr.outputs.registry }}/academy-litellm:sha-${GITHUB_SHA::7}"
          docker build -t "$IMG" deploy/litellm/     # context is the directory
          docker push "$IMG"
```

**A note on the base image, recorded rather than fixed.** `deploy/litellm/Dockerfile` starts `FROM ghcr.io/berriai/litellm:main-stable` — a floating tag that moves. So the same commit can build a different image next week, and a rollback to `sha-<7>` is only faithful while that image still exists in ECR (which the lifecycle policy guarantees for ten builds). Pinning by digest is the correct fix and it is **not** this migration: lift-and-shift means not changing base images while moving hosts. Record the digest at build time so the gap is visible:

```bash
docker buildx imagetools inspect ghcr.io/berriai/litellm:main-stable | head -5   # record it
```

### 3d — RESULT: four workflows committed, 30 October

| Repository | Branch | Commit |
|---|---|---|
| `quintt-ai/academy-api` | `feat/aws-image-publish` | `9297a01` |
| `quintt-ai/academy-frontend` | `feat/aws-image-publish` | `0bab4df` |
| `quintt-ai/academy-tutor` | `feat/aws-image-publish` | `0bd2c33` |
| `quintt-ai/academy-infra` | `feat/aws-image-publish` | `ab43fdf` |

Every diff is `.github/workflows/` only — 19 lines in each service, 20 in infra. No source file, no Dockerfile, no `fly.toml`. `<ACCOUNT_ID>` remains a literal placeholder, which is correct: an account id that nobody has verified is a guess, and a guessed ARN fails in a way that reads like a permissions bug.

### 3d.1 — Merge the four branches to `main` now

They are dispatch-only, so merging cannot trigger anything. `main` is supposed to hold the newest true state in every repository, and a workflow that exists on a branch is a workflow that does not exist.

```bash
for d in /path/to/academy-api /path/to/academy-frontend /path/to/academy-tutor /path/to/academy-infra; do
  cd "$d"
  gh pr create --base main --head feat/aws-image-publish \
    --title "feat(ci): publish image to ECR via GitHub OIDC, manual dispatch only" \
    --body "Image build for the AWS migration. Manual dispatch only — no push trigger, no deploy job. The IAM role and ECR repositories do not exist yet; this activates once they do."
  gh pr merge feat/aws-image-publish --merge
done
```

Do **not** merge to `main` in a repository whose CI is currently red for an unrelated reason — that puts this change's provenance behind someone else's failure. Merge, then check.

### 3e — First run, by hand

Trigger one workflow from the Actions tab (`workflow_dispatch`), then verify from outside:

```bash
aws ecr describe-images --repository-name academy-api --region ap-south-1 \
  --query 'sort_by(imageDetails,&imagePushedAt)[-1].imageTags' --output text
```

**Expect `sha-<7>`.** If the run fails at `configure-aws-credentials`, the `sub` claim does not match — read the error, it prints the claim it received and the pattern it wanted. Do not "fix" it by widening the pattern to `repo:${ORG}/*`; find the mismatch.

### 3f — Enable push triggers, once, after 3e is green

Uncomment `push: { branches: [main] }` in all four workflows and commit. From then on `main` produces an image per merge, and **never deploys anything** — deploy is Step 7, deliberately manual, so a cutover is never triggered by a push.

**Expect:** four repositories, four workflows, four `sha-` images. `~$1/month`.

**Commit and push this step in each repository it touches:**

```bash
# in each of academy-api, academy-frontend, academy-tutor, academy-infra
git switch -c feat/aws-image-publish origin/main
git add .github/workflows/
git commit -m "feat(ci): publish image to ECR via GitHub OIDC, manual dispatch only"
git push -u origin feat/aws-image-publish
```

**This is the one step that writes outside `academy-infra`.** It adds a workflow file to three application repositories and touches no source. If that is not acceptable, the alternative is the `REPO_READ_TOKEN` that v1.2 assumed — a long-lived credential with read access to three private repositories. Say which, and record it.

---

## Step 3g — The environment matrix. No AWS required, and it de-risks Step 5.

**Added in v1.4 because the migration is now waiting on credentials, and this is the most likely thing to break Step 5.** The failure that kills a lift-and-shift is not the ALB — it is one missing environment variable, discovered after the containers are up, producing a stack that deploys cleanly and cannot reach its own database.

Today the values live in three places: `fly.toml` `[env]` blocks in four repositories, Fly secrets (names only, and **the CLI is unauthenticated**), and defaults inside the code. Two of those three are readable right now.

**This step writes names and shapes. It writes no secret.** A file in this repository containing a real credential is a credential in git history forever.

### 3g.1 — What each service declares

```bash
for d in /path/to/academy-api /path/to/academy-frontend /path/to/academy-tutor; do
  echo "=== $(basename "$d") ==="
  sed -n '/\[env\]/,/^\[/p' "$d/fly.toml" 2>/dev/null | head -30
done

echo "=== litellm ==="
sed -n '/\[env\]/,/^\[/p' /path/to/academy-infra/deploy/litellm/fly.toml 2>/dev/null | head -30
```

`[env]` holds only the **non-secret** values. The secrets are referenced but never printed, so the second half has to come from the code:

```bash
for d in /path/to/academy-api /path/to/academy-tutor; do
  echo "=== $(basename "$d") — environment reads ==="
  grep -rhoE "(os\.environ(ent)?\.get|os\.getenv|process\.env)\s*\(?\s*[\"'\''][A-Z][A-Z0-9_]+[\"'\'']" \
    --include="*.py" --include="*.ts" "$d" 2>/dev/null \
    | grep -oE "[A-Z][A-Z0-9_]{3,}" | sort -u | head -40
done
```

**Expect to find, and this list is a checklist rather than a claim** — anything on it that the code does not actually read is itself a finding:

| Service | Almost certainly needs | Note |
|---|---|---|
| api | `DATABASE_URL`, `SUPABASE_URL`, one of the Supabase keys, `PORT=3000`, CORS origin | `PORT` is already `ENV PORT=3000` in the Dockerfile |
| frontend | the public API base URL, `PORT=3000` | if this is baked at build time rather than runtime, **say so** — it changes the build arg, not the env file |
| tutor | `DATABASE_URL`, **`OLLAMA_HOST=http://embeddings:11434`**, the LiteLLM base URL | **`NOMIC_API_KEY` must be absent** (N-91) |
| litellm | `BEDROCK_MANTLE_API_KEY`, `LITELLM_MASTER_KEY` | both already `os.environ/` references (N-88) |
| embeddings | none | Ollama reads nothing we set except the model name |

### 3g.2 — The three files to write

In `academy-infra`, none of which contains a value:

```bash
mkdir -p deploy/env
```

`deploy/env/ssm-parameters.txt` — the authoritative list of parameter names, one per line, with the service and whether it is `SecureString`:

```
# name=<path>  service=<svc>  type=SecureString|String  source=<where it comes from>
/academy/prod/api/DATABASE_URL            service=api  type=SecureString  source=supabase
/academy/prod/api/SUPABASE_URL            service=api  type=String        source=supabase
/academy/prod/api/SUPABASE_KEY            service=api  type=SecureString  source=supabase
/academy/prod/...                          # extend from 3g.1, do not invent
```

`deploy/env/README.md` — how the instance turns those into `/opt/academy/env/*.env` at boot, and the rule that matters: **SSM is the source of truth, `/opt/academy/env/` is a cache, and the cache is rebuilt on boot.** A hand-edited `.env` on the instance is a value that vanishes at the next replacement.

`deploy/env/CHECK.md` — the pre-flight comparison, written down so Step 5 has something to compare against:

```
fly.toml [env] keys        →  ssm-parameters.txt            (must be a superset)
code env reads             →  ssm-parameters.txt            (must be a superset)
fly secrets list (names)   →  ssm-parameters.txt            (must be a SUPERSET — R-14)
```

### 3g.3 — The gap this exposes

The third comparison cannot be closed yet: `fly secrets list` needs a token. So there is a class of variable that exists in production, is read by the code, and appears **neither** in `fly.toml` nor in any file we can read — because it was set directly as a Fly secret and nothing recorded it.

**Recorded as R-14.** The mitigation is ordering, not cleverness: **`fly secrets list -a <app>` (names only) must run before Step 5**, and its output must be a subset of `ssm-parameters.txt`. Without a token, Step 5 is guesswork dressed as a deployment.

```bash
for a in academy-api academy-frontend academy-tutor academy-litellm; do
  echo "=== $a ==="
  fly secrets list -a "$a"
done
```

**That is the command the whole migration is now waiting on**, and it is the same token that unblocks the machine census and the embeddings image identity. One `fly auth login` closes R-14, N-87 and the 29 October inventory in a single step.

**Commit and push this step** — it writes files, none of them secret:

```bash
git add deploy/env/ && git commit -m "feat(env): parameter name matrix from fly.toml and code, no values" && git push
```

---

### 3g — RESULT, 30 October: the matrix is 56 parameters, and none of them are free

Commit `60ed420`. Three files, no values, secret scan clean.

**The finding that reframes the rest of the migration: there are no `[env]` blocks in any of the four `fly.toml` files.** Every value this product runs on is a **Fly secret**. The only build-time declaration anywhere is four `VITE_*` names in the frontend's `[build.args]`.

That means the packet's Step 4 premise — "pull the SSM parameters into `/opt/academy/env/`" — skipped a question: **where do the values come from?**

**They do not come from Fly.** Fly will not return a secret's value. `fly secrets list` gives you a name and a digest, not a credential. So `fly secrets list` closes the question *what exists* and does not touch *what it is*.

**Every one of the 56 parameters must be re-sourced from the system that owns it.** That is a different and larger job than this packet assumed, and it is on the critical path — a stack with 56 unset variables is not a stack.

| Source | What it means | Rough count |
|---|---|---|
| **Supabase dashboard** | URL, anon key, service key, DB connection string. All regenerable by someone with project access | ~6 |
| **AWS** | KMS key ARNs, Bedrock region. Regenerable by someone with the account | ~4 |
| **Newly generated** | `LITELLM_MASTER_KEY`, `KMS_PRIVATE_KEY_ARN`'s key material, `RELEASE_*` identifiers | ~10 |
| **Literal / policy** | `PORT`, `LOG_PRETTY`, `DB_POOL_MAX`, `API_VM_CLASS`, pool and timeout settings | ~20 |
| **Unknown provenance** | 15 listed below — nobody knows where the current value came from, which is exactly the problem | 15 |

**The 15 with no recorded source:** `KMS_PRIVATE_KEY_ARN`, `KMS_PUBLIC_KEY_ARN`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `REDIS_URL`, `RELEASE_VERSION`, `RELEASE_SHA`, `FRONTEND_RELEASE_VERSION`, `FRONTEND_RELEASE_SHA`, `API_VM_CLASS`, frontend runtime `SUPABASE_URL` and `SUPABASE_ANON_KEY`, frontend build-time `VITE_ORG_MOCK_ENABLED`, and litellm `BEDROCK_MANTLE_API_KEY` and `LITELLM_MASTER_KEY` — the last two named in `config.yaml`, values unverified.

**`REDIS_URL` — corrected 30 Oct. It is not a risk.** Resolved from source: the client is an *optional* `ioredis` connection with an **in-memory fallback**, and there is no Redis service declared anywhere in infra. So the Fly deployment was almost certainly running the fallback, and the AWS stack does exactly the same thing by leaving the variable unset. **On one instance that is correct.** It becomes wrong the day a second instance exists, because the fallback is per-process and the two would stop sharing state — noted in the roadmap rather than solved here.

**Elevated to R-14, severity critical.** Not "a few variables may be missing" — *fifty-six parameters, fifteen of unknown provenance, and no free way to read any of them back.*

---

## Step 3h — Two workflow defects that would have shipped a broken frontend

Found by the matrix, fixed here, and both are worse than the env gap because they fail **silently and at first paint**.

### 3h.1 — The frontend is built with no `VITE_*` values

`academy-frontend/fly.toml` declares four `VITE_*` names in `[build.args]`. The publish workflow added in 3c runs `docker build -t "$IMG" .` with **no build args at all**.

`VITE_*` variables are inlined at **build time**, not read at runtime. So the image the current workflow produces has its API and Supabase endpoints baked in as `undefined`. It starts. It serves HTML. It passes a health check on `/`. And every request from the browser goes nowhere.

**This is the failure mode that looks like a successful deployment**, which is why it is being fixed before Step 4 rather than diagnosed during Step 6.

```yaml
# academy-frontend/.github/workflows/publish.yml  — the build step only
      - run: |
          IMG="${{ steps.ecr.outputs.registry }}/academy-frontend:sha-${GITHUB_SHA::7}"
          docker build             --build-arg VITE_SUPABASE_URL="${{ vars.VITE_SUPABASE_URL }}"             --build-arg VITE_SUPABASE_ANON_KEY="${{ secrets.VITE_SUPABASE_ANON_KEY }}"             --build-arg VITE_API_URL="${{ vars.VITE_API_URL }}"             --build-arg VITE_ORG_MOCK_ENABLED=false             -t "$IMG" .
          docker push "$IMG"
```

**Mirror `[build.args]` exactly — those four names and no others.** Read the file rather than trusting this list:

```bash
cd /path/to/academy-frontend
sed -n '/\[build.args\]/,/^\[/p' fly.toml
grep -rn "VITE_" Dockerfile .dockerignore 2>/dev/null | head
ls -la .env.production 2>/dev/null || echo "no .env.production — the Dockerfile comment references one that does not exist"
```

The executor found that `.env.production` is referenced in a Dockerfile comment but absent. **If the build depends on that file, the build fails loudly and that is fine. If it silently continues, the bundle is wrong and that is not.** Confirm which by building once locally and grepping the output for the API hostname:

```bash
docker build -t fe-test . &&   docker run --rm --entrypoint sh fe-test -c 'grep -ro "https://[a-z0-9.-]*quint[a-z0-9.-]*" /usr/share/nginx/html 2>/dev/null | head'   || docker run --rm --entrypoint sh fe-test -c 'grep -rl "supabase" . | head'
```

**Expect a real hostname.** `undefined`, an empty string, or `localhost` is the defect, and a green build does not mean the bundle is right.

### 3h.2 — The API health endpoint will report `unknown` for its own version

`GIT_SHA` is read by the API and is not passed at build. On Fly it was injected by the platform. On AWS nothing injects it, so `/health` reports `unknown` — which means the one field you would use to answer *"is the thing serving traffic the thing I just built"* is blank.

```yaml
# academy-api/.github/workflows/publish.yml  — the build step only
      - run: |
          IMG="${{ steps.ecr.outputs.registry }}/academy-api:sha-${GITHUB_SHA::7}"
          docker build --build-arg GIT_SHA="${GITHUB_SHA::7}" -t "$IMG" .
          docker push "$IMG"
```

**`FLY_REGION` is the other platform variable, and it has no AWS equivalent.** The code falls back to `unknown`, which is acceptable — but decide it rather than inherit it: either stop reading it, or set it to `ap-south-1` in `api.env` so a log line that says where the process is running stays true.

**Commit and push both workflow fixes:**

```bash
# in academy-frontend, then academy-api
git switch -c fix/publish-build-args origin/main
git add .github/workflows/publish.yml
git commit -m "fix(ci): pass build-time args — VITE_* are inlined at build, GIT_SHA feeds /health"
git push -u origin fix/publish-build-args
```

---

### 3h — RESULT, 30 October: the defect is real, and the proof is the bundle

| Repository | Branch | Commit |
|---|---|---|
| `academy-frontend` | `fix/publish-build-args` | `dc56de8` (not merged) |
| `academy-api` | `feat/aws-image-publish` | `fd51131` (PR #13 still open) |

**Two of my assumptions were wrong, and the executor read the file instead of the packet.**

`[build.args]` actually declares **`VITE_API_URL`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, `VITE_TUTOR_ENABLED`**. There is no `VITE_ORG_MOCK_ENABLED` in it — that one is code-read and defaults off. My four-name list was invented from a grep, not from the file. The correct list is now in the workflow.

The bundle path was also wrong: this image runs `node:22-slim`, not nginx, so the bundle lives at **`/app/dist/client`**, not `/usr/share/nginx/html`. The grep returned nothing and would have read as "bundle clean" if the executor had not known better. *That is the same silent-empty-output class as the zsh glob — an instrument that returns nothing looks like a pass.*

### The proof

Built with no args — the defect, confirmed:

```
https://checkout.razorpay.com   https://fonts.googleapis.com   https://github.com   https://react.dev
```

**No API host. No Supabase host.** Plus literal `undefined`, `localhost`, and the un-substituted string `VITE_SUPABASE_URL` in the bundle. The build succeeds, the image runs, and the product is inert.

Built with the four args — fixed:

```
https://dqveqtiypwbgvwromfhd.supabase.co       ← real Supabase project
https://quintt-academy-academy-api.fly.dev     ← real, and WRONG for AWS
```

### And here is the thing that matters more than the fix

**The correctly-built bundle contains `https://quintt-academy-academy-api.fly.dev`** — the Fly-era hostname, because that is what sits in `[build.args]` today. The workflow now reads `vars.VITE_API_URL`, so the AWS value is whatever someone sets in repository variables.

**`VITE_API_URL` is baked into the image at build time and cannot be changed at runtime.** So the frontend build depends on a value that does not exist until the domain decision is made.

**R-8 — `learn.quintt.co.in` versus `learn.quintt.co.in` — is no longer a cutover-day question. It blocks the frontend build.** That is a circular dependency, and it is the first genuine one in this migration:

```
domain decision (R-8)
    → VITE_API_URL
    → frontend image
    → Step 6 target groups
    → Step 9 cutover
```

**The resolution that breaks the circle:** bake the **final domain**, never the ALB DNS name. `https://learn.quintt.co.in` is a value that exists today — it is a name we can write down before anything is provisioned. The ALB's own DNS name is generated by AWS, changes if the load balancer is recreated, and must never appear inside a built artefact.

**So the build waits on one word from the Founder, not on AWS.**

### The routing question in Step 6 is now answered

Because `VITE_API_URL` is a single absolute URL, the frontend calls the API **from the browser, cross-origin**. That is outcome 3 from the Step 6 table:

- **two target groups**, frontend on 3000 and api on 8000
- **a path rule is not needed** if the API gets its own hostname
- **but a second certificate and a second Wix CNAME are needed** for `api.learn.quintt.co.in`
- and **API CORS must allow the frontend origin** — which is a runtime `api.env` value, not a build value

The cheaper alternative, and it is worth one line of consideration: set `VITE_API_URL` to **`https://learn.quintt.co.in`** (the same origin), add the `/api/*` path rule from Step 6, and the browser calls its own origin — **no second certificate, no second CNAME, and CORS stops being a class of bug.** That is the option to prefer unless the API is separately addressable for a reason.

---

## Step 3i — The API workflow is not on `main`, and that is a decision, not an accident

`academy-api` PR #13 was left open: `main` CI is already red from PR #8, and the PR's `build-and-test` failed on database state (`student_signals` missing, duplicate `users_email_key`) — unrelated to the workflow being added.

**Status 30 Oct: not attempted.** No AWS CLI on the executing machine, so nothing ran — correctly. The image `academy-api:sha-<HEAD>` must be built and pushed by the Founder once credentials exist. PR #13 stays open at `fd51131`.

Three options, and only one of them is free:

| Option | Cost | Consequence |
|---|---|---|
| **Admin-merge PR #13** | none | the publish workflow lands on `main` today; the red `build-and-test` stays red |
| **Fix api CI first** | hours to days | the right fix, and it is already a packet — `BUILD-CI-005` |
| **Build the API image by hand** | ten minutes | the migration proceeds without a pipeline for one service |

**Take the third now and the second later.** The migration does not need a CI pipeline for the API; it needs an image. A hand-built, hand-pushed image is identical bytes.

```bash
cd /path/to/academy-api
git switch main && git pull --ff-only
aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin "$ECR"
IMG="$ECR/academy-api:sha-$(git rev-parse --short HEAD)"
docker build --build-arg GIT_SHA="$(git rev-parse --short HEAD)" -t "$IMG" .
docker push "$IMG"
echo "$IMG"     # record this exact string; Step 7 deploys it
```

**Do not admin-merge a PR whose checks failed to make a pipeline look complete.** `academy-api` CI being red is a real defect that predates this migration, it is tracked, and papering over it during a deadline is how a red pipeline becomes normal.

**Recorded as N-99, pointing at `BUILD-CI-005`.**

---

## Step 3j — Clearing the 22 `BLOCKED` parameters. This is the migration now.

**Counts, 30 October:** 61 parameters total — **39 `PENDING`, 22 `BLOCKED`, 0 `SET`.** Nothing has been sourced yet, and the instance cannot usefully exist until most of them have.

This step is not engineering. It is a list of places to go and things to generate, and it is the only thing standing between the project and a stack that runs.

### The rule that makes this finishable

**Every `BLOCKED` parameter is either regenerable or refused.** There is no third state. A credential whose value nobody knows is not lost if the system that issued it will issue another one; it is only lost if the only copy existed inside Fly, and nothing here suggests that.

| Group | Count | Method | Who |
|---|---|---|---|
| Supabase project values | ~4 | dashboard → Settings → API; DB connection string from Settings → Database | Founder |
| AWS values (KMS ARNs, Bedrock region) | ~4 | `aws kms list-aliases` / `describe-key`; region is `ap-south-1` | Founder, **needs credentials** |
| Newly generated | ~10 | `openssl rand -hex 32`; LiteLLM master key; release identifiers from git | Engineering |
| Literal / policy | ~20 | decided, not discovered — pool sizes, timeouts, flags | Engineering |
| **Refused** | ~7 | see below — features that **must not** run against a demo tenant | Founder |

### The seven that are refused rather than sourced

`RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`, `TROPHY_API_KEY`, `CERTIFICATE_BUCKET_URL`, `FOUNDER_ALERT_WEBHOOK_URL`, `LITELLM_API_KEY`.

**Read that list again.** It is payments, trophies, certificates and alerting. Of these:

- **Razorpay must be absent.** A payment gateway wired into a demo tenant with 2-free-lesson gating is a way to charge a college by accident. Absent is the control.
- **`TROPHY_API_KEY` and `CERTIFICATE_BUCKET_URL`** are the certificate path — B5 in Track B. Not running at cutover.
- **`FOUNDER_ALERT_WEBHOOK_URL` must exist**, because Step 8's alerting depends on somebody being told. If it is blocked, use the SNS topic from Step 8 and delete this parameter.
- **`LITELLM_API_KEY`** is the key the *tutor* presents to litellm. If it does not exist, one is generated and set in both places.

**Refusing a parameter is a decision that must be recorded**, not an omission. `status=REFUSED` with a date and a reason. A blank cell in a provenance table is how a refusal becomes a surprise.

### What to do with the table now

```bash
cd /path/to/academy-infra
grep -c "status=BLOCKED" deploy/env/provenance.md
grep "status=BLOCKED" deploy/env/provenance.md | sed 's/.*\/academy/academy/' | cut -d' ' -f1
```

Then, per row: set `method`, set `owner`, move to `PENDING` or `REFUSED`. **Do not set a value in this file.** Values go into SSM in Step 4.

**The cutover rule, restated because it will be tested:** a parameter that is `BLOCKED` or `PENDING` on the morning of the cutover is a parameter that will be missing at 6pm. There is no import step that rescues it.

---

### 3j — RESULT, 30 October: the table is clear, and one row is now the sharpest blocker in the programme

Commit `573a868`.

| Status | Count |
|---|---|
| `PENDING` | **49** |
| `REFUSED` | **7** |
| `BLOCKED` | **5** |
| `SET` | 0 |

By method: 10 `supabase-dashboard`, 2 `aws-console`, 9 `git rev-parse`/`openssl rand`, 28 `decided-not-discovered`.

**Six rows were promoted out of `BLOCKED` by reading the code**, which is the right way to resolve them:

| Parameter | Real source |
|---|---|
| `KMS_PRIVATE_KEY_ARN`, `KMS_PUBLIC_KEY_ARN` | `academy-api/src/services/KmsService.ts` → AWS KMS console |
| `RELEASE_VERSION`, `RELEASE_SHA`, `FRONTEND_RELEASE_*` | `academy-api/src/routes/admin/capacity.ts` → git |
| frontend runtime `SUPABASE_URL`, `SUPABASE_ANON_KEY` | same Supabase project as the build-time values |
| `LITELLM_MASTER_KEY` | `deploy/litellm/config.yaml` → generated |
| `VITE_ORG_MOCK_ENABLED` | `academy-frontend/src/lib/orgs/mock.ts` → code default `false` |

### The five that remain, and what each one actually is

| Parameter | Verdict | Why |
|---|---|---|
| `REDIS_URL` | **drop it** | optional client, in-memory fallback, no Redis service in infra. Correct on one instance |
| `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` | **omit for the demo** | observability, not learner-facing. CloudWatch covers Step 8. Revisit when Langfuse is worth paying for |
| `API_VM_CLASS` | **decide it: `t4g.large`** | it is a *policy* value that describes the box it is running on. `decided-not-discovered`, not blocked |
| **`BEDROCK_MANTLE_API_KEY`** | **STOP — this is the one** | see below |

### `BEDROCK_MANTLE_API_KEY` is the sharpest blocker in the programme

Read what it is. `deploy/litellm/config.yaml` routes every inference call through **Bedrock Mantle**, and this is the credential that authenticates it. It appears in `config.yaml` as `os.environ/BEDROCK_MANTLE_API_KEY`, it has no recorded provenance, and there is no dashboard note, no runbook and no second reference anywhere.

**Without it the migration succeeds and the product does not work.** Every container comes up, every health check passes, the frontend loads, a learner logs in, opens a lesson — and the tutor has no model to call. That is not a degraded experience. It is a demo where the product's central feature does not respond.

**It is not in the same class as the other four.** Those are omissions with a safe default. This one is the difference between a working product and a very convincing empty shell.

**Three ways it resolves, in order of preference:**

1. **AWS console, if the key is an AWS-issued credential.** It is named for a Bedrock endpoint, so there is a reasonable chance it can be **re-issued** from the account rather than recovered. Requires credentials — the same wall as everything else.
2. **`fly secrets` cannot help.** Fly returns names and digests, never values. Even with a token, this one cannot be read back.
3. **Regenerate against the live service.** GLM/Nova inference is reachable through a Bedrock-compatible endpoint; a new key is a configuration change, not a code change — `config.yaml` reads the environment.

**Escalated to R-17, and it must be settled before Step 5, not before Step 9.** Step 5's proof is "the tutor returns an answer with citations" — which cannot pass without this key. So the check belongs in Step 5 with a named stop, which is where it now is.

### What this changes about the plan

**Track A is now blocked on the Founder for four things, and only one of them is a task:**

| Blocker | Type | Cost |
|---|---|---|
| canonical domain (`learn.quintt.co.in` vs `learn.quintt.co.in`) | **decision** | one word |
| AWS CLI + credentials | task | an hour |
| `fly auth login` | task | a minute |
| **`BEDROCK_MANTLE_API_KEY` provenance** | **decision + credential** | unknown — and it gates the tutor |

Everything that can be done without those four is done. Steps 0, 1, 2, 3, 3g, 3h, 3i, 3j are complete. **The next executable step in Track A is Step 4, and it needs credentials.** So the programme moves to Track B, which needs none.

---

## Step 4 — The instance

`t4g.large`, 8 GB, `ap-south-1`. Graviton because it is materially cheaper at the same memory, and every service here is a multi-arch image or has a multi-arch base.

```bash
aws ec2 create-key-pair --key-name academy-aws --region ap-south-1 \
  --query 'KeyMaterial' --output text > ~/.ssh/academy-aws.pem && chmod 600 ~/.ssh/academy-aws.pem

aws ec2 create-security-group --group-name academy-web \
  --description "academy ALB -> instance" --region ap-south-1

# ALB security group: 80/443 from the world
aws ec2 authorize-security-group-ingress --group-name academy-web \
  --protocol tcp --port 80 --cidr 0.0.0.0/0 --region ap-south-1
aws ec2 authorize-security-group-ingress --group-name academy-web \
  --protocol tcp --port 443 --cidr 0.0.0.0/0 --region ap-south-1
```

The **instance** security group accepts port 8000 **from the ALB security group only** — not from the world, and not from `0.0.0.0/0`:

```bash
aws ec2 authorize-security-group-ingress --group-name academy-instance \
  --protocol tcp --port 8000 --source-group <ALB_SG_ID> --region ap-south-1
```

**Before this step can finish, the 56 values have to exist.** See 3g. The instance takes twenty minutes; sourcing the parameters takes as long as it takes to find out who holds each one. Build the provisioning table first, in `deploy/env/provenance.md`:

```
/academy/prod/api/DATABASE_URL   owner=founder  method=supabase-dashboard  status=PENDING
/academy/prod/api/REDIS_URL      owner=?        method=UNKNOWN             status=BLOCKED
```

Three statuses only: `PENDING` (we know how to get it), `BLOCKED` (nobody knows where it comes from), `SET`. **A parameter that is `BLOCKED` on the morning of the cutover is a parameter that will be missing at 6pm.**

Launch with a user-data script that installs Docker, mounts 50 GB gp3, pulls the SSM parameters into `/opt/academy/env/`, and does **not** start the stack:

```bash
aws ec2 run-instances --image-id <AL2023_ARM64_AMI> --instance-type t4g.large \
  --key-name academy-aws --region ap-south-1 \
  --security-groups academy-instance \
  --block-device-mappings '[{"DeviceName":"/dev/xvda","Ebs":{"VolumeSize":50,"VolumeType":"gp3","DeleteOnTermination":false}}]' \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=academy-prod}]' \
  --user-data file:///path/to/academy-infra/scripts/user-data.sh
```

`DeleteOnTermination: false` on the root volume. An instance that dies should not take the only copy of the environment with it.

**Expect:** ~\$49/month instance, ~\$4/month EBS.

**Spend guard, set it now rather than after the first accident:**

```bash
aws budgets create-budget --region us-east-1 \
  --account-id "$(aws sts get-caller-identity --query Account --output text)" \
  --budget '{"BudgetName":"academy-monthly","BudgetLimit":{"Amount":"120","Unit":"USD"},"TimeUnit":"MONTHLY","BudgetType":"COST"}' \
  --notifications-with-subscribers '[{"Notification":{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":80},"Subscribers":[{"SubscriptionType":"EMAIL","Address":"<FOUNDER_EMAIL>"}]}]'
```

\$120 against a \$79 build. Anything that trips this is a mistake, not growth.

---

## Step 5 — Bring the stack up and prove it locally

Before DNS, before the ALB, before any traffic: does it run.

```bash
ssh -i ~/.ssh/academy-aws.pem ec2-user@"$INSTANCE_IP"

sudo dnf install -y docker amazon-ssm-agent && sudo systemctl enable --now docker
sudo usermod -aG docker ec2-user && newgrp docker

cd /opt/academy && git clone https://github.com/$ORG/academy-infra.git .
export ECR="$(aws ecr get-login-password --region ap-south-1 | \
  docker login --username AWS --password-stdin "$ECR_HOST" >/dev/null; echo "$ECR_HOST")"
export TAG="sha-<short>"
docker compose -f docker/compose.aws.yml up -d
sleep 60
docker compose -f docker/compose.aws.yml ps
for p in 8000 3000 8001 4000 11434; do
  printf "%s: " "$p"; curl -s -o /dev/null -w "%{http_code}\n" "http://localhost:$p/" || echo "no answer"
done

echo "=== R-11: embedding dimension must be 768 ==="
curl -s http://localhost:11434/api/embeddings \
  -d '{"model":"nomic-embed-text","prompt":"test"}' | jq '.embedding | length'

echo "=== and the tutor must answer, not just respond ==="
curl -s -X POST http://localhost:8001/ask \
  -H 'content-type: application/json' \
  -d '{"question":"What does the governance cycle require?"}' | head -c 600; echo

echo "=== NO MOCK FLAGS. This is a demo for colleges and government buyers. ==="
docker compose -f docker/compose.aws.yml exec tutor printenv \
  | grep -E "MOCK|ALLOW_" || echo "no mock flags set — correct"

echo "=== and the served bundle contains a real API host, not undefined ==="
curl -s http://localhost:3000/ | grep -oE "https://[a-z0-9.-]+" | sort -u | head || echo "no absolute host in HTML — check a JS chunk"

free -h; docker stats --no-stream --format "table {{.Name}}\t{{.MemUsage}}"
```

**Expect:** every container `Up`, `api` healthy, total RAM **under 3 GB**, `curl` answering on all five ports (a 4xx is fine — it means the process is listening; a connection refused is not), the **embedding dimension 768**, and the tutor returning an answer with citations rather than an empty 200.

**`MOCK_RETRIEVAL` and `TUTOR_ALLOW_MOCK` are the most dangerous variables in this stack.** They exist so the tutor can answer without retrieval. Left on, the product produces fluent, plausible, uncited governance answers — and a college evaluating it cannot tell the difference, because that is exactly what a good mock looks like. **A mocked answer presented as governed output is worse than a broken page**, and it is the one mistake here that damages the brand rather than the uptime. Confirm both are **absent**, not merely `false`.

**A 200 from the tutor with no content is R-11 presenting.** It means embeddings are unreachable or serving a different model. Do not read it as "the tutor works".

**Stop if** total RAM exceeds 5 GB. That means the measurements were wrong and the instance size is wrong, which is a decision, not a workaround.

**Stop if the tutor has no model.** The single question Step 5 cannot answer without trying is whether `BEDROCK_MANTLE_API_KEY` is a live credential. Test it directly, before the prose checks:

```bash
docker compose -f docker/compose.aws.yml exec litellm printenv | grep -c BEDROCK_MANTLE_API_KEY || echo "MISSING — R-17"
docker compose -f docker/compose.aws.yml exec litellm \
  python -c "import litellm; print(litellm.completion(model='bedrock/glm', messages=[{'role':'user','content':'ping'}], max_tokens=5))" \
  2>&1 | tail -3
```

**A 401 here is R-17, and it is a stop, not a retry.** Everything else in this step can be green while the product has no model behind it.

**Stop if** `api` cannot reach Supabase. That is the single most likely failure and it is a network or secret problem, not a code problem — find out which before touching anything else.

---

## Step 6 — ALB, certificate, and the Wix CNAME

**Corrected in v1.2.** v1.1 created a *single* target group and pointed the default action at the API on 8000. That is wrong: the public surface is the **frontend**, on host port 3000, and the API is a second thing behind it. A single target group would have put the API in front of every learner.

**Two target groups, and the routing is decided from source, not from the inventory.** Step 2b already corrected the container ports — the API listens on **3000** inside its container (`ENV PORT=3000`) and the tutor on **3001** (`EXPOSE 3001`), with host ports preserved for the ALB. So the frontend is also on 3000 on the host, and that is not a collision only because they are different containers on different host ports.

First, what does the frontend actually call, and from where:

```bash
cd /path/to/academy-frontend
echo "=== is the API called server-side or from the browser ==="
grep -rnE "API_URL|API_BASE|api\.|fetch\(" --include="*.ts" --include="*.tsx" src/ app/ 2>/dev/null \
  | grep -viE "test|spec" | head -20
echo "=== any same-origin proxy in the build ==="
grep -rn "rewrites\|proxy\|routeHandler\|/api/" --include="*.ts" --include="*.tsx" . 2>/dev/null \
  | grep -v node_modules | head -10
```

**Resolved already, by Step 3h.** The built bundle contains an absolute `VITE_API_URL`, so the frontend calls the API **from the browser**. That is outcome 2 or 3 below, never outcome 1 — the API is never server-side-only. The choice left is whether it shares a hostname.

**Prefer the same origin**: set `VITE_API_URL=https://learn.quintt.co.in` and add the `/api/*` path rule. No second certificate, no second CNAME, and **CORS stops being a class of bug** — the browser calls its own origin. Take the two-hostname route only if the API must be separately addressable.

**Three outcomes, three different ALB shapes:**

| What you find | ALB shape |
|---|---|
| frontend calls the API **server-side only** (SSR) | one public target group, frontend:3000. API stays private on the compose network and needs **no** listener rule at all |
| frontend calls the API **from the browser** at the same origin | two target groups + a path rule, and CORS becomes same-origin — the cheapest outcome |
| frontend calls the API at a **different hostname** | two target groups, a second certificate, and a second Wix CNAME. Say so before building it |

```bash
aws elbv2 create-load-balancer --name academy-alb --type application \
  --subnets <SUBNET_A> <SUBNET_B> --security-groups <ALB_SG_ID> \
  --region ap-south-1

# the public surface
aws elbv2 create-target-group --name academy-frontend-tg --protocol HTTP --port 3000 \
  --vpc-id <VPC_ID> --target-type instance --region ap-south-1 \
  --health-check-path / --health-check-interval-seconds 15 \
  --health-check-timeout-seconds 5 --healthy-threshold-count 2 \
  --unhealthy-threshold-count 3

# the API, if the frontend reaches it through the browser
aws elbv2 create-target-group --name academy-api-tg --protocol HTTP --port 8000 \
  --vpc-id <VPC_ID> --target-type instance --region ap-south-1 \
  --health-check-path /health --health-check-interval-seconds 15 \
  --health-check-timeout-seconds 5 --healthy-threshold-count 2 \
  --unhealthy-threshold-count 3

aws elbv2 register-targets --target-group-arn <FRONTEND_TG_ARN> --targets Id=<INSTANCE_ID> --region ap-south-1
aws elbv2 register-targets --target-group-arn <API_TG_ARN> --targets Id=<INSTANCE_ID> --region ap-south-1
```

The health check on the frontend targets `/`, not `/health` — the frontend bundle is minimal and unlikely to expose one. **Verify it returns 200 from the instance before trusting it**; a target group whose health check 404s will cycle the instance out of service and produce a working stack that the ALB refuses to route to.

The instance security group needs **both** ports open to the ALB security group, and neither to the world:

```bash
aws ec2 authorize-security-group-ingress --group-name academy-instance \
  --protocol tcp --port 3000 --source-group <ALB_SG_ID> --region ap-south-1
aws ec2 authorize-security-group-ingress --group-name academy-instance \
  --protocol tcp --port 8000 --source-group <ALB_SG_ID> --region ap-south-1
```



Certificate. **DNS validation, and the validation record is created in Wix, not Route53:**

```bash
aws acm request-certificate --domain-name learn.quintt.co.in \
  --validation-method DNS --region ap-south-1

sleep 15
aws acm describe-certificate --certificate-arn <CERT_ARN> --region ap-south-1 \
  --query 'Certificate.DomainValidationOptions[0].ResourceRecord'
```

That prints a **CNAME name** and **value**. In Wix → Domains → `quintt.co.in` → DNS records, add them exactly as printed, then wait:

```bash
aws acm wait certificate-validated --certificate-arn <CERT_ARN> --region ap-south-1 \
  && echo "certificate issued"
```

Wix propagation can take **up to an hour**, occasionally more. That is normal and it is why this is a separate step from the cutover.

Then the two listener rules — 80 redirects, 443 terminates:

```bash
aws elbv2 create-listener --load-balancer-arn <ALB_ARN> --protocol HTTP --port 80 \
  --default-actions Type=redirect,RedirectConfig='{Protocol=HTTPS,Port=443,StatusCode=HTTP_301}' \
  --region ap-south-1

# default action goes to the FRONTEND, not the API
aws elbv2 create-listener --load-balancer-arn <ALB_ARN> --protocol HTTPS --port 443 \
  --certificates CertificateArn=<CERT_ARN> \
  --default-actions Type=forward,TargetGroupArn=<FRONTEND_TG_ARN> \
  --region ap-south-1

# only if the browser calls the API directly (outcome 2 or 3 above):
aws elbv2 create-rule --listener-arn <HTTPS_LISTENER_ARN> --priority 10 \
  --conditions Field=path-pattern,Values='/api/*' \
  --actions Type=forward,TargetGroupArn=<API_TG_ARN> --region ap-south-1

aws elbv2 describe-load-balancers --names academy-alb --region ap-south-1 \
  --query 'LoadBalancers[0].DNSName' --output text
```

**Do not add the `learn` CNAME yet.** That is Step 8. Adding it now points a live subdomain at an unproven stack.

**Expect:** ALB `active`, certificate `ISSUED`, frontend target `healthy`, and — before the CNAME exists — `curl -H 'Host: learn.quintt.co.in' http://<alb-dns>/` returning the frontend's HTML rather than a 502. ~\$21/month (fixed charge plus minimal LCU).

**Still open, and it must be closed before this step runs:** the certificate name. `learn.quintt.co.in` is live today and `quintt.co.in` is registered (**R-8**). An ACM certificate must be requested for the name that will actually serve, and it can only be DNS-validated for a zone we control — which is `quintt.co.in`, at Wix. If the decision is `quint.co`, validation needs access to a zone nobody has yet confirmed we own.

---

## Step 7 — The deploy mechanism, and the rollback

This is the property that makes "server upgrade in minutes" true. It is worth getting right once.

Deploy is: pull the new image, recreate **one** container, wait for the health check to go green, and only then move the ALB. The old container is drained, not killed mid-request.

```bash
# scripts/deploy.sh — in academy-infra
set -euo pipefail
SVC="${1:?service}"; TAG="${2:?tag}"
cd /opt/academy

PREV="$(docker compose -f docker/compose.aws.yml images -q "$SVC" || true)"
echo "previous image: ${PREV:-none}"

export TAG
docker compose -f docker/compose.aws.yml pull "$SVC"
docker compose -f docker/compose.aws.yml up -d --no-deps "$SVC"

for i in $(seq 1 24); do
  if docker compose -f docker/compose.aws.yml ps "$SVC" | grep -q healthy; then
    echo "healthy after $((i*5))s"; exit 0
  fi
  sleep 5
done

echo "HEALTH CHECK FAILED — rolling back"
docker compose -f docker/compose.aws.yml up -d --no-deps "$SVC"   # prev tag
exit 1
```

Rollback is a re-run with the previous tag:

```bash
# scripts/rollback.sh
SVC="${1:?service}"; TAG="${2:?previous tag}"
cd /opt/academy && export TAG
docker compose -f docker/compose.aws.yml pull "$SVC"
docker compose -f docker/compose.aws.yml up -d --no-deps "$SVC"
docker compose -f docker/compose.aws.yml ps "$SVC"
```

**Prove it before trusting it — and prove it on a cold instance, not on the live one:**

```bash
time ./scripts/deploy.sh api sha-<same-tag>
time ./scripts/rollback.sh api sha-<same-tag>
```

**Expect:** each under **90 seconds**, with no dropped requests from a `curl` loop running against the ALB during the operation. Run the loop in a second terminal:

```bash
while true; do curl -s -o /dev/null -w "%{http_code} " https://<alb-dns>/health; sleep 1; done
```

Every code must be `200` or `503`-free. **Any 502 means the health check is not gating the swap**, and the deploy mechanism is wrong — stop and fix it before Step 8. A 502 during a demo is the failure this whole step exists to prevent.

**Commit and push both scripts.**

---

## Step 8 — Observability, before traffic rather than after it

Alerting exists **before** the CNAME moves. An alarm added after a cutover only reports the failure that already happened.

```bash
# unhealthy hosts — the ALB-level signal
aws cloudwatch put-metric-alarm --alarm-name academy-unhealthy-hosts \
  --namespace AWS/ApplicationELB --metric-name UnHealthyHostCount \
  --dimensions Name=TargetGroup,Value=<TG_SUFFIX> Name=LoadBalancer,Value=<ALB_SUFFIX> \
  --statistic Maximum --period 60 --evaluation-periods 2 --threshold 1 \
  --comparison-operator GreaterThanOrEqualToThreshold --region ap-south-1 \
  --alarm-actions <SNS_TOPIC_ARN>

# 5xx — fires when the app is up but broken, which the health check cannot see
aws cloudwatch put-metric-alarm --alarm-name academy-5xx \
  --namespace AWS/ApplicationELB --metric-name HTTPCode_Target_5XX_Count \
  --dimensions Name=LoadBalancer,Value=<ALB_SUFFIX> \
  --statistic Sum --period 60 --evaluation-periods 2 --threshold 10 \
  --comparison-operator GreaterThanThreshold --region ap-south-1 \
  --alarm-actions <SNS_TOPIC_ARN>
```

Confirm the phone actually rings — subscribe the number to the SNS topic and trip the alarm by hand:

```bash
aws cloudwatch set-alarm-state --alarm-name academy-unhealthy-hosts \
  --state-value ALARM --state-reason "test" --region ap-south-1
```

**Do not proceed until a notification arrives.** An alarm whose delivery is untested is a YAML file.

Log retention at 7 days — `$3/month`, and unbounded CloudWatch logs are the classic way a \$79 build becomes a \$200 build:

```bash
aws logs put-retention-policy --log-group-name /academy/api --retention-in-days 7 --region ap-south-1
```

Snapshot, and **rehearse the restore** — an untested snapshot is a hope, not a backup:

```bash
aws ec2 create-snapshot --volume-id <VOL_ID> --description "academy pre-cutover" --region ap-south-1
# rehearse: create a volume from the snapshot, attach to a scratch instance, mount, ls /opt/academy
```

Snapshot schedule, daily, 7-day retention:

```bash
aws dlm create-lifecycle-policy --region ap-south-1 \
  --description "academy daily" --state ENABLED --execution-role-arn <DLM_ROLE_ARN> \
  --policy-details '{"PolicyType":"EBS_SNAPSHOT_MANAGEMENT","ResourceTypes":["VOLUME"],"TargetTags":[{"Key":"Name","Value":"academy-prod"}],"Schedules":[{"Name":"daily","CreateRule":{"Interval":24,"IntervalUnit":"HOURS","Times":["19:00"]},"RetainRule":{"Count":7},"CopyTags":true}]}'
```

---

## Step 9 — Cutover, forty-eight hours of dual run, then Fly goes

In Wix, add one record and leave the Fly record alone until the checks pass:

```
learn  CNAME  <alb-dns-name>     TTL 1 hour
```

Wix propagation can take up to an hour. Then run the nine properties from the roadmap, in order, and paste each result:

```bash
H="https://learn.quintt.co.in"
echo "1 https+cert";   curl -sI "$H" | head -1
echo | openssl s_client -connect learn.quintt.co.in:443 -servername learn.quintt.co.in 2>/dev/null \
  | openssl x509 -noout -dates
echo "2 login";         curl -s -o /dev/null -w "%{http_code}\n" "$H/login"
echo "3 dashboard";     curl -s -o /dev/null -w "%{http_code}\n" "$H/dashboard"
echo "4 container dies"; docker restart "$(docker ps --filter name=api -q | head -1)"; sleep 20
                        curl -s -o /dev/null -w "%{http_code}\n" "$H/health"
echo "5 deploy";        time ./scripts/deploy.sh api sha-<tag>
echo "6 rollback";      time ./scripts/rollback.sh api sha-<prevtag>
echo "7 logs";          docker compose -f docker/compose.aws.yml logs --tail=30 api | head -20
echo "8 restart policy"; docker inspect -f '{{.HostConfig.RestartPolicy.Name}}' $(docker ps -q) | sort -u
```

**Check 2, done by hand, is the one that matters.** A 200 on `/dashboard` while the API is unreachable is a page that renders empty — the shell answering is not the product working. Log in with a real learner account and complete a lesson. That is the only check that proves the migration.

**Stop if** any check fails and the cause is not obvious within fifteen minutes. Point the CNAME back at Fly — which is exactly why Fly is still running — report, and retry from a known-good state.

Then keep both stacks up for **48 hours** while real users hit the AWS stack. Log what breaks; expect the CORS or cookie-domain mismatch that only appears on a new hostname.

After 48 clean hours, and not before:

```bash
fly apps list
# one at a time, lowest risk first
# website is NOT destroyed here — its own packet owns it (R-10)
```
then `academy-embeddings` (it is Ollama — confirm the AWS stack answers a tutor query **after** it is gone, because it never should have been the only source), `academy-litellm`, `academy-tutor`, `academy-frontend`, and `academy-api` last.

**Expect the Fly bill to stop accruing.** Confirm the next invoice drops. The current one is \$10–15/day and it has never been diagnosed — that unexplained gap is the strongest argument for leaving.

## What "done" means for this packet

Nine properties, all of which must be true and none of which is "it deployed":

1. `learn.quintt.co.in` resolves over HTTPS with a valid certificate
2. A learner can log in on the first attempt
3. A lesson can be completed
4. Killing a container does not take the site down
5. A deploy finishes in under two minutes without interrupting traffic
6. A rollback is one command
7. A phone alerts within two minutes of downtime
8. Logs are readable without SSH
9. A daily snapshot exists *and* a restore has been rehearsed

Anything less is a stack that is running, which is not the same thing.

## Open, and deliberately not decided here

- **The marketing website.** `quintt-official-website` is a sixth repository outside this window and outside the learner surface. Deferred to its own packet; risk **R-10**. If the Fly account stops rather than individual apps, the site goes down with everything else — which is why `learn.` moves first.

- **`learn.quintt.co.in` versus `learn.quintt.co.in`.** The platform is live on the former; the registered domain is the latter. A demo link that does not resolve cannot be explained away, so this is decided before Step 8, not during it — and the certificate must be reissued if the answer is `quint.co`.
- **Second college.** November onboarding adds an instance (+$49) and Supabase Small (+$15). No re-architecture.
- **R-1.** Still the gate on any *new* code. Nothing in Steps 1–8 depends on it; everything after them does.
