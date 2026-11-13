---
title: "AUDIT-RDS-002 — Post-Cutover Verification and Service Posture (read-only)"
type: audit
status: living
version: v1.1
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - engineer
related:
  - "[[Audit-Packet-Standard-v1.0]]"
  - "[[AUDIT-RDS-001-ledger-reconciliation-v1.0]]"
  - "[[AUDIT-RDS-002-Results-2026-11-13-v1.0]]"
  - "[[OPS-ACCESS-001-mac-access-prep-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-002-post-cutover-verification-v1.0.md"
tags: [build-packet, audit, read-only, rds, phase-2, cutover]
---

# AUDIT-RDS-002 — Post-Cutover Verification and Service Posture

> **Purpose.** Phase 1 (RDS cutover, tracker N-576) is recorded DONE on the Founder's statement.
> This packet converts that from stated to **measured**, and measures the precondition for
> Phase 2 workstream A: **which database the running services actually point at today.**
> It supersedes [[AUDIT-RDS-001-ledger-reconciliation-v1.0]] for the post-cutover purpose —
> that packet targeted the Supabase-side ledger before the cutover.
>
> **Read-only.** No writes, no installs, no deploys, no restarts, no pushes, no migrations.
>
> **RUNS ON:** the Founder's Mac (opencode workspace — the five repos + AWS CLI live there),
> the EC2 box over SSH, and the public internet for the edge checks.

---

## The six rules (per [[Audit-Packet-Standard-v1.0]] §2, verbatim)

1. **Read-only.** Create, modify, move or delete nothing. No commit, push, install, migrate,
   deploy, restart or configuration change. If a step appears to require a write, stop and
   report the step number. (The single declared exception is the ephemeral read-only psql
   client container in Step 3-FB — an `ssh … docker run --rm` that holds no state; if you
   judge it a write, skip it and record Part 9 instead.)
2. **No secrets.** Never print the value of an environment variable, token, key, password or
   connection string. Names only. If output might contain a credential, redact it and say so.
   **The database URL is consumed in place and is never printed.**
3. **Verbatim output.** Paste raw stdout/stderr between BEGIN/END markers. No summarising,
   reformatting or commentary inside the markers.
4. **No fixes.** If a command fails, paste the error and continue. Do not repair anything.
5. **Respect the bounds.** Where a command ends in `| head -N` or a `--query`, do not remove it.
6. **Stay inside bounds.** Do not read `~/.ssh`, `~/.aws` contents, `.env` values, or
   repositories other than the five named here.

---

## Step 0 — Preflight (environment and identity)

```bash
date -u; whoami; pwd; uname -a
aws --version
aws sts get-caller-identity --query '{Account:Account,Arn:Arn}' --output table
psql --version || echo "psql missing — use Step 3-FB"
```

