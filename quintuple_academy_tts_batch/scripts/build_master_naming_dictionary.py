import os, glob, re, json

BASE_VAULT = "03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts"

main_pat = re.compile(
    r"^##\s+(?:.*(?:MAIN SCRIPT|స్క్రిప్ట్|ಸ್ಕ್ರಿಪ್ಟ್|முதன்மை உரை|முக்கிய ஸ்கிரிப்ட்|मुख्य स्क्रिप्ट|मुख्य स्प्ट).*)",
    re.MULTILINE | re.IGNORECASE
)
boundary_pat = re.compile(
    r"^##\s+(?:.*(?:ALTERNATIVE|BRANCHING|VERSION|ప్రత్యామ్నాయం|ಪರ್ಯಾಯ|ಮಾற்று|விருப்பம்|वैकल्पिक|బ్రాంచింగ్|ಬ್ರ್ಯಾಂಚಿಂಗ್|தூண்டுதல்|பிரிவு|వెర్షన్|ಆವೃತ್ತಿ|பதிப்பு|संस्करण).*)",
    re.MULTILINE | re.IGNORECASE
)
non_alt_pat = re.compile(
    r"(?:MAIN SCRIPT|స్క్రిప్ట్|ಸ್ಕ್ರಿಪ್ಟ್|முதன்மை உரை|முக்கிய ஸ்கிரிப்ட்|मुख्य स्क्रिप्ट|मुख्य स्प्ट|BRANCHING|VERSION|బ్రాంచింగ్|ಬ್ರ್ಯಾಂಚಿಂಗ್|தூண்டுதல்|பிரிவு|వెర్షన్|ಆವೃತ್ತಿ|பதிப்பு|संस्करण)",
    re.IGNORECASE
)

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
    m = main_pat.search(content)
    if m:
        start_pos = m.end()
        next_m = boundary_pat.search(content[start_pos:])
        main_part = content[start_pos : start_pos + next_m.start()] if next_m else content[start_pos:]
        sections = [s for s in re.split(r'\n###\s+', main_part) if s.strip()]
        
        # Standardized slot assignment:
        # First = hook
        # Last = closing
        # Middle = block-1, block-2, ...
        total = len(sections)
        for idx, sec in enumerate(sections):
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
    h2s = re.findall(r"^##\s+([^\n]+)", content, re.MULTILINE)
    alts = [h.strip() for h in h2s if not non_alt_pat.search(h)]
    for alt_header_clean in alts:
        if any(w in alt_header_clean.upper() for w in ["ANALOGY", "உவமை", "ಸಾದೃಶ್ಯ", "సాదృశ్యం"]):
            alt_slug = "alt-analogy"
            alt_label = "Alternative 1 — Analogy"
        elif any(w in alt_header_clean.upper() for w in ["ELI5", "ಎಲಿಫೈವ್", "ఎలిఫైవ్"]):
            alt_slug = "alt-eli5"
            alt_label = "Alternative 2 — ELI5"
        elif any(w in alt_header_clean.upper() for w in ["EXAMPLES", "உதாரணங்கள்", "ಉದಾಹರಣೆಗಳು", "ఉదాహరణలు"]):
            if any(d in alt_header_clean for d in ["3", "೩", "౩"]):
                alt_slug = "alt-examples"
                alt_label = "Alternative 3 — Examples"
            else:
                alt_slug = "alt-examples"
                alt_label = "Alternative 2 — Examples"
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
    for lang in ["en", "ta", "te", "hi", "kn", "ml"]:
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
    if "COMMON" in sc.upper() or "INDEX" in sc.upper():
        continue
    entries = parse_tutor_script(sc)
    all_entries.extend(entries)

PROG_ORDER = {
    "Common Reusable Assets": 0,
    "AI Governance Tier 1": 1,
    "AI Governance Tier 2": 2,
    "FDE Strand 1": 3,
    "FDE Strand 2": 4,
    "FDE Strand 3": 5,
    "FDE Strand 4": 6,
    "FDE Strand 5": 7
}

