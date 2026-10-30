---
title: "BUILD-AWS-010 — Fly to AWS, lift and shift, without breaking the demo"
type: sop
status: living
version: v1.1
last_updated: 2026-10-30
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

Six services, thirteen Fly machines today, all in `sin`. Roughly **$79/month**, which is about twelve months of the $1,000 credits.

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

## Step 2 — Resolve embeddings from source, then package five services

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

## Step 3 — ECR and CI

Four repositories to start (the fifth, embeddings, is expected to be an upstream image rather than a build — Step 2a decides). One workflow. Images tagged by commit SHA so a rollback is a tag, not a rebuild.

```bash
cd /path/to/academy-infra
# five known services; add embeddings once Step 2a names its image
for s in api frontend tutor litellm; do
  aws ecr create-repository --repository-name "academy-$s" \
    --image-scanning-configuration scanOnPush=true \
    --region ap-south-1 2>/dev/null || echo "academy-$s exists"
done
aws ecr describe-repositories --region ap-south-1 \
  --query 'repositories[].repositoryName' --output text
```

Lifecycle policy, so six repositories do not quietly accumulate thousands of images:

```bash
cat > /tmp/lifecycle.json <<'JSON'
{ "rules": [ { "rulePriority": 1, "description": "keep last 10",
  "selection": { "tagStatus": "tagged", "tagPrefixList": ["sha-"], "countType": "imageCountMoreThan", "countNumber": 10 },
  "action": { "type": "expire" } } ] }
JSON
for s in api frontend tutor litellm; do
  aws ecr put-lifecycle-policy --repository-name "academy-$s" \
    --lifecycle-policy-text file:///tmp/lifecycle.json --region ap-south-1 >/dev/null && echo "$s ok"
done
```

CI builds on push to `main`, pushes `sha-<short>`, and **does not deploy**:

```yaml
# .github/workflows/aws-image.yml
name: aws-image
on:
  push: { branches: [main] }
  workflow_dispatch:
jobs:
  build:
    runs-on: ubuntu-latest
    permissions: { id-token: write, contents: read }
    strategy:
      matrix:
        # website excluded: out of scope, R-10. embeddings only if Step 2a
        # proves it is a build target — it is expected to be an upstream image.
        svc: [api, frontend, tutor, litellm]
    steps:
      - uses: actions/checkout@v4
        with:
          repository: quintt-mindfleet/academy-${{ matrix.svc }}
      - uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ secrets.AWS_IMAGE_ROLE_ARN }}
          aws-region: ap-south-1
      - id: ecr
        uses: aws-actions/amazon-ecr-login@v2
      - run: |
          IMG="${{ steps.ecr.outputs.registry }}/academy-${{ matrix.svc }}:sha-${GITHUB_SHA::7}"
          docker build -f "${{ github.workspace }}/docker/${{ matrix.svc }}/Dockerfile" -t "$IMG" .
          docker push "$IMG"
          echo "$IMG"
```

The checkout points at each service repository while the workflow lives in `academy-infra`. If the token cannot read the other repositories, **stop and report** — do not copy source into `academy-infra` to work around it.

**Expect:** six images in ECR, all tagged `sha-<7>`. `$1/month`.

**Do not add a deploy job.** Deploy is Step 7, deliberately manual, so a cutover is never triggered by a push.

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

cd /opt/academy && git clone https://github.com/quintt-mindfleet/academy-infra.git .
export ECR="$(aws ecr get-login-password --region ap-south-1 | \
  docker login --username AWS --password-stdin "$ECR_HOST" >/dev/null; echo "$ECR_HOST")"
export TAG="sha-<short>"
docker compose -f docker/compose.aws.yml up -d
sleep 60
docker compose -f docker/compose.aws.yml ps
for p in 8000 3000 8001 4000; do   # add 8002 when embeddings is settled in Step 2a
  printf "%s: " "$p"; curl -s -o /dev/null -w "%{http_code}\n" "http://localhost:$p/" || echo "no answer"
done
free -h; docker stats --no-stream --format "table {{.Name}}\t{{.MemUsage}}"
```

**Expect:** every container `Up`, `api` healthy, total RAM **under 3 GB**, and `curl` answering on all six ports (a 4xx is fine — it means the process is listening; a connection refused is not).

**Stop if** total RAM exceeds 5 GB. That means the measurements were wrong and the instance size is wrong, which is a decision, not a workaround.

**Stop if** `api` cannot reach Supabase. That is the single most likely failure and it is a network or secret problem, not a code problem — find out which before touching anything else.

---

## Step 6 — ALB, certificate, and the Wix CNAME

The target group health check is what makes a deploy zero-downtime later, so it gets configured once, correctly, here.

```bash
aws elbv2 create-load-balancer --name academy-alb --type application \
  --subnets <SUBNET_A> <SUBNET_B> --security-groups <ALB_SG_ID> \
  --region ap-south-1

aws elbv2 create-target-group --name academy-api-tg --protocol HTTP --port 8000 \
  --vpc-id <VPC_ID> --target-type instance --region ap-south-1 \
  --health-check-path /health --health-check-interval-seconds 15 \
  --health-check-timeout-seconds 5 --healthy-threshold-count 2 \
  --unhealthy-threshold-count 3

aws elbv2 register-targets --target-group-arn <TG_ARN> --targets Id=<INSTANCE_ID> --region ap-south-1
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

aws elbv2 create-listener --load-balancer-arn <ALB_ARN> --protocol HTTPS --port 443 \
  --certificates CertificateArn=<CERT_ARN> --default-actions Type=forward,TargetGroupArn=<TG_ARN> \
  --region ap-south-1

aws elbv2 describe-load-balancers --names academy-alb --region ap-south-1 \
  --query 'LoadBalancers[0].DNSName' --output text
```

**Do not add the `learn` CNAME yet.** That is Step 8. Adding it now points a live subdomain at an unproven stack.

**Expect:** ALB `active`, certificate `ISSUED`, target `healthy`. ~\$21/month (fixed charge plus minimal LCU).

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
then `academy-embeddings`, `academy-litellm`, `academy-tutor`, `academy-frontend`, `academy-api` last.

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

- **`learn.quint.co` versus `learn.quintt.co.in`.** The platform is live on the former; the registered domain is the latter. A demo link that does not resolve cannot be explained away, so this is decided before Step 8, not during it — and the certificate must be reissued if the answer is `quint.co`.
- **Second college.** November onboarding adds an instance (+$49) and Supabase Small (+$15). No re-architecture.
- **R-1.** Still the gate on any *new* code. Nothing in Steps 1–8 depends on it; everything after them does.
