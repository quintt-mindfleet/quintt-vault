#!/usr/bin/env python3
"""Generate vault-index.csv and vault-index-summary.md for Quintuple KB."""

import csv, os, pathlib, re, stat
from collections import defaultdict

VAULT = pathlib.Path("/Users/ag/AG Folder/Quintuple/Quintuple KB")
CENSUS = VAULT / "_CENSUS"

EXCLUDE_PATHS = {
    ".obsidian", "09_Archive",
}
EXCLUDE_EXT = {".pdf", ".docx", ".html", ".ds_store", ".xlsx", ".json", ".css"}
EXCLUDE_FILES = {".gitignore", ".DS_Store", "riented variant. Establishes college-profile schema"}

# personal/identity telemetry
PERSONAL_DIRS = {"05_People"}

def top_folder(p):
    parts = p.relative_to(VAULT).parts
    return parts[0] if parts else ""

def subfolder(p):
    rel = p.relative_to(VAULT)
    parts = rel.parts
    if len(parts) <= 2:
        return ""
    return str(pathlib.Path(*parts[1:-1]))

def is_excluded(p, top):
    if top in EXCLUDE_PATHS:
        return True
    if p.suffix.lower() in EXCLUDE_EXT:
        return True
    if p.name in EXCLUDE_FILES:
        return True
    if top in PERSONAL_DIRS:
        return True
    if ".obsidian" in p.parts:
        return True
    return False

def parse_frontmatter(text):
    status = ""
    ftype = ""
    if text.startswith("---"):
        end = text.find("---", 3)
        if end != -1:
            block = text[3:end]
            for line in block.split("\n"):
                line = line.strip()
                if line.startswith("status:"):
                    status = line.split(":", 1)[1].strip().strip('"').strip("'")
                elif line.startswith("type:"):
                    ftype = line.split(":", 1)[1].strip().strip('"').strip("'")
    return status, ftype, bool(status or ftype)

