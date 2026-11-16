#!/usr/bin/env bash
# ==============================================================================
# Quintuple Academy — Local Audio Directory Setup Script
# Creates canonical directory trees for Tier 1 sessions & common assets
# ==============================================================================

set -euo pipefail

BASE_DIR="quintuple_academy_tts_batch/audio/approved"

echo "Creating audio directory structure under: ${BASE_DIR}"

# 1. Common Reusable Assets
for lang in en ta hi; do
    mkdir -p "${BASE_DIR}/common/${lang}"
done

# 2. Tier 1 Sessions (S01 through S10)
for i in $(seq -w 1 10); do
    session="WS-T1-S${i}"
    for lang in en ta hi; do
        mkdir -p "${BASE_DIR}/${session}/${lang}"
    done
done

echo "✅ All audio directories created successfully!"
echo "Directory tree ready under: ${BASE_DIR}"
