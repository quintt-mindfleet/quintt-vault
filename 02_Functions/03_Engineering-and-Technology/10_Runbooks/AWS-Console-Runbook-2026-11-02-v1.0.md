---
title: "AWS Console Runbook — the event deploy, clicked by hand"
type: runbook
status: active
version: v1.1
date: 2026-11-02
owner: Founder
classification: internal
agent_scope: internal-exclude
estimated_minutes: 45
repository: none — console only
changes_repository: false
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AWS-Console-Runbook-2026-11-02-v1.0.md"
tags: [aws, console, runbook, beginner, ec2, event]
related:
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
  - "[[BUILD-AWS-010-fly-to-aws-v1.0]]"
  - "[[academy-platform-completion-tracker]]"

persona_routing:
  - ctopod
  - engineer


# AWS Console Runbook — the event deploy, clicked by hand

**Written for somebody who has not deployed to AWS before.** Every click is named, every value is given, and every step ends with a verification you can see with your own eyes.

**This runbook creates five things. Nothing else.**

| # | Thing | Why | Monthly cost |
|---|---|---|---|
| 1 | A budget alarm | so a mistake announces itself | $0 |
| 2 | A key pair | your only way to log in | $0 |
| 3 | A security group | decides what the internet may reach | $0 |
| 4 | One EC2 instance | the server | **$8.18** |
| 5 | One Elastic IP | a permanent address that DNS can point at | **$3.60** |

Plus 20 GB of disk at **$1.80**. **Total ≈ $13.60/month**, and the event's four days cost about **$2**.

---

## THE MOST IMPORTANT PAGE: what NOT to create

You are new to AWS and the console is full of things with similar names and wildly different prices. **Installing any of the following by accident is the only way this event costs more than ₹1,500 a month.**

| Never create | What it costs | Why it is tempting |
|---|---|---|
| **NAT Gateway** | **$32.85/month, per availability zone** | sits right next to "Internet Gateway" in the VPC menu |
| **Application Load Balancer** | ~$18/month | sounds like something a website needs |
| **RDS** (any database) | $15–60/month | you already have Supabase |
| **Fargate / ECS** | $30+/month | AWS's default "how to run a container" |
| **EKS** (Kubernetes) | $73/month before compute | never, for this project |
| **Lightsail** | looks cheap | it is a different product line and was already rejected |
| **Route 53 hosted zone** | $0.50/month + a nameserver migration | **your DNS stays at Wix. Do not touch Route 53.** |
| **Larger instance types** | see table below | "t4g.xlarge" is $65/month, not $8 |

**If you find yourself in a page you did not intend to be on, close the tab. Nothing is created until you click Create/Launch.**

### The instance size ladder, so you can recognise a mistake

| Type | RAM | $/month | Verdict |
|---|---|---|---|
| t4g.nano | 0.5 GB | $4.09 | too small to start a container reliably |
| **t4g.small** | **2 GB** | **$8.18** | **this one** |
| t4g.medium | 4 GB | $16.35 | the first upgrade, if we need it |
| t4g.large | 8 GB | $32.70 | December, probably |

---

## Step 0 — Two facts to check before clicking anything

### 0a. Which region are you in?

Look at the **top-right corner** of the console. It shows something like `N. Virginia`, `Mumbai`, `Singapore`.

**Click it and select `Asia Pacific (Mumbai) ap-south-1`.**

**Everything you create is region-specific.** A server in Virginia serving Chennai colleges adds 250 ms to every page load. Choose Mumbai now, because moving later means rebuilding.

Verify: the top-right should read **`Asia Pacific (Mumbai)`** and stay that way for every step below.

### 0b. Are you the root user?

Look at the **top-right**: if it says `Root user` next to the account name, you are logged in as root.

**Root can do anything, including close the account, and cannot be restricted.** For a 45-minute console session it is acceptable. Two things make it much safer:

- **MFA on root** — top-right account menu → *Security credentials* → *Assign MFA device*. Two minutes. If this is not already done, do it before anything else.
- **Do not create an access key on root.** If a step anywhere asks for AWS credentials to use on a computer, that is a **different** procedure (an IAM user) and it is not in this runbook.