def bucket_name(name, rel_str, top, sub):
    """Assign suggested bucket based on path heuristics."""
    # Excluded categories already handled earlier
    upp = rel_str.upper()

    # HIGH — architecture / ADR / spec / data-model / governance / VMA / persona charters
    high_keywords = [
        "ARCHITECTURE", "ADR-", "SPEC", "DATA-MODEL", "DATA_MODEL",
        "GOVERNANCE", "VAULT-MASTER-ARCHITECTURE", "MASTER-ARCHITECTURE",
        "PERSONA-CHARTER", "ROLE-CHARTER",
        "AI-GOVERNANCE-FRAMEWORK", "GOVERNANCE-FRAMEWORK",
        "SYSTEM-ARCHITECTURE", "TUTOR-ARCHITECTURE",
        "FOUNDATION", "CANON", "LAYER-",
        "CONTRACT-REGISTRY", "API-BACKEND", "FRONTEND-SPEC",
        "MASTER-KB", "VAULT-INDEX", "CORPUS-BOUNDARY",
    ]
    for kw in high_keywords:
        if kw in upp:
            return "HIGH"

    # MEDIUM — blueprints / research briefs / GTM / operational templates
    medium_keywords = [
        "BLUEPRINT", "GTM", "MARKETING", "RESEARCH", "BRIEF",
        "INTELLIGENCE-BRIEF", "TEMPLATE", "SOP-", "STRATEGY",
        "STRATEGIC", "RUNBOOK", "PLAYBOOK", "CADENCE", "DISCIPLINE",
        "FRAMEWORK", "PROTOCOL", "WEBSITE-CONTENT",
        "FUNDRAISING", "ACTIVATION", "NARRATIVE", "DOCTRINE",
        "TRACKER", "TRACKING", "REGISTER", "PROGRAMME-CHARTER",
        "BUILD-GUIDE", "BUILD-", "PMO-", "HACKATHON",
        "LINKEDIN", "AEO-", "GEO-", "SEO-", "BRAND-",
        "ANNUAL", "ALL-HANDS", "PAYROLL", "VENDOR",
    ]
    for kw in medium_keywords:
        if kw in upp:
            return "MEDIUM"

    # LOW — curriculum / lesson / workstream / vertical ops detail
    low_keywords = [
        "TIER1", "TIER2", "TIER3", "TIER-1", "TIER-2", "TIER-3",
        "WS-", "SESSION", "WORKSTREAM", "TRAINER",
        "FDP", "DELIVERY-TOOLKIT", "CAPSTONE", "INTERNSHIP",
        "CONSENT", "AGREEMENT", "MOU", "ENROLMENT",
        "EMPLOYMENT", "OFFER-LETTER", "POLICY",
        "COMPLIANCE", "STATUTORY", "POSH", "LEAVE-",
        "CODE-OF-CONDUCT", "GRIEVANCE", "KRA-", "PIP-", "DAP-",
        "BOARD-", "HR-", "PEOPLE-AND-EDUCATION",
        "CULTURE", "MENTORSHIP", "ANALYTICS",
        "OPERATIONS-HANDBOOK", "BGV-", "BURN-MODEL",
        "CA-APPOINTMENT", "GST-", "FINANCE-AND-CAPITAL",
        "COWORK", "RECON", "RETRO", "VERTICAL-OPERATIONS",
        "STAGE-", "STEP-", "PACKET", "BUILD-PACKET",
        "DRAFT", "HANDOFF", "CORRECTIVE", "LOCK",
        "HOUSEKEEPING", "PATCH",
        "PHARMA-OS", "LOGISTICS-OS", "COLLECTIONS-OS",
        "CLINIC-OS", "EDU-OS", "DISTRIBUTOR-OS",
        "-OS-", "DEVELOPER-INTEGRATION",
    ]
    for kw in low_keywords:
        if kw in upp:
            return "LOW"

    # If in 03_Verticals but not matched above, check more carefully
    if top == "03_Verticals":
        # Foundation, Canon layers → HIGH (already caught above)
        # Workstreams, Delivery-Toolkit, Legal docs → LOW
        sub_upper = (sub or "").upper()
        if any(x in sub_upper for x in ["WORKSTREAM", "DELIVERY", "LEGAL", "TOOLKIT"]):
            return "LOW"
        if "PLATFORM" in upp:
            if any(x in upp for x in ["BLUEPRINT", "GTM", "MARKETING", "B2C"]):
                return "MEDIUM"

    return "LOW"

def size_kb(p):
    try:
        return round(p.stat().st_size / 1024, 1)
    except OSError:
        return 0.0

rows = []
buckets = {"HIGH": 0, "MEDIUM": 0, "LOW": 0, "EXCLUDE": 0}
size_by_top = defaultdict(float)
size_by_sub = defaultdict(lambda: defaultdict(float))
fm_statuses = defaultdict(int)
fm_types = defaultdict(int)
no_fm_count = 0
design_size = 0.0  # HIGH + MEDIUM .md size
total_md_size = 0.0

all_files = sorted(VAULT.rglob("*"))

for p in all_files:
    if not p.is_file():
        continue
    # Skip .git directory entirely
    if ".git" in p.parts:
        continue
    top = top_folder(p)
    sub = subfolder(p)
    rel_str = str(p.relative_to(VAULT))

    # Determine exclusion
    excluded = is_excluded(p, top)

    filetype = p.suffix.lower().lstrip(".") if p.suffix else "unknown"
    if filetype == "md":
        filetype = "md"

    sz = size_kb(p)
    rel = p.relative_to(VAULT)

    # Frontmatter (only for .md files)
    fm_status = ""
    fm_type = ""
    has_fm = False
    if filetype == "md":
        try:
            content = p.read_text(encoding="utf-8", errors="replace")
            fm_status, fm_type, has_fm = parse_frontmatter(content)
        except Exception:
            pass

    if filetype == "md":
        total_md_size += sz

    # Bucket
    if excluded:
        suggested = "EXCLUDE"
    else:
        suggested = bucket_name(p.name, rel_str, top, sub)

    buckets[suggested] += 1
    size_by_top[top] += sz
    if top == "03_Verticals":
        parts = rel.parts
        vert_sub = parts[1] if len(parts) > 1 else ""
        size_by_sub[vert_sub][sub or ""] += sz

    if filetype == "md" and not excluded:
        if fm_status:
            fm_statuses[fm_status] += 1
        if fm_type:
            fm_types[fm_type] += 1

    if filetype == "md" and not excluded:
        if not has_fm:
            no_fm_count += 1

    if filetype == "md" and not excluded and suggested in ("HIGH", "MEDIUM"):
        design_size += sz

    rows.append({
        "path": rel_str,
        "top_folder": top,
        "subfolder": sub,
        "size_kb": sz,
        "filetype": filetype,
        "fm_status": fm_status,
        "fm_type": fm_type,
        "has_frontmatter": "yes" if has_fm else "no",
        "suggested_bucket": suggested,
    })

