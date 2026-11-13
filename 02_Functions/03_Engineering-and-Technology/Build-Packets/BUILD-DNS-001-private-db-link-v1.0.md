---
title: "BUILD-DNS-001 — the standard private DB link (db.internal.quintt.co.in → Aurora writer)"
type: build
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-A1-Results-2026-11-13-v1.0]]"
  - "[[SEC-EXPOSE-001-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-DNS-001-private-db-link-v1.0.md"
tags: [build-packet, dns, route53, aurora, phase-2]
---

# BUILD-DNS-001 — The Standard Private DB Link (N-623)

> **Purpose (Founder direction, 13-Nov):** every caller — API, tutor, scripts, future functions —
> reaches the database through **one name we own**, not via tunnels, endpoint strings scattered
> in env files, and **never the raw private IP** (`172.31.19.77` moves on failover/patching —
> hardcoding it is an outage-in-waiting).
>
> **Design (locked on the Wix answer):** Wix remains the public DNS authority — **no Wix change
> is needed at all**. We create a Route 53 **Private Hosted Zone** `internal.quintt.co.in`,
> associated with the academy VPC only, holding one CNAME:
> `db.internal.quintt.co.in → academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com`
> (the cluster WRITER endpoint, which follows failover automatically via RDS DNS).
>
> **Why not `db.quintt.co.in` verbatim — two DNS traps, avoided by design:**
> (i) a zone's apex can never be a CNAME, so a zone literally named `db.quintt.co.in` would
> force a static A record onto today's writer IP — the exact fragility this packet exists to
> eliminate; (ii) a PHZ for all of `quintt.co.in` would *shadow Wix's public zone inside the
> VPC*, breaking the box's own resolution of `learn.`/`api.quintt.co.in`. The `internal.`
> subdomain shadows nothing public and keeps the blast radius exactly one name.
>
> **Write set (closed):** W1 `route53 create-hosted-zone` (private, VPC-associated);
> W2 CNAME record create. Optional W3 (gated, maintenance-window): api.env host swap to the new
> name + api recreate + discriminator probe (= the same `172.31.19.77`, proving the alias is
> transparent). Nothing public changes; nothing Supabase-side changes.

## Halt rules

1. Account ≠ 486208158119 → stop. 2. A zone named `internal.quintt.co.in` already exists →
   list it, stop (someone pre-created; we review before adopting). 3. CNAME create returns a
   conflict → paste, stop. 4. Post-create box-side `getent hosts db.internal.quintt.co.in`
   returns anything other than an Aurora private address (or fails) → delete the record
   (authorized corrective), stop, report. 5. W3 only: probe after recreate shows anything but
   `172.31.x.x` / users-count mismatch → revert the env line, recreate, stop, report (this is
   BUILD-A1's drilled rollback path, reused).

## Steps

### Step 0 — identify the VPC (read-only)

```bash
AWS_PROFILE=AdministratorAccess-486208158119 AWS_REGION=ap-south-1 \
aws ec2 describe-instances --instance-ids <ACADEMY_BOX_INSTANCE_ID> \
  --query 'Reservations[].Instances[].{Vpc:VpcId}' --output table
# (instance id discoverable: aws ec2 describe-instances --filters "Name=ip-address,Values=15.252.127.16")
```

### Step 1 — W1: create the private hosted zone

```bash
aws route53 create-hosted-zone --name internal.quintt.co.in \
  --vpc VPCRegion=ap-south-1,VPCId=<VPC_ID> \
  --caller-reference build-dns-001-2026-11-13 \
  --hosted-zone-config Comment="Phase2 N-623: standard private DB link; VPC-only; Wix untouched"
aws route53 list-hosted-zones-by-name --dns-name internal.quintt.co.in --output table
```

### Step 2 — W2: the CNAME

```bash
aws route53 change-resource-record-sets --hosted-zone-id <ZONE_ID> --change-batch '{
 "Comment":"N-623 db link",
 "Changes":[{"Action":"CREATE","ResourceRecordSet":{
   "Name":"db.internal.quintt.co.in","Type":"CNAME","TTL":60,
   "ResourceRecords":[{"Value":"academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com"}]}}]}'
```

### Step 3 — verify from inside the VPC (the acceptance gate)

```bash
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'getent hosts db.internal.quintt.co.in; getent hosts learn.quintt.co.in | head -1; getent hosts api.quintt.co.in | head -1'
```

PASS: `db.internal…` → a `172.31.x.x` address (same as the cluster endpoint's writer today);
**and** `learn.`/`api.` still resolve (public names NOT shadowed — the explicit trap check).

### Step 4 — W3 (optional, maintenance window): adopt the name in the API env

Same masked-write pattern as BUILD-A1 Step 1: replace only the hostname segment of
`DATABASE_URL` in `/opt/academy/env/api.env` (`academy-prod.cluster-…rds.amazonaws.com` →
`db.internal.quintt.co.in`), backup first, `docker compose -f compose.aws.yml up -d
--force-recreate api`, health 200, and the node probe shows the same `172.31.19.77` +
users 45 + chunks 1153. From this moment the API's *recorded* DB address is ours, and RDS-side
re-endpointing never requires an app change again.

## Evidence bundle (BEGIN/END BUILD-DNS-001)

Ten parts + zone id + change id + the three `getent` lines verbatim + (if W3 runs) the env
backup name, probe JSON, and flip elapsed time.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial packet. Founder direction (one standard name, never the raw IP) + Wix answer → PHZ design: `internal.quintt.co.in` VPC-only zone, CNAME to the writer endpoint; two DNS traps (apex-CNAME ban; full-domain shadowing) designed out explicitly; public DNS untouched by construction; optional same-packet env adoption (W3) reusing BUILD-A1's drilled rollback. | AG via session |