**Nothing below requires root specifically.** If you have an IAM user with AdministratorAccess, use that instead.

---

## Step 1 — The budget alarm. Do this first.

The point of an alarm is that it tells you about a mistake you did not notice. Creating it after the mistake is pointless.

1. Search bar (top) → type **`Budgets`** → open **AWS Budgets**
2. **Create budget**
3. Choose **Use a template** → **Monthly cost budget**
4. Fill in:
   - **Budget name:** `academy-event`
   - **Enter your budgeted amount:** `50` **USD**
   - **Email recipients:** your email
5. **Create budget**

**Expect:** the budget appears in the list, and the email arrives within a few minutes.

**Why $50 when the real bill is ~$14?** An alarm set at the expected value fires constantly on normal variation and gets ignored. Three times the real burn means **if it fires, something is genuinely wrong** — usually a NAT Gateway or an RDS instance created by accident.

**AWS Budgets is free for your first two budgets.** A third costs $0.02/day.

---

## Step 2 — Launch the instance

Everything is done inside one wizard. **Go slowly in the first three fields; they are the ones that cannot be changed later.**

EC2 → **Instances** → **Launch instance**.

### 2a. Name

- **Name:** `academy-prod`

### 2b. Application and OS Image (AMI)

Choose **Amazon Linux**.

Then, in **Amazon Machine Image (AMI)**:
- Select **Amazon Linux 2023 AMI**

Then — **this is the one people miss** — set **Architecture** to:

- **64-bit (Arm)**

**Why Arm matters.** The `t4g` family is Graviton, which is Arm. An x86 image on an Arm instance fails with `exec format error` — the container starts, prints nothing useful, and dies. Choosing Arm here is what keeps the instance and the images consistent.

**Expect:** the AMI name contains `al2023` and the summary says Arm.

### 2c. Instance type

- **Instance type:** `t4g.small`

The console will show a price near **$0.0112/hour** and will **not** say "Free tier eligible". That is correct and expected — this is not a free-tier size, and it costs $8.18/month.

### 2d. Key pair

This is your only way to log in. **It cannot be downloaded twice.**

- **Key pair name:** `academy-aws`
- **Key pair type:** RSA
- **Private key file format:** `.pem`

Click **Create key pair**. A file named `academy-aws.pem` downloads.

**Move it somewhere permanent and back it up.** If it is lost, the instance cannot be reached — the only fix is to build a new instance and move the Elastic IP to it. It will take 20 minutes and it will feel like an hour.

### 2e. Network settings

Click **Edit** (top-right of this section).

- **VPC:** leave as `vpc-... (default)`
- **Subnet:** `No preference`
- **Auto-assign public IP:** **Enable**
- **Firewall (security groups):** **Create security group**

Now the rules. **Delete the default SSH rule and re-add it with a narrower source.**

| Type | Protocol | Port | Source | What it allows |
|---|---|---|---|---|
| SSH | TCP | **22** | **My IP** | you, from this network only |
| HTTP | TCP | **80** | Anywhere (0.0.0.0/0) | certificate issuance, redirect to HTTPS |
| HTTPS | TCP | **443** | Anywhere (0.0.0.0/0) | the actual website |

- **Security group name:** `academy-web`
- **Description:** `academy web: 22 from admin IP, 80/443 from world`

**Why port 22 must not be `Anywhere`.** SSH open to the world is scanned within minutes and attacked continuously. Restricting it to your IP costs nothing to set and removes the entire category.

**Note the consequence honestly:** if your IP changes — different café, different home network, mobile hotspot — SSH stops working until you come back to this page and update the rule. That is one edit, and it is the correct trade.

**Ports 80 and 443 must be open to Anywhere.** Caddy obtains its HTTPS certificate by being reachable on port 80 from the internet. Closing 80 means no certificate, which means no HTTPS, which means the demo URL shows a browser warning.

**Do not add a rule for 8000, 3000, or 3001.** The application ports are never exposed to the internet; Caddy reaches them over Docker's internal network. Exposing them is how a database gets found.

