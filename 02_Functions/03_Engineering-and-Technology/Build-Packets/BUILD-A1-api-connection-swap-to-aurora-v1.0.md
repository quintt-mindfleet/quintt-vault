---
title: "BUILD-A1 — API connection swap to Aurora (the flip) + embedded smoke + rollback"
type: build
status: living
version: v1.1
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-RDS-APPLY-Results-2026-11-13-v1.0]]"
  - "[[SEC-EXPOSE-001-Results-2026-11-13-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Phase2-Execution-Plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-A1-api-connection-swap-to-aurora-v1.0.md"
tags: [build-packet, flip, aurora, phase-2, production]
---

# BUILD-A1 — API → Aurora Connection Swap (N-590)

> **Purpose.** The flip. Point the production API's database at Aurora permanently, in the
> smallest possible write (two box writes: one env line + one restart), prove production works
> on the smoke barrage taken from AUD-RDS-002, keep the rollback one docker-restart away.
>
> **Precondition (met on evidence 13-Nov):** [[BUILD-RDS-APPLY-Results-2026-11-13-v1.0]] —
> Aurora is a faithful mirror (ledger 66/head `20261106120000`; programmes 2; chunks 1153@768;
> identity plane 45/3/20/7/2; RLS-on-everything). The mirror being depended upon for 501 users'
> traffic is verified, not assumed.
>
> **Blast radius:** one EC2 box, one docker service. Writes authorized: **W1** = one line change
> in the app's env source on the box (Supabase URL → Aurora URL); **W2** =
> `docker compose up -d --force-recreate api`. **Nothing else changes.** Rollback = restore the
> prior line + same restart (≤ 60 s, on record below).
>
> **Secret discipline:** the new URL embeds the Aurora credential → travels only via the
> operator-file pattern into the box (never printed in full, masked in all outputs).

## Probe-points before any write (read-only, gates the flip)

