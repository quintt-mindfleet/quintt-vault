---
title: "BUILD-CI-014 — Push to deploy: GitHub Actions to the AWS box, without keys"
type: sop
status: active
version: v1.0
date: 2026-11-03
owner: Engineering
classification: internal
agent_scope: internal-exclude
estimated_minutes: 150
repository: academy-frontend, academy-api, academy-infra
changes_repository: true
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-CI-014-github-to-aws-v1.0.md"
tags: [build-packet, ci, cd, github-actions, ecr, oidc, ssm]
related:
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
---

# BUILD-CI-014 — Push to deploy

## RULE ZERO — do not run this packet before 5 November

**The deploy path works. That is the rarest and most valuable property a system has on the day of a demo.**

This packet replaces a working manual process with an automated one. Every automation has failure modes that the manual process does not, and they are discovered by using it. **Discovering them on Thursday, in front of buyers, is the exact risk this packet exists to remove later.**

| | Now (manual) | This packet (automated) |
|---|---|---|
| Deploy a frontend change | 3 commands, ~2 min | `git push` |
| Can it break the demo? | only if you type wrong | **if OIDC, ECR, SSM, or the workflow is wrong** |
| Debuggable at 23:00 by one person | yes | yes, with more surface |
| Setup cost | zero | ~2.5 hours |

**Run this on 6 or 7 November.** It is written now because the intent is correct and a written plan is not a risk — an unrun pipeline is.

---

## 1 — What is wrong with the current manual path

Stated plainly, because the Founder is right that it is not good enough long term:

1. **Images exist only on one disk.** No registry, so the instance is a single point of failure in a way that rebuilding cannot fix quickly.
2. **Deployment is knowledge, not code.** It works because somebody remembers the three commands. That does not survive a new person.
3. **Nothing verifies it happened.** A typo deploys the old tag and reports success.
4. **No history.** No record of what was deployed when, or why.

All four are fixed by the same thing: **build in CI, push to a registry, deploy by command — none of it on a laptop.**

---

## 2 — The architecture, and why not the obvious one

```
git push to academy-frontend
        │
        ▼
GitHub Actions runner  ── build linux/arm64 → push ──▶  ECR
        │                                                 │
        │  (assumes IAM role via OIDC — NO stored keys)    │
        ▼                                                 ▼
  aws ssm send-command ──────────────────────▶ EC2 instance (instance profile)
                                                  docker compose pull && up -d
```

**Three deliberate choices:**

**OIDC, not access keys.** GitHub proves who it is with a short-lived token; AWS trades it for a role. **No long-lived AWS credential exists anywhere** — not in the repo, not in GitHub secrets, not on the laptop. This is the entire reason to use OIDC.

**SSM Run Command, not SSH.** A deploy that SSHes to the box needs a private key stored in GitHub, and it needs port 22 open to the internet. **SSM needs neither** — the instance already has (or can get) an instance profile, and the command is pulled by the agent rather than pushed through a firewall. It also gives a recorded history of every command run on the box.

**ECR, not Docker Hub.** Same region as the box, so pulls are fast and free of egress, and the instance authenticates with its own role.

---

## 3 — Setup, in order

### 3a — ECR repositories

```bash
aws ecr create-repository --repository-name academy/api      --region ap-south-1
aws ecr create-repository --repository-name academy/frontend --region ap-south-1
```

**Set a lifecycle policy immediately.** Untagged images accumulate at ~300 MB each and ECR is billed by storage:

```bash
aws ecr put-lifecycle-policy --region ap-south-1 \
  --repository-name academy/frontend --lifecycle-policy-text '{
    "rules":[{"rulePriority":1,"description":"keep last 5",
      "selection":{"tagStatus":"any","countType":"imageCountMoreThan","countNumber":5},
      "action":{"type":"expire"}}]}'
```

### 3b — GitHub OIDC provider, once per account

```bash
aws iam create-open-id-connect-provider \
  --url https://token.actions.githubusercontent.com \
  --client-id-list sts.amazonaws.com \
  --thumbprint-list 6938fd4d98bab03faadb97b34396831e3780aea1
```

**Already created? The command fails with `EntityAlreadyExists` — that is success.**

### 3c — One role per repository, scoped to that repository

The trust policy is where the security lives. **`sub` must name the repo and branch**, or any repo in the org can assume the role.