LANG_ORDER = {"en": 0, "ta": 1, "te": 2, "hi": 3, "kn": 4, "ml": 5}

def lesson_sort_key(lesson_id):
    if lesson_id == "COMMON":
        return (0, 0, 0, 0)
    if "WS-T1-S" in lesson_id:
        return (1, int(lesson_id.split("-S")[1]), 0, 0)
    if "WS-T2-S" in lesson_id:
        return (2, int(lesson_id.split("-S")[1]), 0, 0)
    if "FDE-F" in lesson_id:
        p = lesson_id.replace("FDE-F", "").split(".")
        return (3, int(p[0]), int(p[1]), int(p[2]))
    return (9, 0, 0, 0)

def segment_sort_key(seg):
    if seg == "hook":
        return 0
    if seg.startswith("block-"):
        try:
            return int(seg.split("-")[1])
        except:
            return 50
    if seg == "closing":
        return 100
    if seg == "alt-analogy":
        return 201
    if seg == "alt-eli5":
        return 202
    if seg == "alt-examples":
        return 203
    if seg.startswith("alt-"):
        try:
            return 200 + int(seg.split("-")[1])
        except:
            return 250
    return 300

all_entries.sort(key=lambda e: (
    PROG_ORDER.get(e["program"], 99),
    lesson_sort_key(e["lesson_id"]),
    LANG_ORDER.get(e["language"], 99),
    segment_sort_key(e["segment_slug"])
))

print(f"Total catalogued audio assets in dictionary: {len(all_entries)}")

# Save JSON Dictionary
out_json = "quintuple_academy_tts_batch/manifests/master-audio-naming-dictionary.json"
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(all_entries, f, indent=2, ensure_ascii=False)
print(f"Saved JSON dictionary: {out_json}")

out_json2 = "quintuple_academy_tts_batch/scripts/master-audio-naming-dictionary.json"
with open(out_json2, "w", encoding="utf-8") as f:
    json.dump(all_entries, f, indent=2, ensure_ascii=False)
