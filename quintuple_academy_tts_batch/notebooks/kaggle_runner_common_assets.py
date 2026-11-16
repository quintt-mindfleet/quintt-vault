"""
Quintuple Academy — Kaggle GPU T4 Batch Runner: Common Reusable Assets
Model: ai4bharat/indic-parler-tts (Apache 2.0)
Voices:
  - English (en): Kavya (warm, pedagogical classroom educator)
  - Tamil (ta): Anitha (warm, explanatory native educator)
  - Hindi (hi): Rohit (steady, formal explanatory cadence)
Output Target: /kaggle/working/output/common/{language}/{slug}.mp3 (and .wav)
"""

import os, sys, time, json, hashlib, subprocess

# 1. Enforce PyTorch & disable TensorFlow checks in Transformers
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"

# Monkeypatch transformers to bypass optional TensorFlow image transform checks
try:
    import transformers.utils.import_utils as _iu
    import transformers.utils as _u
    _iu.is_tf_available = lambda *args, **kwargs: False
    _iu.is_flax_available = lambda *args, **kwargs: False
    _u.is_tf_available = lambda *args, **kwargs: False
    _u.is_flax_available = lambda *args, **kwargs: False
except Exception:
    pass

import torch
import numpy as np
import soundfile as sf

print("=== Kaggle GPU Runner: Common Assets ===")
print("CUDA Available:", torch.cuda.is_available())
if not torch.cuda.is_available():
    raise SystemExit("Error: GPU accelerator not active. Set Accelerator to 'GPU T4' in right sidebar.")

device = "cuda:0"
print(f"Running on GPU: {torch.cuda.get_device_name(0)}")

# 2. Auth from Kaggle Secrets using HF_Secerts
from kaggle_secrets import UserSecretsClient
from huggingface_hub import login

user_secrets = UserSecretsClient()
try:
    HF_TOKEN = user_secrets.get_secret("HF_Secerts")
    print("Loaded secret 'HF_Secerts' successfully.")
except Exception:
    HF_TOKEN = user_secrets.get_secret("HF_Secrets")

login(token=HF_TOKEN, add_to_git_credential=False)
print("Hugging Face Authentication: OK (token kept secret)")

# 3. Load AI4Bharat Indic-Parler-TTS
from transformers import AutoTokenizer
from parler_tts import ParlerTTSForConditionalGeneration

MODEL_ID = "ai4bharat/indic-parler-tts"
print(f"Loading model {MODEL_ID} on {device}...")
tts = ParlerTTSForConditionalGeneration.from_pretrained(MODEL_ID).to(device)
prompt_tok = AutoTokenizer.from_pretrained(MODEL_ID)
desc_tok = AutoTokenizer.from_pretrained(tts.config.text_encoder._name_or_path)
SAMPLING_RATE = tts.config.sampling_rate
print(f"Model loaded successfully @ {SAMPLING_RATE} Hz")

