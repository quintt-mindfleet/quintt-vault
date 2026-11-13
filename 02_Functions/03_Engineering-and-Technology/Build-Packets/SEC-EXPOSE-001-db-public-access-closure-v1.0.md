---
title: "SEC-EXPOSE-001 — Open the private box path, close the public 5432 door"
type: ops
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
> **Exactly THREE authorized writes, in this order:** (W1) **authorize** tcp/5432 inbound on
> `sg-0226d0313ce945f4c` **from the box's SG** (`sg-072aa0f61e066bfc9`, academy-web) — the
> private path the flip itself will need; (W2) revoke the `0.0.0.0/0` tcp/5432 rule from the
> same SG; (W3) set `PubliclyAccessible=false` on `academy-prod-instance-1`.
> Without W1 the box (which is on `academy-web`, not the default SG) loses its only future
> route to 5432 — closing the world rule alone would lock the upcoming flip out too.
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
3b. The academy box's SG lookup returns anything other than exactly `sg-072aa0f61e066bfc9` on
   the academy-prod instance → paste and stop (W1's assumption is stale).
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
aws ec2 describe-instances --instance-ids i-0579175ec2a89dfcf --query "Reservations[0].Instances[0].SecurityGroups" --output table
aws rds describe-db-instances --db-instance-identifier academy-prod-instance-1 --query "DBInstances[0].{public:PubliclyAccessible,sgs:VpcSecurityGroups[].VpcSecurityGroupId,status:DBInstanceStatus,caz:AvailabilityZone}" --output table
```

(The middle line verifies halt rule 3b — the academy box really is on `academy-web`
`sg-072aa0f61e066bfc9`.) If `DBInstanceStatus` is not `available`, paste and stop.

### Step 2 — W1: open the private path (box SG → 5432)

```bash
aws ec2 authorize-security-group-ingress --group-id sg-0226d0313ce945f4c --ip-permissions "IpProtocol=tcp,FromPort=5432,ToPort=5432,UserIdGroupPairs=[{GroupId=sg-072aa0f61e066bfc9,Description='academy box to db (sec-expose-001)'}]"
```

Verify it landed before touching the world rule:

```bash
aws ec2 describe-security-groups --group-ids sg-0226d0313ce945f4c --query "SecurityGroups[0].IpPermissions[?FromPort==\`5432\`]" --output table
```

### Step 3 — W2: revoke the world rule

```bash
aws ec2 revoke-security-group-ingress --group-id sg-0226d0313ce945f4c --ip-permissions "IpProtocol=tcp,FromPort=5432,ToPort=5432,IpRanges=[{CidrIp=0.0.0.0/0}]"
```

### Step 4 — W3: disable PubliclyAccessible

```bash
aws rds modify-db-instance --db-instance-identifier academy-prod-instance-1 --no-publicly-accessible --apply-immediately
```

This restarts the DB's network attachment only — the DB **engine keeps running**, and nothing
production-impacting follows, because the run-2 measurement proves **no production service
consumes this database** (both containers CLASS=SUPABASE). If `DBInstanceStatus` were anything
other than `available` at Step 1, paste and stop instead (halt rule extension).

### Step 5 — AFTER snapshot + poll (paste in full)

```bash
aws ec2 describe-security-groups --group-ids sg-0226d0313ce945f4c --query "SecurityGroups[0].IpPermissions" --output table
aws rds describe-db-instances --db-instance-identifier academy-prod-instance-1 --query "DBInstances[0].{public:PubliclyAccessible,status:DBInstanceStatus}" --output table
aws rds wait db-instance-available --db-instance-identifier academy-prod-instance-1 && echo MODIFICATION_APPLIED
aws rds describe-db-instances --db-instance-identifier academy-prod-instance-1 --query "DBInstances[0].{public:PubliclyAccessible,status:DBInstanceStatus}" --output table
```

### Step 6 — truth-table probes

```bash
nc -vz -w 5 academy-prod-instance-1.cv0uuouw4aqm.ap-south-1.rds.amazonaws.com 5432
curl -s -o /dev/null -w "%{http_code}\n" https://learn.quintt.co.in/auth
curl -s https://api.quintt.co.in/health | head -c 200; echo
curl -s https://learn.quintt.co.in/tutor/v1/health | head -c 200; echo
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'echo SSH_OK; docker exec docker-api-1 sh -c '"'"'u="$DATABASE_URL"; [ -z "$u" ] && u="$SUPABASE_DB_URL"; case "$u" in *rds.amazonaws.com*) echo CLASS=RDS;; *supabase*) echo CLASS=SUPABASE;; *) echo CLASS=OTHER;; esac'"'"''
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'nc -vz -w 5 academy-prod-instance-1.cv0uuouw4aqm.ap-south-1.rds.amazonaws.com 5432 || echo BOX_TO_DB_UNREACHABLE'
```

**Pass criteria:** internet nc now **fails** (timeout/refused — the vault wants the *failure*
verbatim); **box → DB nc now succeeds** (that's W1 working — the future flip's private path);
site + API + tutor unchanged (`200`/UP); SSH fine; api class still SUPABASE (flip is A1's job,
not this packet's). The EIP `13.232.130.144` **stays put for now** — disassociating it is B1's
call (N-620), recorded in the plan, not a fourth write.

## Evidence to return

Between `BEGIN SEC-EXPOSE-001` / `END SEC-EXPOSE-001`: identity, BEFORE snapshot, the three
write commands as run with their outputs (no secrets involved), the W1 verification describe,
AFTER snapshot + `MODIFICATION_APPLIED`, final public flags, and all truth probes verbatim.
Then proceed immediately to the AUDIT-RDS-003-R2 rerun prompt pasted after this packet.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | Design correction caught pre-execution: the two-write version would have locked the box itself out of 5432 (the academy box rides `academy-web`, not the default SG) — breaking the very flip this packet protects. Now three ordered writes: **W1 authorize box-SG→5432 (the private path the flip needs), W2 revoke world, W3 public flag off.** Halt rule 3b added (verify the box really is on `sg-072aa0f61e066bfc9`); truth table gains the box-side nc probe (must SUCCESS while internet nc FAILS). The EIP stays untouched; that decision is B1/N-620. | AG via session |
| v1.0 | 2026-11-13 | Initial packet, authored on AUDIT-RDS-003's Q2=YES/SEVERITY-HIGH verdict. Two writes only: revoke tcp/5432 0.0.0.0/0 from the default SG (authorizes the rule removal, not the whole-SG hygiene E3 owns); `--no-publicly-accessible --apply-immediately` on `academy-prod-instance-1`. Zero production impact by construction (no service uses Aurora yet — the odd enabling fact). EIP disassociation deferred to the B1 credential packet. Explicitly does NOT touch port 22. | AG via session |