print(f"Saved JSON dictionary: {out_json2}")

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
    "# Creates complete canonical local directory tree for AG (T1, T2), FDE (F1-F5), and Common",
    "# Default Root Target Directory: C:\\Quintuple\\quintuple_academy_tts",
    "# ==============================================================================",
    'param([string]$TargetDir = "C:\\Quintuple\\quintuple_academy_tts")',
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
md_header = """# Quintuple Academy — Master Audio Naming Dictionary & Engineering KT Guide

**Product:** Quintuple Academy (MindFleet Academy Platform)  
**Target AWS S3 Bucket:** `quintt-academy-voiceovers`  
**AWS Region:** `ap-south-1` (Asia Pacific - Mumbai)  
**Bucket ARN:** `arn:aws:s3:::quintt-academy-voiceovers`  
**Access Model:** Private Bucket (`Block all public access: ON`), Bucket owner enforced, ACLs disabled  
**Default Local Sync Root:** `/Users/ag/AG Folder/Quintuple/quintuple_academy_tts`  

---

## 🏛️ PART 1: SYSTEM ARCHITECTURE & ENGINEERING KNOWLEDGE TRANSFER (KT)

### 1.1 Overview & Product Context
Quintuple Academy voiceover assets are pre-generated audio files designed to provide a 24/7 personalized, branchable voice tutor experience without requiring dedicated runtime GPU inference. This dictionary defines the **canonical contract** between:
1. **Teaching Content Authors / Voice Artists / Edge-TTS Generation Pipeline** (Local Filesystem)
2. **Cloud Storage Infrastructure** (AWS S3 Bucket `quintt-academy-voiceovers`)
3. **Application API & Database Layer** (Supabase PostgreSQL `public.lesson_voiceovers` table)
4. **Learner Experience Frontend** (React/Next.js HTML5 `<audio>` player at `learn.quintt.co.in`)

---

### 1.2 AWS S3 Storage Architecture & Security Model

```text
[ Content Author / TTS Runner ]
              │ (AWS CLI / boto3 sync)
              ▼
    s3://quintt-academy-voiceovers/  (Private ap-south-1)
              │
              ├── common/{lang}/...                 (Common greetings, closings, cues)
              ├── ag/t1/s{session}/{lang}/...       (AI Governance Tier 1 assets)
              ├── ag/t2/s{session}/{lang}/...       (AI Governance Tier 2 assets)
              └── fde/f{strand}/u{unit}/{lang}/...  (FDE Programme Strands 1-5 assets)
              ▲
              │ GetObjectCommand (Signed with 15-min expiry)
      [ Academy Backend API ]
              │
              ▼ JSON { audio_key, url: "https://...presigned..." }
      [ Student Browser / Mobile App ]
```

#### Bucket Security Hardening:
- 🔒 **Private S3 Storage:** No public read permissions. Direct URLs like `https://quintt-academy-voiceovers.s3.ap-south-1.amazonaws.com/...mp3` ➔ **403 Forbidden (Access Denied)**
- ✅ **Authorized Delivery:** The client browser MUST request a temporary **S3 Presigned URL** generated by the backend API.

#### Audio Delivery Sequence (ADR-P010 & BUILD-C5):
1. **Student opens lesson on `learn.quintt.co.in`** ➔ Frontend requests audio:
   `GET /v1/lessons/:lessonId/voiceover?language=te&segment=script`
2. **Backend API (`academy-api`) validates access:**
   - Verifies JWT authentication token and tenant.
   - Verifies student enrollment / module preview permissions.
3. **Backend signs S3 `GetObject` request:**
   - Resolves the S3 object key (e.g. `WS-T1-S01/te/script.mp3`).
   - Uses AWS SDK to sign a `GetObjectCommand` with a **15-minute expiry (900 seconds)**.
4. **Backend returns JSON:**
   ```json
   {
     "audio_key": "WS-T1-S01/te/script.mp3",
     "url": "https://quintt-academy-voiceovers.s3.ap-south-1.amazonaws.com/WS-T1-S01/te/script.mp3?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=...&X-Amz-Expires=900&X-Amz-Signature=...",
     "expires_in": 900
   }
   ```
5. **Browser plays audio:** HTML5 `<audio src="url">` streams seamlessly. S3 CORS headers allow `https://learn.quintt.co.in` and `https://www.quintt.co.in` without origin errors.

---

### 1.3 Database Schema: Supabase / PostgreSQL (`public.lesson_voiceovers`)

The platform database tracks all synthesized voiceover assets using this schema (from BUILD-C2):

```sql
CREATE TABLE IF NOT EXISTS public.lesson_voiceovers (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  lesson_id uuid NOT NULL REFERENCES public.lessons(id) ON DELETE CASCADE,
  language text NOT NULL,                       -- 'en', 'ta', 'hi', 'kn', 'ml', 'te'
  segment text NOT NULL,                        -- 'script' | 'greeting' | 'alt:analogy' | 'alt:eli5' | 'alt:examples'
  audio_key text NOT NULL,                      -- S3 Object Key: '{lesson_id}/{language}/{segment}.mp3'
  byte_length integer,
  duration_ms integer,
  model_id text,                                -- e.g. 'edge-tts/te-IN-ShrutiNeural'
  script_sha256 text,                           -- SHA256 of the exact text synthesized
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  CONSTRAINT lesson_voiceovers_natural UNIQUE (lesson_id, language, segment)
);

-- Row Level Security: Audio catalog is service-side only; direct public read is revoked.
ALTER TABLE public.lesson_voiceovers ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.lesson_voiceovers FROM authenticated, anon;
```

---

### 1.4 Backend Code Implementation Snippets

#### Node.js / TypeScript (`@aws-sdk/client-s3` + `@aws-sdk/s3-request-presigner`):

```typescript
import { S3Client, GetObjectCommand } from "@aws-sdk/client-s3";
import { getSignedUrl } from "@aws-sdk/s3-request-presigner";

const s3Client = new S3Client({
  region: process.env.AWS_REGION || "ap-south-1",
  credentials: {
    accessKeyId: process.env.AWS_ACCESS_KEY_ID!,
    secretAccessKey: process.env.AWS_SECRET_ACCESS_KEY!,
  },
});

const BUCKET_NAME = process.env.AWS_VOICEOVER_BUCKET || "quintt-academy-voiceovers";
const PRESIGN_EXPIRY_SECONDS = 900; // 15 minutes

export async function getVoiceoverPresignedUrl(audioKey: string): Promise<string> {
  const command = new GetObjectCommand({
    Bucket: BUCKET_NAME,
    Key: audioKey,
  });

  return await getSignedUrl(s3Client, command, { expiresIn: PRESIGN_EXPIRY_SECONDS });
}

// Route Handler: GET /v1/lessons/:lessonId/voiceover
export async function getLessonVoiceoverHandler(req: Request, res: Response) {
  const { lessonId } = req.params;
  const language = (req.query.language as string) || "en";
  const segment = (req.query.segment as string) || "script";

  // 1. Verify user access / enrollment
  await verifyLessonAccess(req.user, lessonId);

  // 2. Query Supabase public.lesson_voiceovers
  const record = await db.lessonVoiceovers.findUnique({
    where: { lesson_id_language_segment: { lesson_id: lessonId, language, segment } }
  });

  if (!record) {
    return res.status(404).json({ error: "VOICEOVER_NOT_FOUND", message: "Audio segment not yet generated." });
  }

  // 3. Generate presigned URL
  const presignedUrl = await getVoiceoverPresignedUrl(record.audio_key);

  return res.json({
    audio_key: record.audio_key,
    url: presignedUrl,
    duration_ms: record.duration_ms,
    expires_in: PRESIGN_EXPIRY_SECONDS,
  });
}

// Route Handler: GET /v1/voiceover/common
export async function getCommonCueHandler(req: Request, res: Response) {
  const language = (req.query.language as string) || "en";
  const cue = (req.query.cue as string) || "greeting-morning";

  const audioKey = `common/${language}/${cue}.mp3`;
  const presignedUrl = await getVoiceoverPresignedUrl(audioKey);

  return res.json({
    audio_key: audioKey,
    url: presignedUrl,
    expires_in: PRESIGN_EXPIRY_SECONDS,
  });
}
```

#### Python / FastAPI (`boto3`):

```python
import os
import boto3
from botocore.config import Config
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/v1/voiceover")

s3_client = boto3.client(
    "s3",
    region_name=os.getenv("AWS_REGION", "ap-south-1"),
    config=Config(signature_version="s3v4")
)

BUCKET_NAME = os.getenv("AWS_VOICEOVER_BUCKET", "quintt-academy-voiceovers")
EXPIRY_SECONDS = 900  # 15 minutes

def generate_presigned_url(audio_key: str) -> str:
    try:
        return s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": BUCKET_NAME, "Key": audio_key},
            ExpiresIn=EXPIRY_SECONDS
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"S3 Presign Error: {str(e)}")

@router.get("/common")
async def get_common_cue(language: str = "en", cue: str = "greeting-morning"):
    audio_key = f"common/{language}/{cue}.mp3"
    url = generate_presigned_url(audio_key)
    return {"audio_key": audio_key, "url": url, "expires_in": EXPIRY_SECONDS}
```

---

### 1.5 Frontend Playback & Audio Sequencing (React / HTML5)

According to **ADR-P010 § Playback Flow**, the lesson tutor voice experience stitches together:
`Time-Based Greeting` ➔ `Student Name Audio` ➔ `Main Lesson Script` ➔ *(Optional)* `Branching Alternative`.

```typescript
// Example: Sequential Audio Player in React
async function playTutorSequence(lessonId: string, language: string, userTime: Date) {
  const hour = userTime.getHours();
  const greetingSlug = hour < 12 ? "greeting-morning" : hour < 17 ? "greeting-afternoon" : "greeting-evening";

  // 1. Fetch presigned URLs from API
  const [greetingRes, scriptRes] = await Promise.all([
    fetch(`/v1/voiceover/common?language=${language}&cue=${greetingSlug}`).then(r => r.json()),
    fetch(`/v1/lessons/${lessonId}/voiceover?language=${language}&segment=script`).then(r => r.json())
  ]);

  const audioPlayer = new Audio();
  
  // Play greeting first, then chain into main script
  audioPlayer.src = greetingRes.url;
  audioPlayer.onended = () => {
    audioPlayer.src = scriptRes.url;
    audioPlayer.play();
  };
  audioPlayer.play();
}
```

---

### 1.6 Neural Voice Configuration by Language

| Language | BCP-47 Tag | Primary Neural Voice | Secondary Voice | Character & Recommended Application |
| :--- | :---: | :--- | :--- | :--- |
| **English** | `en` | `en-IN-NeerjaNeural` (Female) | `en-IN-PrabhatNeural` (Male) | Warm, professional Indian English; authoritative technical cadence |
| **Tamil** | `ta` | `ta-IN-ValluvarNeural` (Male) | `ta-IN-PallaviNeural` (Female) | Crisp Dravidian retroflexes; clear loanword separation; warm tutor tone |
| **Telugu** | `te` | `te-IN-ShrutiNeural` (Female) | `te-IN-MohanNeural` (Male) | Fluid, resonant articulation; balanced cadence for data engineering contracts |
| **Kannada** | `kn` | `kn-IN-SapnaNeural` (Female) | `kn-IN-GaganNeural` (Male) | Clear syllable pacing; corporate instructional tone for governance frameworks |
| **Malayalam** | `ml` | `ml-IN-SobhanaNeural` (Female) | `ml-IN-MidhunNeural` (Male) | Smooth cadence across retroflexes; natural enterprise Manglish register |
| **Hindi** | `hi` | `hi-IN-MadhurNeural` (Male) | `hi-IN-SwaraNeural` (Female) | Steady, formal explanatory cadence; clear Devanagari phonetics |

---

## 📚 PART 2: HOW TO USE THIS DICTIONARY (CONTENT CREATORS & TTS OPERATORS)

1. **Scaffold Local Directory Tree:** Run `./quintuple_academy_tts_batch/scripts/setup_audio_folders.sh`.
2. **Find Target Lesson & Slot Below:** Check the exact `Target Filename` and `Subfolder under Root`.
3. **Open the Script in the Vault:** Look up the exact `Heading to Copy` specified.
4. **Copy Prose into Edge-TTS:** The prose is 100% acoustically normalized (spaced acronyms, 0 code blocks).
5. **Save to Local Path & Sync to S3:**
   ```bash
   aws s3 sync "/Users/ag/AG Folder/Quintuple/quintuple_academy_tts/" s3://quintt-academy-voiceovers/ --region ap-south-1
   ```

---
"""

md_lines = [md_header]

current_prog = None
current_lesson = None

for e in all_entries:
    if e["program"] != current_prog:
        current_prog = e["program"]
        md_lines.append(f"\n## {current_prog}\n")
    
    if e["lesson_id"] != current_lesson:
        current_lesson = e["lesson_id"]
        md_lines.append(f"\n### Lesson: `{current_lesson}`\n")
        md_lines.append("| Target Filename (Click to Copy) | Lang | Section / Slot | Heading to Copy in Vault | Subfolder under Root | Canonical S3 Key |")
        md_lines.append("| :--- | :---: | :--- | :--- | :--- | :--- |")

    fn = e["target_filename"]
    lang = e["language"]
    slot = e["slot_label"]
    hd = e["heading_to_copy"].replace('|', '\\|')
    sub = e["subfolder_under_root"]
    s3_key = e["s3_key"]
    md_lines.append(f"| `{fn}` | `{lang}` | **{slot}** | `{hd}` | `{sub}` | `{s3_key}` |")

out_md = "quintuple_academy_tts_batch/manifests/MASTER-AUDIO-NAMING-DICTIONARY.md"
with open(out_md, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

print(f"Generated {out_md} successfully.")
