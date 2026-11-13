---
name: BUILD-C1 — S3 voiceover bucket runbook (console path)
type: ops-runbook
status: in-flight
version: v1.0
created: 2026-11-13
owner: masterpod
target_row: N-599
context: OpenCode window closed (rate limit); founder executes in AWS console; no box/SSH needed
---

# C1 — create the voiceover bucket (ADR-P010: private, presigned-only)

Region: **ap-south-1 (Mumbai)** — matches the existing estate (RDS, Cognito `ap-south-1_EnA8V10rK`, SES).
Bucket name: **`quintt-academy-voiceovers`** *(S3 names are global; if taken: `quintt-academy-voiceovers-prod`, then record the change back here and in the IaC step below)*.

## Console steps (~5 min)

1. **S3 → Create bucket**
   - Name: `quintt-academy-voiceovers` · Region: Asia Pacific (Mumbai) ap-south-1
   - Object Ownership: **Bucket owner enforced** (default; ACLs disabled) ✓
   - **Block Public Access: leave ALL FOUR boxes ticked** (this is the ADR rule; never untick)
   - Bucket Versioning: **Disable** (audio is regenerated, not mutated)
   - Default encryption: **SSE-S3 (AES-256)** — default, no KMS cost
   - Advanced → Object Lock: off → **Create bucket**
2. **CORS** (bucket → Permissions → Cross-origin resource sharing → Edit) — paste:
```json
[
  {
    "AllowedHeaders": ["*"],
    "AllowedMethods": ["GET"],
    "AllowedOrigins": ["https://learn.quintt.co.in", "https://www.quintt.co.in"],
    "ExposeHeaders": ["ETag"],
    "MaxAgeSeconds": 3000
  }
]
```
   (Get-only; the `<audio>` tag needs no CORS, but a future fetch-based player does — cheap to have now.)
3. **Lifecycle: none.** Pre-generated audio is small and permanent; revisit Intelligent-Tiering only if the catalogue grows past ~GBs. Recorded as deliberate.
4. **IAM policy (for C5's presign)** — IAM → Policies → Create policy → JSON:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "VoiceoversPresignRead",
    "Effect": "Allow",
    "Action": ["s3:GetObject"],
    "Resource": "arn:aws:s3:::quintt-academy-voiceovers/*"
  }]
}
```
   Name: `AcademyVoiceoversPresignRead`. **Do not attach it to anything yet** — C5 wires it to the api's principal when OpenCode returns.

## Verification (paste back to me)

After creation: bucket → Properties → report **(1)** "Block all public access: On" **(2)** region line **(3)** the exact bucket name as created. Also upload NOTHING yet — objects arrive via the C4 batch script.

## Doctrines ledgered

- Presigned-only reads (N-603); no public objects, ever; CloudFront only with the Phase-3 redesign.
- No user-identity-dependent naming of objects; layout `{lesson_id}/{language}/{segment}.mp3` (set by C4).
- IaC codification into `academy-infra` happens when OpenCode returns (function of doctrine, not of function).

## CHANGELOG
| v1.0 | 2026-11-13 | Console runbook authored during OpenCode window; region locked ap-south-1; presign-read IAM policy specced pre-created-unattached. |