`academy-frontend` trust policy — note the `repo:quintt-ai/academy-frontend:ref:refs/heads/main` condition:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Federated": "arn:aws:iam::486208158119:oidc-provider/token.actions.githubusercontent.com" },
    "Action": "sts:AssumeRoleWithWebIdentity",
    "Condition": {
      "StringEquals": { "token.actions.githubusercontent.com:aud": "sts.amazonaws.com" },
      "StringLike": { "token.actions.githubusercontent.com:sub": "repo:quintt-ai/academy-frontend:ref:refs/heads/main" }
    }
  }]
}
```

Permission policy — **push only, and only to that one repository**:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow",
      "Action": ["ecr:GetAuthorizationToken"],
      "Resource": "*" },
    { "Effect": "Allow",
      "Action": ["ecr:BatchCheckLayerAvailability","ecr:InitiateLayerUpload",
                 "ecr:UploadLayerPart","ecr:CompleteLayerUpload","ecr:PutImage",
                 "ecr:BatchGetImage","ecr:GetDownloadUrlForLayer"],
      "Resource": "arn:aws:ecr:ap-south-1:486208158119:repository/academy/frontend" }
  ]
}
```

**Note the org in the `sub` is `quintt-ai`, not `quintt-mindfleet`.** The Academy repos live under a different GitHub account from the vault; writing the wrong org here produces `Not authorized to perform sts:AssumeRoleWithWebIdentity`, which reads like a broken trust policy and is actually a correct one doing its job.

### 3d — The instance profile, so the box can pull

The EC2 instance needs `ECR read` and `SSM` permission. Attach a role:

```bash
aws iam create-role --role-name academy-instance \
  --assume-role-policy-document '{"Version":"2012-10-17","Statement":[{
    "Effect":"Allow","Principal":{"Service":"ec2.amazonaws.com"},
    "Action":"sts:AssumeRole"}]}'

aws iam attach-role-policy --role-name academy-instance \
  --policy-arn arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly
aws iam attach-role-policy --role-name academy-instance \
  --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore

aws iam create-instance-profile --instance-profile-name academy-instance
aws iam add-role-to-instance-profile --instance-profile-name academy-instance \
  --role-name academy-instance
```

Then **EC2 console → select the instance → Actions → Security → Modify IAM role → `academy-instance`.** This is the one step that needs the console; it cannot be attached to a running instance from the CLI without stopping it.

**Install the SSM agent on the box** (AL2023 usually ships it):

```bash
sudo systemctl status amazon-ssm-agent || sudo dnf install -y amazon-ssm-agent
sudo systemctl enable --now amazon-ssm-agent
```

**Expect the instance to appear in SSM → Fleet Manager within 5 minutes.** If it does not, the instance profile is wrong or there is no route to the SSM endpoints — and that is the failure this step exists to find, long before a demo depends on it.

---

## 4 — The workflow

`academy-frontend/.github/workflows/deploy.yml`

```yaml
name: build and deploy

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  id-token: write      # required for OIDC
  contents: read

env:
  AWS_REGION: ap-south-1
  ECR_REPO: academy/frontend
  INSTANCE_ID: i-0579175ec2a89dfcf

jobs:
  build:
    runs-on: ubuntu-24.04-arm      # native arm64 — no QEMU, fast
    steps:
      - uses: actions/checkout@v4

      - name: configure aws credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: arn:aws:iam::486208158119:role/gha-academy-frontend
          aws-region: ${{ env.AWS_REGION }}

      - uses: aws-actions/amazon-ecr-login@v2
        id: ecr

      - name: build and push
        run: |
          TAG=${GITHUB_SHA::7}
          docker build --platform linux/arm64 \
            --build-arg VITE_SUPABASE_URL=${{ secrets.VITE_SUPABASE_URL }} \
            --build-arg VITE_SUPABASE_ANON_KEY=${{ secrets.VITE_SUPABASE_ANON_KEY }} \
            --build-arg VITE_API_URL=https://api.quintt.co.in \
            --build-arg VITE_TUTOR_ENABLED=false \
            -t ${{ steps.ecr.outputs.registry }}/$ECR_REPO:$TAG .
          docker push ${{ steps.ecr.outputs.registry }}/$ECR_REPO:$TAG
          echo "TAG=$TAG" >> $GITHUB_ENV

      - name: deploy
        run: |
          aws ssm send-command \
            --instance-ids "$INSTANCE_ID" \
            --document-name "AWS-RunShellScript" \
            --comment "deploy $TAG" \
            --parameters commands='[
              "set -e",
              "cd /opt/academy",
              "aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin 486208158119.dkr.ecr.ap-south-1.amazonaws.com",
              "TAG='"$TAG"' docker compose -f docker/compose.aws.yml pull frontend",
              "TAG='"$TAG"' docker compose -f docker/compose.aws.yml up -d frontend",
              "sleep 20",
              "curl -fsS https://learn.quintt.co.in/ > /dev/null && echo DEPLOY_OK"
            ]' \
            --query Command.CommandId --output text
```

