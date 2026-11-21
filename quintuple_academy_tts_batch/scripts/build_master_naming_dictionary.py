import os, glob, re, json

BASE_VAULT = "03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts"

def slugify(text):
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def parse_tutor_script(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract metadata
    m_id = re.search(r'lesson_id:\s*([^\n]+)', content)
    lesson_id = m_id.group(1).strip() if m_id else os.path.basename(file_path)
    
    m_lang = re.search(r'language:\s*([^\n]+)', content)
    lang = m_lang.group(1).strip() if m_lang else "en"

    # Determine program and folder
    # AG Tier 1: WS-T1-S01 -> ag-t1-s01
    # AG Tier 2: WS-T2-S01 -> ag-t2-s01
    # FDE: F1.1.1 -> fde-f1-u1-1-1
    if "WS-T1-" in file_path:
        sess_num = re.search(r'WS-T1-S(\d+)', file_path).group(1)
        prog_prefix = f"ag-t1-s{sess_num.lower()}"
        rel_folder = f"audio/ag/t1/s{sess_num.lower()}/{lang}"
        prog_name = "AI Governance Tier 1"
    elif "WS-T2-" in file_path:
        sess_num = re.search(r'WS-T2-S(\d+)', file_path).group(1)
        prog_prefix = f"ag-t2-s{sess_num.lower()}"
        rel_folder = f"audio/ag/t2/s{sess_num.lower()}/{lang}"
        prog_name = "AI Governance Tier 2"
    elif "FDE-" in file_path:
        unit = re.search(r'FDE-F(\d+)\.(\d+)\.(\d+)', file_path)
        f_num = unit.group(1)
        u_slug = f"u{unit.group(1)}-{unit.group(2)}-{unit.group(3)}"
        prog_prefix = f"fde-f{f_num}-{u_slug}"
        rel_folder = f"audio/fde/f{f_num}/{u_slug}/{lang}"
        prog_name = f"FDE Strand {f_num}"
    else:
        return []

    entries = []
    
    # Check for MAIN SCRIPT
    if "## MAIN SCRIPT" in content:
        main_part = content.split("## MAIN SCRIPT")[1]
        if "## ALTERNATIVE" in main_part:
            main_part = main_part.split("## ALTERNATIVE")[0]
        elif "## BRANCHING" in main_part:
            main_part = main_part.split("## BRANCHING")[0]
        elif "## VERSION" in main_part:
            main_part = main_part.split("## VERSION")[0]

        sections = re.split(r'\n###\s+', main_part)
        valid_secs = [s for s in sections if s.strip()]
        
        # Standardized slot assignment:
        # First = hook
        # Last = closing
        # Middle = block-1, block-2, ...
        total = len(valid_secs)
        for idx, sec in enumerate(valid_secs):
            lines = sec.strip().split("\n")
            heading = lines[0].strip()
            
            if idx == 0:
                seg = "hook"
                slot_label = "Opening Hook"
            elif idx == total - 1:
                seg = "closing"
                slot_label = "Comprehension Check & Close"
            else:
                seg = f"block-{idx}"
                slot_label = f"Lesson Block {idx}"

            filename = f"{prog_prefix}-{lang}-{seg}.mp3"
            sub_fldr = rel_folder.replace("audio/", "", 1)
            entries.append({
                "program": prog_name,
                "lesson_id": lesson_id,
                "language": lang,
                "segment_slug": seg,
                "slot_label": slot_label,
                "source_file": file_path,
                "heading_to_copy": f"### {heading}",
                "target_filename": filename,
                "subfolder_under_root": f"{sub_fldr}/",
                "mac_full_path": f"/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/{sub_fldr}/{filename}",
                "relative_folder": rel_folder,
                "s3_key": f"{rel_folder}/{filename}"
            })

    # Alternatives
    alts = re.findall(r'##\s+(ALTERNATIVE\s+\d+:[^\n]+)', content)
    for alt_header in alts:
        alt_header_clean = alt_header.strip()
        if "ANALOGY" in alt_header_clean.upper():
            alt_slug = "alt-analogy"
            alt_label = "Alternative 1 — Analogy"
        elif "ELI5" in alt_header_clean.upper():
            alt_slug = "alt-eli5"
            alt_label = "Alternative 2 — ELI5"
        elif "EXAMPLES" in alt_header_clean.upper():
            alt_slug = "alt-examples"
            alt_label = "Alternative 3 — Examples"
        else:
            num = re.search(r'\d+', alt_header_clean)
            n_str = num.group(0) if num else "1"
            alt_slug = f"alt-{n_str}"
            alt_label = f"Alternative {n_str}"

        filename = f"{prog_prefix}-{lang}-{alt_slug}.mp3"
        sub_fldr = rel_folder.replace("audio/", "", 1)
        entries.append({
            "program": prog_name,
            "lesson_id": lesson_id,
            "language": lang,
            "segment_slug": alt_slug,
            "slot_label": alt_label,
            "source_file": file_path,
            "heading_to_copy": f"## {alt_header_clean}",
            "target_filename": filename,
            "subfolder_under_root": f"{sub_fldr}/",
            "mac_full_path": f"/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/{sub_fldr}/{filename}",
            "relative_folder": rel_folder,
            "s3_key": f"{rel_folder}/{filename}"
        })

    return entries

all_entries = []

# Common Assets entries
COMMON_CUES = [
    ("greeting-morning", "Greeting (Morning)", "Good morning, and welcome to today's lesson. Let's begin."),
    ("greeting-afternoon", "Greeting (Afternoon)", "Good afternoon, and welcome to today's lesson. Let's begin."),
    ("greeting-evening", "Greeting (Evening)", "Good evening, and welcome to today's lesson. Let's begin."),
    ("closing-standard", "Closing (Standard)", "That concludes this session. Take a few minutes to review your core concepts, and continue to the next part when you are ready."),
    ("closing-next-lesson", "Closing (Next Lesson)", "Excellent progress! You're ready for the next lesson in the sequence. Head over to your dashboard or next module."),
    ("closing-assessment", "Closing (Assessment)", "You have completed the instruction for this module. Please proceed to the integration assessment to verify your practical understanding."),
    ("cue-activity-start", "Activity Start Cue", "Now, let's pause for a hands-on activity. Open your exercise sheet, and follow the instructions on your screen."),
    ("cue-activity-complete", "Activity Complete Cue", "Great job completing this exercise. Now let's return to the lesson and see how these concepts connect."),
    ("cue-analogy", "Branching Cue (Analogy)", "Let's look at this concept through a real-world analogy."),
    ("cue-eli5", "Branching Cue (ELI5)", "Here is the simplest, most intuitive way to understand this."),
    ("cue-examples", "Branching Cue (Examples)", "Let's examine three concrete industry examples where this applies."),
    ("cue-review-notes", "Review Notes Cue", "Take a moment to write down your key takeaways before we move forward.")
]

for cue_slug, cue_label, cue_text in COMMON_CUES:
    for lang in ["en", "ta", "hi", "kn", "ml", "te"]:
        fn = f"common-{lang}-{cue_slug}.mp3"
        fldr = f"audio/common/{lang}"
        sub_fldr = fldr.replace("audio/", "", 1)
        source_p = f"03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/Common/{lang.upper()}/Academy-Tutor-Script-COMMON-Cues-and-Closings-{lang}-v1.0.md"
        all_entries.append({
            "program": "Common Reusable Assets",
            "lesson_id": "COMMON",
            "language": lang,
            "segment_slug": cue_slug,
            "slot_label": cue_label,
            "source_file": source_p,
            "heading_to_copy": f"### {cue_label}",
            "target_filename": fn,
            "subfolder_under_root": f"{sub_fldr}/",
            "mac_full_path": f"/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/{sub_fldr}/{fn}",
            "relative_folder": fldr,
            "s3_key": f"{fldr}/{fn}"
        })

# Parse all tutor script files
all_scripts = sorted(glob.glob(os.path.join(BASE_VAULT, "**", "Academy-Tutor-Script-*.md"), recursive=True))
print(f"Found {len(all_scripts)} tutor scripts in vault.")

for sc in all_scripts:
    entries = parse_tutor_script(sc)
    all_entries.extend(entries)

print(f"Total catalogued audio assets in dictionary: {len(all_entries)}")

# Save JSON Dictionary
out_json = "quintuple_academy_tts_batch/manifests/master-audio-naming-dictionary.json"
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(all_entries, f, indent=2, ensure_ascii=False)
print(f"Saved JSON dictionary: {out_json}")

# Generate Folder Setup Scripts
all_folders = sorted(list(set(e["relative_folder"] for e in all_entries)))
print(f"Total distinct folders required: {len(all_folders)}")

sh_lines = [
    "#!/usr/bin/env bash",
    "# ==============================================================================",
    "# Quintuple Academy — Master Audio Folder Setup Script",
    "# Rebranded: Quintuple Academy (formerly MindFleet Academy Platform)",
    "# Creates complete canonical local directory tree for AG (T1, T2), FDE (F1-F5), and Common",
    "# Default Root Target Directory: /Users/ag/AG Folder/Quintuple/quintuple_academy_tts",
    "# ==============================================================================",
    "set -euo pipefail",
    "",
    'TARGET_DIR="${1:-/Users/ag/AG Folder/Quintuple/quintuple_academy_tts}"',
    'echo "Creating Quintuple Academy canonical audio folder tree under: ${TARGET_DIR}"',
    ""
]
for fldr in all_folders:
    sub = fldr.replace("audio/", "", 1)
    sh_lines.append(f'mkdir -p "${{TARGET_DIR}}/{sub}"')
    sh_lines.append(f'mkdir -p "${{TARGET_DIR}}/audio/{sub}"')

sh_lines.append("")
sh_lines.append('echo "All Quintuple Academy audio directories created successfully!"')

with open("quintuple_academy_tts_batch/scripts/setup_audio_folders.sh", "w", encoding="utf-8") as f:
    f.write("\n".join(sh_lines) + "\n")
os.chmod("quintuple_academy_tts_batch/scripts/setup_audio_folders.sh", 0o755)

# PowerShell setup script
ps_lines = [
    "# ==============================================================================",
    "# Quintuple Academy — Master Audio Folder Setup Script (PowerShell)",
    "# Rebranded: Quintuple Academy (formerly MindFleet Academy Platform)",
    "# Creates complete canonical directory tree for AG (T1, T2), FDE (F1-F5), and Common",
    "# Usage: .\\setup_audio_folders.ps1 [-TargetDir <Path>]",
    "# ==============================================================================",
    "param(",
    '    [string]$TargetDir = "/Users/ag/AG Folder/Quintuple/quintuple_academy_tts"',
    ")",
    "",
    'Write-Host "Creating Quintuple Academy canonical audio folder tree under: $TargetDir" -ForegroundColor Cyan',
    ""
]
for fldr in all_folders:
    sub = fldr.replace("audio/", "", 1).replace('/', '\\')
    ps_lines.append(f'New-Item -ItemType Directory -Force -Path "$TargetDir\\{sub}" | Out-Null')
    ps_lines.append(f'New-Item -ItemType Directory -Force -Path "$TargetDir\\audio\\{sub}" | Out-Null')

ps_lines.append("")
ps_lines.append('Write-Host "All Quintuple Academy audio directories created successfully!" -ForegroundColor Green')

with open("quintuple_academy_tts_batch/scripts/setup_audio_folders.ps1", "w", encoding="utf-8") as f:
    f.write("\n".join(ps_lines) + "\n")

print("Generated setup_audio_folders.sh and setup_audio_folders.ps1.")

# Generate Master Markdown Dictionary
md_lines = [
    "# Quintuple Academy — Master Audio Naming Dictionary",
    "",
    "**Product:** Quintuple Academy (Rebranded from MindFleet Academy Platform)",
    "**Local Mac Root Folder:** `/Users/ag/AG Folder/Quintuple/quintuple_academy_tts`",
    "**Audio Output Format:** MP3 (192 kbps)",
    "**TTS Tool:** [https://edge-tts.com/](https://edge-tts.com/)",
    "**S3 Target Path:** `s3://quintuple-academy-content/audio/`",
    "",
    "## How to Use This Dictionary",
    "1. **Root Directory Scaffolding:** Run `./quintuple_academy_tts_batch/scripts/setup_audio_folders.sh` to create all subfolders inside `/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/`.",
    "2. **Find your Lesson and Section below.**",
    "3. **Open the Source Script** path directly in the repository.",
    "4. **Copy the exact prose** under the indicated `Heading to Copy`.",
    "5. **Paste into Edge-TTS** and generate the audio.",
    "6. **Save / Rename** the downloaded file using the exact `Target Filename`.",
    "7. **Move the file** into your local folder path (under `/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/`).",
    "",
    "---",
    ""
]

current_prog = None
current_lesson = None

for e in all_entries:
    if e["program"] != current_prog:
        current_prog = e["program"]
        md_lines.append(f"## {current_prog}\n")
    
    if e["lesson_id"] != current_lesson:
        current_lesson = e["lesson_id"]
        md_lines.append(f"### Lesson: `{current_lesson}`\n")
        md_lines.append("| Target Filename (Click to Copy) | Lang | Section / Slot | Heading to Copy in Vault | Subfolder under Root | Canonical S3 Key |")
        md_lines.append("| :--- | :---: | :--- | :--- | :--- | :--- |")

    fn = e["target_filename"]
    lang = e["language"]
    slot = e["slot_label"]
    hd = e["heading_to_copy"].replace('|', '\\|')
    sub = e["subfolder_under_root"]
    s3_key = e["s3_key"]
    md_lines.append(f"| `{fn}` | `{lang}` | **{slot}** | `{hd}` | `{sub}` | `{s3_key}` |")

with open("quintuple_academy_tts_batch/manifests/MASTER-AUDIO-NAMING-DICTIONARY.md", "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

print("Generated MASTER-AUDIO-NAMING-DICTIONARY.md successfully.")

