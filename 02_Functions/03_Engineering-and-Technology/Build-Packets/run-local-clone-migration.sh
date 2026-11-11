#!/usr/bin/env bash
# BUILD-PLATFORM-029 — Cloud → Local migration runbook (corrected v2)
# Date: 2026-11-11
#
# Corrects the original runbook per review findings B1–B6:
#   - Data-only restore (schema stays authoritative from migration chain)
#   - No --clean (avoids DROP SCHEMA public / pgvector / ACL loss)
#   - supabase db reset --version for atomic schema pinning
#   - supabase migration up for history recording (not psql -f)
#   - Gate on prod head, branch on the result
#
# Usage:
#   1. Set PROD_PW env var:  export PROD_PW='your-pooler-password'
#   2. cd academy-platform
#   3. ./run-local-clone-migration.sh
#
# Prerequisites:
#   - supabase CLI v2.107.0 (pinned)
#   - pg_dump / pg_restore / psql ≥ 14
#   - Local stack running (supabase start), project linked
#   - Idempotency fix from BUILD-PLATFORM-028 applied + committed

set -euo pipefail

# ── Config ──────────────────────────────────────────────────────────────
PROD_HOST="aws-0-ap-south-1.pooler.supabase.com"
PROD_PORT="5443"
PROD_USER="postgres.dqveqtiypwbgvwromfhd"
PROD_DB="postgres"

LOCAL_HOST="127.0.0.1"
LOCAL_PORT="54422"
LOCAL_USER="postgres"
LOCAL_DB="postgres"

PROD_URL="postgresql://${PROD_USER}:\${PROD_PW}@${PROD_HOST}:${PROD_PORT}/${PROD_DB}"
LOCAL_URL="postgresql://${LOCAL_USER}:postgres@${LOCAL_HOST}:${LOCAL_PORT}/${LOCAL_DB}"

PRE_ONBOARDING_VERSION="20261104150000"
MIGRATION_225141="20261104225141_platform_programme_identity_and_onboarding.sql"
MIGRATION_120000="20261106120000_me_analytics_foundations.sql"

DUMP_DIR="./.migration-dumps"

# ── Helpers ────────────────────────────────────────────────────────────
log()  { echo "[$(date -u +%H:%M:%S)] $*"; }
die()  { echo "[FATAL] $*" >&2; exit 1; }

check_prereqs() {
  command -v supabase >/dev/null || die "supabase CLI not found"
  command -v pg_dump  >/dev/null || die "pg_dump not found"
  command -v pg_restore >/dev/null || die "pg_restore not found"
  command -v psql     >/dev/null || die "psql not found"
  [ -n "${PROD_PW:-}" ] || die "PROD_PW env var not set (pooler password)"

  # Verify local stack is running
  supabase status 2>/dev/null | grep -q "API" || die "Local stack not running (supabase start first)"
}

get_prod_head() {
  psql "${PROD_URL}" -t -A -c \
    "SELECT version FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 5;"
}

get_local_head() {
  psql "${LOCAL_URL}" -t -A -c \
    "SELECT version FROM supabase_migrations.schema_migrations ORDER BY version DESC LIMIT 5;"
}

verify_counts() {
  local label="$1"
  log "Verifying counts (${label})..."
  psql "${LOCAL_URL}" -c "
    SELECT 'progress' AS t, count(*) FROM public.progress
    UNION ALL SELECT 'certificates', count(*) FROM public.certificates
    UNION ALL SELECT 'enrollments', count(*) FROM public.enrollments
    UNION ALL SELECT 'assessment_attempts', count(*) FROM public.assessment_attempts
    UNION ALL SELECT 'lessons', count(*) FROM public.lessons
    ORDER BY t;"
}

# ── Step 0: Gate on prod head ─────────────────────────────────────────
gate_prod_head() {
  log "Step 0: Checking production migration head..."
  local prod_head
  prod_head=$(get_prod_head)
  log "Production head: $(echo "$prod_head" | tr '\n' ' ')"

  # Check if prod is at or beyond the pre-onboarding version
  if ! echo "$prod_head" | grep -q "$PRE_ONBOARDING_VERSION"; then
    die "Production head does not include $PRE_ONBOARDING_VERSION.
Production head: $(echo "$prod_head" | tr '\n' ' ')
This runbook requires prod to be at exactly $PRE_ONBOARDING_VERSION.
If prod is ahead (already has 225141), use the head-restore variant (see ADR §8.2)."
  fi

  # Check if prod is already at or beyond 225141
  if echo "$prod_head" | grep -q "20261104225141"; then
    die "Production already has migration 225141 applied.
The ordering trap does not apply — prod data already has granted_by populated.
Use the head-restore variant: reset local to head, restore data-only, verify.
See ADR §8.2 for the branch."
  fi

  log "Production is at $PRE_ONBOARDING_VERSION (pre-onboarding). Ordering trap applies."
}