### 2f. Configure storage

- **Size:** `20` GiB
- **Volume type:** **gp3**
- Leave encryption as default (on)

Then in **Advanced** (small link under the size):
- **Delete on termination:** **uncheck it** for the root volume

**Why uncheck.** By default AWS deletes the disk when the instance is deleted. That disk holds the whole environment. Unchecking means deleting the server by accident does not also delete the configuration, and the disk can be reattached.

**Cost of unchecking: nothing while the instance runs.** A detached leftover disk costs $1.60/month, which is a reminder, not a bill.

### 2g. Advanced details

**Leave everything alone.** Specifically do **not** enable:
- **Detailed monitoring** — an extra charge for finer graphs nobody will look at
- **Termination protection** — sounds safe, but it turns "delete this" into a two-step operation under pressure. The `DeleteOnTermination: false` setting above already protects the thing that matters.

### 2h. Launch

**Summary panel on the right should read:** `t4g.small` · `Amazon Linux 2023` · Arm · `academy-aws` · `academy-web` · 20 GiB gp3.

Click **Launch instance**, then **View all instances**.

**Expect:** `academy-prod` showing **Instance state: Running**, **Status check: 2/2 checks passed** within about 60 seconds.

**Stop if** status checks stay at 1/2 for more than five minutes. That is a network or image problem, and it is worth reporting rather than waiting.

### 2i. Verify — and this is the checkpoint that matters

Select `academy-prod` and read the **Details** tab:

- **Instance type** must say `t4g.small`
- **Architecture** must say `arm64`
- **Public IPv4 address** — note it, but it will **change** if the instance is ever stopped. That is why Step 3 exists.

If the architecture says anything other than `arm64`, **stop now** — terminate and redo Step 2b. Continuing produces a server that cannot run the images built for it.

---

## Step 3 — The Elastic IP

Everything in this project points at one address, in DNS, permanently. Instance IPs are not permanent: stop the instance and it comes back with a different one, and DNS points at nothing. **The Elastic IP is the fixed point.**

EC2 → left sidebar → **Network & Security** → **Elastic IPs** → **Allocate Elastic IP address**

- **Public IPv4 address pool:** Amazon's pool of IPv4 addresses
- Click **Allocate**

**Expect:** a new address appears, with the IPv4 shown.

**Then associate it — allocating alone is not enough:**

1. Select the new Elastic IP → **Actions** → **Associate Elastic IP address**
2. **Resource type:** Instance
3. **Instance:** `academy-prod`
4. **Private IP:** leave as shown
5. **Associate**

**Verify:** the Elastic IP list shows **Associated instance ID** = your instance, and the instance's *Public IPv4 address* now equals the Elastic IP.

**⚠️ Write the Elastic IP down. Every DNS record in the next step uses it.**

**Cost honesty, because AWS changed this and most guides are stale:** every public IPv4 address now costs **$0.005/hour — $3.60/month — whether it is attached or idle.** This has been true since February 2024. An Elastic IP is not free, and neither is a plain public IP on an instance. Budget **one** Elastic IP and **zero** idle ones.

---

## Step 4 — Wix DNS. Exact clicks, exact values.

**Nothing in this section is optional, and nothing outside it may be changed.** The zone holds Zoho mail, SES, Vercel sites and an Okta tenant; a misplaced edit stops company email.

### 4a — The one field everybody gets wrong

Wix's DNS table displays `learn.quintt.co.in` in the **Host name** column, but the field you type into is **the subdomain only**. Wix appends `.quintt.co.in` itself.

| What you type | What Wix creates |
|---|---|
| `learn` | `learn.quintt.co.in` ✅ |
| `www.learn` | `www.learn.quintt.co.in` ✅ |
| `api` | `api.quintt.co.in` ✅ |
| `learn.quintt.co.in` | `learn.quintt.co.in.quintt.co.in` ❌ **broken** |

**Type the subdomain. Never the whole domain.**

### 4b — THE FOUR CHANGES

**Elastic IP: `15.252.127.16`** (from Step 3).

---

