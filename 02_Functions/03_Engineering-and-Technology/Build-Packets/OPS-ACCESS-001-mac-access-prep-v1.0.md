---
title: "OPS-ACCESS-001 — Mac access prep for the AUDIT-RDS-002 rerun (one authorized write)"
type: ops
status: living
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - ctopod
  - engineer
related:
  - "[[AUDIT-RDS-002-post-cutover-verification-v1.0]]"
  - "[[AUDIT-RDS-002-Results-2026-11-13-v1.0]]"
  - "[[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/OPS-ACCESS-001-mac-access-prep-v1.0.md"
tags: [build-packet, ops, access, security-group, sso]
---

# OPS-ACCESS-001 — Mac access prep (SSO refresh + port-22 IP)

> **Purpose.** Audit run 1 (13 Nov) failed on two preconditions, not on the estate: the Mac's
> AWS SSO session had expired, and the security group's port-22 rule no longer matches the
> Mac's egress IP — the exact recurrence predicted by
> [[BUILD-OPS-024-ssh-is-down-site-is-up-v1.0]] (site up, SSH down ⇒ *your IP changed*).
> This run restores both, making **exactly one authorized network change**, then hands off to
> the AUDIT-RDS-002 v1.1 rerun.
>
> **Scope discipline.** One write only: the inbound TCP/22 source on the SG attached to
> `i-0579175ec2a89dfcf` (academy-prod) becomes the Mac's current egress IPv4 `/32`. **No other
> rule, port, resource, parameter or instance changes. Do NOT reboot, stop or replace the box**
> (the runbook's dangerous-moves list stands). E3 (N-614) owns the eventual proper fix; this is
> the known recurring trap being walked through again on purpose.
>
> **RUNS ON:** the Founder's Mac (opencode), with the operator completing one browser login.

## Halt rules (stop and paste; do not improvise)

1. `sts` shows any account other than `486208158119` → stop.
2. More than one SG candidate for the instance → paste candidates, stop.
3. The SG has **no existing** TCP/22 rule → paste the rule set, stop; do NOT create rules
   beyond the one authorized replacement.
4. authorize/revoke errors → paste verbatim, stop.
5. Egress probe returns an IPv6 or nothing → paste it, stop (the known trap is IPv4 `/32`).

## Steps

### 1 — Credentials (operator action, local only, touches no estate)

- Refresh the session the way this machine's profile requires:
  `aws sso login --profile AdministratorAccess-486208158119`
  (or the `aws login` flow aws-cli 2.40 offered in the error text). The operator completes the
  browser step.
- Verify:
  `AWS_PROFILE=AdministratorAccess-486208158119 aws sts get-caller-identity --query '{Account:Account,Arn:Arn}' --output table`
- Expect account `486208158119`. Prefix **every** aws call below with
  `AWS_PROFILE=AdministratorAccess-486208158119 AWS_REGION=ap-south-1`.

### 2 — Egress IP (read-only)

```bash
curl -s https://checkip.amazonaws.com
```

Record it as `$MYIP` (shell variable; the 13-Nov value was `223.236.152.110` — re-measure,
never trust the stale one). If it does not look like an IPv4 address, halt rule 5.

### 3 — Locate the target (read-only)

```bash
SG=$(aws ec2 describe-instances --instance-ids i-0579175ec2a89dfcf --query "Reservations[0].Instances[0].SecurityGroups[0].GroupId" --output text); echo "$SG"
aws ec2 describe-security-groups --group-ids "$SG" --query "SecurityGroups[0].IpPermissions[?FromPort==\`22\`]" --output table
```

Halt rules 2–3 apply here.

### 4 — BEFORE snapshot (read-only, paste in full)

```bash
aws ec2 describe-security-groups --group-ids "$SG" --query "SecurityGroups[0].IpPermissions" --output table
```

### 5 — THE ONE AUTHORIZED WRITE

```bash
aws ec2 authorize-security-group-ingress --group-id "$SG" --ip-permissions "IpProtocol=tcp,FromPort=22,ToPort=22,IpRanges=[{CidrIp=${MYIP}/32,Description='mac-relay ops-access-001 2026-11-13'}]"
```

Then, for each **previous** TCP/22 CIDR seen in the BEFORE snapshot that differs from
`$MYIP/32` (and only those), revoke:

```bash
aws ec2 revoke-security-group-ingress --group-id "$SG" --ip-permissions "IpProtocol=tcp,FromPort=22,ToPort=22,IpRanges=[{CidrIp=<old-cidr>}]"
```

### 6 — AFTER snapshot (read-only, paste in full)

Same describe as Step 4. **The diff between BEFORE and AFTER must be exactly: the TCP/22
source CIDR changed (old `/32` out, `$MYIP/32` in, description added). Anything else → state
it verbatim in the deviations section.**

### 7 — Reachability proof (read-only)

```bash
nc -vz 15.252.127.16 22
ssh -i ~/.ssh/academy-aws.pem -o BatchMode=yes -o ConnectTimeout=10 ec2-user@15.252.127.16 'echo SSH_OK; hostname'
```

If the key path differs on this machine, say so and stop (do not go browsing `~/.ssh`).

### 8 — Handoff

Immediately run **AUDIT-RDS-002 v1.1** verbatim (pasted alongside this packet). Its
preflight should now confirm the account, and its SSH steps should now connect.

## Evidence to return

Everything between `BEGIN OPS-ACCESS-001` and `END OPS-ACCESS-001`: credential verification
(account/arn only), egress IP, SG id, BEFORE and AFTER IpPermissions snapshots, the write
commands as run (CIDRs are not secrets), reachability output. Then the audit rerun's own
`BEGIN/END AUDIT-RDS-002` bundle. Raw output only; the human relays it unedited.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial packet, authored on the run-1 evidence ([[AUDIT-RDS-002-Results-2026-11-13-v1.0]] R2-F6): SSO refresh + the BUILD-OPS-024 port-22 IP-drift fix, operationalised via CLI with halt rules and before/after snapshots. E3/N-614 still owns the durable fix; this is the tracked recurrence, walked knowingly. | AG via session |