**Expected:** an AWS CLI 2.x; the account is `486208158119`. If the account **differs**, stop —
every later number would describe the wrong estate. If the account is instead **unverifiable**
(run-1 evidence: SSO token expired, refresh failed), do not log in mid-packet — credential
refresh is operator preparation outside this packet ([[OPS-ACCESS-001-mac-access-prep-v1.0]]).
Continue, paste the error verbatim, mark every estate-dependent part as not measured, and
return the run as PARTIAL; PARTIAL with verbatim errors is a valid audit outcome.
Note from run 1: this machine's CLI needs `AWS_PROFILE=AdministratorAccess-486208158119
AWS_REGION=ap-south-1` prefixed on every `aws` call.

---

## Step 1 — AWS estate facts (settles the Aurora-vs-RDS question and the cost base)

```bash
aws rds describe-db-instances --region ap-south-1 --query "DBInstances[*].{id:DBInstanceIdentifier,engine:Engine,ver:EngineVersion,class:DBInstanceClass,storage:AllocatedStorage,endpoint:Endpoint.Address,port:Endpoint.Port,backup_retention:BackupRetentionPeriod,multi_az:MultiAZ,encrypted:StorageEncrypted,status:DBInstanceStatus}" --output table
aws rds describe-db-clusters --region ap-south-1 --query "DBClusters[*].{id:DBClusterIdentifier,engine:Engine,ver:EngineVersion,endpoint:Endpoint,reader:ReaderEndpoint,backup_retention:BackupRetentionPeriod,encrypted:StorageEncrypted,status:Status}" --output table
aws ec2 describe-instances --region ap-south-1 --query "Reservations[*].Instances[*].{id:InstanceId,type:InstanceType,state:State.Name,name:Tags[?Key=='Name']|[0].Value}" --output table
aws ec2 describe-addresses --region ap-south-1 --query "Addresses[*].{ip:PublicIp,instance:InstanceId}" --output table
aws ec2 describe-security-groups --region ap-south-1 --query "SecurityGroups[*].{id:GroupId,name:GroupName,inbound:IpPermissions[].{proto:IpProtocol,from:FromPort,to:ToPort,cidrs:IpRanges[].CidrIp}}" --output table
aws s3 ls
aws ecr describe-repositories --region ap-south-1 --query "repositories[*].repositoryName" --output table
aws ses get-send-quota --region ap-south-1 --output table
aws cognito-idp describe-user-pool --region ap-south-1 --user-pool-id ap-south-1_EnA8V10rK --query "UserPool.{name:Name,status:Status,mfa:MfaConfiguration,estimated_users:EstimatedNumberOfUsers}" --output table
aws ce get-cost-and-usage --region us-east-1 --time-period Start=2026-11-01,End=2026-11-14 --granularity MONTHLY --metrics UnblendedCost --query "ResultsByTime[*].Total.UnblendedCost.{unit:Unit,amount:Amount}" --output table
```

**Expected:**

- Exactly one database resource, endpoint host
  `academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com`, port 5432. **Record the
  engine verbatim** (`postgres` vs `aurora-postgresql`) — the tracker flagged the `cluster-`
  endpoint naming against ADR §8.3's vanilla-RDS ~$14–20/mo pricing.
- EC2: `academy-prod` `i-0579175ec2a89dfcf`, running, **t4g.medium** (upscaled 12 Nov from the
  t4g.small of N-141). **No GPU instance should exist** — N-601 is unstarted Phase 2 work.
- Addresses: exactly one public IPv4, `15.252.127.16` (N-140).
- S3: **no voiceover bucket** (that is the expected absence — C1/N-599 is not started).
- SES: `Max24HourSend` 50000.0, `MaxSendRate` 14.0 (N-587).
- Cognito: pool exists, MFA `OFF` (per the plan's console record).
- Cost Explorer is `us-east-1`; if the call is denied, paste the error verbatim (rule 4).

---

## Step 2 — Repository posture (each of the five repos, in turn)

For each of `academy-platform`, `academy-api`, `academy-frontend`, `academy-tutor`,
`academy-infra` (`cd` into the repo root on this machine first):

```bash
git rev-parse HEAD; git rev-parse --abbrev-ref HEAD; git status --porcelain | wc -l; git log --oneline -3
```

Then in `academy-platform` only, the chain census:

```bash
ls -1 supabase/migrations | wc -l
ls -1 supabase/migrations | tail -8
ls -1 supabase/migrations | sed -E 's/^([0-9]+)_.*$/\1/' | sort | uniq -d | head
```

Back in the folder holding the five repositories, the branch and pending-work facts (read-only;
uses the locally recorded `origin/main`, no fetch):

```bash
git -C academy-api merge-base --is-ancestor $(git -C academy-api rev-parse HEAD) $(git -C academy-api rev-parse origin/main) && echo API_HEAD_ON_ORIGIN_MAIN || echo API_HEAD_NOT_ON_ORIGIN_MAIN
git -C academy-platform status --porcelain
git -C academy-api status --porcelain
git -C academy-tutor status --porcelain
```

(File names only, never contents.) **Expected:** branches and dirty counts are recorded as
found — run 1 found api on `build-027-offers` with that exact HEAD publicly deployed, which is
parity, not a violation; the ancestry line settles whether that work has reached `main`. The
chain has no duplicate version numbers (the `uniq -d` output is **empty** — one of the two
absence checks; N-365's defect was exactly this).

---

## Step 3 — The N-576 post-check: RDS content read

**Secret discipline:** the read-only database URL is sourced once into a shell variable and
never printed. Every output is counts and versions only.

```bash
# Operator: place the read URL into PGURL by whatever means the machine already has
# (deploy env on the box, or the vault-recorded Supabase read credential pattern).
# VERIFY NO ECHO: the next line must print nothing but OK if set
[ -n "$PGURL" ] && echo OK || echo "PGURL unset — use Step 3-FB"
```

Queries (run each; all bounded by construction):

```bash
psql "$PGURL" -X -A -t -c "SELECT count(*) || ' rows, head ' || max(version) FROM supabase_migrations.schema_migrations;"
psql "$PGURL" -X -A -t -c "SELECT 'progress', count(*) FROM progress UNION ALL SELECT 'certificates', count(*) FROM certificates UNION ALL SELECT 'enrollments', count(*) FROM enrollments UNION ALL SELECT 'assessment_attempts', count(*) FROM assessment_attempts UNION ALL SELECT 'lessons', count(*) FROM lessons UNION ALL SELECT 'modules', count(*) FROM modules UNION ALL SELECT 'programmes', count(*) FROM programmes UNION ALL SELECT 'assessment_items', count(*) FROM assessment_items UNION ALL SELECT 'activity_submissions', count(*) FROM activity_submissions ORDER BY 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS active_without_grant FROM enrollments WHERE status='active' AND granted_by IS NULL;"
psql "$PGURL" -X -A -t -c "SELECT programme, count(*) FROM modules GROUP BY programme ORDER BY 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS chunks FROM chunks;"
psql "$PGURL" -X -A -t -c "SELECT vector_dims(embedding) FROM chunks LIMIT 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS auth_users FROM auth.users;"
```

**Expected:**

- Ledger head equals the disk head from Step 2 (this is the B-27 reconciliation the cutover
  claimed to carry).
- Content counts at or near the §8.2 baseline measured 3 Nov on Supabase: **progress 70 ·
  certificates 1 · enrollments 16 · assessment_attempts 280 · lessons 25** (growth since is
  fine; record what is there). `active_without_grant` = **0**. `programmes` = 2.
- `chunks` ≈ 1,153 and every `vector_dims` = **768** (N-575; the model never changed).
- `auth.users` ≈ 45. **If the `auth` schema does not exist on RDS, do not fix it — record the
  error verbatim; that is a finding about what the cutover carried, not a failure of this packet.**

**3-FB — fallback if the Mac cannot reach the database** (a timeout on the first `psql` — the
RDS security group legitimately allows only the app box):

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'docker ps --format "{{.Names}}"'
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv DATABASE_URL 2>/dev/null)"; [ -n "$U" ] || U="$(docker exec docker-api-1 printenv SUPABASE_DB_URL 2>/dev/null)"; [ -n "$U" ] || { echo NO_DB_URL_IN_CONTAINER; exit 0; }; docker run --rm postgres:16-alpine psql "$U" -X -A -t -c "SELECT count(*) AS ledger_rows, max(version) AS head FROM supabase_migrations.schema_migrations;"' 2>&1 | head -5
```