**① REPLACE `learn`**

The existing row is a **CNAME** and it must become an **A**. Wix will not let you change a record's type in place, so this is **delete then add**:

1. In **CNAME (Aliases)**, find the row whose Host name is `learn.quintt.co.in`
2. Hover it → **delete** (trash icon). *Record the old value first:* `z3z90r3.quintt-academy-academy-frontend.fly.dev`
3. In the **A (Host)** section → **Add Record** (or `+ Add`):

| Field | Value |
|---|---|
| **Host name** | `learn` |
| **Value / Points to** | `15.252.127.16` |
| **TTL** | `1 Hour` |

4. **Save**

---

**② REPLACE `www.learn`**

Same procedure, same type change:

1. In **CNAME (Aliases)**, find `www.learn.quintt.co.in` → **delete**. *Old value to record:* `z3z90r3.quintt-academy-academy-frontend.fly.dev`
2. **A (Host)** → **Add Record**:

| Field | Value |
|---|---|
| **Host name** | `www.learn` |
| **Value / Points to** | `15.252.127.16` |
| **TTL** | `1 Hour` |

3. **Save**

---

**③ ADD `api` — this one is brand new**

There is no `api` record today. Without it the frontend loads and then calls a hostname that does not exist — the exact `undefined` failure the bundle check exists to prevent.

**A (Host)** → **Add Record**:

| Field | Value |
|---|---|
| **Host name** | `api` |
| **Value / Points to** | `15.252.127.16` |
| **TTL** | `1 Hour` |

**Save**

---

**④ DELETE the five stale Fly / Railway records**

All five point at services this deployment is leaving. Each is a lie to whoever debugs this next.

| Section | Host name | Current value |
|---|---|---|
| CNAME | `_acme-challenge.learn.quintt.co.in` | `learn.quintt.co.in.z3z90r3.flydns.net` |
| CNAME | `_acme-challenge.www.learn.quintt.co.in` | `www.learn.quintt.co.in.z3z90r3.flydns.net` |
| TXT | `_fly-ownership.learn.quintt.co.in` | `app-z3z90r3` |
| TXT | `_fly-ownership.www.learn.quintt.co.in` | `app-z3z90r3` |
| TXT | `_railway-verify.learn.quintt.co.in` | `railway-verify=a0f7ea89...` |

**These are safe to delete** because the new setup uses **HTTP-01**, which needs no DNS records at all.

### 4c — DO NOT TOUCH — read this list twice

| Record | Why |
|---|---|
| **`quintt.co.in`** and **`www.quintt.co.in`** (A → `213.188.213.251`) | the **Wix marketing site**. Changing these takes the company website down |
| **`academy.quintt.co.in`** (CNAME → `edu-os-frontend.fly.dev`) | **a different product.** Not ours, not this deployment |
| `app`, `portfolio`, `try` (CNAME → vercel) | live sites |
| `login` (CNAME → okta) | the identity tenant |
| `send`, `rsend`, `bounce-zem`, `send.auth` | email sending (SES / Zepto) |
| `_dmarc`, `19152323._domainkey`, `resend._domainkey`, `zmail._domainkey` | **email authentication. Deleting any one of these starts marking company mail as spam** |
| `quintt.co.in` MX ×3 (Zoho) | **company email stops** |
| `_acme-challenge.quintt.co.in`, `_acme-challenge.www.quintt.co.in` | belong to the marketing site's own certificate |
| `_fly-ownership.www.quintt.co.in` | marketing site |
| all `_vercel` TXT, `google-site-verification`, `openai-domain-verification`, `zoho-verification`, `subdomain-owner-verification` | domain verification. Removing them de-verifies the domain |
| **Nameservers `ns4/ns5.wixdns.net`** | **leave alone. No Route 53, no nameserver migration** |

### 4d — Verify before you close the tab

The DNS table should now show, and show only these new entries:

```
A     learn          15.252.127.16    1 Hour
A     www.learn      15.252.127.16    1 Hour
A     api            15.252.127.16    1 Hour
```

