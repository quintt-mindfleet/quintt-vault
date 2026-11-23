---
name: BUILD-C2/C5 — lesson_voiceovers schema + presigned serving
type: handoff
status: ready
version: v1.0
created: 2026-11-14
owner: masterpod
target_rows: N-600 (C2 schema), N-603 (C5 presigned serving)
governing: ADR-P010 (presigned-only; private bucket), N-579, N-626 doctrine (table migrations include grants)
---

# C2 — `lesson_voiceovers` on the platform migration chain

Migration file (chain position: next platform migration id; name `*_lesson_voiceovers.sql`):

```sql
-- C2: lesson voiceovers (ADR-P010) — audio catalog for pre-generated lesson audio.
-- audio_url stores the S3 KEY (not a URL): {lesson_id}/{language}/{segment}.mp3 under quintt-academy-voiceovers.
BEGIN;

CREATE TABLE IF NOT EXISTS public.lesson_voiceovers (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  lesson_id uuid NOT NULL REFERENCES public.lessons(id) ON DELETE CASCADE,
  language text NOT NULL,                       -- 'en', 'ta', … (BCP-47 short form)
  segment text NOT NULL,                        -- ADR-P010: 'greeting' | 'name' | 'script' | 'alt:<kind>'
  audio_key text NOT NULL,                      -- S3 object key (bucket is environmental)
  byte_length integer,
  duration_ms integer,
  model_id text,                                -- pinned at generation (C4 ledger)
  script_sha256 text,                           -- provenance: hash of the exact script text synthesized
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT lesson_voiceovers_natural UNIQUE (lesson_id, language, segment)
);

-- N-626 doctrine: grants land WITH the table, not as a post-hoc console patch.
-- Nothing here is readable by 'authenticated' directly — audio is served only via C5 presign.
REVOKE ALL ON public.lesson_voiceovers FROM authenticated;
-- (service role / api superuser keep full access via ownership; adjust role name if the chain diff)

ALTER TABLE public.lesson_voiceovers ENABLE ROW LEVEL SECURITY;
-- No permissive/read policy for authenticated: catalog is service-side only (G: presign flow).

COMMIT;
```

Acceptance: migration applies idempotently (re-run → no-op); `lesson_voiceovers_natural` uniqueness proven by a duplicate-insert reject; RLS enabled (`relrowsecurity=true`).

# C5 — presigned serving route (academy-api)

Endpoint: `GET /v1/lessons/:lessonId/voiceover?language=en&segment=script`

1. Auth (existing middleware) → resolve tenant + user.
2. **Access check mirrors the lesson rule**: lesson is preview (`module_access_policies.is_preview` computed field) → allow; else require an `active` (or AG-gated fde) enrollment for that lesson's programme. 404-vs-403 doctrine: same shape as lessons.ts already returns locked — reuse its pattern, don't invent.
3. Look up `lesson_voiceovers` row by (lessonId, language, segment) → 404 `VOICEOVER_NOT_FOUND` if absent.
4. Presign `s3:GetObject` on `audio_key` with **15-minute** expiry using the api's AWS credentials; return `{ url, expires_in: 900 }`.
5. Audit-log issuance (existing auditRepository) — audio access is edge-of-gate; log rows let support answer "who heard what".

**IAM wiring (the deferred C1 attach):** attach policy `AcademyVoiceoversPresignRead` (arn:aws:iam::486208158119:policy/AcademyVoiceoversPresignRead — verified today) to the api runtime principal. Engine measures the principal first (`/health` env or task-role/instance-profile on the api box) — never assumed.

# Gates
G1 migration idempotent + RLS on · G2 preview lesson voiceover fetchable unauthed-or-preview-auth path, non-preview without enrollment → refused · G3 presigned URL works in-browser via <audio>; direct s3 console URL stays blocked (Block-public still On) · G4 expiry actually expires (15 min; wait-test or TTL asserted in code) · G5 audit row per issuance.

# Out of scope here
C3 GPU (quota-blocked), C4 batch generation (vault artefacts in progress), name-recording flow (ADR-P010 § — deferred lane), CloudFront (Phase 3).