If the fallback runs, re-run every Step 3 query the same way. If the SSH key path differs or the
connection times out — run-1 evidence: port-22 `/32` drift with a new Mac egress IP, the
[[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]] recurrence — record it in Part 9 and continue.
**The URL never appears in any output.**

---

## Step 4 — Service posture: what the running containers point at (the A1/A3 precondition)

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'docker ps --format "{{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}"'
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'docker exec docker-api-1 sh -c '"'"'u="$DATABASE_URL"; [ -z "$u" ] && u="$SUPABASE_DB_URL"; [ -z "$u" ] && { echo CLASS=EMPTY; exit 0; }; case "$u" in *rds.amazonaws.com*) echo CLASS=RDS;; *supabase*) echo CLASS=SUPABASE;; *) echo CLASS=OTHER;; esac'"'"''
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'docker ps --format "{{.Names}}" | grep -i tutor || echo NO_TUTOR_CONTAINER'
```

If the tutor container exists under a different compose name, repeat the class probe against it
(same one-liner, different container name). If `docker-api-1` is named differently, use the name
from the first command.

**Expected (record actual, either way):** `CLASS=RDS` for the api if the Phase 1 flip included
the services; `CLASS=SUPABASE` means workstream A has live, urgent work (production is still
being served off a database the programme intends to decommission). Also record whether the
**tutor** container's database env class matches. Classify only — the value is never printed.

Edge checks from the Mac (public, no credentials):

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://learn.quintt.co.in/auth
curl -s https://api.quintt.co.in/health | head -c 400; echo
curl -s -o /dev/null -w "%{http_code}\n" https://learn.quintt.co.in/tutor/health
curl -s -o /dev/null -w "%{http_code}\n" https://learn.quintt.co.in/tutor/
curl -s -o /dev/null -w "%{http_code}\n" https://learn.quintt.co.in/tutor/v1/health
curl -s https://learn.quintt.co.in/tutor/v1/health | head -c 200; echo
```

**Expected:** frontend 200; API 200 with a JSON body carrying a commit sha (N-102). The tutor
route statuses are recorded verbatim — run-1 evidence (R2-F2): the tutor answers **only** under
`/tutor/v1/*`, so bare-path 404s measure routing shape, not tutor health. N-612 owns making the
URL final; a 404 or 502 anywhere here is a measurement, not a defect of this packet.

---

## Step 5 — Negative evidence: the endpoint must not be committed anywhere

In the folder holding the five repositories:

```bash
grep -rn "cv0uuouw4aqm" academy-api academy-frontend academy-tutor academy-platform academy-infra 2>/dev/null | head
grep -rn "BEDROCK_MANTLE_API_KEY" academy-api academy-frontend academy-tutor academy-platform academy-infra 2>/dev/null | head
```

