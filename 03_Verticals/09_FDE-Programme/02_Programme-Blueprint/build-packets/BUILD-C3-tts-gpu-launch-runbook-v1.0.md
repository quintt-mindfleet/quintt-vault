---
name: BUILD-C3 — Indic-Speak TTS GPU launch runbook (console path)
type: ops-runbook
status: in-flight
version: v1.0
created: 2026-11-14
owner: masterpod
target_row: N-601
governing: ADR-P007 (Indic-Speak, HF, Apache-2.0, 22 languages) · P008-v1.1 (window 4:30–6:30 PM) · P009-v1.1 (g5.4xlarge pilot, Spot preferred → On-Demand fallback, ap-south-1)
---

# C3 — launch the voice/TTS GPU (console, no OpenCode)

## Step 0 — instance role (IAM, once)

IAM → Roles → Create role → Trusted: **AWS service → EC2** → attach a NEW customer policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "VoiceoversBatchWrite",
    "Effect": "Allow",
    "Action": ["s3:PutObject", "s3:GetObject", "s3:ListBucket"],
    "Resource": ["arn:aws:s3:::quintt-academy-voiceovers",
                 "arn:aws:s3:::quintt-academy-voiceovers/*"]
  }, {
    "Sid": "SSMCore",
    "Effect": "Allow",
    "Action": ["ssmmessages:*", "ssm:UpdateInstanceInformation", "ec2messages:*"],
    "Resource": "*"
  }]
}
```
Policy name: `AcademyVoiceoversBatchWrite`. Role name: **`academy-tts-gpu-role`**. (SSM grants give a non-SSH management path — belt-and-braces if the founder-IP drifts.)

## Step 1 — launch the instance (EC2 console)

| Field | Value |
|---|---|
| Name | `academy-tts-gpu-pilot` |
| AMI | **Deep Learning Base OSS Nvidia Driver GPU AMI (Ubuntu 22.04)** — ap-south-1 catalog; drivers preinstalled |
| Instance type | **g5.4xlarge** (1× A10G 24 GB). If capacity errors: retry another AZ, else P009 fallback (On-Demand) |
| Purchase option | **Spot preferred** (ADR P009) — set interruption behaviour "Stop" if offered; On-Demand acceptable for tonight's first batch |
| Key pair | your existing academy key (the one used for the main box) |
| Network/SG | NEW SG `academy-tts-gpu-sg`: inbound **SSH 22 from My IP only**; inbound **8000 from My IP only** (verification of the TTS endpoint); **no other inbound** |
| Storage | **200 GB gp3** root (weights + staging) |
| Advanced → IAM instance profile | `academy-tts-gpu-role` |
| Advanced → User data | the bootstrap script below |

### Bootstrap (paste as user data; set HF_TOKEN first)

```bash
#!/bin/bash
set -euo pipefail
exec > >(tee /var/log/tts-bootstrap.log) 2>&1
apt-get update -y && apt-get install -y python3-pip ffmpeg
pip3 install --no-cache-dir fastapi "uvicorn[standard]" torch --index-url https://download.pytorch.org/whl/cu121 || pip3 install fastapi "uvicorn[standard]" torch
pip3 install --no-cache-dir transformers accelerate soundfile boto3 huggingface_hub
mkdir -p /opt/tts && cd /opt/tts
# HF token arrives via SSM or is pasted post-launch — never committed anywhere.
cat > /opt/tts/server.py <<'PY'
from fastapi import FastAPI
app = FastAPI()
@app.get("/health")
def health(): return {"status": "ok", "model_loaded": False}
PY
nohup uvicorn server:app --host 0.0.0.0 --port 8000 > /var/log/tts-server.log 2>&1 &
```
(Model pull + real server = C4 step; tonight's bootstrap proves drivers + endpoint + S3 role.)

## Step 2 — the ADR window (EventBridge Scheduler, two rules)

EventBridge → Schedules → Create schedule (x2):
- **Start daily**: cron `20 16 * * ? *` (16:20 IST daily — 10 min warmup before the 4:30 window) → target **Amazon EC2 → StartInstances** → instance-id `academy-tts-gpu-pilot`'s id → new role (console creates it).
- **Stop daily**: cron `40 18 * * ? *` (18:40 IST — 10 min past close) → target **StopInstances**, same id.
Timezone: set schedule timezone to **Asia/Kolkata** in each rule. Result: GPU burns ~2h20m/day max — the P009 cost model (~$27/mo pilot).

## Verification (paste back)

1. EC2 shows state Running + **IAM role attached** (`academy-tts-gpu-role`).
2. From your Mac: `curl http://<instance-public-ip>:8000/health` → `{"status":"ok"…}` (SG scopes 8000 to your IP only).
3. `tail -30 /var/log/tts-bootstrap.log` via SSH or SSM → clean install.
4. Role S3 write smoke (SSH): `aws s3 cp /etc/hostname s3://quintt-academy-voiceovers/_smoke.txt` → succeeds; then delete it.

## Ledgered doctrines
- Spot-preferred w/ On-Demand fallback; window never 24/7 (P008/P009).
- Port 8000 is **founder-IP firewalled now and removed entirely when C4 finishes batching** — the runtime tutor path stays behind the platform, never raw-public.
- HF model id pinned at C4 bootstrap (`ai4bharat/indic-speech` or the official successor repo — the ADR's "or equivalent" resolves at pull time against HF, recorded in ledger with the exact id used).