# Write CSV
CENSUS.mkdir(parents=True, exist_ok=True)
csv_path = CENSUS / "vault-index.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=[
        "path", "top_folder", "subfolder", "size_kb", "filetype",
        "fm_status", "fm_type", "has_frontmatter", "suggested_bucket",
    ])
    w.writeheader()
    w.writerows(rows)

vma_path = VAULT / "00_Vault-System" / "Vault-Master-Architecture-v1.2.md"
vma_exists = vma_path.exists()
vma_ver = "v1.2"
vma_full = str(vma_path.relative_to(VAULT)) if vma_exists else "NOT FOUND"

# Check hygiene: non-.md still tracked in git
import subprocess as sp
result = sp.run(
    ["git", "ls-files"],
    capture_output=True, text=True, cwd=VAULT
)
tracked = result.stdout.strip().split("\n")
hygiene_violations = []
for tf in tracked:
    if not tf.strip():
        continue
    ext = pathlib.Path(tf).suffix.lower()
    # Check if it's a non-.md, non-.gitignore file
    if ext not in (".md", ".gitignore", "") and ext != "":
        hygiene_violations.append(tf)
    elif ext == "" and not tf.startswith("."):
        hygiene_violations.append(tf)

# Also check for .obsidian still tracked
for tf in tracked:
    if ".obsidian" in tf:
        hygiene_violations.append(tf)

# Check for tracked xlsx, pdf, docx, html
for tf in tracked:
    ext = pathlib.Path(tf).suffix.lower()
    if ext in (".pdf", ".docx", ".html", ".xlsx", ".json"):
        if tf not in hygiene_violations:
            hygiene_violations.append(tf)

hygiene_violations = sorted(set(hygiene_violations))

# Build summary
summary = []
summary.append("# Vault Index Summary\n")
summary.append(f"Generated: 2026-06-19\n")
summary.append(f"Total files: {len(rows)}  |  Total .md files: {sum(1 for r in rows if r['filetype'] == 'md')}\n")
summary.append(f"Total size (all tracked): {sum(r['size_kb'] for r in rows):,.0f} KB\n")
summary.append(f"Design-layer .md size (HIGH + MEDIUM only): {design_size:,.0f} KB ({design_size/1024:.2f} MB)\n")

summary.append("## 1. Size Rollup by Top-Level Folder\n\n")
summary.append("| Folder | Size (KB) | % of Total |\n")
summary.append("|--------|----------:|----------:|\n")
CONTENT_FOLDERS = [
    "00_Vault-System", "01_Canonical", "02_Functions", "03_Verticals",
    "04_Personas", "05_People", "06_Research", "07_Operations",
    "08_Templates", "09_Archive", "_CENSUS", "_Inbox",
]
total = sum(size_by_top[f] for f in CONTENT_FOLDERS if f in size_by_top)
for folder in CONTENT_FOLDERS:
    if folder in size_by_top:
        pct = size_by_top[folder] / total * 100 if total else 0
        summary.append(f"| {folder} | {size_by_top[folder]:,.0f} | {pct:.1f}% |\n")