**Expected (re-rated on run-1 evidence R2-F5):** the endpoint grep must be **empty** — the RDS
endpoint belongs in environment configuration, never in code. For `BEDROCK_MANTLE_API_KEY`:
**names inside `academy-infra/deploy/` are the known R-14 ledger state** (SSM parameter name,
provenance `UNKNOWN`/`BLOCKED`, `os.environ/` references in litellm/config.yaml) and are NOT a
failure; a finding is a **value-like string anywhere**, or any hit **outside**
`academy-infra/deploy/`. The vault's working belief is still that the IAM instance role carries
auth (ADR-ENG-003, N-109) — whether litellm still consumes a static key at runtime is an open
question measurable only on the box, not by this grep.

---

## Step 6 — Evidence bundle (all ten parts, plus the two extras)

Paste everything between `BEGIN AUDIT-RDS-002` and `END AUDIT-RDS-002`:

1. **Environment** — Step 0 output (date UTC, operator, machine, cwd, AWS account).
2. **Base** — per-repo HEAD / branch / dirty-count / last-three-commits from Step 2.
3. **Toolchain** — `aws --version`, `psql --version`, docker presence on the box.
4. **Inventory** — Step 1 tables (RDS, EC2, EIPs, SGs, S3, ECR), Step 4 container table.
5. **Claims under test** — tracker rows: N-576 (ledger head vs disk head + content baseline),
   N-575 (768 dims), N-574 (tutor edge answers), N-587 (SES quota), N-141/N-140 (instance +
   single EIP), A1/A3 precondition (container class probe).
6. **Gaps** — anything the packet asked that the estate does not contain (e.g. `auth` schema
   absent on RDS).
7. **Deviations** — anything found unasked (a second instance, a surprise bucket, a GPU box).
8. **Negative evidence** — Step 5 (both greps empty) and Step 1's absent voiceover bucket.
9. **Not examined** — what could not be reached (SSH, psql path, CE permission), stated plainly.
10. **Contradictions** — where the estate disagrees with the vault (endpoint class vs ADR §8.3
    pricing; container class vs the belief the flip is complete).

**Extra Part 11 — the verdict row, filled from the output above:**

| Question | Answer from output |
|---|---|
| Ledger head on RDS = disk head? | yes / no + the two values |
| §8.2 baseline within drift? | yes / no + the count line |
| Corpus dims | the number |
| api container class | RDS / SUPABASE / OTHER / EMPTY |
| tutor container class | RDS / SUPABASE / OTHER / EMPTY / NO_TUTOR_CONTAINER |
| RDS engine + class + storage | verbatim |
| One EIP, one box, no GPU? | yes / no |
| API HEAD on origin/main? | API_HEAD_ON_ORIGIN_MAIN / API_HEAD_NOT_ON_ORIGIN_MAIN / not measured |
| Tutor public path prefix? | /tutor/v1/* only / bare path also / unreachable |
| **N-576 verified by measurement?** | **YES / NO / PARTIAL + why** |

---

## Rules remainder

- **Read-only throughout.** The one exception is named at the top (3-FB's ephemeral client).
- If any command would print a credential, redact and say so.
- **Do not fix anything.** Every surprise is output, not a repair.
- The output is relayed back to the vault chat **unedited** by the human; the vault agent checks
  arithmetic and internal consistency; authenticity is witnessed by the human on the machine.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | Revised on run-1 evidence ([[AUDIT-RDS-002-Results-2026-11-13-v1.0]]). Step 0 gains the unverifiable-account rule (continue, mark PARTIAL — run 1 proved the value) and the machine's `AWS_PROFILE`/`AWS_REGION` prefix note. Step 1 unchanged. Step 2 gains api HEAD↔origin/main ancestry and `git status --porcelain` name listings (build-packet bases need them; run 1 found api on `build-027-offers` deployed at parity). SSH calls gain `-o BatchMode=yes -o ConnectTimeout=10` and the port-22 IP-drift trap is named. Step 4 adds the `/tutor/v1/health` probes from the run's accepted extra (tutor answers only under `/v1`, R2-F2). Step 5 expectation re-rated per R2-F5: Mantle-key names inside `academy-infra/deploy/` are the known R-14 ledger state; a finding is now a *value* anywhere or any hit outside that path. Verdict row gains two rows (API head on main; tutor public path prefix). Packet is unchanged in kind: read-only, no secrets, verbatim output. | AG via session |
| v1.0 | 2026-11-13 | Initial packet at Phase 2 entry. Six read-only steps: preflight/identity; AWS estate (RDS engine-class-cost question, EC2/EIP/SG/S3/ECR/SES/Cognito/CE); five-repo posture + chain census; the N-576 post-check (ledger vs disk head, §8.2 content baseline, corpus dims, auth presence) with the ephemeral-client box fallback; the A1/A3 service-posture class probe plus public edge checks; two absence checks (endpoint not in code, no static Mantle key). Ten-part bundle plus a verdict row. Supersedes AUDIT-RDS-001 for the post-cutover purpose. | AG via session |
