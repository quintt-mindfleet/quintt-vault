---
title: "BUILD-FE-019 — Supabase key recovery: sign-in is broken on learn.quintt.co.in"
version: v1.1
status: executed
date: 2026-11-04
owner: Engineering
agent_scope: internal-exclude
supersedes: none
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[BUILD-AWS-013-event-deploy-v1.0]]"
tags: [build, frontend, supabase, auth, incident, deadline]
---

# BUILD-FE-019 — Supabase key recovery

**RUNS ON: mac, VS Code terminal, opencode agent.**

**Event is 5-6 November. This packet restores sign-in and nothing else.**

---

## 0 — The incident in one paragraph

`https://learn.quintt.co.in/auth` returns **"Invalid API key"** when anyone tries to sign in, including in a private window and therefore including a first-time visitor. The database, the API container and Supabase itself are all healthy. The cause is a **Supabase anon key that GoTrue rejects**, and it is not new: the browser console has shown `dqveqtiypwbgvwromfhd.supabase.co/auth/v1/user → 401` since at least last night, while the founder stayed signed in because an already-issued access token keeps working after the key stops validating.

**Nothing about tonight's frontend deploy caused this.** The deploy that broke the site (`r8`, missing anon key at build time) was rolled back to `r6` within minutes and the API was never restarted.

---

## 1 — Facts already established. Do not re-derive these.

| Fact | Evidence |
|---|---|
| Live frontend | `docker-frontend-1` = `local/academy-frontend:r6`, Up |
| Live API | `docker-api-1` = `local/academy-api:r2`, Up, healthy, sha `9a715b95…` |
| Supabase project | `dqveqtiypwbgvwromfhd`, **auth / rest / db all ACTIVE_HEALTHY** |
| Database | `activity_submissions` holds 1 row, `submitted`, revision 1 — criterion 4 closed |
| Compose | `/opt/academy/docker/compose.aws.yml`, image `${ECR}/academy-frontend:${TAG}` |
| Frontend env | `env_file: [ /opt/academy/env/frontend.env ]` |
| Caddy | `learn.quintt.co.in` + `www` → `127.0.0.1:3000`; `api.quintt.co.in` → `127.0.0.1:8000` |
| Container env | earlier showed `SUPABASE_URL=…`, `SUPABASE_ANON_KEY=eyJhbGci…` |
| **The tell** | `grep -c "^SUPABASE_ANON_KEY=eyJ" /opt/academy/env/frontend.env` → **`0`** |
| Build args | `VITE_SUPABASE_URL` and `VITE_SUPABASE_ANON_KEY` are **load-bearing at build time** — `import.meta.env` is inlined into `dist/server` as well as `dist/client`; a runtime env file cannot satisfy it |
| Brokers already built | `r7` (placeholder key), `r8` (no anon key, 500 on every route), `r9` (empty anon key, same defect) |

**`r7`, `r8` and `r9` must not be deployed. `r9` should be deleted.**

---

## 2 — ROOT CAUSE HYPOTHESIS (test it, do not assume it)

The Supabase **anon key in use does not validate against GoTrue**. Two candidate mechanisms, and step 3 distinguishes them:

- **H1 — stale or rotated key.** The project's legacy anon key was regenerated, or the key in `frontend.env` predates a rotation.
- **H2 — malformed value in the file.** Quotes, a trailing newline, a `\r`, or a missing/blank line, so the value the container receives is not the key.

---

## 3 — Steps

### Step 1 — Read the env file's *shape*, never its value

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 \
  "sed -E 's/=(.{0,12}).*/=\1…/' /opt/academy/env/frontend.env"
```

**Expected:** one line per variable, no quotes, `SUPABASE_ANON_KEY=eyJhbGciOi…`.

**If the anon line is quoted (`="eyJ…"`), blank, or absent → H2.** Record it and go to Step 4.

---

### Step 2 — Read what the **container** actually received

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 \
  "docker exec docker-frontend-1 env | grep -E '^SUPABASE|^VITE' | sed -E 's/=(.{0,12}).*/=\1…/'"
```

**A key present here and absent in Step 1 means compose is reading a different file than you edited.** Check the `env_file` path resolves.

---

### Step 3 — **The decisive test: does the key validate?**