summary.append("\n### 03_Verticals Subfolder Breakdown\n\n")
summary.append("| Subfolder (Vertical) | Size (KB) | % of 03_Verticals |\n")
summary.append("|---------------------|----------:|------------------:|\n")
vert_total = sum(sum(sub_dict.values()) for _vert, sub_dict in size_by_sub.items())
VERT_CONTENT = [
    "01_Distributor-OS", "02_MindFleet-Academy", "03_MindFleet-Academy-Platform",
    "04_Pharma-OS", "05_Logistics-OS", "06_Collections-OS", "07_Clinic-OS",
    "08_Edu-OS",
]
for vert in VERT_CONTENT:
    if vert in size_by_sub:
        vert_sz = sum(size_by_sub[vert].values())
        pct = vert_sz / vert_total * 100 if vert_total else 0
        summary.append(f"| {vert} | {vert_sz:,.0f} | {pct:.1f}% |\n")

summary.append("\n## 2. Design Layer Size\n\n")
summary.append(f"**HIGH + MEDIUM .md files: {design_size:,.0f} KB ({design_size/1024:.2f} MB)**\n\n")
# Check project-knowledge capacity (assume ~100MB headroom)
headroom_mb = 100.0
used_mb = design_size / 1024
if used_mb < headroom_mb:
    summary.append(f"✅ Fits under typical project-knowledge capacity ({used_mb:.1f} MB < {headroom_mb:.0f} MB) with {headroom_mb - used_mb:.1f} MB headroom.\n")
else:
    summary.append(f"⚠️  Exceeds typical {headroom_mb:.0f} MB project-knowledge capacity ({used_mb:.1f} MB).\n")

summary.append("\n## 3. Frontmatter Census\n\n")
summary.append("### Status Distribution\n\n")
summary.append("| Status | Count |\n")
summary.append("|--------|-----:|\n")
for s in sorted(fm_statuses, key=fm_statuses.get, reverse=True):
    summary.append(f"| {s} | {fm_statuses[s]} |\n")
summary.append(f"\n### Type Distribution\n\n")
summary.append("| Type | Count |\n")
summary.append("|------|-----:|\n")
for t in sorted(fm_types, key=fm_types.get, reverse=True):
    summary.append(f"| {t} | {fm_types[t]} |\n")
summary.append(f"\n### Missing Frontmatter\n\n")
all_md = sum(1 for r in rows if r['filetype'] == 'md' and r['suggested_bucket'] != 'EXCLUDE')
summary.append(f"**Files with NO frontmatter: {no_fm_count} / {all_md} non-excluded .md files ({no_fm_count/all_md*100:.1f}%)**\n")
summary.append(f"\n*Baseline (2026-05-27): TBD — this run establishes the current drift snapshot.*\n")

summary.append("\n## 4. Vault-Master-Architecture (VMA) Check\n\n")
if vma_exists:
    summary.append(f"✅ **Found** at `{vma_full}` — version **{vma_ver}**\n")
else:
    summary.append(f"❌ **NOT FOUND** on disk\n")

summary.append("\n## 5. Hygiene Violations (non-.md still tracked in git)\n\n")
if hygiene_violations:
    summary.append(f"**{len(hygiene_violations)} file(s) still tracked after Step 1 cleanup:**\n\n")
    for v in hygiene_violations:
        summary.append(f"- `{v}`\n")
else:
    summary.append("✅ No violations — all non-.md artifacts are properly untracked.\n")

# Write summary
summary_path = CENSUS / "vault-index-summary.md"
with open(summary_path, "w", encoding="utf-8") as f:
    f.writelines(summary)

print(f"Wrote {csv_path} ({len(rows)} rows)")
print(f"Wrote {summary_path}")
print(f"\n--- Quick stats ---")
print(f"Buckets: {buckets}")
print(f"Design size: {design_size:.0f} KB ({design_size/1024:.2f} MB)")
print(f"No frontmatter: {no_fm_count}/{all_md}")
print(f"VMA: {'found' if vma_exists else 'NOT FOUND'}")
print(f"Hygiene violations: {len(hygiene_violations)}")
for v in hygiene_violations:
    print(f"  - {v}")
