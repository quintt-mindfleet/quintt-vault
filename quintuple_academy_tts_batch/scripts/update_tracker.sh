#!/usr/bin/env bash
# ==============================================================================
# Quintuple Academy — Automated Audio Production Tracker Launcher
# Rebranded: Quintuple Academy (formerly MindFleet Academy Platform)
# Usage:
#   ./update_tracker.sh          # Audits files and updates PROGRESS-TRACKER.md
#   ./update_tracker.sh --fix    # Audits and auto-fixes near-match filenames
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_EXEC="$(command -v python3 || command -v python)"

exec "$PYTHON_EXEC" "${SCRIPT_DIR}/update_tracker.py" "$@"