**`runs-on: ubuntu-24.04-arm`** — GitHub now provides native arm64 runners. On a standard `ubuntu-latest` the build works but every Vite build runs under QEMU at 5–15 minutes. **If the arm runner is unavailable on the plan, keep `ubuntu-latest` and accept the time** — do not switch to `amd64`, which produces an image that fails at `exec format error` on a Graviton instance.

**The `--build-arg` values must be GitHub secrets.** A `VITE_*` value is public by definition (Vite inlines it into the bundle), but `VITE_SUPABASE_ANON_KEY` differs between environments, so it belongs in secrets rather than the workflow file for hygiene, not security.

### The one check that must not be dropped

The build step must verify the bundle before deploying, exactly as the manual path does. **A wrong `VITE_API_URL` produces a frontend that loads perfectly and calls `undefined`** — no error, no failed health check, nothing in any log.

```yaml
      - name: verify bundle
        run: |
          HOST=$(docker run --rm --entrypoint sh \
            ${{ steps.ecr.outputs.registry }}/$ECR_REPO:$TAG \
            -c "grep -rhoE 'https://[a-z0-9.-]+' /app --include='*.js' | sort -u")
          echo "$HOST"
          echo "$HOST" | grep -q 'https://api.quintt.co.in' \
            || { echo "FATAL: api host missing from bundle"; exit 1; }
          echo "$HOST" | grep -q 'undefined' \
            && { echo "FATAL: undefined in bundle"; exit 1; }
          echo "bundle OK"
```

**This runs before deploy.** A pipeline that deploys an unverified bundle is worse than a manual deploy, because it does it automatically.

---

## 5 — Verification, in the order that matters

| # | Check | Expected |
|---|---|---|
| 1 | Push a trivial change to `main` | Action starts within 10s |
| 2 | `configure aws credentials` step | succeeds, no access keys anywhere |
| 3 | Build on arm runner | under 3 minutes |
| 4 | `verify bundle` | prints the api host, "bundle OK" |
| 5 | `ssm send-command` | returns a Command ID |
| 6 | SSM → Run Command → command history | `Success` |
| 7 | `https://learn.quintt.co.in` | the change is visible |
| 8 | Repeat with a deliberately wrong `VITE_API_URL` | **the pipeline FAILS at step 4 and does not deploy** |

**Check 8 is the one that matters.** A pipeline that has never failed has never been tested. Run it deliberately once, on a branch, and confirm the guard stops it.

---

## 6 — Rollback, once this exists

```bash
TAG=<previous-sha> ; cd /opt/academy
TAG=$TAG docker compose -f docker/compose.aws.yml up -d frontend
```

**Images stay in ECR for the last 5 builds**, so rollback is a tag change and about 20 seconds — significantly better than today's position, where rollback means rebuilding from source.

---

## 7 — Cost

| Item | $/month |
|---|---|
| ECR storage, 2 repos × 5 images × ~300 MB | ~$0.30 |
| GitHub Actions minutes, arm64 | free tier covers it at this volume |
| SSM Run Command | free |
| Data transfer, ECR → EC2 in-region | free |
| **Total** | **≈ $0.30** |

**Roughly thirty cents to remove the entire manual deployment process.**

---

## 8 — Stop conditions

- Any step requires creating an access key instead of OIDC → **stop**, the trust policy is wrong
- The instance does not appear in SSM Fleet Manager → stop, report; do not open port 22 as a workaround
- The workflow needs `ubuntu-latest` because arm runners are unavailable → acceptable, but record the build time
- Anything must be changed on the running box by hand → that is the manual process returning, note why

**Do not run this packet on 5 or 6 November.**
