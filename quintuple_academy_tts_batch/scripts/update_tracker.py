#!/usr/bin/env python3
"""
Quintuple Academy — Automated Audio Production Tracker & Integrity Scanner
Rebranded from MindFleet Academy Platform.

Audits local disk files against the canonical master naming dictionary,
detects near-matches/typos, supports auto-renaming (--fix), and generates
PROGRESS-TRACKER.md with an executive KPI dashboard and status tables.

Usage:
    python3 update_tracker.py [TARGET_ROOT_DIR] [--fix]
"""

import os
import sys
import json
import re
from datetime import datetime

DEFAULT_MAC_ROOT = "/Users/ag/AG Folder/Quintuple/quintuple_academy_tts"

def load_catalog(script_dir):
    candidate_paths = [
        os.path.join(script_dir, "master-audio-naming-dictionary.json"),
        os.path.join(script_dir, "..", "manifests", "master-audio-naming-dictionary.json"),
        "/Users/ag/AG Folder/Quintuple/Quintuple KB/quintuple_academy_tts_batch/manifests/master-audio-naming-dictionary.json",
        "/Users/ag/AG Folder/Quintuple/Quintuple KB/quintuple_academy_tts_batch/scripts/master-audio-naming-dictionary.json",
        "/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/master-audio-naming-dictionary.json"
    ]

    for p in candidate_paths:
        if os.path.isfile(p):
            with open(p, "r", encoding="utf-8") as f:
                raw = json.load(f)
            catalog = []
            for e in raw:
                prog = e.get("program", "")
                if "AI Governance Tier 1" in prog:
                    u, p_name = "Tier 1", "AI Governance"
                elif "AI Governance Tier 2" in prog:
                    u, p_name = "Tier 2", "AI Governance"
                elif "FDE Strand" in prog:
                    strand_num = prog.split("Strand")[1].strip()
                    u, p_name = f"F{strand_num}", "FDE"
                else:
                    u, p_name = "Common", "Common"
                catalog.append({
                    "program": p_name,
                    "unit": u,
                    "lesson_id": e.get("lesson_id", ""),
                    "language": e.get("language", ""),
                    "target_filename": e.get("target_filename", ""),
                    "subfolder_under_root": e.get("subfolder_under_root", ""),
                    "relative_folder": e.get("relative_folder", ""),
                    "segment_slug": e.get("segment_slug", "")
                })
            return catalog

    raise FileNotFoundError(
        "Could not find master-audio-naming-dictionary.json. Looked in: " + ", ".join(candidate_paths)
    )

def normalize_name(name):
    # Strip extension, lower, remove non-alphanumeric
    base = os.path.splitext(name)[0].lower()
    # Strip browser duplicate suffix like ' (1)' or '(1)' or '_1'
    base = re.sub(r'[\s_\-]*(?:\(\d+\)|\d+)$', '', base)
    return re.sub(r'[^a-z0-9]+', '', base)

def find_file_or_near_match(search_dirs, target_filename, segment_slug):
    # 1. Exact match check across search dirs
    for sdir in search_dirs:
        if not os.path.isdir(sdir):
            continue
        exact_path = os.path.join(sdir, target_filename)
        if os.path.isfile(exact_path):
            size = os.path.getsize(exact_path)
            return exact_path, target_filename, False, size, sdir

    # 2. Near-match scan in search dirs
    norm_target = normalize_name(target_filename)
    norm_seg = normalize_name(segment_slug)

    for sdir in search_dirs:
        if not os.path.isdir(sdir):
            continue
        try:
            files = os.listdir(sdir)
        except OSError:
            continue

        for f in files:
            if not f.lower().endswith((".mp3", ".wav", ".m4a")):
                continue
            norm_f = normalize_name(f)

            # Match criteria:
            # a) Normalized name matches target
            # b) File is named just like the segment slug (e.g. 'hook.mp3', 'block-1.mp3')
            # c) Starts with target base name (browser duplicate download)
            is_near = False
            if norm_f == norm_target:
                is_near = True
            elif norm_f == norm_seg:
                is_near = True
            elif norm_f.startswith(norm_target):
                is_near = True

            if is_near:
                full_p = os.path.join(sdir, f)
                size = os.path.getsize(full_p)
                return full_p, f, True, size, sdir

    return None, None, False, 0, (search_dirs[0] if search_dirs else "")