# ── Step 1: Dump production data (data-only, public + auth) ───────────
dump_production() {
  log "Step 1: Dumping production data (data-only)..."
  mkdir -p "$DUMP_DIR"

  # Public data only — no DDL, no schema objects
  log "  Dumping public schema data..."
  pg_dump "${PROD_URL}" \
    --schema=public \
    --data-only \
    --no-owner \
    --no-privileges \
    -Fc \
    -f "${DUMP_DIR}/production_public_data.dump"

  # Auth users + identities (public.users FK → auth.users)
  log "  Dumping auth.users and auth.identities..."
  pg_dump "${PROD_URL}" \
    --table=auth.users \
    --table=auth.identities \
    --data-only \
    --no-owner \
    --no-privileges \
    -Fc \
    -f "${DUMP_DIR}/production_auth.dump"

  log "  Dumps created: $(ls -la ${DUMP_DIR}/)"
}

# ── Step 2: Reset local to pre-onboarding, no seed ───────────────────
reset_local() {
  log "Step 2: Resetting local stack to $PRE_ONBOARDING_VERSION (no seed)..."
  supabase db reset --version "$PRE_ONBOARDING_VERSION" --no-seed

  local local_head
  local_head=$(get_local_head)
  log "  Local head now: $(echo "$local_head" | tr '\n' ' ')"

  if ! echo "$local_head" | grep -q "$PRE_ONBOARDING_VERSION"; then
    die "Local reset did not reach $PRE_ONBOARDING_VERSION.
Local head: $(echo "$local_head" | tr '\n' ' ')"
  fi
}

# ── Step 3: Restore data (auth first, then public) ───────────────────
restore_data() {
  log "Step 3: Restoring production data..."

  # Auth first — public.users FK references auth.users
  log "  Restoring auth.users + auth.identities..."
  pg_restore --data-only --disable-triggers \
    -d "${LOCAL_URL}" \
    "${DUMP_DIR}/production_auth.dump"

  # Then public data
  log "  Restoring public data..."
  pg_restore --data-only --disable-triggers \
    -d "${LOCAL_URL}" \
    "${DUMP_DIR}/production_public_data.dump"

  # Re-enable triggers
  psql "${LOCAL_URL}" -c "
    ALTER TABLE public.progress ENABLE TRIGGER ALL;
    ALTER TABLE public.certificates ENABLE TRIGGER ALL;
    ALTER TABLE public.enrollments ENABLE TRIGGER ALL;
    ALTER TABLE public.assessment_attempts ENABLE TRIGGER ALL;
    ALTER TABLE public.lessons ENABLE TRIGGER ALL;
  " 2>/dev/null || log "  (some tables may not have had triggers disabled — skipping re-enable)"
}

# ── Step 4: Apply delta through the CLI ───────────────────────────────
apply_delta() {
  log "Step 4: Applying migrations to head via CLI..."
  supabase migration up --local

  local local_head
  local_head=$(get_local_head)
  log "  Local head now: $(echo "$local_head" | tr '\n' ' ')"

  if ! echo "$local_head" | grep -q "20261104225141"; then
    die "Migration 225141 was not applied. Local head: $(echo "$local_head" | tr '\n' ' ')"
  fi
  if ! echo "$local_head" | grep -q "20261106120000"; then
    log "  Warning: $MIGRATION_120000 not applied yet — run 'supabase migration up --local' again"
  fi
}

# ── Step 5: Verify ───────────────────────────────────────────────────
verify() {
  log "Step 5: Verifying restored data..."
  verify_counts "post-migration"

  log "Baseline expected: progress 70 · certificates 1 · enrollments 16 · assessment_attempts 280 · lessons 25"

  # Check for NULL granted_by on active enrollments (should be 0 after backfill)
  local null_granted
  null_granted=$(psql "${LOCAL_URL}" -t -A -c \
    "SELECT count(*) FROM public.enrollments WHERE status = 'active' AND granted_by IS NULL;")
  if [ "$null_granted" -ne 0 ]; then
    log "  WARNING: $null_granted active enrollments have NULL granted_by (backfill may have failed)"
  else
    log "  granted_by backfill: OK (0 NULLs on active enrollments)"
  fi
}

# ── Main ─────────────────────────────────────────────────────────────
main() {
  log "=== Cloud → Local Migration (corrected runbook v2) ==="
  check_prereqs

  gate_prod_head
  dump_production
  reset_local
  restore_data
  apply_delta
  verify

  log "=== Migration complete ==="
  log "Local stack at head with production data restored."
  log "Next: FDE content pipeline (12 modules × 3 lessons) → local PG."
}

main "$@"
