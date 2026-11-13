---
title: "AUDIT-RDS-003 — Aurora content verification and exposure facts (read-only)"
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
  - "[[AUDIT-RDS-002-post-cutover-verification-v1.0]]"
  - "[[AUDIT-RDS-002-Results-2026-11-13-R2-v1.0]]"
  - "[[OPS-ACCESS-001-mac-access-prep-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/AUDIT-RDS-003-aurora-content-verification-v1.0.md"
tags: [build-packet, audit, read-only, aurora, phase-2]
---

# AUDIT-RDS-003 — Aurora Content Verification and Exposure Facts

> **Purpose.** Run 2 of [[AUDIT-RDS-002-post-cutover-verification-v1.0]] established that Aurora
> is provisioned but both services still point at Supabase — **so the Aurora database has never
> been read**. This packet answers exactly two questions, and both gate every Phase 2 BUILD
> packet (N-590 onward):
>
> **Q1 — Content:** does `academy-prod` (Aurora) contain the migrated production data — i.e. is
> it at parity with the Supabase numbers measured 13 Nov (baseline table below)?
> **Q2 — Exposure:** is that database reachable from the internet — `PubliclyAccessible`, and is
> any of its security groups the `default` SG that has tcp/5432 open to `0.0.0.0/0`
> (finding R2B-F4)?
>
> **Read-only** per [[Audit-Packet-Standard-v1.0]] §2 — the six rules apply verbatim; rule 2
> bites hardest here: **RDS credentials are consumed in place and never printed.** Declared
> exceptions, same class as RDS-002: the ephemeral `docker run --rm postgres:16-alpine` client on
> the box, and one SSH local port-forward held only for the duration of PATH 2.

---

## The six rules (verbatim, per the standard)

1. Read-only; no writes, installs, deploys, restarts, pushes, migrations. A step that appears to
   need a write is a stop-and-report, not an improvisation.
2. No secrets. Names only in output. Database URLs/passwords live only inside shell variables.
3. Verbatim output between markers; no summarising inside them.
4. No fixes; errors are pasted and execution continues.
5. Respect `| head -N` and `--query` bounds.
6. No `~/.ssh`/`~/.aws` contents, no `.env` **values**, no repos beyond the five named. Never
   invent a result.

Prefix every `aws` call with `AWS_PROFILE=AdministratorAccess-486208158119 AWS_REGION=ap-south-1`.

## Step 0 — Preflight

```bash
date -u; whoami; pwd
git -C academy-api rev-parse HEAD
aws sts get-caller-identity --query '{Account:Account,Arn:Arn}' --output table
```

Account must be `486208158119` (differs → stop; unverifiable → continue-as-PARTIAL per the v1.1
rule in RDS-002).

## Step 1 — Exposure facts (answers Q2, all read-only)

```bash
aws rds describe-db-instances --region ap-south-1 --query "DBInstances[*].{id:DBInstanceIdentifier,public:PubliclyAccessible,class:DBInstanceClass,sgs:VpcSecurityGroups[].VpcSecurityGroupId,subnet_group:DBSubnetGroup.DBSubnetGroupName}" --output table
aws rds describe-db-clusters --region ap-south-1 --query "DBClusters[*].{id:DBClusterIdentifier,sgs:VpcSecurityGroupIds[].VpcSecurityGroupId,port:Port}" --output table
aws ec2 describe-network-interfaces --region ap-south-1 --filters "Name=group-id,Values=sg-0226d0313ce945f4c" --query "NetworkInterfaces[*].{id:NetworkInterfaceId,type:InterfaceType,desc:Description,attachment:Attachment.InstanceId}" --output table
aws ec2 describe-security-groups --region ap-south-1 --group-ids sg-0226d0313ce945f4c --output table
```

**Reading:** if the Aurora instance holds `sg-0226d0313ce945f4c` **and** `public=True`, the
production database is internet-reachable — that is a `SEVERITY: HIGH` line in the bundle (still
no fix here; the fix is a separate authorized ops packet). If unattached or not public, the
5432-rule finding downgrades to hygiene debt under E3/N-614. Record which.

## Step 2 — Credential discovery (names only; three sources, in order)

