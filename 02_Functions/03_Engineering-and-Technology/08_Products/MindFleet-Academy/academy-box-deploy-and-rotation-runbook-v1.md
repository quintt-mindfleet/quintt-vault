---
title: "Academy Box — Terminal Deploy & Secret-Rotation Runbook v1"
type: runbook
status: living
version: v1.1
last_updated: 2026-11-15
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: restricted-ops
tags: [mindfleet-academy, deploy, runbook, secrets-rotation, doctrine]
---

# Academy Box — Terminal Deploy & Secret-Rotation Runbook v1

Distilled from the 2026-11-15 api dark deploy + N-633 `academy_admin` password rotation. Every failed attempt below is recorded with its root cause and the pattern that finally worked. **Read §2 before authoring any new terminal-relay block.**

## 1. Banked facts (measured, 2026-11-15)

- Box: `i-0579175ec2a89dfcf` @ `15.252.127.16` (ap-south-1). SSH: `ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16`.
- Compose: `/opt/academy/docker/compose.aws.yml`; services `api`, `frontend`, `tutor`, `caddy`, `embeddings`; images via `${ECR}/academy-<svc>:${TAG}` (deploy with literal `ECR=local TAG=<tag>`).
- **Env source of truth: `env_file:` entries at compose lines 7/19/25/36 → `/opt/academy/env/{api,frontend,tutor,litellm}.env`** (i.e. NOT under `/opt/academy/docker/`).
- DB endpoint: `db.internal.quintt.co.in:5432/academy_production`, role `academy_admin`; **pg_hba accepts TLS only** — non-encrypted connections are refused (`no pg_hba.conf entry … no encryption`). api URL plain; tutor URL carries `?sslmode=no-verify`.
- Health: container healthcheck hits `127.0.0.1:3000/health`; canonical external verify = `https://api.quintt.co.in/health` (caddy → api `:8000`). Current sha: `c90e5deb50ac4a431a092e798b80ad5123b281ef` (image `local/academy-api:d2d9-20261115-arm64`). Api rollback image on box: `local/academy-api:b6-ee4f0b4-arm64`.
- API DB client probe that works from the box (TLS, hex-inline secrets — §2 P7/P10):
  `docker exec docker-api-1 node -e 'const {Client}=require("pg"); const url=process.env.DATABASE_URL.split("?")[0]; const c=new Client({connectionString:url, ssl:{rejectUnauthorized:false}}); …'`

## 2. Failure catalog — root causes and the winning pattern

| # | Failed attempt | Error / symptom | Root cause | Winning pattern |
|---|---|---|---|---|
| P1 | Rotation block run from `academy-api` repo | `WRONG REPO: …/academy-api` | Block required `academy-platform/.env` (tunnel URL) | **Repo guard stays**: `[ "$(basename "$(git rev-parse --show-toplevel)")" = "<repo>" ]`. Guard fired correctly twice — keep it in every repo-bound block. |
| P2 | `cat ~/.academy-pw.new` after stash never created; trailing `echo "rotation complete"` still printed | `No such file or directory` then a lying success echo | Chain used `&&` correctly for ssh, but the final `rm -f … && echo` ran unguarded after a `;` newline | **Final echo lives inside the same guarded chain as the work.** Delete the stash only on verified success; never print terminal success after an unchained command. |
| P3 | `ssh "NEWPW='$NEWPW' ec2-user@host" 'bash -s'` | `remote username contains invalid characters` | ssh parsed the whole string as the destination → `NEWPW='…' ec2-user` treated as username | **Never pass env through the ssh destination string.** Pattern: generate locally → `ssh -i key user@host "bash -s -- '$NEWPW'" <<'REMOTE'` → remote script reads `NEWPW="$1"`. |
| P4 | Block shipped with `<OLD-password-you-paste-here>` placeholder | (would have pasted a literal placeholder into psql) | Asking the operator to hand-insert secrets into heredocs is error-prone and leaks risk | **Extract the old secret on the box** from the live container/env files (`sed -nE 's#.*://[^:]+:([^@]+)@.*#\1#p' …`), never via chat paste. |
| P5 | `sed -nE … compose.aws.yml .env 2>/dev/null | head -1` inside `set -euo pipefail` | Remote script died with **zero output** before `docker run` | `.env` didn't exist → sed exit 2 → `pipefail` failed the command substitution → `set -e` abort; the suppressed stderr hid the cause | **Never silence file errors inside guarded substitutions.** Loop over existing files, or test `[ -f x ]` first. If a block produces NO output at all, suspect a pipefail/set -e silent kill. |
| P6 | `ECR=local TAG=d2d9-… docker compose up -d api tutor` | `pull access denied for local/academy-tutor:d2d9-…` | **Both services interpolate the same `${TAG}`** — one tag can't name api's and tutor's images | **One `up -d` per service, tag derived from the running container:** `TAG=$(docker inspect docker-<svc>-1 --format '{{.Config.Image}}' | sed 's#.*:##')`. |
| P7 | `c.query("ALTER ROLE … PASSWORD $1", [pw])` | `syntax error at or near "$1"` | **Postgres DDL rejects bind parameters** ($1 works only in DML) | **Inline hex-only secrets** (`openssl rand -hex 24` — URL/shell/quote-safe), embedding `'` via `String.fromCharCode(39)` to avoid nested shell-quote conflicts. |
| P8 | `grep -rl academy_admin` under `/opt/academy/docker/` | `NOT FOUND` while containers demonstrably had DATABASE_URL | Wrong search root: env lives in `/opt/academy/env/*.env` via compose `env_file:` lines | **Locate env sources before rewriting them:** read the compose `env_file:` lines first; grep the deploy ROOT (`/opt/academy`), not a subdirectory. |
| P9 | Diagnostic needle `academy_admin@` | Missed files that clearly contained the cred | In `user:pass@host` the literal substring is `academy_admin:` not `academy_admin@` | **Validate the needle against a known-positive sample before concluding absence.** When uncertain, grep `academy_admin` (user only) and widen after. |
| P10 | `psql … sslmode` unset / node pg without ssl | `no pg_hba.conf entry for host … no encryption` | Server accepts **TLS only** | Always `sslmode=require` (psql) or `ssl:{rejectUnauthorized:false}` (node-pg). |
| P11 | Needing env propagation without knowing the original source | N-633 mid-flight deadlock risk | — | **Compose override file**: `compose.rotate.yml` with `environment: DATABASE_URL` for api+tutor (environment beats env_file; later -f file wins per-key). Render-gate before applying: `docker compose -f base -f override config | grep -c <marker>` must equal expected count. Then converge: write the value into the real env files, re-render WITHOUT override, expect same count, `rm` the override. |
| P12 | `curl localhost:8000/health` = 404 while `127.0.0.1:8000` = 200 | False alarm during dark deploy | localhost → IPv6/`docker-proxy` quirk on the box | Canonical verification is the **public** URL via caddy; never read failures into the localhost variant. |
| P13 | AWS CLI acted as `opencode-bedrock` | `UnauthorizedOperation` on ec2 describe | Service-user creds were **globally exported** in `~/.zshrc`, silently overriding SSO | Never globally export service-user creds; scope per-process. After `unset`, every aws call needs explicit `--region ap-south-1` (no region in default profile). Check SG inbound-22 for founder's current `/32` (`curl -s ifconfig.me`) before ssh. |
| P14 | My Learning cards fail post-deploy; api log window shows **zero** error lines | 404s in browser, silence in logs | 404 route-miss/domain-miss never logs at error level — absence of error lines ≠ absence of failures. Console stack traces omit the response body, which is the discriminator. | **A/B parity probe:** run the previous image side-by-side on loopback (env cloned via `docker inspect … {{range .Config.Env}}` → /tmp file, never printed; `docker run -p 127.0.0.1:18000:3000 --env-file … `, self-destruct via `trap EXIT`) and probe BOTH with a malformed token: identical `401 Malformed JWT` ⇒ routes exist in both + middleware parity proven; `404` vs `401` ⇒ route tables differ. Always capture the browser response **body**, not just the stack. |

