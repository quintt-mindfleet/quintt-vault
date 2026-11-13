---
title: "SEC-EXPOSE-001 — Close public 5432: revoke the world rule + disable PubliclyAccessible"
type: ops
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - masterpod
  - engineer
related:
  - "[[AUDIT-RDS-003-aurora-content-verification-v1.0]]"
  - "[[AUDIT-RDS-002-Results-2026-11-13-R2-v1.0]]"
  - "[[OPS-ACCESS-001-mac-access-prep-v1.0]]"
  - "[[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/SEC-EXPOSE-001-db-public-access-closure-v1.0.md"
tags: [build-packet, ops, security, rds, aurora, security-group]
---

# SEC-EXPOSE-001 — Close the database to the internet

> **Purpose.** AUDIT-RDS-003 measured **Q2 = YES, SEVERITY HIGH**: the production Aurora is
> internet-reachable — `PubliclyAccessible=True`, instance attached to the **default** SG
> (`sg-0226d0313ce945f4c`) which has inbound `tcp/5432 → 0.0.0.0/0`, a public EIP
> (`13.232.130.144`) on the RDS ENI (`eni-0d3f661920a1a872c`), and a live TCP handshake to
> 5432 succeeded from the Founder's Mac. The R2B-F4 severity question is answered; **the
> narrow expedited fix now leaves ahead of E3/N-614** (exactly the carve-out the tracker note
> allowed). This packet is that fix.
>
> **EXPEDITE — run it in the same window as the audit.** A live production database listening
> on a world-open port is not a "next session" item.
>
> **Exactly TWO authorized writes:** (W1) revoke the `0.0.0.0/0` tcp/5432 rule from
> `sg-0226d0313ce945f4c`; (W2) set `PubliclyAccessible=false` on `academy-prod-instance-1`.
> **Nothing else changes:** no other SG rule, no EIP disassociation, no parameter touches, no
> reboot/stop/replace of anything. The EC2 boxes are untouched; **port 22 is untouched** —
> the BUILD-OPS-024 trap is not re-sprung.

---

## Halt rules (stop, paste, and wait)

1. `sts` account ≠ `486208158119` → stop.
2. The full describe of the SG shows **more, or different, tcp/5432 rules than the one
   `0.0.0.0/0` rule** → paste and stop (do not revoke anything else).
3. The tcp/5432 rule is **absent** → someone fixed it between measurements; verify with the
   truth table, report, stop.
4. Any write returns an error → paste verbatim, stop; do not retry in a loop.
5. `modify-db-instance` shows a **pending-reboot** class of pending change in the AFTER status
   (would indicate you touched the wrong parameter) → paste and stop.

## Steps

### Step 0 — identity

```bash
AWS_PROFILE=AdministratorAccess-486208158119 aws sts get-caller-identity --query '{Account:Account,Arn:Arn}' --output table
```

Prefix **every** aws call with `AWS_PROFILE=AdministratorAccess-486208158119 AWS_REGION=ap-south-1`.

### Step 1 — BEFORE snapshot (paste in full)

```bash
aws ec2 describe-security-groups --group-ids sg-0226d0313ce945f4c --query "SecurityGroups[0].IpPermissions" --output table
aws rds describe-db-instances --db-instance-identifier academy-prod-instance-1 --query "DBInstances[0].{public:PubliclyAccessible,sgs:VpcSecurityGroups[].VpcSecurityGroupId,status:DBInstanceStatus,caz:AvailabilityZone}" --output table
```

### Step 2 — W1: revoke the world rule

```bash
aws ec2 revoke-security-group-ingress --group-id sg-0226d0313ce945f4c --ip-permissions "IpProtocol=tcp,FromPort=5432,ToPort=5432,IpRanges=[{CidrIp=0.0.0.0/0}]"
```

### Step 3 — W2: disable PubliclyAccessible

```bash
aws rds modify-db-instance --db-instance-identifier academy-prod-instance-1 --no-publicly-accessible --apply-immediately
```

This restarts the DB's network attachment only — the DB **engine keeps running**, and nothing
production-impacting follows, because the run-2 measurement proves **no production service
consumes this database** (both containers CLASS=SUPABASE). If `DBInstanceStatus` were anything
other than `available` at Step 1, paste and stop instead (halt rule extension).

### Step 4 — AFTER snapshot + poll (paste in full)

```bash
aws ec2 describe-security-groups --group-ids sg-0226d0313ce945f4c --query "SecurityGroups[0].IpPermissions" --output table
aws rds describe-db-instances --db-instance-identifier academy-prod-instance-1 --query "DBInstances[0].{public:PubliclyAccessible,status:DBInstanceStatus}" --output table
aws rds wait db-instance-available --db-instance-identifier academy-prod-instance-1 && echo MODIFICATION_APPLIED
aws rds describe-db-instances --db-instance-identifier academy-prod-instance-1 --query "DBInstances[0].{public:PubliclyAccessible,status:DBInstanceStatus}" --output table
```

### Step 5 — truth-table probes

```bash
nc -vz -w 5 academy-prod-instance-1.cv0uuouw4aqm.ap-south-1.rds.amazonaws.com 5432
curl -s -o /dev/null -w "%{http_code}\n" https://learn.quintt.co.in/auth
curl -s https://api.quintt.co.in/health | head -c 200; echo
curl -s https://learn.quintt.co.in/tutor/v1/health | head -c 200; echo
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'echo SSH_OK; docker exec docker-api-1 sh -c '"'"'u="$DATABASE_URL"; [ -z "$u" ] && u="$SUPABASE_DB_URL"; case "$u" in *rds.amazonaws.com*) echo CLASS=RDS;; *supabase*) echo CLASS=SUPABASE;; *) echo CLASS=OTHER;; esac'"'"''
```

**Pass criteria:** internet nc now **fails** (timeout/refused — the vault wants the *failure*
verbatim); site + API + tutor unchanged (`200`/UP); SSH fine; api class still SUPABASE (flip is
A1's job, not this packet's). The EIP `13.232.130.144` **stays put for now** — disassociating it
is B1's call, recorded in the plan, not a third write.

## Evidence to return

Between `BEGIN SEC-EXPOSE-001` / `END SEC-EXPOSE-001`: identity, BEFORE snapshot, both write
commands as run (no secrets involved), AFTER snapshot + `MODIFICATION_APPLIED`, final public
flags, and the five truth probes verbatim. Then proceed immediately to the AUDIT-RDS-003-R2
rerun prompt pasted after this packet.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial packet, authored on AUDIT-RDS-003's Q2=YES/SEVERITY-HIGH verdict. Two writes only: revoke tcp/5432 0.0.0.0/0 from the default SG (authorizes the rule removal, not the whole-SG hygiene E3 owns); `--no-publicly-accessible --apply-immediately` on `academy-prod-instance-1`. Zero production impact by construction (no service uses Aurora yet — the odd enabling fact). EIP disassociation deferred to the B1 credential packet. Explicitly does NOT touch port 22. | AG via session |