**2a. Box-side staged names** (the cutover runbook may have left an RDS credential staged in the
container environment):

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'docker exec docker-api-1 printenv | cut -d= -f1 | sort'
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'ls -1 /home/ec2-user/docker 2>/dev/null | head -20'
```

(Names and file names only — the second line may reveal a compose env file *name*; its contents
stay unread.)

**2b. SSM parameter names** (Mac; names and types only):

```bash
aws ssm get-parameters-by-path --path /academy/prod --recursive --query "Parameters[].{name:Name,type:Type}" --output table
```

**2c. Local runbook references** (code text only — the grep proves which env-var name the
migration runbook expected):

```bash
grep -rn "RDS\|AURORA" academy-platform/scripts 2>/dev/null | grep -ioE "[A-Z_]*(RDS|AURORA)[A-Z_]*" | sort -u | head
```

## Step 3 — The Aurora content read (three paths, in order; one must succeed or Q1 = not measured)

**PATH 1 — staged box credential.** If 2a surfaced an RDS-class variable name (e.g. anything
`*RDS*`, `*AURORA*`), consume it in place on the box (name substituted, never echoed):

```bash
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'U="$(docker exec docker-api-1 printenv <NAME> 2>/dev/null)"; [ -n "$U" ] && docker run --rm postgres:16-alpine psql "$U" -X -A -t -c "SELECT version();" || echo NO_STAGED_RDS_URL'
```

A `PostgreSQL 17.9 … aurora` (or similar) version line also independently confirms which engine
the credential reaches. If it prints `NO_STAGED_RDS_URL`, PATH 2.

**PATH S — the human paste (primary, added in v1.1).** Run 1 proved no credential is persisted
*anywhere* (container env, SSM, Secrets Manager, box env dirs, runbook naming — all negative
[[AUDIT-RDS-003-Results-2026-11-13-v1.0]] R3-F3). So the credential comes from the one place it
lives: the person who created the cluster. The **operator** types this line into opencode's
shell, substituting the real values:

```bash
PGURL='postgresql://<user>:<password>@academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432/<db>'   # operator pastes; NEVER echoed
```

If only the password is in human custody, the operator pastes `RSPW='<password>'` instead and
opencode assembles `PGURL="postgresql://<user>:${RSPW}@…/<db>"` using user/db discovered without
reading a value (PATH 1 names, 2c naming, or the operator states them). Opencode never echoes the
variable; the paste itself is the operator's act and appears in no output block. Direct connect
from the Mac (`psql "$PGURL" …`) is legal **only while SEC-EXPOSE-001 has not yet closed public
access**; afterwards, route through PATH T below.

**PATH T — tunnel variant of PATH S (post-closure).** Same credential, different transport:
`ssh … -N -L 15432:academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432 ec2-user@15.252.127.16 & TUN=$!`
then `PGURL` rewritten to `127.0.0.1:15432` in-memory; `kill $TUN` afterwards, echoing only
`tunnel closed`.

**PATH 2 — SSM SecureString + SSH tunnel (secondary — run 1 found `/academy` empty; keep for the
hygiene record).** From **2b**, pick the candidate parameter that reads
as the RDS URL. On the Mac:

```bash
V="$(aws ssm get-parameter --name "<PARAM-NAME>" --with-decryption --query Parameter.Value --output text)"; [ -n "$V" ] || echo PARAM_EMPTY_OR_DENIED
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -N -L 15432:academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432 ec2-user@15.252.127.16 & TUN=$!; sleep 3; echo "tunnel pid $TUN"
```

If the parameter holds a raw password rather than a full URL, assemble
`PGURL="postgresql://<user>:${V}@127.0.0.1:15432/<db>"` with the `<user>`/`<db>` taken from the
runbook naming found in 2c — and if user/db are not discoverable without reading a value, stop
this path and go to PATH 3. **The variable is never echoed; the assembled URL is never echoed.**

**PATH 3 — not measured.** State exactly which source lacks the credential — and, after v1.1,
whether the human paste was declined/unavailable. A valid outcome only when the human could not
paste either; it reroutes the question to the Founder's console.

**Queries (whichever path connected; identical set so the parity table is mechanical):**

```bash
psql "$PGURL" -X -A -t -c "SELECT count(*) || ' rows, head ' || max(version) FROM supabase_migrations.schema_migrations;"
psql "$PGURL" -X -A -t -c "SELECT 'progress', count(*) FROM progress UNION ALL SELECT 'certificates', count(*) FROM certificates UNION ALL SELECT 'enrollments', count(*) FROM enrollments UNION ALL SELECT 'assessment_attempts', count(*) FROM assessment_attempts UNION ALL SELECT 'lessons', count(*) FROM lessons UNION ALL SELECT 'modules', count(*) FROM modules UNION ALL SELECT 'programmes', count(*) FROM programmes UNION ALL SELECT 'assessment_items', count(*) FROM assessment_items UNION ALL SELECT 'activity_submissions', count(*) FROM activity_submissions ORDER BY 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS active_without_grant FROM enrollments WHERE status='active' AND granted_by IS NULL;"
psql "$PGURL" -X -A -t -c "SELECT programme, count(*) FROM modules GROUP BY programme ORDER BY 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS chunks FROM chunks;"
psql "$PGURL" -X -A -t -c "SELECT vector_dims(embedding) FROM chunks LIMIT 1;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS auth_users FROM auth.users;"
psql "$PGURL" -X -A -t -c "SELECT count(*) AS public_tables FROM information_schema.tables WHERE table_schema='public';"
```

Then close the tunnel: `kill $TUN 2>/dev/null; echo tunnel closed`.

**Parity baseline (Supabase, measured 13 Nov — the target Aurora must match or explain):**
ledger 66 rows / head `20261106120000` · progress 70 · certificates 1 · enrollments 17 ·
assessment_attempts 370 · lessons 25 · modules 2 (`ai_governance` only) · programmes 2 ·
activity_submissions 16 · assessment_items 375 · `active_without_grant` 0 · chunks 1153 ·
dims 768 · `auth.users` 46. Missing tables or a missing ledger mean "schema never applied";
equal heads with equal counts mean "content parity ✓"; equal schema with lower counts means
"partial migration" — say which, verbatim.

## Step 4 — Evidence bundle

Between `BEGIN AUDIT-RDS-003` / `END AUDIT-RDS-003`: the ten parts as in RDS-002 §6 (Environment;
Base; Toolchain; Inventory — Step 1 tables; Claims — Q1 parity, Q2 exposure; Gaps; Deviations;
Negative evidence — "no RDS credential found in any names survey" or "no staged RDS env name", as
applicable; Not examined; Contradictions), then the verdict table:

| Question | Answer |
|---|---|
| Path used | 1 / S / T / 2 / 3 (not measured) |
| Aurora engine reached | the `version()` line, or n/a |
| Ledger head on Aurora = disk head `20261106120000`? | yes / no + value |
| Counts parity vs the Supabase baseline? | per-row table of actuals |
| chunks present on Aurora? dims? | the numbers |
| `auth.users` presence on Aurora? | count / schema-missing error verbatim |
| **Q1: Aurora contains the migrated production data?** | **YES (parity) / PARTIAL (say what) / NO (empty or missing) / NOT MEASURED** |
| `PubliclyAccessible`? | True / False |
| Aurora SG attachments | the id list |
| Anyone on `sg-0226d0313ce945f4c`? | the ENI list |
| **Q2: production DB internet-reachable?** | **YES — SEVERITY HIGH / NO / UNKNOWN + why** |

## Rules remainder

Read-only throughout; declared exceptions named at the top. No fixes — the 5432 finding is
output, not a repair. The returned bundle is relayed to the vault chat unedited; authenticity is
witnessed by the human on the machine, consistency is checked by the vault agent.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | Run-1 evidence ([[AUDIT-RDS-003-Results-2026-11-13-v1.0]]): **no RDS credential exists anywhere inventoried** — SSM `/academy/**`, Secrets Manager, box env dirs and runbook naming all negative — so PATH 2's premise was empty. Added **PATH S (operator paste of the writer credential, never echoed)** as the primary route and **PATH T** (same over an SSH tunnel, for the post-SEC-EXPOSE-001 posture where the writer is no longer public); PATH 2 kept as a negative-evidence hygiene survey. Verdict path set extended (1/S/T/2/3). Q2 was answered by run 1 (YES — SEVERITY HIGH → SEC-EXPOSE-001/N-619); the rerun is Q1-focused. | AG via session |
| v1.0 | 2026-11-13 | Initial packet, authored the hour run 2 landed. Two questions only: Aurora content parity vs the 13-Nov Supabase baseline (three credential paths in order — staged box env, SSM+SSH tunnel, not-measured), and the exposure facts deciding the severity of R2B-F4 (default-SG tcp/5432 world-open). Gates N-590–N-592 and every later Phase 2 BUILD packet. | AG via session |