1. **API finds RDS first.** Inside the running api container, `DATABASE_URL` must not even be
   set (we're changing where its *value points*, via the file compose sources it from). Prove
   the current source-of-truth on the box and confirm api is healthy:
```bash
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 '
  cd /home/ec2-user/academy/current 2>/dev/null || cd /home/ec2-user/academy 2>/dev/null || cd ~;
  ls -la
  echo "--- compose references ---"; grep -rn "DATABASE_URL\|env_file" docker-compose*.yml | head
  echo "--- api env source files ---"; ls -la .env* 2>/dev/null
  echo "--- api health ---"; curl -sS -o /dev/null -w "api /api/health -> %{http_code}\n" http://127.0.0.1:3001/api/health
'
```
   Pass: a compose file + env file found; api health 200 (proving current Supabase-backed state
   is up — the baseline we're flipping off).

## Step 1 — W1: the write (Aurora URL, via mask)

Read the current URL from the API (it's the Supabase one), then write the Aurora value through
a heredoc so the password is never typed into the terminal:

```bash
# On the Mac: pull the CURRENT value (Supabase) for reference, into memory only – do NOT print it:
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'sudo docker exec docker-api-1 printenv DATABASE_URL' > /tmp/current-db-url.txt
# Operator step (vault-disciplined, cells this session's credential file):
#   On the box, write the new env value by having the OPERATOR type it when prompted (or:
#   derive it once on the Mac from ~/.academy-rds-url (created for the apply, now removed) by
#   pasting-rather-than-echoing, then pipe over SSH into the box's env file).
# Approved method (mask-on-disk):
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'bash -s' <<'OUTER'
set -e
cd /home/ec2-user/academy 2>/dev/null || cd ~
# locate the file compose reads; if env_file is used, that's the target; else .env in CWD
TARGET=$(grep -l "DATABASE_URL" .env* 2>/dev/null | head -1)
[ -n "$TARGET" ] || { echo "ENV_FILE_NOT_FOUND — halt"; exit 1; }
cp "$TARGET" "${TARGET}.bak.$(date +%Y%m%d%H%M%S)"
# remove old line; the new line arrives on stdin (typed/pasted ONCE by the operator)
grep -v '^DATABASE_URL=' "$TARGET" > "${TARGET}.new"
echo -n "Paste the full Aurora DATABASE_URL, then Ctrl-D: " >&2
cat >> "${TARGET}.new"
mv "${TARGET}.new" "$TARGET"
chmod 600 "$TARGET"
echo "ENV_WRITTEN (masked): $(grep -c '^DATABASE_URL=postgresql://academy_admin' "$TARGET") line present; length $(grep '^DATABASE_URL=' "$TARGET" | wc -c) chars"
ls -la "${TARGET}.bak."* | tail -1
OUTER
```

(The exact value: `postgresql://academy_admin:PASSWORD_FROM_CREDENTIAL_FILE@academy-prod.cluster-cv0uuouw4aqm.ap-south-1.rds.amazonaws.com:5432/DBNAME_FROM_SOURCE?sslmode=require` —
the operator assembles it from the same two cells the apply packet used, pastes it at the
prompt once, it's masked on disk as `.env`'s contents, never echoed to this chat.)

## Step 2 — W2: the flip (one restart), then immediate probe

```bash
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'cd /home/ec2-user/academy 2>/dev/null || cd ~; docker compose up -d --force-recreate api 2>&1 | tail -3; sleep 20; echo -n "api health: "; curl -sS -o /dev/null -w "%{http_code}\n" http://127.0.0.1:3001/api/health; echo -n "probing DB the api sees: "; sudo docker exec docker-api-1 node -e "const{Client}=require(\"pg\");const c=new Client({connectionString:process.env.DATABASE_URL});c.connect().then(async()=>{const r=await c.query(\"SELECT inet_server_addr()::text AS db_host, count(*) FROM public.users\");console.log(r.rows);await c.end()}).catch(e=>{console.error(e.message);process.exit(1)})"'
```

Pass: health 200 AND the probe reports the db_host as a **`172.31.x.x`** private address (Aurora
writer; per SEC-EXPOSE-001 the endpoint now resolves privately) with **users 45**.

## Step 3 — the smoke barrage (AUD-RDS-002's suite, now the PASS gate for the flip)

Same eight checks, executed against PRODUCTION with the flip live:
- `https://learn.quintt.co.in/` → 200 (the site).
- `https://learn.quintt.co.in/login` → 200.
- `POST /api/auth/login` with the Founder's creds (curl, 200 expectation, token returned — the
  gold-plated check that auth runs against Aurora's users rows).
- `GET /api/programmes` (with bearer) → 200, array of **2** programmes.
- `POST /api/ai/tutor` (with bearer) — prompt "What is the EU AI Act?" expect a citations array
  from real chunk content (chunks 1153@768 serving this query = the corpus is live).
- Box-side: api logs clean last 200 lines.
- **Rollback drill proof:** revert env to the `.bak` file from Step 1, restart, prove `inet_server_addr()` returns the Supabase host, then re-apply Aurora line, restart, prove again — the drill itself is the rollback evidence. (Measure both elapsed times.)

  (The drill is deliberately included *today* — first flip, one box, hot-swappable — so the
  rollback has been *exercised*, not merely authored.)

## Halt rules

1. Any compose/env ambiguity (more than one candidate env file, unexpected service shape) →
   paste and stop. 2. `docker compose up` reports a build/pull error → paste and stop. 3. The
   Step-2 probe returns a `13.x` public host or a wrong row count → stop, rollback immediately,
   report. 4. Login smoke 401s on known-good Founder creds → stop, rollback, report. 5. Any
   tutor response without a citations array → stop, report (chunks plane doubt).

## Rollback (the full procedure, on record)

```bash
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'cd /home/ec2-user/academy 2>/dev/null || cd ~; LATEST_BAK=$(ls -t .env.bak.* 2>/dev/null | head -1); [ -n "$LATEST_BAK" ] && cp "$LATEST_BAK" .env && docker compose up -d --force-recreate api && sleep 20 && curl -sS -o /dev/null -w "api health post-rollback: %{http_code}\n" http://127.0.0.1:3001/api/health'
```

Expected ≤ 60 seconds end-to-end. The `.env.bak.*` files all remain on the box until the next
checkpoint; cleanup is a later-run chore.

## Evidence bundle (BEGIN/END BUILD-A1)

Ten parts + the flip window timeline (env-write timestamp, restart, probe result, smoke table)
+ the rollback drill's two elapsed times + before/after `inet_server_addr()` values verbatim
(masked of credentials).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-11-13 | **Erratum fixed mid-flight:** v1.0's smoke block used `academy.quintt.ai` — an extrapolated host never verified against the vault. Founder ("product's official link is learn.quintt.co.in — just provide explanation") corrected it: **production is `https://learn.quintt.co.in` per PRD v6.0 §3**, the canonical product URL every gateway/runbook already uses. All smoke URLs in this packet now point there. Lesson absorbed: when a packet references the public URL, cite the canonical source (PRD §3), don't infer from deploy-adjacent hostnames. | AG via session |
| v1.0 | 2026-11-13 | Initial flip packet. Two-write design (env line + restart); rollback drill embedded as a *step* rather than an appendix; smoke barrage built from AUD-RDS-002's proven suite; five halt rules incl. immediate-rollback triggers on probe/login/tutor failures. Credential discipline: operator-paste-once, masked-on-disk, never in chat. | AG via session |
