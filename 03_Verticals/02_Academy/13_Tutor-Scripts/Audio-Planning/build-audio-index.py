#!/usr/bin/env python3
"""
Build the Academy audio key index (CSV) from the audio filename dictionary.

Reads the inventory tables in academy-audio-filename-dictionary-v<VER>.md and
writes one row per planned audio object key, so production can be matched
against the dictionary mechanically instead of by eye.

Usage:
    python3 build-audio-index.py                      # English keys -> CSV
    python3 build-audio-index.py --all-languages      # all six languages
    python3 build-audio-index.py --version v0.4 --out audio-key-index-v0.4.csv

The dictionary remains authoritative. This index is a derived artefact: if the
two disagree, the dictionary wins and the index must be regenerated.
"""

import argparse
import csv
import pathlib
import re
import sys

LANGUAGES = [
    # (folder, token, bcp47, name)
    ("EN", "en", "en-IN", "English"),
    ("TA", "ta", "ta-IN", "Tamil"),
    ("HI", "hi", "hi-IN", "Hindi"),
    ("TE", "te", "te-IN", "Telugu"),
    ("ML", "ml", "ml-IN", "Malayalam"),
    ("KN", "kn", "kn-IN", "Kannada"),
]

HEADING = re.compile(r"^###\s+\[\[([^\]]+)\]\]")
SECTION = re.compile(r"^##\s+(.+?)\s*$")
PATH_CELL = re.compile(r"`(Audio/[^`]+\.mp3)`")

# Section headings that introduce an inventory whose tables are not under a
# per-script "###" heading. The source is named in the section prose instead.
SECTION_SOURCES = {
    "Common cue inventory": "academy-common-cues-english-master-script-v0.1",
}


def read_inventory(md_path):
    """Return list of (source_script, heading_label, object_key) in document order."""
    rows = []
    current_script = ""
    in_table = False
    for line in md_path.read_text(encoding="utf-8").splitlines():
        s = SECTION.match(line)
        if s:
            current_script = ""
            for marker, src in SECTION_SOURCES.items():
                if s.group(1).startswith(marker):
                    current_script = src
                    break
            in_table = False
            continue
        h = HEADING.match(line)
        if h:
            current_script = h.group(1)
            in_table = False
            continue
        if not line.startswith("|"):
            in_table = False
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2:
            continue
        # skip header and separator rows
        if set(cells[0]) <= {"-", ":"} or cells[0].lower() in {"script heading", "cue", "version"}:
            in_table = True
            continue
        if not in_table:
            continue
        for cell in cells:
            m = PATH_CELL.fullmatch(cell)
            if m:
                rows.append((current_script, cells[0], m.group(1)))
                break
    return rows


def classify(key):
    """Split an object key into its structural parts."""
    parts = key.split("/")          # Audio / track / ...
    track = parts[1]
    if track == "FQP":
        programme = parts[2]
        rest = parts[3:]
        track_label = f"FQP-{programme}"
        module = unit = lesson = ""
        if len(rest) >= 3 and rest[0].startswith("M") and rest[1].startswith("L"):
            module, lesson = rest[0], rest[1]
        else:
            module = rest[0] if rest else ""
        return track_label, programme, module, unit, lesson
    if track == "Common":
        return "Common", "", "", "", ""
    module = parts[2] if len(parts) > 2 else ""
    unit = lesson = ""
    pos = parts[3:-1]
    for p in pos:
        if p.startswith("U"):
            unit = p
        elif p.startswith("L") or p.startswith("S"):
            lesson = p
    return track, "", module, unit, lesson


def language_of(key, token_map):
    """Detect the existing language leaf folder of a key."""
    for folder, token, _bcp, _name in LANGUAGES:
        if f"/{folder}/" in key:
            return folder, token
    return "", ""


def localise(key, folder, token):
    """Swap the language leaf folder and the filename language token."""
    out = re.sub(
        r"/(%s)/([^/]+)$" % "|".join(f for f, _t, _b, _n in LANGUAGES),
        r"/%s/\2" % folder,
        key,
    )
    out = re.sub(
        r"-(%s)-" % "|".join(t for _f, t, _b, _n in LANGUAGES),
        "-%s-" % token,
        out,
    )
    return out


def main():
    ap = argparse.ArgumentParser()
    here = pathlib.Path(__file__).resolve().parent
    ap.add_argument("--dictionary", default=None)
    ap.add_argument("--version", default="v0.4")
    ap.add_argument("--out", default=None)
    ap.add_argument("--all-languages", action="store_true")
    args = ap.parse_args()

    if args.dictionary:
        md_path = pathlib.Path(args.dictionary)
    else:
        md_path = here.parent / f"academy-audio-filename-dictionary-{args.version}.md"
    if not md_path.is_file():
        sys.exit(f"ERROR: dictionary not found: {md_path}")

    out_path = pathlib.Path(args.out) if args.out else (
        here / f"academy-audio-key-index-{args.version}"
        f"{'-all-languages' if args.all_languages else ''}.csv"
    )

    inventory = read_inventory(md_path)
    if not inventory:
        sys.exit(f"ERROR: no audio keys parsed from {md_path}")

    fields = [
        "object_key", "track", "programme", "module", "unit", "lesson_or_stage",
        "language_folder", "language_code", "bcp47", "language_name",
        "filename", "source_script", "dictionary_version",
    ]

    rows = []
    for script, label, key in inventory:
        track_label, programme, module, unit, lesson = classify(key)
        folder, token = language_of(key, None)

        langs = LANGUAGES if args.all_languages else [
            (folder, token, dict((f, b) for f, _t, b, _n in LANGUAGES)[folder],
             dict((f, n) for f, _t, _b, n in LANGUAGES)[folder])
        ]
        for f, t, bcp, name in langs:
            lang_key = localise(key, f, t)
            rows.append({
                "object_key": lang_key,
                "track": track_label,
                "programme": programme,
                "module": module,
                "unit": unit,
                "lesson_or_stage": lesson,
                "language_folder": f,
                "language_code": t,
                "bcp47": bcp,
                "language_name": name,
                "filename": lang_key.rsplit("/", 1)[-1],
                "source_script": script,
                "dictionary_version": args.version,
            })

    with out_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    # report
    from collections import Counter
    by_track = Counter(r["track"] for r in rows)
    uniq_en = len(set(r["object_key"] for r in rows if r["language_folder"] == "EN"))
    print(f"dictionary : {md_path.name}")
    print(f"wrote      : {out_path.name}")
    print(f"rows       : {len(rows)}")
    print(f"unique keys: {len(set(r['object_key'] for r in rows))}")
    print(f"EN keys    : {uniq_en}")
    for k in sorted(by_track):
        print(f"  {k:<10} {by_track[k]}")


if __name__ == "__main__":
    main()