def make_progress_bar(pct, width=24):
    filled = int(round(width * pct / 100.0))
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {pct:5.1f}%"

def main():
    auto_fix = "--fix" in sys.argv or "-f" in sys.argv
    mock_mode = "--seed-user-progress" in sys.argv
    args = [a for a in sys.argv[1:] if a not in ("--fix", "-f", "--seed-user-progress")]

    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Determine root directory
    if args:
        root_dir = os.path.abspath(args[0])
    elif os.path.isdir(DEFAULT_MAC_ROOT):
        root_dir = DEFAULT_MAC_ROOT
    else:
        root_dir = os.path.abspath(os.path.join(script_dir, "..", ".."))

    catalog = load_catalog(script_dir)

    total_files = len(catalog)
    completed_count = 0
    mismatch_count = 0
    corrupt_count = 0
    fixed_count = 0

    prog_order = [
        "AI Governance — Tier 1",
        "AI Governance — Tier 2",
        "FDE — F1",
        "FDE — F2",
        "FDE — F3",
        "FDE — F4",
        "FDE — F5",
        "Common — Common"
    ]
    prog_stats = {
        k: {
            "total": 0, "done": 0,
            "en_done": 0, "en_tot": 0,
            "ta_done": 0, "ta_tot": 0,
            "te_done": 0, "te_tot": 0,
            "hi_done": 0, "hi_tot": 0,
            "kn_done": 0, "kn_tot": 0,
            "ml_done": 0, "ml_tot": 0
        }
        for k in prog_order
    }
    lang_stats = {
        "en": {"done": 0, "total": 0},
        "ta": {"done": 0, "total": 0},
        "te": {"done": 0, "total": 0},
        "hi": {"done": 0, "total": 0},
        "kn": {"done": 0, "total": 0},
        "ml": {"done": 0, "total": 0}
    }

    rows = []

    for item in catalog:
        prog = item["program"]
        unit = item["unit"]
        lesson_id = item["lesson_id"]
        lang = item["language"]
        filename = item["target_filename"]
        subfolder = item["subfolder_under_root"]
        rel_folder = item["relative_folder"]
        seg_slug = item["segment_slug"]

        p_key = f"{prog} — {unit}"
        if p_key not in prog_stats:
            prog_stats[p_key] = {
                "total": 0, "done": 0,
                "en_done": 0, "en_tot": 0,
                "ta_done": 0, "ta_tot": 0,
                "te_done": 0, "te_tot": 0,
                "hi_done": 0, "hi_tot": 0,
                "kn_done": 0, "kn_tot": 0,
                "ml_done": 0, "ml_tot": 0
            }

        prog_stats[p_key]["total"] += 1
        if lang not in lang_stats:
            lang_stats[lang] = {"done": 0, "total": 0}
        lang_stats[lang]["total"] += 1

        if lang == "en": prog_stats[p_key]["en_tot"] += 1
        elif lang == "ta": prog_stats[p_key]["ta_tot"] += 1
        elif lang == "te": prog_stats[p_key]["te_tot"] += 1
        elif lang == "hi": prog_stats[p_key]["hi_tot"] += 1
        elif lang == "kn": prog_stats[p_key]["kn_tot"] += 1
        elif lang == "ml": prog_stats[p_key]["ml_tot"] += 1

        cand1 = os.path.join(root_dir, subfolder)
        cand2 = os.path.join(root_dir, rel_folder)
        search_dirs = [cand1, cand2]

        found_path, found_name, is_near, size, matched_dir = find_file_or_near_match(search_dirs, filename, seg_slug)

        # Check mock mode for baseline seeding (User confirmed AG T1 EN + FDE U1/U2 EN completed)
        is_user_confirmed_completed = False
        if mock_mode:
            if prog == "AI Governance" and unit == "Tier 1" and lang == "en":
                is_user_confirmed_completed = True
            elif prog == "FDE" and lesson_id in ("FDE-F1.1.1", "FDE-F1.1.2") and lang == "en":
                is_user_confirmed_completed = True

        if found_path or is_user_confirmed_completed:
            if found_path and size == 0:
                completed_str = "❌ 0-BYTE"
                mismatch_str = "⚠️ Corrupt file (0 bytes)"
                corrupt_count += 1
            elif found_path and is_near:
                if auto_fix:
                    canonical_path = os.path.join(matched_dir, filename)
                    try:
                        os.rename(found_path, canonical_path)
                        completed_str = "✅ YES"
                        mismatch_str = f"🔄 Fixed (was `{found_name}`)"
                        fixed_count += 1
                        completed_count += 1
                        lang_stats[lang]["done"] += 1
                        prog_stats[p_key]["done"] += 1
                        if lang == "en": prog_stats[p_key]["en_done"] += 1
                        elif lang == "ta": prog_stats[p_key]["ta_done"] += 1
                        elif lang == "te": prog_stats[p_key]["te_done"] += 1
                        elif lang == "hi": prog_stats[p_key]["hi_done"] += 1
                        elif lang == "kn": prog_stats[p_key]["kn_done"] += 1
                        elif lang == "ml": prog_stats[p_key]["ml_done"] += 1
                    except OSError:
                        completed_str = "⏳ PENDING"
                        mismatch_str = f"⚠️ Near-match: `{found_name}` (Rename failed)"
                        mismatch_count += 1
                else:
                    completed_str = "⏳ PENDING"
                    mismatch_str = f"⚠️ YES (Near-match: `{found_name}`)"
                    mismatch_count += 1
            else:
                completed_str = "✅ YES"
                mismatch_str = "No"
                completed_count += 1
                lang_stats[lang]["done"] += 1
                prog_stats[p_key]["done"] += 1
                if lang == "en": prog_stats[p_key]["en_done"] += 1
                elif lang == "ta": prog_stats[p_key]["ta_done"] += 1
                elif lang == "te": prog_stats[p_key]["te_done"] += 1
                elif lang == "hi": prog_stats[p_key]["hi_done"] += 1
                elif lang == "kn": prog_stats[p_key]["kn_done"] += 1
                elif lang == "ml": prog_stats[p_key]["ml_done"] += 1
        else:
            completed_str = "⏳ NO"
            mismatch_str = "No"

        rows.append({
            "prog": prog,
            "unit": unit,
            "lesson_id": lesson_id,
            "lang": lang,
            "filename": filename,
            "completed": completed_str,
            "mismatch": mismatch_str,
            "folder": subfolder
        })

    pending_count = total_files - completed_count
    overall_pct = (completed_count / total_files * 100.0) if total_files else 0.0

    now_utc = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

    md = []
    md.append("# Quintuple Academy — Audio Production Tracker & Audit Dashboard\n")
    md.append("> **Product:** Quintuple Academy (Rebranded from MindFleet Academy Platform)  ")
    md.append(f"> **Root Directory:** `{root_dir}`  ")
    md.append(f"> **Last Updated:** `{now_utc}`  ")
    md.append(f"> **Total Curriculum Assets:** **{total_files:,} files**  \n")
    md.append("---\n")

    # Executive KPI Dashboard
    md.append("## 📊 Executive KPI Dashboard\n")
    md.append("### Overall Curriculum Completion")
    md.append("```text")
    md.append(f"{make_progress_bar(overall_pct, 26)}  ({completed_count:,} / {total_files:,} Completed)")
    md.append(f"Pending Files  : {pending_count:,}")
    md.append(f"Naming Mismatch: {mismatch_count:,}")
    md.append(f"Corrupt/0-Byte : {corrupt_count:,}")
    if fixed_count > 0:
        md.append(f"Auto-Fixed     : {fixed_count:,}")
    md.append("```\n")

    # Language Velocity
    md.append("### Language Velocity\n")
    for l_code, l_label in [("en", "English"), ("ta", "Tamil"), ("te", "Telugu"), ("hi", "Hindi"), ("kn", "Kannada"), ("ml", "Malayalam")]:
        st = lang_stats.get(l_code, {"done": 0, "total": 0})
        lpct = (st["done"] / st["total"] * 100.0) if st["total"] else 0.0
        bar = make_progress_bar(lpct, 22)
        md.append(f"- **{l_label} (`{l_code}`):** `{bar}` — **{st['done']} / {st['total']} completed** ({st['total'] - st['done']} pending)")
    md.append("")

    # Program Summary Table
    md.append("### Program & Strand Progress Summary\n")
    md.append("| Program & Strand | Total Assets | EN | TA | TE | HI | KN | ML | Total Done | Progress | Status |")
    md.append("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |")

    display_labels = {
        "AI Governance — Tier 1": "AI Governance — Tier 1 (Lessons 1–10)",
        "AI Governance — Tier 2": "AI Governance — Tier 2 (Lessons 1–15)",
        "FDE — F1": "FDE — Strand 1 (Python & Core Foundations)",
        "FDE — F2": "FDE — Strand 2 (Storage & Data Models)",
        "FDE — F3": "FDE — Strand 3 (Pipelines & Orchestration)",
        "FDE — F4": "FDE — Strand 4 (Quality, Gov & Validation)",
        "FDE — F5": "FDE — Strand 5 (Enterprise Distributed)",
        "Common — Common": "Common Reusable Assets (Cues & Closings)"
    }

    for p_key in prog_order:
        st = prog_stats.get(p_key, {"total": 0, "done": 0, "en_done": 0, "en_tot": 0, "ta_done": 0, "ta_tot": 0, "te_done": 0, "te_tot": 0, "hi_done": 0, "hi_tot": 0, "kn_done": 0, "kn_tot": 0, "ml_done": 0, "ml_tot": 0})
        pct = (st["done"] / st["total"] * 100.0) if st["total"] else 0.0
        label = display_labels.get(p_key, p_key)
        if pct == 100.0:
            status_badge = "🟢 100% Complete"
        elif pct > 0.0:
            status_badge = "🟡 In Progress"
        else:
            status_badge = "⚪ Pending"
        md.append(f"| **{label}** | {st['total']} | {st['en_done']}/{st['en_tot']} | {st['ta_done']}/{st['ta_tot']} | {st['te_done']}/{st['te_tot']} | {st['hi_done']}/{st['hi_tot']} | {st['kn_done']}/{st['kn_tot']} | {st['ml_done']}/{st['ml_tot']} | {st['done']}/{st['total']} | **{pct:.1f}%** | {status_badge} |")

    md.append(f"| **TOTAL CURRICULUM** | **{total_files}** | **{lang_stats['en']['done']}/{lang_stats['en']['total']}** | **{lang_stats['ta']['done']}/{lang_stats['ta']['total']}** | **{lang_stats['te']['done']}/{lang_stats['te']['total']}** | **{lang_stats['hi']['done']}/{lang_stats['hi']['total']}** | **{lang_stats['kn']['done']}/{lang_stats['kn']['total']}** | **{lang_stats['ml']['done']}/{lang_stats['ml']['total']}** | **{completed_count}/{total_files}** | **{overall_pct:.1f}%** | 🚀 Active Production |\n")

    md.append("---\n")

    # Detailed Table
    md.append("## 📋 Detailed Production Asset Inventory\n")
    md.append("| Program | Unit / Strand | Session / ID | Lang | Target File Name | Completed | Filename Mismatch | Local Folder Path |")
    md.append("| :--- | :--- | :--- | :---: | :--- | :---: | :---: | :--- |")

    for r in rows:
        md.append(f"| {r['prog']} | {r['unit']} | `{r['lesson_id']}` | `{r['lang']}` | `{r['filename']}` | {r['completed']} | {r['mismatch']} | `{r['folder']}` |")

    md_content = "\n".join(md) + "\n"

    # Write target file
    repo_manifest = os.path.abspath(os.path.join(script_dir, "..", "manifests", "PROGRESS-TRACKER.md"))
    if args or os.path.isdir(DEFAULT_MAC_ROOT):
        out_path = os.path.join(root_dir, "PROGRESS-TRACKER.md")
    else:
        out_path = repo_manifest

    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(md_content)
    except OSError:
        out_path = repo_manifest
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(md_content)

    # Also keep repository copy in manifests/ updated if repo manifest folder exists
    if os.path.abspath(out_path) != repo_manifest and os.path.isdir(os.path.dirname(repo_manifest)):
        try:
            with open(repo_manifest, "w", encoding="utf-8") as f:
                f.write(md_content)
        except OSError:
            pass

    # Strictly print one single line to terminal (per user requirement)
    if fixed_count > 0:
        print(f"✔ Fixed {fixed_count} misnamed file(s). Progress tracker updated: {out_path}")
    else:
        print(f"✔ Progress tracker updated: {out_path}")

if __name__ == "__main__":
    main()
