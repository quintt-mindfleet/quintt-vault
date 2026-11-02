---
title: "BUILD-AWS-013 — Event Deploy: the minimal AWS stack, live by 5 November"
version: v1.2
status: active
date: 2026-11-02
owner: Engineering
agent_scope: internal-exclude
supersedes: "BUILD-AWS-010 steps 4, 6, and the build path of step 3 — cost, edge, and instance class only. Everything else in 010 stands."
related:
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[BUILD-LOCAL-012-local-environment-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
tags: [build, aws, deploy, event, deadline]
---

# BUILD-AWS-013 — Event Deploy

**Deadline: the platform is publicly reachable on `learn.quintt.co.in` before 5 November 2026.**

A founder event on the 5th and 6th needs a live product to show 10–20 preview users. Not a finished product. Not a scalable one. **A real one, on a real URL, that does not fall over.**

This packet is deliberately narrow, and it exists because `BUILD-AWS-010` was written for a different job: a permanent migration with an ALB, a certificate chain, and a build pipeline. That is the right shape for December. It is the wrong shape for Thursday.

---

## 0 — What changed, and why

| Decision | Was | Now | Reason |
|---|---|---|---|
| Instance | `t4g.large` 8 GB, $49 | **`t4g.small` 2 GB, $8.18** | Inference is remote. 8 GB was headroom for services not running |
| Edge | ALB, ~$18 | **Caddy on the box, $0** | An ALB spreads load across AZs. There is one AZ and one box |
| Frontend | container behind ALB | **container behind Caddy** | CloudFront was reconsidered and **rejected for this deadline** |
| Build path | GitHub Actions → ECR | **local build → ECR → pull** | CI is the highest-variance part of a 3-day deploy |
| Tutor | live | **off** (`VITE_TUTOR_ENABLED=false`) | Removes R-17 and two containers from a 2 GB box |
| Canonical domain | `learn.quintt.co.in` vs itself | **`learn.quintt.co.in`** | R-8 was written as a string compared with itself. Fixed |

**Rejected and not to be re-proposed before the event:** Route 53 (nameservers stay at Wix), CloudFront, NAT Gateway, Fargate, RDS, EKS, Lightsail, Auto Scaling, Multi-AZ.

---

## 1 — Cost. Measured, not estimated.

ap-south-1 (Mumbai), on-demand, verified 2 November:

| Item | $/month |
|---|---|
| EC2 `t4g.small` — 2 vCPU, 2 GB, ARM | **8.18** |
| Elastic IP (public IPv4 is charged whether attached or not) | 3.60 |
| EBS 20 GB `gp3` root | 1.80 |
| EBS snapshot | 1.00 |
| ECR, two images ~2 GB | 0.20 |
| CloudWatch logs, 7-day retention | 0.60 |
| Data transfer — first 100 GB/month free | 0.00 |
| **Total** | **≈ $15.40** |

**≈ ₹1,370/month. The four-day event window costs about $2.**

`BUILD-AWS-010` said `$49` for the instance and alarmed at `$120`. Both were us-east pricing applied to a Mumbai build, and 40% too high for the box that was actually chosen. Corrected here: **budget alarm at $50**, which is three times the real burn and therefore an alarm rather than a report.

**The AWS Startup credits ($1,000, arriving 8–10 November) land *after* the event and are not a dependency.** The stack costs less than one learner's annual fee per month. Nothing in this packet is designed around credits, which is exactly why it survives them arriving late.

---

## 2 — Architecture

```
                  Wix DNS (ns4/ns5.wixdns.net — unchanged)
                          │
        learn.quintt.co.in  A → Elastic IP
        api.quintt.co.in    A → Elastic IP
                          │
                  ┌───────┴────────┐
                  │  EC2 t4g.small │  ap-south-1, AL2023 arm64
                  │  ┌──────────┐  │
                  │  │  Caddy   │  │  :80 :443, HTTP-01, auto-cert
                  │  └──┬────┬──┘  │
                  │  frontend  api │  docker compose, restart: unless-stopped
                  └───────┬────────┘
                          │
                 Supabase project (Mumbai) — 97 migrations
```

**One box. Two containers plus Caddy. One certificate. One origin.**

Because the frontend and api share a hostname family under Caddy, there is **no CORS surface** and no second certificate chain. `VITE_API_URL` becomes `https://api.quintt.co.in`, baked once at build.

### Why 2 GB is enough at runtime and not enough to build

Node api ≈ 250 MB, Caddy ≈ 30 MB, OS ≈ 350 MB. Comfortable. But a Vite production build plus a node image build will exhaust 2 GB and thrash. **So the box never builds — it pulls.** That is the only reason ECR is in this packet.

### Why the api and frontend get separate hostnames after all

`BUILD-AWS-010` argued for a single origin with a `/api/*` path rule. That is cheaper and I would normally take it — but it puts a path-prefix dependency into the **frontend build**, which is exactly the class of defect that `R-15` has already shipped once. **Two hostnames, both `A` records to one IP, one certificate with two SANs.** One extra DNS record removes an entire failure class from the only build that cannot be re-run quickly.

---

## 3 — What this packet does *not* do

Stated plainly, because a demo that overclaims is worse than a demo that is small:

- **It does not add screens.** `BUILD-FE-011` is zero percent started. The 5 November demo shows **what exists today**.
- **It does not enable the tutor.** No inference, no citations, no chat.
- **It does not migrate data from Fly.** Fresh seed into the production database.
- **It does not build the 500-user architecture.** It builds the one that upgrades into it (see §9).

---

## Step 0 — Reconnaissance. Read-only. Nothing is created.

**This step exists because the port topology is ambiguous in `BUILD-AWS-010`** — step 5 curls `:3000`, `:8000`, `:8001`, `:4000`, `:11434` and never says which is the edge. Guessing a port on a deadline produces a stack that is up and unreachable, which is worse than one that is down.

```bash
cd /path/to/academy-infra
sed -n '1,200p' docker/compose.aws.yml

for d in /path/to/academy-api /path/to/academy-frontend; do
  echo "=== $d"
  ls $d/Dockerfile* 2>/dev/null || echo "NO DOCKERFILE"
  grep -nE '^(FROM|EXPOSE|ENV PORT|ARG|CMD)' $d/Dockerfile* 2>/dev/null
done
```

**Report exactly this, and nothing else is required at this stage:**

| Question | Format |
|---|---|
| Services in `compose.aws.yml` | name · image or build context · container port |
| Which service is the **edge** (the one that answers on a single port) | name and port, or **"none — there is no proxy"** |
| Frontend Dockerfile base + how the build is served | `FROM ...`, `EXPOSE ...`, nginx or node |
| Frontend build `ARG`s | the literal lines, **names only** |
| Api Dockerfile `EXPOSE` / `ENV PORT` | literal |
| Does `academy-infra` have a Caddyfile or nginx conf already? | path or none |

**Stop after reporting.** Do not build, pull, push, or create anything.

**If there is no edge service**, that is the expected answer and it is fine — Caddy becomes the edge, which is Step 4.

---

### Step 0 — RESULT, 2 November: the topology was not what this packet assumed

| Question | Answer |
|---|---|
| Services | `api` · **3000** (host 8000:3000) · `frontend` · **3000** (host 3000:3000) · `tutor` 3001 · `litellm` 4000 · `embeddings` **commented out** |
| Edge | **none — no proxy at all.** The frontend is a bare container on host port 3000 |
| Frontend image | `FROM node:22-slim` builder **and** runner; **`EXPOSE 3000`; node `server.mjs`, not nginx** |
| Frontend ARGs | `VITE_API_URL`, `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, `VITE_TUTOR_ENABLED` |
| Api | `ENV PORT=3000`, `EXPOSE 3000` |
| Existing Caddyfile | **none** |
| Hardcoded hosts | `docker/compose.aws.yml:10` → `http://localhost:3000/health` (healthcheck inside the container — **correct and safe**) |

**Three corrections, all found by asking before acting.**

**1. Every Caddyfile in this document would have produced a 502 on every page.** This packet and the console runbook both guessed `academy-api:8000`. **Both containers listen on 3000.** A proxy pointing at a port nothing listens on is the least intuitive failure in the stack: containers report *healthy*, the proxy logs nothing, every request returns an empty 502.

**2. The frontend is a node server, not nginx.** The `R-15` verification grepped `/usr/share/nginx/html/assets/`, which does not exist in this image. It would have returned **nothing**, and the rule says "if you see nothing, do not push" — so it would have **blocked a correct build** the night before the demo. **A check whose failure mode is indistinguishable from its pass condition is not a check.**

**3. `tutor`, `litellm`, `embeddings` share the same compose file.** For the event only `api` and `frontend` start, plus Caddy. Service names on the command line are the trim — no file edit, no second compose file to drift.

### OPEN — the compose file is not on `main`

The recon reports the source as **`feat/aws-lift-and-shift`, not `main`**. Every `feat/*` branch verified during branch remediation was `ahead_by = 0`, **but that check ran against `origin`, and a local-only branch never appears there.**

**Until resolved, the only definition of how this product runs in production exists as an unpushed file on one machine.**

```bash
cd /path/to/academy-infra
git branch --show-current
git cat-file -e origin/main:docker/compose.aws.yml && echo "ON MAIN" || echo "NOT ON MAIN"
git branch -a --contains $(git log -1 --format=%H -- docker/compose.aws.yml)
git ls-remote --heads origin | sed 's|.*refs/heads/||' | sort
```

**Stop before Step 5 if it is not on `main`.** Images built from an unreproducible source are images nobody can rebuild on the 4th.

---

## Step 1 — Preflight. Five commands. All must be green.

```bash
aws sts get-caller-identity          # account id: ................
aws configure get region             # must be ap-south-1
aws ec2 describe-instance-types --instance-types t4g.small \
  --query 'InstanceTypes[0].VCpuInfo.DefaultVCpus' --region ap-south-1
aws ec2 describe-regions --region-names ap-south-1 --query 'Regions[0].RegionName'
```

**Then, in the console, Billing → Credits:** record whether credits exist and their expiry. **Informational only — nothing here depends on it.**

**Account is ~3 months old, so it predates the free-plan change.** Do not assume free-tier EC2 hours are available; the numbers in §1 assume on-demand and they are small enough that it does not matter.

**Stop if** the region is not `ap-south-1`. Proximity to colleges is the whole point, and a region change after the instance exists is a rebuild.

---

## Step 2 — DNS at Wix. **After the stack answers locally.**

**Revised in v1.1.** v1.0 said flip on day one. The Founder held the change until something was deployed, and **that was the better call** — flipping early traded a broken demo URL for an hour and bought nothing, because Caddy cannot obtain a certificate until the name resolves to this box anyway.

**Correct order:**

```
images pulled → containers up → curl localhost:3000 answers → FLIP DNS → Caddy starts → cert in ~60s
```

**HTTP-01 needs the name to resolve here.** Caddy proves control of `learn.quintt.co.in` by serving a token on port 80 at that hostname. A Caddy started before propagation fails and retries automatically every few minutes — nothing needs restarting.

**Create the Elastic IP before the DNS change so the value is known.**

```bash
aws ec2 allocate-address --domain vpc --region ap-south-1
# note the PublicIp — this is the single address every record below points at
```

### Records to REPLACE

| Host | From | To |
|---|---|---|
| `learn` | CNAME → `z3z90r3.quintt-academy-academy-frontend.fly.dev` | **A → Elastic IP** |
| `www.learn` | CNAME → `z3z90r3.quintt-academy-academy-frontend.fly.dev` | **A → Elastic IP** |

### Records to ADD

| Host | Type | To |
|---|---|---|
| `api` | **A** | **Elastic IP** |

### Records to DELETE — stale, and each one is a live claim on a service we are leaving

```
_acme-challenge.learn.quintt.co.in            CNAME  flydns
_acme-challenge.www.learn.quintt.co.in        CNAME  flydns
_fly-ownership.learn.quintt.co.in             TXT    app-z3z90r3
_fly-ownership.www.learn.quintt.co.in         TXT    app-z3z90r3
_railway-verify.learn.quintt.co.in            TXT    railway-verify
```

**`_acme-challenge` records must be deleted.** Caddy uses **HTTP-01**, not DNS-01; a leftover challenge CNAME pointing at Fly is harmless for HTTP-01 but it is a stale pointer that will confuse the next person who debugs this.

### Records that must NOT be touched

**Apex and `www`** (Wix site) · **`app`, `portfolio`, `try`** (Vercel) · **`login`** (Okta) · **`send`, `bounce`, `rsend`, `dmarc`, DKIM/SES/SPF** (mail — deleting any of these stops email) · **`academy`** → `edu-os-frontend.fly.dev`, which is **a different product and not ours**.

**Nameservers stay at Wix.** No Route 53, no ACM, no DNS-01. Caddy obtains its own certificate.

**Expect:** `dig +short learn.quintt.co.in` returns the Elastic IP within the hour. It will time out on HTTPS until Step 4 — **that is correct and is not a fault.**

**Stop if** any record other than the seven listed above is modified. Mail records are in this zone.

---

## Step 3 — The instance, the group, the disk

```bash
export IP=13.x.x.x                      # from Step 2
export SG=$(aws ec2 create-security-group --group-name academy-web \
  --description "academy web: 22 from my IP, 80/443 from world" \
  --region ap-south-1 --query GroupId --output text)

MYIP=$(curl -s https://checkip.amazonaws.com)
aws ec2 authorize-security-group-ingress --group-id $SG --region ap-south-1 \
  --ip-permissions \
  "IpProtocol=tcp,FromPort=22,ToPort=22,IpRanges=[{CidrIp=$MYIP/32,Description=admin}]" \
  "IpProtocol=tcp,FromPort=80,ToPort=80,IpRanges=[{CidrIp=0.0.0.0/0}]" \
  "IpProtocol=tcp,FromPort=443,ToPort=443,IpRanges=[{CidrIp=0.0.0.0/0}]"
```

**`22` is restricted to your current IP, not `0.0.0.0/0`.** The api's port is never opened — Caddy reaches it over the Docker network.

```bash
aws ec2 create-key-pair --key-name academy-aws --region ap-south-1 \
  --query KeyMaterial --output text > ~/.ssh/academy-aws.pem
chmod 600 ~/.ssh/academy-aws.pem

AMI=$(aws ssm get-parameters --region ap-south-1 \
  --names /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-arm64 \
  --query 'Parameters[0].Value' --output text)

aws ec2 run-instances --image-id $AMI --instance-type t4g.small \
  --key-name academy-aws --security-group-ids $SG --region ap-south-1 \
  --block-device-mappings '[{"DeviceName":"/dev/xvda","Ebs":{"VolumeSize":20,"VolumeType":"gp3","DeleteOnTermination":false}}]' \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=academy-prod}]'

aws ec2 associate-address --instance-id <i-...> --allocation-id <eipalloc-...> --region ap-south-1
```

**Expect:** instance `running`, Elastic IP associated, `ssh -i ~/.ssh/academy-aws.pem ec2-user@$IP` connects.

**`DeleteOnTermination: false`.** An instance that dies must not take the environment with it.

---

### Step 3 — RESULT, 2 November: the app is running on the box, and two of my assumptions were wrong

```
docker-api-1        local/academy-api:r1        Up (unhealthy)   0.0.0.0:8000->3000/tcp
docker-frontend-1   local/academy-frontend:r1   Up               0.0.0.0:3000->3000/tcp

api /health   -> {"status":"ok","sha":"c5fec3a"}   DB probe succeeded
frontend /    -> 200, redirects to /auth
CORS          -> access-control-allow-origin: https://learn.quintt.co.in
bundle        -> https://api.quintt.co.in and the production Supabase host, baked in
memory        -> 515Mi used of 1.8Gi, swap 3Mi used
```

**The application is up and correct.** Both containers healthy in behaviour, serving, talking to Supabase, with the right origins compiled into the bundle.

**1. This box builds its own images, and it does it well.** The assumption that 2 GB "cannot build a Vite frontend and a node image" — repeated in this packet and argued in `BUILD-AWS-010` — **was wrong.** Native arm64 needs no QEMU, and the 2 GB swap added in Step 4 covers the peak. Both images built **on the instance**.

That removes three moving parts from Wednesday: **no ECR, no AWS CLI, no laptop cross-build.** Rebuild-with-tutor becomes `docker build` on the box, which is the same command that already worked. **Keep ECR as a convenience, not a dependency.**

**2. The api will report `unhealthy` forever, and it is a false signal.** The healthcheck runs `curl`, which **does not exist in `node:22-slim`**. The endpoint is fine; the probe cannot run. Docker reports the container unhealthy while it serves every request correctly.

**This matters on demo day.** An operator glancing at `docker compose ps` at 09:50 sees `unhealthy` on the api and starts troubleshooting a working system. Fix it — the image has `node`, so use `node`:

```yaml
healthcheck:
  test: ["CMD", "node", "-e", "fetch('http://127.0.0.1:3000/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"]
  interval: 30s
  timeout: 5s
  retries: 3
  start_period: 20s
```

**A healthcheck that cannot execute is worse than no healthcheck**: no healthcheck is silent, a broken one lies.

**3. The images exist only on the box.** No AWS CLI and no configured credentials meant no ECR push, so the fallback ran. **Correct decision** — the event needs a working stack, not a registry. But the consequence is concrete: **if the instance is replaced, the images are gone** and must be rebuilt (about 10 minutes on-box). Acceptable before Thursday; fix before any rebuild.

**4. `academy-infra` `main` is now `ef2a0a7`**, with `feat/aws-lift-and-shift` merged and deleted. **The deploy definition is upstream.** `N-146` closes fully.

---

## Step 4 — The box: Docker, Caddy, and a stack that survives a reboot

```bash
ssh -i ~/.ssh/academy-aws.pem ec2-user@$IP

sudo dnf install -y docker git
sudo systemctl enable --now docker
sudo usermod -aG docker ec2-user && newgrp docker

# 2 GB needs swap to build nothing but to survive a memory spike
sudo dd if=/dev/zero of=/swapfile bs=1M count=2048
sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile swap swap defaults 0 0' | sudo tee -a /etc/fstab
sudo dnf install -y amazon-cloudwatch-agent   # log shipping, Step 7
```

**Caddy is the edge.** `/opt/academy/Caddyfile`:

**Revision note, v1.2.** The compose project name is **`docker`** (hence `docker-api-1`, `docker-frontend-1`), so its network is `docker_default`. A Caddy started from a *different* compose file lands on a *different* network and cannot resolve `api` or `frontend` — a 502 on every page with both containers healthy.

**Run Caddy with `--network host` and proxy to the published host ports.** No shared network to arrange, no service-name resolution to get wrong:

```caddy
{
  email ops@quintt.co.in
}

learn.quintt.co.in, www.learn.quintt.co.in {
  encode gzip
  reverse_proxy 127.0.0.1:3000
  log {
    output file /var/log/caddy/frontend.log
  }
}

api.quintt.co.in {
  encode gzip
  reverse_proxy 127.0.0.1:8000
  log {
    output file /var/log/caddy/api.log
  }
}
```

**Corrected in v1.2: upstreams are `127.0.0.1:3000` (frontend) and `127.0.0.1:8000` (api) — the published host ports — with Caddy on `--network host`.** Both containers listen on 3000 *inside* their own namespace; the api is published on host 8000. Proxying to the host port removes the network dependency entirely. v1.0 guessed `8000` for the api, which would have been a 502 on every request while both containers reported healthy.

**Both containers bind 3000 in their own network namespace, so there is no conflict.** Caddy reaches them by service name over the compose network; the host mappings (`8000:3000`, `3000:3000`) are **not used by Caddy** and are blocked from the internet by the security group anyway.

Caddy obtains certificates automatically over **HTTP-01** on ports 80/443, which Step 3 opened. **No certificate upload, no ACM, no DNS record to add.**

```bash
docker run -d --name caddy --restart unless-stopped --network host \
  -v /opt/academy/Caddyfile:/etc/caddy/Caddyfile:ro \
  -v caddy_data:/data -v caddy_config:/config \
  caddy:2-alpine

sleep 20 && docker logs caddy 2>&1 | grep -iE 'certificate|error|serving' | tail -20
```

**`--network host` also means Caddy binds 80/443 directly**, which is what the security group already allows — no port mapping to add.

**Do not start Caddy until `dig +short` returns the Elastic IP for all three names.** Caddy retries failed challenges automatically, but five failures per hostname per hour is a Let's Encrypt lockout, and there is no reason to spend them.

**`restart: unless-stopped` on every service, and Docker enabled at boot.** An instance reboot at 09:40 on the 5th must not be a manual recovery.

### Starting two services out of five, without editing the compose file

**The event runs `api`, `frontend` and Caddy only.** Naming services on the command line is the whole trim:

```bash
cd /opt/academy
export ECR=<account>.dkr.ecr.ap-south-1.amazonaws.com
export TAG=r1
aws ecr get-login-password --region ap-south-1 | \
  docker login --username AWS --password-stdin $ECR

docker compose -f docker/compose.aws.yml -f docker/compose.edge.yml \
  up -d api frontend caddy
```

**Do not start `tutor` or `litellm`.** On a 2 GB box two extra services are what turns a working demo into a swap-thrashing one, and `VITE_TUTOR_ENABLED=false` means the frontend never calls them.

**Prove both answer before touching DNS:**

```bash
curl -s -o /dev/null -w "frontend %{http_code}\n" http://localhost:3000/
curl -s -o /dev/null -w "api      %{http_code}\n" http://localhost:8000/health
docker stats --no-stream --format "table {{.Name}}\t{{.MemUsage}}"
```

**If Caddy returns 502 while both containers are healthy**, the upstream is wrong — confirm both are on the same network:

```bash
docker compose -f docker/compose.aws.yml exec caddy wget -qO- http://frontend:3000/ | head -c 200
docker compose -f docker/compose.aws.yml exec caddy wget -qO- http://api:3000/health
```

**If the second fails with "connection refused" while `localhost:8000` works, the api binds `127.0.0.1` inside its container rather than `0.0.0.0`.** One-line fix in the app, and invisible from outside the container.

---

## Step 5 — Images: build on the laptop, pull on the box

**This is the highest-risk step and it is deliberately boring.**

```bash
# ON THE DEV MACHINE, not the instance
export ECR=653...dkr.ecr.ap-south-1.amazonaws.com
aws ecr create-repository --repository-name academy/api      --region ap-south-1
aws ecr create-repository --repository-name academy/frontend --region ap-south-1
aws ecr get-login-password --region ap-south-1 | \
  docker login --username AWS --password-stdin $ECR

# frontend — VITE_* are compiled IN, so they must be right at build time
cd /path/to/academy-frontend
docker build --platform linux/arm64 \
  --build-arg VITE_SUPABASE_URL=https://<project>.supabase.co \
  --build-arg VITE_SUPABASE_ANON_KEY=<anon key> \
  --build-arg VITE_API_URL=https://api.quintt.co.in \
  --build-arg VITE_TUTOR_ENABLED=false \
  -t $ECR/academy/frontend:r1 .

cd /path/to/academy-api
docker build --platform linux/arm64 -t $ECR/academy/api:r1 .

docker push $ECR/academy/frontend:r1
docker push $ECR/academy/api:r1
```

### `VITE_API_URL` must be baked, and this is the one value that must be right the first time

Vite inlines every `VITE_*` at build. **A wrong `VITE_API_URL` produces a frontend that loads perfectly and calls `undefined`** — no build error, no container error, no health-check failure. It is invisible until a human clicks.

**Prove it in the bundle before pushing:**

**Corrected in v1.1.** v1.0 grepped `/usr/share/nginx/html/assets/`, but this image is **`node:22-slim` running `server.mjs`** — no nginx, no such directory. That grep returns nothing, and "if you see nothing, do not push" would have **blocked a correct build**. Discover the layout, then grep it:

```bash
cd /path/to/academy-frontend
IMG=$ECR/academy/frontend:r1

docker run --rm --platform linux/arm64 --entrypoint sh $IMG \
  -c "ls -la /app 2>/dev/null; find / -maxdepth 4 -type d -name assets 2>/dev/null | head"

docker run --rm --platform linux/arm64 --entrypoint sh $IMG \
  -c "grep -rhoE 'https://[a-z0-9.-]+' /app --include='*.js' --include='*.mjs' --include='*.html' 2>/dev/null | sort -u"
```

**Pass condition, stated as a positive rather than a silence:**

- `https://api.quintt.co.in` **must appear**
- the Supabase host **must appear**
- `localhost` and `undefined` **must not appear**
- **zero results is a FAILURE** — it means the grep looked in the wrong place. Widen to `/` before concluding anything

**That is the entire defence for `R-15`**, and it only works if a wrong answer looks different from a right one.

**`--platform linux/arm64` is mandatory.** The instance is Graviton. An `amd64` image builds cleanly, pushes cleanly, and fails at `exec format error` on the box.

**On an Intel/Windows machine the frontend build runs under QEMU emulation — 5 to 15 minutes is normal, not a hang.** Do not cancel at the 5-minute mark and start debugging; check `docker stats` for CPU activity instead. On Apple Silicon it is native and fast.

**Fallback if ECR auth misbehaves:** `docker save $ECR/academy/api:r1 | ssh ... 'docker load'`. Slower, zero moving parts, and it is the right choice at 23:00 on the 4th.

---

## Step 6 — The database. The step most likely to break the demo.

**The production Supabase ledger reads `0061`. The migration chain is `0097`.** That gap is `R-1` and it has been open since the plan was written. **This is the first time it has to be closed on a live project that the demo depends on.**

### 6a — Snapshot before anything

**The free tier has no automated backups.** There is no restore point to fall back to. Take one by hand:

```bash
cd /path/to/academy-platform
supabase link --project-ref <ref>
pg_dump "$(supabase status -o env | grep DB_URL)" > /dev/null 2>&1 || true   # local sanity only
PGPASSWORD=<db-password> pg_dump -h db.<ref>.supabase.co -U postgres -d postgres \
  -Fc > ~/backup-prod-$(date +%Y%m%d-%H%M).dump
ls -lh ~/backup-prod-*.dump     # must be non-trivial; a 0-byte dump is not a backup
```

**A dump that is 0 bytes or a few kilobytes is a failure, not a thin database.** Confirm the file size against the project's reported database size in the Supabase dashboard before proceeding.

### 6b — See what would change

```bash
supabase db push --dry-run
```

**Report the output verbatim.** Three outcomes, three different responses:

| Outcome | Meaning | Action |
|---|---|---|
| lists `0062`…`0097` | the ledger is genuinely behind by 36 | proceed to 6c |
| **fails on a migration the ledger already has** | the ledger and the chain disagree about history | **stop.** Report the migration name |
| empty / "up to date" | the ledger is already at 0097 and `R-1` is stale | **re-verify the count directly**, do not trust either reading |

**`R-1` may itself be wrong.** It was recorded from a ledger read made before this session learned to count rather than infer. If `db push` says "up to date", the risk closes and a plan changes.

### 6c — Push, then prove the count

```bash
supabase db push
```

Then, directly against the project, count:

```sql
select count(*) from supabase_migrations.schema_migrations;
select max(version) from supabase_migrations.schema_migrations;
```

**Expect `97` and `0099`.** `0099_global_item_binding.sql` asserts its own content on the way through — watch for `item binding OK: 25 lessons, all approved items bound and quoted` in the output. **That line is the chain's own proof and it has already passed once on a database built from nothing.**

**Stop if** the count is not 97. Do not seed onto a schema you cannot count.

### 6d — The RLS probe, now against production

The local probe (`BUILD-LOCAL-012` 3a-iv) has not run. Run it **here**, against the real project:

```sql
select c.relname, c.relrowsecurity as rls_on
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where n.nspname = 'public' and c.relkind = 'r'
order by rls_on, c.relname;
```

**Any table with `rls_on = false` that holds learner data is a public read grant**, because `VITE_SUPABASE_ANON_KEY` ships to every browser by design. With 10–20 preview users from a startup event, this is the difference between a product and a data incident.

**Stop and report the table names. Do not fix RLS inside this packet.**

---

## Step 7 — Seed, guards, and the rehearsal

### 7a — Seed the production database

`academy-platform/supabase/seed.sql` (6803 bytes) already exists and is what `[db.seed]` runs locally. **Read it before running it against production** — it may contain localhost URLs or demo accounts with weak passwords.

```bash
grep -nE "localhost|127\.0\.0\.1|password|@example" supabase/seed.sql | head -20
```

**Then run it and verify by counting, not by trusting exit code:**

```sql
select count(*) from <lessons table>;    -- expect 25
```

**Demo accounts: create 3–5 real ones by hand with real email addresses you control.** A preview user who cannot log in on the stand is the whole event wasted, and login is the one flow that cannot be rehearsed by curling.

### 7b — Guards. Fifteen minutes, on the 4th, not the 5th.

```bash
aws budgets create-budget --account-id "$(aws sts get-caller-identity --query Account --output text)" \
  --budget '{"BudgetName":"academy-event","BudgetLimit":{"Amount":"50","Unit":"USD"},"TimeUnit":"MONTHLY","BudgetType":"COST"}'

aws ec2 create-snapshot --volume-id <vol-...> --description "pre-event" --region ap-south-1
```

**CloudWatch log retention 7 days on every log group.** Unbounded logs are the classic way a $15 stack becomes a $200 one.

### 7c — The rehearsal. Twice, on the 4th.

Not a smoke test. **The actual journey, on the actual URL, on a phone as well as a laptop:**

1. Open `https://learn.quintt.co.in` — padlock, no mixed content
2. Log in with a demo account
3. Reach the catalogue — **does it show 25 lessons, not an empty grid**
4. Open a lesson
5. Complete something, close the browser, reopen — **did it persist**
6. Check the browser console — **zero requests to `undefined`**

**Then reboot the instance and do it again.** If the stack does not come back by itself, `restart: unless-stopped` or the boot config is wrong, and that is far better found on the 4th.

---

## Step 8 — If it breaks on the day

| Symptom | First check | Do not |
|---|---|---|
| 502 on every page | `docker compose ps`; **both services listen on 3000** — Caddyfile must say `frontend:3000` and `api:3000` | rebuild anything |
| 502 only on api | `docker compose exec caddy wget -qO- http://api:3000/health`; connection refused means the api binds `127.0.0.1` inside its container | change the Caddyfile |
| 526 / cert error | ports 80/443 in the security group; `dig` still on fly.dev | add a DNS record |
| Login fails, page loads | Supabase URL/key baked into the bundle | alter RLS |
| Empty catalogue | seed count, not the UI | reseed blindly |
| Slow, not down | `free -h`, `docker stats` | resize mid-event |

**Rollback is one DNS change.** The Fly records are being deleted, but the app names remain until the event is over. If AWS fails catastrophically on the 5th, restoring the two CNAMEs to `z3z90r3.quintt-academy-academy-frontend.fly.dev` returns the previous state in an hour — **which is only possible if the Fly apps are suspended, not destroyed, until the 8th.**

**Therefore: `fly apps suspend`, never `destroy`, until after the event.**

---

## 9 — The 500-user path, not built today

| Trigger | Change | Cost delta |
|---|---|---|
| CPU above 60% sustained, or swap thrashing | `t4g.small` → `t4g.medium` (stop/start, 2 min) | +$8/mo |
| Still saturated | → `t4g.large` | +$16/mo |
| Need real zero-downtime | ALB + second instance in a second AZ | +$35/mo |
| Frontend traffic dominates | S3 + CloudFront for the static build | +$2/mo |
| Tutor enabled | separate inference host; do not put it on the web box | +$25/mo |

**500 registered learners is not 500 concurrent users.** A college demo with 20–50 concurrent sessions behind Caddy on `t4g.small`, proxying to managed Supabase, is comfortable. **Measure before resizing.** The upgrade path is a stop/start and a DNS record, not a rebuild — which is the entire justification for this shape.

---

## 10 — Schedule

| Day | Work | Owner |
|---|---|---|
| **Sun 2 Nov** | Step 0 recon reported. Step 1 preflight. Step 2 EIP + **DNS flipped**. Fly apps **suspended**. | OpenCode |
| **Mon 3 Nov** | Steps 3–5. Instance up, images pushed, containers running. `curl` both hostnames green. | OpenCode |
| **Tue 4 Nov** | Step 6 (snapshot → push → count → RLS), Step 7a seed, 7b guards, **7c rehearsal twice incl. reboot**. | OpenCode + Founder |
| **Wed 5–Thu 6 Nov** | Event. **Nothing changes.** | Founder |
| **Fri 7 Nov** | Resume local build: `BUILD-FE-011`, Step 4 extension, Tier 2. | Both |

**No production change after 18:00 on 4 November.** A stack that is good enough and untouched beats a stack that is better and unknown.

---

## 11 — Stop conditions

- Region is not `ap-south-1`
- Any DNS record outside the seven named in Step 2 is modified
- `supabase db push --dry-run` conflicts with a migration the ledger already has
- Migration count after push is not 97
- The RLS probe returns a learner-data table with `rls_on = false`
- The frontend bundle grep shows `localhost`, `undefined`, or nothing
- Total images fail to pull with `exec format error` (wrong platform — rebuild, do not retry)
- Anything requires creating an ALB, NAT, RDS, Fargate, EKS, or Lightsail
- It is after 18:00 on 4 November and the step is not required for login or catalogue

**Every one of these is a report-and-stop, not a workaround.**
