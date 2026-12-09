#!/bin/bash
# ==============================================================================
# Academy Voice Tutor — Audio Folder Scaffold (dictionary v0.4, language-last)
# ------------------------------------------------------------------------------
# Creates the destination folder tree defined in
#   academy-audio-filename-dictionary-v0.4.md
#
# Structure: Audio/<TRACK>/<MODULE>[/<UNIT>]/<LESSON>/<LANG>/
#   AG      Audio/AG/M1/L01/EN/
#   AG M8   Audio/AG/M8/S01/EN/          (stages, not lessons)
#   FDE     Audio/FDE/M1/U01/L01/EN/
#   FQP/AG  Audio/FQP/AG/M1/L01/EN/
#   FQP/FDE Audio/FQP/FDE/M1/L01/EN/
#   Common  Audio/Common/EN/             (exception: no module/lesson level)
#
# Safe to re-run: uses mkdir -p, never deletes anything, never writes files.
#
# Usage:
#   bash create-audio-folders-v0.4.sh                       # all 6 languages
#   bash create-audio-folders-v0.4.sh --langs EN            # English only
#   bash create-audio-folders-v0.4.sh --langs "EN TA"       # two languages
#   bash create-audio-folders-v0.4.sh --dry-run             # preview, no changes
#   bash create-audio-folders-v0.4.sh --root "/path/to/Audio"
#
# Default root: /Users/ag/AG Folder/Quintuple/Academy-voice-generation/Audio
# ==============================================================================

set -euo pipefail

ROOT="/Users/ag/AG Folder/Quintuple/Academy-voice-generation/Audio"
LANGS="EN TA HI TE ML KN"
DRY_RUN=0

# ---------------------------- argument parsing --------------------------------
while [ $# -gt 0 ]; do
  case "$1" in
    --root)    ROOT="${2:?--root needs a path}"; shift 2 ;;
    --langs)   LANGS="${2:?--langs needs one or more codes}"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) sed -n '2,30p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1 (try --help)" >&2; exit 1 ;;
  esac
done

# ------------------------------- guard rails ----------------------------------
if [ ! -d "$ROOT" ]; then
  echo "ERROR: root folder does not exist:" >&2
  echo "       $ROOT" >&2
  echo "Create it first, or pass --root \"/your/path/Audio\"." >&2
  exit 1
fi

for L in $LANGS; do
  case "$L" in
    EN|TA|HI|TE|ML|KN) ;;
    *) echo "ERROR: unsupported language code '$L'. Use EN TA HI TE ML KN." >&2; exit 1 ;;
  esac
done

COUNT=0
mk() {
  # mk "$ROOT/AG/M1/L01/EN"
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "  would create: ${1#"$ROOT"/}"
  else
    mkdir -p "$1"
  fi
  COUNT=$((COUNT + 1))
}

echo "Academy audio scaffold — dictionary v0.4 (language-last)"
echo "Root:      $ROOT"
echo "Languages: $LANGS"
[ "$DRY_RUN" -eq 1 ] && echo "Mode:      DRY RUN (nothing will be written)"
echo

for LANG_CODE in $LANGS; do
  echo "[$LANG_CODE]"

  # -------- AG: modules 1-7 are lessons; module 8 uses stages ----------------
  for L in 01 02 03; do mk "$ROOT/AG/M1/L$L/$LANG_CODE"; done
  for L in 01 02 03; do mk "$ROOT/AG/M2/L$L/$LANG_CODE"; done
  for L in 01 02 03; do mk "$ROOT/AG/M3/L$L/$LANG_CODE"; done
  for L in 01 02 03; do mk "$ROOT/AG/M4/L$L/$LANG_CODE"; done
  for L in 01 02 03 04; do mk "$ROOT/AG/M5/L$L/$LANG_CODE"; done   # M5 has 4 lessons
  for L in 01 02 03; do mk "$ROOT/AG/M6/L$L/$LANG_CODE"; done
  for L in 01 02 03; do mk "$ROOT/AG/M7/L$L/$LANG_CODE"; done
  for S in 01 02 03; do mk "$ROOT/AG/M8/S$S/$LANG_CODE"; done

  # -------- FDE: modules 1-5, units hold 3 lessons each ---------------------
  # M1: U01-U02   M2: U01-U03   M3: U01-U02   M4: U01-U02   M5: U01-U03
  for U in 01 02; do
    for L in 01 02 03; do mk "$ROOT/FDE/M1/U$U/L$L/$LANG_CODE"; done
  done
  for U in 01 02 03; do
    for L in 01 02 03; do mk "$ROOT/FDE/M2/U$U/L$L/$LANG_CODE"; done
  done
  for U in 01 02; do
    for L in 01 02 03; do mk "$ROOT/FDE/M3/U$U/L$L/$LANG_CODE"; done
  done
  for U in 01 02; do
    for L in 01 02 03; do mk "$ROOT/FDE/M4/U$U/L$L/$LANG_CODE"; done
  done
  for U in 01 02 03; do
    for L in 01 02 03; do mk "$ROOT/FDE/M5/U$U/L$L/$LANG_CODE"; done
  done

  # -------- FQP: AG and FDE, modules 1-4, two lessons each ------------------
  for M in 1 2 3 4; do
    for L in 01 02; do mk "$ROOT/FQP/AG/M$M/L$L/$LANG_CODE"; done
  done
  for M in 1 2 3 4; do
    for L in 01 02; do mk "$ROOT/FQP/FDE/M$M/L$L/$LANG_CODE"; done
  done

  # -------- Common cues: no module/lesson level (documented exception) ------
  mk "$ROOT/Common/$LANG_CODE"

  echo
done

echo "-------------------------------------------------------------"
if [ "$DRY_RUN" -eq 1 ]; then
  echo "DRY RUN complete: $COUNT folders would be created."
else
  echo "Done: $COUNT leaf folders ensured under $ROOT"
  echo "Verify with:  find \"$ROOT\" -type d | wc -l"
  echo "              find \"$ROOT\" -type d -name EN"
fi