## 3. Proven deploy template (api dark deploy, went green first try after P1–P13 were known)

1. Build from a clean detached worktree at the merge SHA; tag `local/academy-<svc>:<stamp>-arm64`; record image `sha256`.
2. `docker save | gzip` → scp → `docker load` on box.
3. Snapshot: `cp compose.aws.yml compose.aws.yml.bak-<date>` (post-2026-11-15 rule: backups must not be trusted as rollback configs if they carry rotated secrets — rollback = previous image tag, not old compose env).
4. Deploy one service at a time with its own tag: `ECR=local TAG=<tag> docker compose -f compose.aws.yml up -d <svc>`.
5. Health gate loop: `docker inspect --format '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}'` until `healthy` (24×5s budget).
6. Public verify: `curl https://api.quintt.co.in/health` must pin the expected sha.
7. Rollback stays armed: previous image tag remains on box; `up -d` with old TAG restores in <60s.

## 4. Proven secret-rotation choreography (N-633 final form)

1. Generate hex secret locally; stash at `~/.academy-pw.new` with `umask 177` — the ONLY copy until verified.
2. Rotate at the DB from the box: positional-arg ssh transport → in-container node-pg ALTER ROLE (TLS; hex inlined via charCode 39).
3. Propagate via a **compose override file** → render-gate count → `up -d` per service.
4. Prove: `DB LOGIN WITH NEW PASSWORD: ok=1` from inside the recreated container (SELECT 1 = real credential validation) + both containers healthy + public `/health` sha.
5. Converge: write the new value into the `env_file` sources (needle `academy_admin:`), re-render WITHOUT override, counts match, delete override, recreate, re-prove.
6. Local sync sweep on Mac dev `.env*` files (same needle). Delete the stash only now.
7. Purge or scrub any pre-rotation env copies (backups, `/tmp` files) — a restored stale env silently resurrects the dead credential.

## 5. Output doctrine for relay blocks (unchanged, reaffirmed by N-633)

- Probe blocks print env-var **names only** (`awk -F= '{print $1}'`) or masked values. No pattern exceptions — N-633 was born from a masking regex that missed URL-shaped secrets and `*_PUBLIC_KEY`.
- Every block: `set -euo pipefail`, repo guard where repo-bound, `[ -s stash ]` preconditions, and success echoes chained to the work they claim.

## 6. Open residuals

- N-634: pre-rotation compose backups on box (`/opt/academy/docker/compose.aws.yml.bak-20261115`, `compose.aws.yml.bak-rotate-20261115`) hold the dead password — purge (rollback-by-image-tag supersedes env rollback).