# 4. Master Job List (36 assets: 12 per language)
JOBS = [
    # GREETINGS
    {"lang": "en", "slug": "greeting-morning", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Good morning, and welcome to today's lesson. Let's begin."},
    {"lang": "ta", "slug": "greeting-morning", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "காலை வணக்கம், இன்றைய பாடத்திற்கு வரவேற்கிறோம். தொடங்குவோம்."},
    {"lang": "hi", "slug": "greeting-morning", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "शुभ प्रभात, आज के पाठ में आपका स्वागत है। चलिए शुरू करते हैं।"},

    {"lang": "en", "slug": "greeting-afternoon", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Good afternoon, and welcome to today's lesson. Let's begin."},
    {"lang": "ta", "slug": "greeting-afternoon", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "மதிய வணக்கம், இன்றைய பாடத்திற்கு வரவேற்கிறோம். தொடங்குவோம்."},
    {"lang": "hi", "slug": "greeting-afternoon", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "शुभ दोपहर, आज के पाठ में आपका स्वागत है। चलिए शुरू करते हैं।"},

    {"lang": "en", "slug": "greeting-evening", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Good evening, and welcome to today's lesson. Let's begin."},
    {"lang": "ta", "slug": "greeting-evening", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "மாலை வணக்கம், இன்றைய பாடத்திற்கு வரவேற்கிறோம். தொடங்குவோம்."},
    {"lang": "hi", "slug": "greeting-evening", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "शुभ संध्या, आज के पाठ में आपका स्वागत है। चलिए शुरू करते हैं।"},

    # CLOSINGS
    {"lang": "en", "slug": "closing-standard", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "That concludes this session. Take a few minutes to review your core concepts, and continue to the next part when you are ready."},
    {"lang": "ta", "slug": "closing-standard", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இத்துடன் இந்தப் பாடம் நிறைவடைகிறது. முக்கிய கருத்துக்களை ஒருமுறை மீள்பார்வை செய்து, தயாராக இருக்கும்போது அடுத்த பகுதிக்குத் தொடருங்கள்."},
    {"lang": "hi", "slug": "closing-standard", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "इसके साथ ही यह पाठ समाप्त होता है। मुख्य अवधारणाओं की समीक्षा करें और तैयार होने पर अगले भाग पर आगे बढ़ें।"},

    {"lang": "en", "slug": "closing-next-lesson", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Excellent progress! You're ready for the next lesson in the sequence. Head over to your dashboard or next module."},
    {"lang": "ta", "slug": "closing-next-lesson", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "சிறப்பான முன்னேற்றம்! நீங்கள் அடுத்த பாடத்திற்குச் செல்லத் தயாராக உள்ளீர்கள். உங்கள் அடுத்த தொகுதியைத் தொடங்குங்கள்."},
    {"lang": "hi", "slug": "closing-next-lesson", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "शानदार प्रगति! अब आप अगले पाठ के लिए तैयार हैं। अपने अगले मॉड्यूल पर आगे बढ़ें।"},

    {"lang": "en", "slug": "closing-assessment", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "You have completed the instruction for this module. Please proceed to the integration assessment to verify your practical understanding."},
    {"lang": "ta", "slug": "closing-assessment", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இந்த மாட்யூலின் கற்றலை முடித்துவிட்டீர்கள். உங்கள் நடைமுறை அறிவை சரிபார்க்க ஒருங்கிணைப்பு மதிப்பீட்டிற்குச் செல்லுங்கள்."},
    {"lang": "hi", "slug": "closing-assessment", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "आपने इस मॉड्यूल का अध्ययन पूरा कर लिया है। अपनी व्यावहारिक समझ की पुष्टि के लिए एकीकरण मूल्यांकन पर आगे बढ़ें।"},

    # ACTIVITY CUES
    {"lang": "en", "slug": "cue-activity-start", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Now, let's pause for a hands-on activity. Open your exercise sheet, and follow the instructions on your screen."},
    {"lang": "ta", "slug": "cue-activity-start", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இப்போது, ஒரு நடைமுறைச் செயல்பாட்டிற்கு இடைநிறுத்துவோம். உங்கள் பயிற்சித் தாளைத் திறந்து, திரையில் உள்ள வழிமுறைகளைப் பின்பற்றுங்கள்."},
    {"lang": "hi", "slug": "cue-activity-start", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "अब, व्यावहारिक गतिविधि के लिए रुकते हैं। अपनी कार्यपुस्तिका खोलें और स्क्रीन पर दिए गए निर्देशों का पालन करें।"},

    {"lang": "en", "slug": "cue-activity-complete", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Great job completing this exercise. Now let's return to the lesson and see how these concepts connect."},
    {"lang": "ta", "slug": "cue-activity-complete", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இந்தப் பயிற்சியை சிறப்பாக முடித்துவிட்டீர்கள். இப்போது பாடத்திற்குத் திரும்பி, இந்தக் கருத்துக்கள் எவ்வாறு இணைகின்றன என்று பார்ப்போம்."},
    {"lang": "hi", "slug": "cue-activity-complete", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "इस अभ्यास को पूरा करने के लिए बहुत बढ़िया। अब पाठ पर वापस चलते हैं और देखते हैं कि ये अवधारणाएं कैसे जुड़ती हैं।"},

    # BRANCHING CUES
    {"lang": "en", "slug": "cue-analogy", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Let's look at this concept through a real-world analogy."},
    {"lang": "ta", "slug": "cue-analogy", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இப்போது இந்தக் கருத்தை ஒரு நிஜ உலக உதாரணத்தின் மூலம் பார்ப்போம்."},
    {"lang": "hi", "slug": "cue-analogy", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "आइए इस अवधारणा को एक वास्तविक दुनिया के सादृश्य के माध्यम से समझें।"},

    {"lang": "en", "slug": "cue-eli5", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Here is the simplest, most intuitive way to understand this."},
    {"lang": "ta", "slug": "cue-eli5", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இதைப் புரிந்து கொள்ள மிக எளிய, நேரடியான விளக்கம் இதோ."},
    {"lang": "hi", "slug": "cue-eli5", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "इसे समझने का सबसे सरल और सहज तरीका यहाँ है।"},

    {"lang": "en", "slug": "cue-examples", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Let's examine three concrete industry examples where this applies."},
    {"lang": "ta", "slug": "cue-examples", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "இது நடைமுறையில் எவ்வாறு பயன்படுகிறது என்பதற்கான மூன்று தொழில்முறை உதாரணங்களைப் பார்ப்போம்."},
    {"lang": "hi", "slug": "cue-examples", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "आइए तीन ठोस उद्योग उदाहरण देखें जहाँ यह लागू होता है।"},

    # REVIEW CUES
    {"lang": "en", "slug": "cue-review-notes", "speaker": "Kavya", "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "Take a moment to write down your key takeaways before we move forward."},
    {"lang": "ta", "slug": "cue-review-notes", "speaker": "Anitha", "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.", "text": "முன்னேறுவதற்கு முன், உங்கள் முக்கியக் குறிப்புகளை எழுதிக்கொள்ள சிறிது நேரம் எடுத்துக்கொள்ளுங்கள்."},
    {"lang": "hi", "slug": "cue-review-notes", "speaker": "Rohit", "desc": "Rohit speaks clear, formal Hindi at a steady explanatory pace with high fidelity studio audio.", "text": "आगे बढ़ने से पहले, अपने मुख्य बिंदुओं को लिखने के लिए कुछ समय निकालें।"}
]

# 5. Output Target
OUT_BASE = "/kaggle/working/output/common"
os.makedirs(OUT_BASE, exist_ok=True)
manifest = []

print(f"\nStarting batch generation of {len(JOBS)} common assets...")

for i, job in enumerate(JOBS, 1):
    lang = job["lang"]
    slug = job["slug"]
    text = job["text"]
    desc = job["desc"]

    lang_dir = os.path.join(OUT_BASE, lang)
    os.makedirs(lang_dir, exist_ok=True)
    wav_path = os.path.join(lang_dir, f"{slug}.wav")
    mp3_path = os.path.join(lang_dir, f"{slug}.mp3")

    print(f"[{i:02d}/{len(JOBS)}] Generating [{lang}] {slug}...")

    d = desc_tok(desc, return_tensors="pt").to(device)
    p = prompt_tok(text, return_tensors="pt").to(device)

    t0 = time.time()
    with torch.no_grad():
        gen = tts.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                           prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
    raw_wav = gen.cpu().numpy().squeeze().astype(np.float32)
    dur = time.time() - t0

    # 250ms lead + 350ms trail silence padding
    lead = np.zeros(int(0.25 * SAMPLING_RATE), dtype=np.float32)
    trail = np.zeros(int(0.35 * SAMPLING_RATE), dtype=np.float32)
    wav = np.concatenate([lead, raw_wav, trail])

    # Normalize to -1.5 dBFS (~0.84 max amplitude)
    peak = np.max(np.abs(wav))
    if peak > 0:
        wav = wav * (0.84 / peak)

    # Export Lossless WAV master and MP3 derivative
    sf.write(wav_path, wav, SAMPLING_RATE, subtype="PCM_16", format="WAV")
    sf.write(mp3_path, wav, SAMPLING_RATE, format="MP3")

    audio_secs = len(wav) / SAMPLING_RATE
    with open(mp3_path, "rb") as fp:
        mp3_sha = hashlib.sha256(fp.read()).hexdigest()

    manifest.append({
        "audio_key": f"common/{lang}/{slug}.mp3",
        "language": lang,
        "slug": slug,
        "duration_sec": round(audio_secs, 2),
        "duration_ms": int(audio_secs * 1000),
        "mp3_sha256": mp3_sha
    })
    print(f"  -> OK ({audio_secs:.1f}s audio in {dur:.1f}s | SHA: {mp3_sha[:12]}...)")

# 6. Save Provenance Manifest
with open(os.path.join(OUT_BASE, "manifest.json"), "w", encoding="utf-8") as fp:
    json.dump(manifest, fp, indent=2, ensure_ascii=False)

print("\n=== Generation Complete ===")
print(f"All 36 common assets successfully generated under {OUT_BASE}")