Count check: **three A records all reading `15.252.127.16`**, plus the two original `213.188.213.251` apex records = **five A records total**. If there are four, one of the three is missing. If there are six, a duplicate was created with the wrong host name.

Then, from a terminal, **wait up to one hour** and run:

```bash
for h in learn.quintt.co.in www.learn.quintt.co.in api.quintt.co.in; do
  printf '%-24s %s\n' "$h" "$(dig +short "$h" | tail -1)"
done
```

**Expect `15.252.127.16` on all three.** Cached answers may still show the old `fly.dev` value for up to an hour — that is propagation, not error.

**`https://learn.quintt.co.in` will now fail.** Connection refused, no certificate yet. **Expected. Do not debug it** — Caddy has not been started.

### 4e — Rollback, if the deploy fails on the day

Keep these two lines. Restoring them returns the previous working site **within an hour**, because the Fly app still exists and is only suspended:

```
CNAME   learn       → z3z90r3.quintt-academy-academy-frontend.fly.dev   1 Hour
CNAME   www.learn   → z3z90r3.quintt-academy-academy-frontend.fly.dev   1 Hour
```

**This is why the Fly apps are suspended, never destroyed.**

---

## Step 5 — The fifteen-minute verification before you tell anybody

Do these in order. Each one either passes visibly or gives you a specific thing to report.

| # | Check | Where | Expected |
|---|---|---|---|
| 1 | Instance running | EC2 → Instances | Running, **2/2 checks passed** |
| 2 | Instance type | EC2 → Details | `t4g.small` |
| 3 | Architecture | EC2 → Details | `arm64` |
| 4 | Elastic IP associated | EC2 → Elastic IPs | shows instance ID |
| 5 | Security group rules | EC2 → Security Groups → `academy-web` | 22 = your IP only · 80, 443 = 0.0.0.0/0 · **no other ports** |
| 6 | Nothing else running | EC2 → **Load Balancers** | **empty** |
| 7 | Nothing else running | VPC → **NAT Gateways** | **empty** |
| 8 | Nothing else running | RDS → **Databases** | **empty** |
| 9 | Bill so far | Billing → **Bills** | a few cents, not dollars |
| 10 | Budget exists | AWS Budgets | `academy-event`, $50 |

**Checks 6, 7 and 8 are the important ones.** They prove nothing expensive was created alongside the instance. An empty Load Balancers page and an empty NAT Gateways page are the two most reassuring screens in AWS.

**Report back:** the Elastic IP, the instance type, and the result of each of the ten checks. That is enough for the next step to be safe.

---

## Troubleshooting, in the language you will actually need

| What you see | What it means | What to do |
|---|---|---|
| Instance type shows "Free tier eligible" | you selected `t2.micro` or `t3.micro` | stop — terminate, redo Step 2c with `t4g.small` |
| "Architecture: x86_64" | you picked Arm in the wrong place | terminate and redo 2b; do not proceed |
| Status checks stuck at 1/2 | still booting, or a real problem | wait 5 minutes, then report |
| Can't SSH: "Connection timed out" | your IP changed, or the instance has no public IP | check your IP against the security group rule |
| Can't SSH: "Permission denied (publickey)" | wrong key file, or wrong username | username is `ec2-user` on Amazon Linux |
| A red banner about "no default VPC" | the account has no default networking | stop and report — this needs a VPC decision, not a workaround |
| Console keeps switching region | each service page has its own region selector | set it back to Mumbai, top-right |

---

## What you have when this is done

A running Mumbai server with 2 GB of memory and a permanent public address, reachable on 22 from your IP only and on 80/443 from the world. **Empty — no application on it yet.** That is correct: this runbook builds the house, `BUILD-AWS-013` moves the furniture in.

**Next, and not in this document:** install Docker and Caddy, pull the two images, point DNS, obtain the certificate. That is Steps 4–6 of `BUILD-AWS-013`, and it needs the recon output from its Step 0 — specifically **which port the frontend container actually listens on**, which is unknown until somebody reads `academy-infra/docker/compose.aws.yml`.

**Do not install anything on the server from this page.** Finish, verify the ten checks, report, and wait.