Run on the box. This prints a status code only — **never print the key itself.**

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 '
  KEY=$(grep -m1 "^SUPABASE_ANON_KEY=" /opt/academy/env/frontend.env | cut -d= -f2- | tr -d "\"'"'"'")
  echo "key length: ${#KEY}"
  curl -s -o /tmp/gotrue.json -w "gotrue settings: %{http_code}\n" \
    -H "apikey: $KEY" https://dqveqtiypwbgvwromfhd.supabase.co/auth/v1/settings
  head -c 200 /tmp/gotrue.json; echo
'
```

| Result | Meaning | Go to |
|---|---|---|
| **`200`** | the key is valid; the failure is elsewhere (CORS, wrong env var name, a second key in the build) | Step 6 |
| **`401` with `Invalid API key`** | **H1 confirmed — the key is dead** | **Step 4** |
| **length 0** | **H2 confirmed — the file line is unusable** | **Step 4** |

---

### Step 4 — Install a known-good key

**Founder action, one minute, outside this repo:** Supabase dashboard → project `dqveqtiypwbgvwromfhd` → **Settings → API Keys** → copy the **anon / publishable** key. **Do not paste it into any chat, ticket, or commit.**

Write it to the box without echoing it:

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'read -rs NEWKEY; echo; \
  sudo cp /opt/academy/env/frontend.env /opt/academy/env/frontend.env.bak-$(date +%s); \
  sudo sed -i "/^SUPABASE_ANON_KEY=/d" /opt/academy/env/frontend.env; \
  printf "SUPABASE_ANON_KEY=%s\n" "$NEWKEY" | sudo tee -a /opt/academy/env/frontend.env >/dev/null; \
  echo "key length now: $(grep -m1 ^SUPABASE_ANON_KEY= /opt/academy/env/frontend.env | cut -d= -f2- | wc -c)"'
```

**The `read -rs` prompts silently — paste the key, press Enter.** A backup with a timestamp is taken first.

**Re-run Step 3. It must now return `200`. If it does not, stop and report — do not proceed to a deploy on an unvalidated key.**

---

### Step 5 — Decide: runtime or rebuild?

**A `frontend.env` change only reaches the container on recreate, and only helps if the app reads the key at runtime.**

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'cd /opt/academy/docker && \
  ECR=local TAG=r6 docker compose -f compose.aws.yml up -d frontend && sleep 8 && \
  docker ps --format "{{.Names}}\t{{.Image}}\t{{.Status}}"'
```

**`docker-api-1` must still read `academy-api:r2 · Up`. If it does not, restore it immediately:**

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'cd /opt/academy/docker && \
  ECR=local TAG=r2 docker compose -f compose.aws.yml up -d api'
```

**Then test sign-in in a private window** (Step 7). **If it works, stop — the incident is over and nothing is rebuilt.**

---

### Step 6 — Only if Step 5 does not fix it: rebuild as `r10`

**The key must be baked at build time.** Recover the current key from where it is already known-good, and build on the **Mac**:

```
cd "/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/MindFleet Academy/academy-frontend"
export SHA=$(git rev-parse HEAD)
export KEY=$(ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 \
  'grep -m1 "^SUPABASE_ANON_KEY=" /opt/academy/env/frontend.env | cut -d= -f2-')
echo "sha=$SHA  key=${#KEY}"
```

**`key` must be greater than 100. If it is `0`, STOP — do not run the build.** The previous incident was caused by exactly this line being empty and the build being run anyway.

```
docker build --platform linux/arm64 \
  --build-arg GIT_SHA="$SHA" \
  --build-arg VITE_API_URL="https://api.quintt.co.in" \
  --build-arg VITE_SUPABASE_URL="https://dqveqtiypwbgvwromfhd.supabase.co" \
  --build-arg VITE_SUPABASE_ANON_KEY="$KEY" \
  -t local/academy-frontend:r10 . 2>&1 | tee /tmp/r10-build.log | tail -8
```

**Three checks. All three or stop:**

```
grep -c 'if \[ -n "" \]' /tmp/r10-build.log
docker run --rm --entrypoint sh local/academy-frontend:r10 -c \
 'grep -rlo "api.quintt.co.in" /app/dist/client 2>/dev/null | head -2'
docker run --rm --entrypoint sh local/academy-frontend:r10 -c \
 'grep -ohE "eyJ[A-Za-z0-9_-]{10,}\." /app/dist/server /app/dist/client 2>/dev/null | head -1 | cut -c1-12'
```

| Check | Required |
|---|---|
| empty-arg count | **`0`** |
| api host | a client filename printed |
| key present | **a `eyJ…` prefix printed** — *this is the check `r8` lacked* |

**Boot test, this time testing a request and not just startup:**

```
docker rm -f r10test 2>/dev/null
docker run -d --name r10test -p 3999:3000 local/academy-frontend:r10
sleep 8
docker logs r10test 2>&1 | tail -12
curl -s -o /dev/null -w 'local=%{http_code}\n' http://127.0.0.1:3999/auth
docker rm -f r10test
```

**`local=200` or `307`, and no `must be set` in the log. `000` or `500` means do not transfer it.**

```
docker save local/academy-frontend:r10 | gzip -1 | \
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'gunzip -c | docker load'
```

```
ssh -i ~/.ssh/academy-aws.pem ec2-user@15.252.127.16 'cd /opt/academy/docker && \
  ECR=local TAG=r10 docker compose -f compose.aws.yml up -d frontend && sleep 8 && \
  docker ps --format "{{.Names}}\t{{.Image}}\t{{.Status}}"'
```

---

### Step 7 — Acceptance test. All four, in a **private window**.

1. `https://learn.quintt.co.in` loads — no 500.
2. **Sign in with `anand.ganesan@quintt.co.in` succeeds.** No "Invalid API key".
3. Open `WS-T1-S02`, reach **Activity 1**, click submit with fields empty → it says **"Still needed: …"** *(only if the image carries `bb77b79`)*.
4. `docker logs docker-api-1 --since 10m | grep -i activit` shows the `GET … 200` on mount.

**Sign-in is the only pass condition that matters. If 2 fails, the key is still wrong — return to Step 3, not to a rebuild.**

---

## 4 — Hard constraints

- **Do not deploy `r7`, `r8` or `r9`.** Delete `r9` when the Docker daemon is running: `docker rmi local/academy-frontend:r9`.
- **Never run `docker compose up -d` without naming `frontend` or `api`.** An unnamed invocation resolves both services from one `${TAG}` and takes the API down.
- **Never print a key.** Lengths and 12-character prefixes only.
- **Do not touch the API container** beyond the restore command in Step 5. It is healthy and it is the only thing serving criterion 4.
- **Do not modify the vault from this packet.** Recording is done separately.
- **Do not `git commit` in `academy-frontend`** — there is nothing to change there for this incident.

---

## 5 — What this packet is not

It does not fix the `429` on `POST /v1/assessments/{id}/start`, the `422` on `PATCH /v1/progress`, or the nav honesty gaps. **Those are the next packets and none of them blocks sign-in.**

---

## 6 — EXECUTED 2026-11-04 by opencode. Corrections to this packet.

**Outcome: resolved. Live frontend is `local/academy-frontend:r10`; `docker-api-1` untouched on `r2`.**

### 6.1 — The root cause was neither H1 nor H2

**`r6` was built with the literal string `<the anon key from step 1>` baked into the client bundle:**

```js
createBrowserClient("https://dqveqtiypwbgvwromfhd.supabase.co", "<the anon key from step 1>")
```

**That literal was sent as the `apikey` header, so GoTrue answered `401 Invalid API key` to every browser.** **Server-side was unaffected** — `server.mjs` reads `process.env` at runtime — **which is exactly why an already-issued session kept working while every fresh sign-in failed.** **N-329's chronology was right; its mechanism was wrong.**

### 6.2 — The packet's Step 1 "tell" was a false signal

`grep -c "^SUPABASE_ANON_KEY=eyJ"` → `0` **does not mean the key is missing.** **Every value in `frontend.env` is single-quoted** (`SUPABASE_ANON_KEY='eyJ…'`), **Compose strips the quotes correctly, and the container received a valid 208-character key — Step 3 returned `200`.** **The anchor character `e` was simply preceded by a quote.** **This is the anchor-as-assumption defect (N-245) firing again, this time in a grep pattern.**

### 6.3 — The Step 6 boot test is a harness artifact, not an image defect

**A bare `docker run` of the image returns `500`** because it omits the runtime `SUPABASE_URL` / `SUPABASE_ANON_KEY` that `env_file` supplies in production. **With those passed, `/auth` returns `200`.** **A boot test that does not reproduce the production environment tests the harness.**

### 6.4 — The durable lesson: a non-empty guard cannot detect a placeholder

**`if [ -n "$VITE_SUPABASE_ANON_KEY" ]` passes for `<the anon key from step 1>`.** It is non-empty, it is not a JWT, **and the build succeeds.** **This happened to `r6` and again to `r7`.**

**The guard must test the SHAPE, not the presence:**

```sh
case "$KEY" in
  eyJ*.*.*)  echo "JWT ok (${#KEY} chars)" ;;
  sb_publishable_*) echo "publishable ok (${#KEY} chars)" ;;
  *) echo "REFUSING: key is not a JWT or publishable key (${#KEY} chars, starts '${KEY:0:8}')"; exit 1 ;;
esac
```

**And no packet may ever contain a `<...>` placeholder inside a command that will be pasted.** **Write the assignment, leave the value to a `read -rs`, or make the command fail.**
