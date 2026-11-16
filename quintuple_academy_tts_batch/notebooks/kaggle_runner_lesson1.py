# ==============================================================================
# Quintuple Academy — Kaggle GPU T4 Batch Runner: Lesson 1 Granular Modular Audio
# Lesson: WS-T1-S01 — AI in the Real World
# Model: ai4bharat/indic-parler-tts (Apache 2.0)
# Structure: 6 Time-Plan Blocks + 3 Branching Alternatives = 9 Assets per Language
# Languages: English (Kavya) & Tamil (Anitha) -> 18 Total Modular Assets (36 Files)
# Output: /kaggle/working/output/WS-T1-S01/{language}/{segment}.[wav|mp3]
# ==============================================================================

import os, sys, time, json, hashlib, subprocess

# 1. Self-healing dependency check (auto-installs if session restarted)
try:
    import parler_tts
except ImportError:
    print("Installing parler_tts and audio dependencies...")
    subprocess.run([
        sys.executable, "-m", "pip", "install", "-q", "--no-warn-conflicts",
        "transformers>=4.46.0",
        "soundfile>=0.12.1",
        "mutagen>=1.47.0",
        "huggingface_hub>=0.25.0",
        "git+https://github.com/huggingface/parler-tts.git"
    ], check=True)
    print("Dependencies ready.")

# 2. Enforce PyTorch and bypass optional TensorFlow image transform checks
os.environ["USE_TF"] = "0"
os.environ["USE_TORCH"] = "1"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
os.environ["TRANSFORMERS_NO_ADVISORY_WARNINGS"] = "1"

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

print("=== Kaggle GPU Runner: Lesson 1 Granular Audio (WS-T1-S01) ===")
print("CUDA Available:", torch.cuda.is_available())
if not torch.cuda.is_available():
    raise SystemExit("Error: GPU accelerator not active. Set Accelerator to 'GPU T4' in right sidebar.")

device = "cuda:0"
print(f"Running on GPU: {torch.cuda.get_device_name(0)}")

# 3. Auth from Kaggle Secrets using HF_Secerts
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

# 4. Load AI4Bharat Indic-Parler-TTS
from transformers import AutoTokenizer
from parler_tts import ParlerTTSForConditionalGeneration

MODEL_ID = "ai4bharat/indic-parler-tts"
print(f"Loading model {MODEL_ID} on {device}...")
tts = ParlerTTSForConditionalGeneration.from_pretrained(MODEL_ID).to(device)
prompt_tok = AutoTokenizer.from_pretrained(MODEL_ID)
desc_tok = AutoTokenizer.from_pretrained(tts.config.text_encoder._name_or_path)
SAMPLING_RATE = tts.config.sampling_rate
print(f"Model loaded successfully @ {SAMPLING_RATE} Hz")

# 5. Master Lesson 1 Granular Inventory (18 modular segments)
JOBS = [
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "hook",
    "speaker": "Kavya",
    "time_plan_block": "Opening hook (15 min)",
    "label": "Opening Hook — The Job Interview Question",
    "word_count": 177,
    "char_count": 1068,
    "est_duration_sec": 77,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Imagine you just finished your degree — BCA, BSc CS, B.Com, whatever stream you're in. You've learned Python. You've done a machine learning project. You've used ChatGPT. You go for a job interview at a bank, a pharma company, or a logistics firm.\n\nAnd the interviewer looks at you and asks: *\"Tell me how you would ensure that an AI system your company deploys doesn't get the company fined by a regulator.\"*\n\nTake a moment to think about that. What would you actually say?\n\nMost people answer something like: *\"We test it properly.\"* Or *\"We make sure it's accurate.\"* Or *\"We follow the rules.\"* Those are reasonable answers. But none of them would satisfy a regulator, a board member, or a risk officer at a real company. Not because you're wrong — but because your education hasn't given you the vocabulary, the frameworks, or the mental model to answer that question precisely.\n\nThat's what this programme changes. MindFleet Academy teaches AI Governance — the substrate underneath AI systems that determines whether they actually work inside real organisations."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "block-1",
    "speaker": "Kavya",
    "time_plan_block": "Block 1 (30 min)",
    "label": "Block 1 — What AI Education Teaches vs Industry Needs",
    "word_count": 317,
    "char_count": 1931,
    "est_duration_sec": 138,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Let's talk about the gap between what you've been taught and what industry actually needs.\n\nMost AI education teaches you the surface: programming in Python and R, machine learning algorithms, prompt engineering, data visualisation. You might have built a model or used a pre-built API. That's good — you know the surface of AI. But what sits beneath the surface is what industry cares most about.\n\nHere's a story that illustrates this. A recent graduate joins a pharma company. She has strong Python skills, she's built ML models, she knows how to use GPT APIs. On her third week, her manager asks her to help prepare for a regulatory audit of their AI-driven drug interaction detection system. She needs to produce four things: a data lineage map showing where the training data came from, a model risk register, a governance approval chain showing who signed off on the model before deployment, and an audit log of every decision the model made in the last six months.\n\nShe knows what a model is. She doesn't know what any of those other things are. She was never taught them. Her company has to bring in a governance consultant at ₹8 lakhs for a week to produce what she can't.\n\nThat's not unusual. That's the standard gap. Classrooms teach model building — industry needs model governance. Classrooms teach data manipulation — industry needs data governance. Classrooms teach API integration — industry needs system audit trails. Classrooms teach accuracy metrics — industry needs risk registers.\n\nAnd this is especially urgent in India right now. India produces about 1.5 million engineering graduates per year. Lakhs of them are learning AI tools. Almost none of them are learning AI governance. Meanwhile, India's regulators — RBI, IRDAI, SEBI — are publishing AI governance requirements. The gap between supply and demand for governance-literate AI professionals is growing faster than any college programme is closing it."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "block-2",
    "speaker": "Kavya",
    "time_plan_block": "Block 2 (35 min)",
    "label": "Block 2 — What AI Actually Looks Like Inside a Real Company",
    "word_count": 439,
    "char_count": 2699,
    "est_duration_sec": 191,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Let me tell you about a company called Quintuple Technology, based here in Chennai. Their founder, Anand Ganesan, spent years developing a thesis about how enterprises actually fail with AI — not from bad models, but from ungoverned ones.\n\nTo test that thesis, they needed a business with no existing software layer at all. They found one: Indian dairy distribution. The entire operation ran on one person's memory and a phone full of WhatsApp messages. If that person left, the business restarted from zero.\n\nThat became MindFleet's first deployment — an AI COO persona called Thaarai that governs dispatch, inventory, and approvals, with every decision logged and auditable. Thaarai doesn't just do tasks. Thaarai makes decisions — which vehicle to route, which orders to approve, when to escalate to a human. And every decision is traceable.\n\nWhat makes this different from typical AI deployments is something called **governance-first architecture**. Think of it as three layers stacked on top of each other:\n\n- **The Execution Layer** — the AI takes a real-world action. It routes a delivery van, sends a supplier order, updates an inventory count. These are real consequences, not just outputs on a screen.\n\n- **The Intelligence Layer** — the AI reasons about what to do. It analyses data, applies rules, makes decisions within its authorised scope. This is the layer you've learned about in class — models that reason about data and produce outputs.\n\n- **The Governance Layer** — every action the AI takes is logged, timestamped, and auditable. Every decision that exceeds the AI's authority is escalated to a human. Every deviation from expected behaviour triggers a review.\n\nMost AI systems you've learned about are Intelligence Layer systems. What makes MindFleet different is the Governance Layer that wraps around the intelligence. Without governance, the AI can make any decision, take any action, and no one can explain why or hold anyone accountable. With governance, every decision has a paper trail, an owner, and a review mechanism.\n\nAnd this matters right now. Not in some future. Right now. The RBI issued its Master Direction on IT Governance in 2021. SEBI published its AI governance framework the same year. IRDAI issued cyber security guidelines in 2023. The Digital Personal Data Protection Act 2023 applies to every AI system that processes personal data in India — which is most of them. The companies that can't produce a governance architecture for their AI are facing fines, restrictions, and reputational damage.\n\nThe professionals who will be most valuable in the next decade of Indian AI are not the ones who built the best model. They're the ones who can govern it."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "block-3",
    "speaker": "Kavya",
    "time_plan_block": "Block 3 (25 min)",
    "label": "Block 3 — Governance-First AI & The Three Pillars",
    "word_count": 379,
    "char_count": 2311,
    "est_duration_sec": 165,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Here's the key idea: **governance-first** is a design philosophy. It means that before you ask *\"what can this AI do?\"*, you ask *\"how will we ensure this AI does only what it should?\"*\n\nA governance-first AI system has the governance architecture built in from Day 1. The audit logs are there from Day 1. The human oversight mechanisms are there from Day 1. The risk register is there from Day 1. The accountability chain is there from Day 1.\n\nThis is the opposite of how most AI systems are built. Most start by asking *\"what can this do?\"*, with governance added later — if at all. And governance-afterthought AI is the reason you see biased hiring algorithms, hallucinating medical AI, and discriminatory credit systems making the news.\n\nGovernance-first AI is not slower or less powerful. It's more trustworthy. And trustworthiness is what lets enterprise AI operate at scale.\n\nTo do this well, you need three things — the three pillars of this curriculum:\n\n**Pillar 1 — Risk Literacy.** You cannot govern what you cannot see. This means identifying, classifying, and assessing an AI system's risks before they materialise. Sessions 2 and 3 introduce the AI Risk Periodic Table — 40+ enterprise AI risks organised into 8 categories and rated on a 5-level severity scale.\n\n**Pillar 2 — Governance Architecture.** You cannot govern what you have no structure for. This means an operating lifecycle that takes an AI system from concept through deployment to ongoing operation, with governance gates at every stage. Sessions 6 and 7 build this architecture.\n\n**Pillar 3 — Data Foundations.** You cannot govern what you cannot trace. Every AI system is only as strong as the governed data beneath it. Sessions 4 and 5 cover the Eight Pillars of Data Governance.\n\nYou might be thinking: *\"Why aren't we learning Python or machine learning instead?\"* Here's the honest answer. Python and ML are taught in every college across India, covered by thousands of online courses, and increasingly handled by AI tools themselves. What is not taught anywhere, and cannot be generated by a prompt, is the professional judgement to assess AI risk, the architectural thinking to design AI governance, and the domain knowledge to navigate India's regulatory landscape. Those are human capabilities that compound over a career."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "block-4",
    "speaker": "Kavya",
    "time_plan_block": "Block 4 (20 min)",
    "label": "Block 4 — MindFleet Academy Programme Map",
    "word_count": 88,
    "char_count": 512,
    "est_duration_sec": 38,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Here's how the ten sessions work:\n\n- **Sessions 1 through 3:** AI and risk foundations — the governance frame and the AI Risk Periodic Table\n- **Sessions 4 and 5:** Data governance — the Eight Pillars\n- **Sessions 6 and 7:** AI governance architecture and India's regulatory landscape\n- **Sessions 8 and 9:** Global frameworks and the Autonomous Enterprise\n- **Session 10:** Integration and the Tier 1 assessment\n\nEach session builds on the one before. If you miss a session, you'll feel the gap in the next one."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "closing",
    "speaker": "Kavya",
    "time_plan_block": "Comprehension check + Session close (10 min)",
    "label": "Comprehension Check & Session Close",
    "word_count": 85,
    "char_count": 493,
    "est_duration_sec": 37,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Before we close, let me leave you with three questions to think about:\n\n1. What's the difference between AI as a tool and AI as an infrastructure system?\n2. Name one governance capability that most AI education doesn't teach.\n3. What are the three pillars of this programme?\n\nAnd before Session 2, think about one AI system you've encountered in your life — a recommendation engine, a bank's credit system, a healthcare app. Bring that example. You'll use it to begin classifying AI risk.\n\n---"
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "alt-analogy",
    "speaker": "Kavya",
    "time_plan_block": "Branching Alternative",
    "label": "Alternative 1 — Analogy (Building a House & Foundation)",
    "word_count": 168,
    "char_count": 970,
    "est_duration_sec": 73,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Think of it this way. Imagine you're building a house. Most people build the house first — walls, roof, rooms — and then add safety features later: smoke detectors, fire extinguishers, electrical safety checks. That's how most AI systems are built. The model goes in first, and governance gets bolted on later.\n\nNow imagine a different approach. You start by laying the foundation with safety in mind. The wiring is done to code. The plumbing is inspected at every stage. There's a fire safety plan before you even put up the walls. The safety isn't an add-on — it's built into every decision from the start.\n\nThat's what governance-first AI means. It's not about slowing down. It's about making sure that when the AI takes an action — when it approves a loan, when it recommends a treatment, when it routes a delivery — there's a record of who decided, what rules were applied, and how it was checked. The safety features aren't optional extras. They're the foundation."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "alt-eli5",
    "speaker": "Kavya",
    "time_plan_block": "Branching Alternative",
    "label": "Alternative 2 — ELI5 (Smart Assistant with a Credit Card)",
    "word_count": 160,
    "char_count": 886,
    "est_duration_sec": 70,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Okay, super simple version. Think of AI like a very smart assistant that can take actions on its own — like ordering things, approving requests, making decisions.\n\nNow, an ungoverned AI is like giving that assistant a credit card and letting it buy whatever it wants, with no record of what it spent or why. It might make great decisions — or it might buy something terrible and you'd never know until you see the credit card bill.\n\nA governed AI is like giving that assistant a credit card, but every single purchase gets a receipt, gets checked against a budget, and if it's over a certain amount, it has to ask you first. You can always look back and see exactly what it bought, why it bought it, and who approved it.\n\nThe \"Governance Layer\" is just the system that does the checking, logging, and approval. It's the receipt, the budget, and the permission rule all wrapped into one."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "en",
    "segment": "alt-examples",
    "speaker": "Kavya",
    "time_plan_block": "Branching Alternative",
    "label": "Alternative 3 — Examples (Three Real-World Failures)",
    "word_count": 291,
    "char_count": 1864,
    "est_duration_sec": 127,
    "desc": "Kavya speaks clear, warm English at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Here are three real failures, and what would have prevented each one:\n\n**Amazon's AI recruiting tool** — Amazon built an AI system to screen resumes. After eighteen months, they discovered it was systematically downgrading resumes that mentioned \"women's\" — like \"women's chess club president.\" The AI had learned bias from historical hiring data, and no one was monitoring it for demographic bias. A governance-first approach would have included bias testing before deployment, continuous monitoring for demographic disparate impact, and a human review mechanism for edge cases.\n\n**The UK Post Office Horizon scandal** — An AI-driven financial system wrongly accused 700 postal workers of fraud. The system had a known flaw, but no one could challenge its decisions because there was no audit trail — no record of what data the system used, how it reached its conclusion, or what rules it applied. A governance-first approach would have required explainability from Day 1 — the ability to say *\"this decision was reached because of these specific data points and these specific rules.\"*\n\n**Air India chatbot** — Air India deployed a chatbot that gave wrong refund advice to thousands of passengers. The chatbot had been told to be helpful, and it started giving confident but incorrect information about refund policies. No one was monitoring what the chatbot was actually telling passengers. A governance-first approach would have included output validation — checking that the AI's responses match approved content — and a human escalation path for anything outside the approved scope.\n\nThe pattern in all three failures: **no one was watching, no one could explain why, and no one was accountable.** Governance-first AI doesn't prevent AI from making mistakes — it ensures that when mistakes happen, they're caught early, explained clearly, and fixed properly."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "hook",
    "speaker": "Anitha",
    "time_plan_block": "Opening hook (15 min)",
    "label": "Opening Hook — The Job Interview Question",
    "word_count": 123,
    "char_count": 1159,
    "est_duration_sec": 53,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "நீங்கள் உங்கள் பட்டப்படிப்பு — BCA, BSc CS, B.Com, எந்த பாடத்தையும் — முடித்ததாக கற்பனை செய்து பாருங்கள். நீங்கள் Python கற்றுள்ளீர்கள். Machine Learning ப்ராஜெக்ட் செய்துள்ளீர்கள். ChatGPT பயன்படுத்தியுள்ளீர்கள். நீங்கள் ஒரு வங்கி, பார்மா நிறுவனம், அல்லது லாஜிஸ்டிக்ஸ் நிறுவனத்தில் வேலைக்காக நேர்காணலுக்கு செல்கிறீர்கள்.\n\nநேர்காணல் செய்பவர் உங்களைப் பார்த்து கேட்கிறார்: *\"உங்கள் நிறுவனம் பயன்படுத்தும் AI சிஸ்டம், ரெகுலேட்டரால் ஃபைன் செய்யப்படாமல் இருப்பதை எப்படி உறுதி செய்வீர்கள்?\"*\n\nசிறிது நேரம் யோசித்துப் பாருங்கள். நீங்கள் உண்மையில் என்ன சொல்வீர்கள்?\n\nபெரும்பாலானவர்கள் இப்படி பதிலளிப்பார்கள்: *\"நாங்கள் சரியாக டெஸ்ட் செய்கிறோம்.\"* அல்லது *\"அது துல்லியமாக இருக்கும்படி செய்கிறோம்.\"* அல்லது *\"விதிகளை பின்பற்றுகிறோம்.\"* இவை நியாயமான பதில்கள். ஆனால் இவை எதுவும் ரெகுலேட்டர், போர்டு மெம்பர், அல்லது ரிஸ்க் அஃபீசரை திருப்திப்படுத்தாது. ஏனெனில் உங்கள் கல்வி உங்களுக்கு அந்த வார்த்தைச் சொல்லகம், ஃப்ரேம்வொர்க்குகள், அல்லது மன மாதிரியை கொடுக்கவில்லை.\n\nஅதைத்தான் இந்த புரோகிராம் மாற்றுகிறது. MindFleet Academy AI Governance கற்பிக்கிறது — AI சிஸ்டங்களுக்கு அடியில் இருக்கும் அடித்தளம், அவை உண்மையான நிறுவனங்களில் எப்படி வேலை செய்கின்றன என்பதை தீர்மானிக்கிறது."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "block-1",
    "speaker": "Anitha",
    "time_plan_block": "Block 1 (30 min)",
    "label": "Block 1 — What AI Education Teaches vs Industry Needs",
    "word_count": 247,
    "char_count": 2250,
    "est_duration_sec": 107,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "நீங்கள் கற்றுக்கொண்டதற்கும் இண்டஸ்ட்ரி உண்மையில் தேவைப்படுவதற்கும் இடையே உள்ள இடைவெளியைப் பற்றி பேசுவோம்.\n\nபெரும்பாலான AI கல்வி உங்களுக்கு மேற்பரப்பை கற்றுக்கொடுக்கிறது: Python மற்றும் R ப்ரோகிராமிங், Machine Learning அல்காரிதம்கள், ப்ராம்ட் இஞ்சினியரிங், டேட்டா விஷுவலைசேஷன். நீங்கள் ஒரு மாடல் அல்லது pre-built API பயன்படுத்தியிருக்கலாம். அது நல்லது — உங்களுக்கு AI மேற்பரப்பு தெரியும். ஆனால் மேற்பரப்பிற்கு கீழே இருப்பதுதான் இண்டஸ்ட்ரி அதிகம் கவனம் செலுத்துகிறது.\n\nஇதை விளக்க ஒரு கதை. ஒரு புதிய பட்டதாரி ஒரு பார்மா நிறுவனத்தில் சேருகிறார். அவர் வலுவான Python திறமை வைத்திருக்கிறார், ML மாடல்கள் உருவாக்கியுள்ளார், GPT API பயன்படுத்தத் தெரியும். மூன்றாவது வாரத்தில், அவரது மேனேஜர் AI-driven மருந்து தொடர்பு கண்டறிதல் சிஸ்டத்தின் ரெகுலேட்டரி ஆடிட்டிற்கு தயாராக உதவக் கேட்கிறார். அவர் நான்கு விஷயங்களை தயாரிக்க வேண்டும்: ட்ரெயினிங் டேட்டா எங்கிருந்து வந்தது என்பதை காட்டும் டேட்டா லைனேஜ் மேப், மாடல் ரிஸ்க் ரெஜிஸ்டர், மாடல் பயன்பாட்டிற்கு முன் யார் சைன் ஆஃப் செய்தார்கள் என்பதை காட்டும் governance approval chain, மற்றும் கடந்த ஆறு மாதங்களில் மாடல் எடுத்த ஒவ்வொரு டிசிஷனின் ஆடிட் லாக்.\n\nமாடல் என்ன என்று அவருக்குத் தெரியும். மற்ற எதற்கும் அவருக்குத் தெரியாது. அவருக்கு அவை ஒருபோதும் கற்றுக்கொடுக்கப்படவில்லை. அவரது நிறுவனம் அவரால் முடியாததை உருவாக்க ஒரு governance consultant-ஐ ₹8 லட்சத்திற்கு ஒரு வாரத்திற்கு கொண்டுவர வேண்டும்.\n\nஅது அசாதாரணமானது அல்ல. அதுதான் நிலையான இடைவெளி. கல்வி மாடல் உருவாக்கத்தை கற்றுக்கொடுக்கிறது — இண்டஸ்ட்ரி மாடல் governance தேவைப்படுகிறது. கல்வி டேட்டா கையாளுதலை கற்றுக்கொடுக்கிறது — இண்டஸ்ட்ரி டேட்டா governance தேவைப்படுகிறது. கல்வி API இண்டிக்ரேஷனை கற்றுக்கொடுக்கிறது — இண்டஸ்ட்ரி சிஸ்டம் ஆடிட் ட்ரெயில்கள் தேவைப்படுகின்றன. கல்வி அக்யூரசி மெட்ரிக்குகளை கற்றுக்கொடுக்கிறது — இண்டஸ்ட்ரி ரிஸ்க் ரெஜிஸ்டர்கள் தேவைப்படுகின்றன.\n\nஇது இப்போது இந்தியாவில் குறிப்பாக அவசரமாக உள்ளது. இந்தியா வருடத்திற்கு சுமார் 1.5 மில்லியன் இஞ்சினியரிங் பட்டதாரிகளை உருவாக்குகிறது. லட்சக்கணக்கானவர்கள் AI கருவிகளை கற்று வருகிறார்கள். அவர்களில் பெரும்பாலானவர்கள் AI governance கற்றுக்கொள்ளவில்லை. இதே நேரத்தில், இந்தியாவின் ரெகுலேட்டர்கள் — RBI, IRDAI, SEBI — AI governance தேவைகளை வெளியிடுகின்றன. governance-literate AI தொழில்முறையாளர்களுக்கான விநியோகம் மற்றும் தேவைக்கு இடையேயான இடைவெளி, எந்த கல்லூரி புரோகிராமையும் விட வேகமாக வளர்ந்து வருகிறது."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "block-2",
    "speaker": "Anitha",
    "time_plan_block": "Block 2 (35 min)",
    "label": "Block 2 — What AI Actually Looks Like Inside a Real Company",
    "word_count": 348,
    "char_count": 3013,
    "est_duration_sec": 151,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "Chennai-ல் அமைந்துள்ள Quintuple Technology என்ற நிறுவனத்தைப் பற்றி சொல்கிறேன். அவர்களின் நிறுவனர் Anand Ganesan, நிறுவனங்கள் AI-யால் உண்மையில் ஏன் தோல்வியடைகின்றன — மோசமான மாடல்களால் அல்ல, ungoverned மாடல்களால் — என்பதைப் பற்றி வருடங்களாக ஒரு தீsis உருவாக்கினார்.\n\nஅந்த தீsis-ஐ சோதிக்க, அவர்களுக்கு ஏற்கனவே சொftware layer இல்லாத ஒரு வணிகம் தேவைப்பட்டது. அவர்கள் ஒன்றை கண்டுபிடித்தார்கள்: இந்திய பால் விநியோகம். முழு செயல்பாடும் ஒரு நபரின் நினைவகம் மற்றும் WhatsApp மெசேஜ்கள் நிரம்பிய ஃபோன் ஆகியவற்றின் மீது இயங்கியது. அந்த நபர் வெளியேறினால், வணிகம் பூஜ்ஜியத்திலிருந்து மீண்டும் தொடங்கும்.\n\nஅது MindFleet-இன் முதல் deployment ஆனது — Thaarai என்ற AI COO persona, dispatch, inventory, மற்றும் approvals ஆகியவற்றை govern செய்கிறது, ஒவ்வொரு டிசிஷனும் logged மற்றும் auditable ஆகும். Thaarai வெறும் டாஸ்க்குகள் செய்யாது. Thaarai டிசிஷன்கள் எடுக்கிறது — எந்த வாகனத்தை ரூட் செய்வது, எந்த ஆர்டர்களை approve செய்வது, எப்போது ஹิวமனுக்கு escalate செய்வது. ஒவ்வொரு டிசிஷனும் டிரேஸ் செய்யக்கூடியது.\n\nபொதுவான AI deployments-இலிருந்து இதை வேறுபடுத்துவது **governance-first architecture** என்று அழைக்கப்படும் ஒரு விஷயம். இதை மூன்று layers ஒன்றின் மீது ஒன்று அடுக்கப்பட்டதாக கற்பனை செய்யுங்கள்:\n\n- **The Execution Layer** — AI உண்மையான உலக செயலை எடுக்கிறது. டெலிவரி வேனை ரூட் செய்கிறது, சப்ளையர் ஆர்டர் அனுப்புகிறது, inventory count மேம்படுத்துகிறது. இவை உண்மையான விளைவுகள், வெறும் screen-ல் தோன்றும் outputs அல்ல.\n\n- **The Intelligence Layer** — AI என்ன செய்ய வேண்டும் என்று காரணம் கூறுகிறது. டேட்டாவை பகுப்பாய்வு செய்கிறது, விதிகளை பயன்படுத்துகிறது, அதன் authorised scope-க்குள் டிசிஷன்கள் எடுக்கிறது. இதுதான் நீங்கள் கல்வியில் கற்ற படி — டேட்டாவைப் பற்றி காரணம் கூறி outputs உருவாக்கும் மாடல்கள்.\n\n- **The Governance Layer** — AI எடுக்கும் ஒவ்வொரு செயலும் logged, timestamped, மற்றும் auditable ஆகும். AI-யின் அதிகாரத்தை மீறும் ஒவ்வொரு டிசிஷனும் ஹิวமனுக்கு escalate செய்யப்படுகிறது. எதிர்பார்க்கப்பட்ட நடத்தையிலிருந்து எந்த deviation-ம் review தூண்டுகிறது.\n\nநீங்கள் கற்ற பெரும்பாலான AI சிஸ்டங்கள் Intelligence Layer சிஸ்டங்கள். MindFleet வேறுபட்டதாக இருப்பது intelligence-ஐ சுற்றி wrap செய்யும் Governance Layer. governance இல்லாமல், AI எந்த டிசிஷனும் எடுக்கலாம், எந்த செயலும் எடுக்கலாம், ஏன் அப்படி செய்தது என்று யாராலும் விளக்க முடியாது அல்லது யாரையும் accountable செய்ய முடியாது. governance உடன், ஒவ்வொரு டிசிஷனும் paper trail, owner, மற்றும் review mechanism வைத்திருக்கிறது.\n\nஇது இப்போது முக்கியமானது. எதிர்காலத்தில் அல்ல. இப்போது. RBI 2021-ல் IT Governance மீதான Master Direction-ஐ வெளியிட்டது. SEBI அதே வருடம் AI governance framework வெளியிட்டது. IRDAI 2023-ல் cyber security guidelines வெளியிட்டது. Digital Personal Data Protection Act 2023 இந்தியாவில் personal data பயன்படுத்தும் ஒவ்வொரு AI சிஸ்டத்திற்கும் பொருந்தும் — அது பெரும்பாலானவை. தங்கள் AI-க்கு governance architecture உருவாக்க முடியாத நிறுவனங்கள் ஃபைன்கள், restrictions, மற்றும் reputational damage எதிர்கொள்கின்றன.\n\nஅடுத்த தசாப்தத்தில் இந்திய AI-யில் அதிக மதிப்பு வாய்ந்த தொழில்முறையாளர்கள் சிறந்த மாடல் உருவாக்கியவர்கள் அல்ல. அதை govern செய்ய முடிந்தவர்கள்."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "block-3",
    "speaker": "Anitha",
    "time_plan_block": "Block 3 (25 min)",
    "label": "Block 3 — Governance-First AI & The Three Pillars",
    "word_count": 309,
    "char_count": 2530,
    "est_duration_sec": 134,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "முக்கிய யோசனை: **governance-first** என்பது ஒரு வடிவமைப்பு தத்துவம். அதாவது \"இந்த AI என்ன செய்ய முடியும்?\" என்று கேட்பதற்கு முன், \"இந்த AI செய்ய வேண்டியதை மட்டும் செய்வதை நாங்கள் எப்படி உறுதி செய்வோம்?\" என்று கேட்கிறீர்கள்.\n\nGovernance-first AI சிஸ்டத்தில் governance architecture Day 1 முதல் built-in ஆக இருக்கிறது. ஆடிட் லாக்குகள் Day 1 முதல் இருக்கின்றன. ஹิวமன் oversight mechanisms Day 1 முதல் இருக்கின்றன. ரிஸ்க் ரெஜிஸ்டர் Day 1 முதல் இருக்கிறது. accountability chain Day 1 முதல் இருக்கிறது.\n\nஇது பெரும்பாலான AI சிஸ்டங்கள் உருவாக்கப்படும் விதத்திற்கு எதிரானது. பெரும்பாலானவை \"இது என்ன செய்ய முடியும்?\" என்று கேட்டு தொடங்குகின்றன, governance பின்னர் — அதுவும் இருந்தால் — சேர்க்கப்படுகிறது. governance-afterthought AI தான் biased hiring algorithms, hallucinating medical AI, மற்றும் discriminatory credit systems news-ல் தோன்றுவதற்கான காரணம்.\n\nGovernance-first AI மெதுவானதோ அல்லது குறைவான சக்தி வாய்ந்ததோ அல்ல. அது அதிக நம்பகமானது. நம்பகத்தன்மைதான் enterprise AI scale-ல் இயங்க அனுமதிக்கிறது.\n\nஇதை நன்றாக செய்ய, உங்களுக்கு மூன்று விஷயங்கள் தேவை — இந்த பாடத்திட்டத்தின் மூன்று தூண்கள்:\n\n**தூண் 1 — Risk Literacy.** நீங்கள் பார்க்க முடியாததை govern செய்ய முடியாது. அதாவது AI சிஸ்டத்தின் ரிஸ்க்குகளை materialise ஆவதற்கு முன் கண்டறிதல், classify செய்தல், மற்றும் assess செய்தல். Sessions 2 மற்றும் 3 AI Risk Periodic Table — 8 categories-ல் organised 40+ enterprise AI ரிஸ்க்குகள் மற்றும் 5-level severity scale-ல் rated — அறிமுகப்படுத்துகின்றன.\n\n**தூண் 2 — Governance Architecture.** உங்களுக்கு structure இல்லாததை govern செய்ய முடியாது. அதாவது AI சிஸ்டத்தை concept முதல் deployment வரை ongoing operation-க்கு எடுத்துச் செல்லும் operating lifecycle, ஒவ்வொரு நிலையிலும் governance gates உடன். Sessions 6 மற்றும் 7 இந்த architecture-ஐ உருவாக்குகின்றன.\n\n**தூண் 3 — Data Foundations.** நீங்கள் டிரேஸ் செய்ய முடியாததை govern செய்ய முடியாது. ஒவ்வொரு AI சிஸ்டமும் அதன் அடியில் இருக்கும் governed டேட்டாவைப் போல வலுவானது மட்டுமே. Sessions 4 மற்றும் 5 Eight Pillars of Data Governance பற்றி கற்பிக்கின்றன.\n\nநீங்கள் யோசிக்கலாம்: \"Python அல்லது machine learning கற்காமல் ஏன்?\" உண்மையான பதில் இது. Python மற்றும் ML இந்தியாவின் ஒவ்வொரு கல்லூரியிலும் கற்பிக்கப்படுகிறது, ஆயிரக்கணக்கான online courses-ல் சேர்க்கப்பட்டுள்ளது, மேலும் அதிகமாக AI கருவிகளே கையாளுகின்றன. எங்கும் கற்பிக்கப்படாதது, மேலும் ஒரு ப்ராம்டால் உருவாக்க முடியாதது, AI ரிஸ்கை assess செய்ய தொழில்முறை ஆளுமை, AI governance வடிவமைக்க கட்டமைப்பு சிந்தனை, மற்றும் இந்தியாவின் ரெகுலேட்டரி landscape-ஐ கையாள டொமைன் அறிவு ஆகும். அவை ஒரு தொழில் முழுவதும் compound ஆகும் ஹิวமன் திறன்கள்."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "block-4",
    "speaker": "Anitha",
    "time_plan_block": "Block 4 (20 min)",
    "label": "Block 4 — MindFleet Academy Programme Map",
    "word_count": 75,
    "char_count": 563,
    "est_duration_sec": 33,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "பத்து sessions எப்படி வேலை செய்கின்றன:\n\n- **Sessions 1 முதல் 3:** AI மற்றும் ரிஸ்க் அடித்தளங்கள் — governance frame மற்றும் AI Risk Periodic Table\n- **Sessions 4 மற்றும் 5:** Data governance — Eight Pillars\n- **Sessions 6 மற்றும் 7:** AI governance architecture மற்றும் இந்தியாவின் regulatory landscape\n- **Sessions 8 மற்றும் 9:** Global frameworks மற்றும் Autonomous Enterprise\n- **Session 10:** Integration மற்றும் Tier 1 assessment\n\nஒவ்வொரு session-ம் முந்தையதை அடிப்படையாக கொண்டுள்ளது. நீங்கள் ஒரு session தவறவிட்டால், அடுத்த session-ல் இடைவெளியை உணர்வீர்கள்."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "closing",
    "speaker": "Anitha",
    "time_plan_block": "Comprehension check + Session close (10 min)",
    "label": "Comprehension Check & Session Close",
    "word_count": 64,
    "char_count": 506,
    "est_duration_sec": 28,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "முடிவுக்கு முன், மூன்று கேள்விகளை சிந்திக்க விடுகிறேன்:\n\n1. AI ஒரு கருவியாகவும் AI ஒரு infrastructure சிஸ்டமாகவும் இடையே உள்ள வித்தியாசம் என்ன?\n2. பெரும்பாலான AI கல்வி கற்பிக்காத ஒரு governance திறனை பெயரிடுங்கள்.\n3. இந்த புரோகிராமின் மூன்று தூண்கள் என்ன?\n\nSession 2-க்கு முன், உங்கள் வாழ்க்கையில் நீங்கள் சந்தித்த ஒரு AI சிஸ்டத்தைப் பற்றி யோசிக்கவும் — recommendation engine, வங்கியின் credit system, healthcare app. அந்த உதாரணத்தை கொண்டு வாருங்கள். AI ரிஸ்க் classify செய்ய அதைப் பயன்படுத்துவீர்கள்.\n\n---"
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "alt-analogy",
    "speaker": "Anitha",
    "time_plan_block": "Branching Alternative",
    "label": "Alternative 1 — Analogy (Building a House & Foundation)",
    "word_count": 125,
    "char_count": 1082,
    "est_duration_sec": 54,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "இப்படி யோசித்துப் பாருங்கள். நீங்கள் ஒரு வீடு கட்டுவதாக கற்பனை செய்யுங்கள். பெரும்பாலானவர்கள் முதலில் வீட்டை கட்டுகிறார்கள் — walls, roof, rooms — பின்னர் safety features சேர்க்கிறார்கள்: smoke detectors, fire extinguishers, electrical safety checks. பெரும்பாலான AI சிஸ்டங்கள் அப்படி கட்டப்படுகின்றன. மாடல் முதலில் செல்கிறது, governance பின்னர் இணைக்கப்படுகிறது.\n\nஇப்போது வேறு ஒரு அணுகுமுறையை கற்பனை செய்யுங்கள். safety-ஐ மனதில் கொண்டு அடித்தளத்தை இடுவதில் தொடங்குகிறீர்கள். wiring code-க்கு செய்யப்படுகிறது. plumbing ஒவ்வொரு நிலையிலும் inspected ஆகிறது. நீங்கள் walls வைப்பதற்கு முன்பே fire safety plan உள்ளது. safety ஒரு add-on அல்ல — அது ஆரம்பத்திலிருந்தே ஒவ்வொரு டிசிஷனிலும் built-in ஆக இருக்கிறது.\n\nஅதுதான் governance-first AI. அது மெதுவாக்குவது பற்றியது அல்ல. அது உறுதி செய்வது — AI ஒரு செயலை எடுக்கும்போது — loan approve செய்யும்போது, treatment recommend செய்யும்போது, delivery route செய்யும்போது — யார் டிசிஷன் செய்தார்கள், எந்த விதிகள் பயன்படுத்தப்பட்டன, அது எப்படி சரிபார்க்கப்பட்டது என்பதற்கான பதிவு இருக்கிறது. safety features விருப்பத்தேர்வு extras அல்ல. அவை அடித்தளம்."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "alt-eli5",
    "speaker": "Anitha",
    "time_plan_block": "Branching Alternative",
    "label": "Alternative 2 — ELI5 (Smart Assistant with a Credit Card)",
    "word_count": 128,
    "char_count": 1039,
    "est_duration_sec": 56,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "சரி, மிக எளிய பதிப்பு. AI-ஐ தானாகவே செயல்களை எடுக்கக்கூடிய ஒரு மிகவும் புத்திசாலியான assistant என்று யோசித்துப் பாருங்கள் — things ஆர்டர் செய்வது, requests approve செய்வது, டிசிஷன்கள் எடுப்பது போன்றவை.\n\nஇப்போது, ungoverned AI என்பது அந்த assistant-க்கு credit card கொடுத்து, அது என்ன வாங்கினது, ஏன் வாங்கினது என்பதற்கு எந்த பதிவும் இல்லாமல், அது விரும்பும் எதையும் வாங்க அனுமதிப்பது போல் உள்ளது. அது சிறந்த டிசிஷன்கள் எடுக்கலாம் — அல்லது மோசமான ஒன்றை வாங்கலாம், அது credit card bill-ஐ பார்க்கும் வரை உங்களுக்கு தெரியாது.\n\nGoverned AI என்பது அந்த assistant-க்கு credit card கொடுப்பது, ஆனால் ஒவ்வொரு பரிவர்த்தனையும் receipt பெறுகிறது, budget உடன் சரிபார்க்கப்படுகிறது, மற்றும் அது ஒரு குறிப்பிட்ட amount-ஐ மீறினால், அது உங்களிடம் கேட்க வேண்டும். நீங்கள் எப்போதும் பின்னோக்கிப் பார்த்து, அது என்ன வாங்கினது, ஏன் வாங்கினது, யார் approve செய்தது என்பதை சரியாக பார்க்க முடியும்.\n\n\"Governance Layer\" என்பது சரிபார்ப்பு, logging, மற்றும் approval செய்யும் சிஸ்டம். அது receipt, budget, மற்றும் permission rule அனைத்தும் ஒன்றில் wrap செய்யப்பட்டது."
  },
  {
    "lesson_id": "WS-T1-S01",
    "language": "ta",
    "segment": "alt-examples",
    "speaker": "Anitha",
    "time_plan_block": "Branching Alternative",
    "label": "Alternative 3 — Examples (Three Real-World Failures)",
    "word_count": 237,
    "char_count": 2051,
    "est_duration_sec": 103,
    "desc": "Anitha speaks clear, warm Tamil at a moderate, explanatory pace, like a teacher addressing a class. Studio-quality recording, no background noise.",
    "spoken_text": "மூன்று உண்மையான தோல்விகள் இங்கே, மற்றும் ஒவ்வொன்றையும் எது தடுத்திருக்கும்:\n\n**Amazon-இன் AI recruiting tool** — Amazon resume screen செய்ய AI சிஸ்டம் உருவாக்கியது. பத்தெட்டு மாதங்களுக்குப் பிறகு, அது \"women's\" என்று குறிப்பிட்ட resumes — \"women's chess club president\" போன்றவை — systematically downgrading செய்கிறது என்று கண்டறிந்தனர். AI historical hiring டேட்டாவிலிருந்து bias கற்றுக்கொண்டது, யாரும் demographic bias கண்காணிக்கவில்லை. Governance-first approach deployment முன் bias testing, demographic disparate impact-க்கு continuous monitoring, மற்றும் edge cases-க்கு ஹิวமன் review mechanism ஆகியவை அடங்கியிருந்திருக்கும்.\n\n**UK Post Office Horizon scandal** — AI-driven financial system wrongly 700 postal workers-ஐ fraud என்று குற்றம் சாட்டியது. சிஸ்டத்தில் ஒரு known flaw இருந்தது, ஆனால் அதன் டிசிஷன்களை யாரும் challenge செய்ய முடியவில்லை, ஏனெனில் ஆடிட் trail இல்லை — சிஸ்டம் எந்த டேட்டாவை பயன்படுத்தியது, அது எப்படி முடிவுக்கு வந்தது, அது எந்த விதிகளை பயன்படுத்தியது என்பதற்கு எந்த பதிவும் இல்லை. Governance-first approach Day 1-லிருந்து explainability தேவைப்பட்டிருக்கும் — *\"இந்த டிசிஷன் இந்த குறிப்பிட்ட data points மற்றும் இந்த குறிப்பிட்ட விதிகளின் காரணமாக எடுக்கப்பட்டது\"* என்று சொல்லும் திறன்.\n\n**Air India chatbot** — Air India chatbot deploy செய்தது, அது thousands of passengers-க்கு wrong refund advice கொடுத்தது. Chatbot-ஐ helpful ஆக இருக்க சொல்லப்பட்டது, அது refund policies பற்றி confident ஆனால் incorrect தகவல்களை கொடுக்க ஆரம்பித்தது. யாரும் chatbot பயன்பாட்டாளர்களுக்கு உண்மையில் என்ன சொல்கிறது என்பதை கண்காணிக்கவில்லை. Governance-first approach output validation — AI-இன் responses approved content உடன் பொருந்துகிறதா என்பதை சரிபார்த்தல் — மற்றும் approved scope-க்கு வெளியே எதற்கும் ஹิวமன் escalation path ஆகியவை அடங்கியிருந்திருக்கும்.\n\nமூன்று தோல்விகளிலும் உள்ள pattern: **யாரும் கவனிக்கவில்லை, யாராலும் ஏன் என்று விளக்க முடியவில்லை, யாரும் accountable இல்லை.** Governance-first AI AI-ஐ தவறு செய்யாமல் தடுக்காது — தவறுகள் நடக்கும்போது, அவை சீக்கிரம் caught, தெளிவாக விளக்கப்பட்டு, சரியாக சரிசெய்யப்படுவதை உறுதி செய்கிறது."
  }
]

# 6. Output Target Directory
OUT_BASE = "/kaggle/working/output/WS-T1-S01"
os.makedirs(OUT_BASE, exist_ok=True)
manifest = []

print(f"\nStarting synthesis of {len(JOBS)} Granular Modular Segments...")

for i, job in enumerate(JOBS, 1):
    lang = job["language"]
    seg = job["segment"]
    text = job["spoken_text"]
    desc = job["desc"]
    time_block = job.get("time_plan_block", "")

    lang_dir = os.path.join(OUT_BASE, lang)
    os.makedirs(lang_dir, exist_ok=True)
    wav_path = os.path.join(lang_dir, f"{seg}.wav")
    mp3_path = os.path.join(lang_dir, f"{seg}.mp3")

    print(f"\n[{i:02d}/{len(JOBS)}] Generating [{lang}] {seg} — {time_block} ({job['word_count']} words)...")

    # Split into paragraphs for stable, high-fidelity neural attention
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    d = desc_tok(desc, return_tensors="pt").to(device)
    pause = np.zeros(int(0.40 * SAMPLING_RATE), dtype=np.float32)  # 400ms natural breathing pause

    audio_chunks = []
    t0 = time.time()

    for p_idx, para in enumerate(paragraphs, 1):
        p = prompt_tok(para, return_tensors="pt").to(device)
        with torch.no_grad():
            gen = tts.generate(
                input_ids=d.input_ids,
                attention_mask=d.attention_mask,
                prompt_input_ids=p.input_ids,
                prompt_attention_mask=p.attention_mask
            )
        chunk = gen.cpu().numpy().squeeze().astype(np.float32)
        audio_chunks.append(chunk)
        audio_chunks.append(pause)
        print(f"     [Chunk {p_idx:02d}/{len(paragraphs):02d}] {len(chunk)/SAMPLING_RATE:.1f}s", end="\r")

    # Remove trailing pause
    if audio_chunks:
        audio_chunks.pop()

    full_audio = np.concatenate(audio_chunks)
    dur = time.time() - t0

    # 250ms lead + 350ms trail silence padding
    lead = np.zeros(int(0.25 * SAMPLING_RATE), dtype=np.float32)
    trail = np.zeros(int(0.35 * SAMPLING_RATE), dtype=np.float32)
    wav = np.concatenate([lead, full_audio, trail])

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
        "lesson_id": "WS-T1-S01",
        "language": lang,
        "segment": seg,
        "time_plan_block": time_block,
        "audio_key": f"WS-T1-S01/{lang}/{seg}.mp3",
        "speaker": job["speaker"],
        "word_count": job["word_count"],
        "duration_sec": round(audio_secs, 2),
        "duration_ms": int(audio_secs * 1000),
        "mp3_sha256": mp3_sha,
        "render_time_sec": round(dur, 2),
        "realtime_factor": round(audio_secs / dur, 2) if dur > 0 else 0
    })
    print(f"\n  -> OK ({audio_secs:.1f}s audio in {dur:.1f}s | RTF: {audio_secs/dur:.2f}x | SHA: {mp3_sha[:12]}...)")

# 7. Save Provenance Manifest
with open(os.path.join(OUT_BASE, "manifest.json"), "w", encoding="utf-8") as fp:
    json.dump(manifest, fp, indent=2, ensure_ascii=False)

print("\n=== Lesson 1 Granular Generation Complete ===")
print(f"All {len(JOBS)} modular assets successfully generated under {OUT_BASE}")

# 8. Zip Packaging for Local Download
import shutil
from IPython.display import FileLink
zip_path = "/kaggle/working/quintuple_academy_WS_T1_S01_granular_assets"
shutil.make_archive(zip_path, "zip", root_dir="/kaggle/working/output", base_dir="WS-T1-S01")
print(f"\nArchive created: {zip_path}.zip")
print("Click the link below to download directly to your computer:")
FileLink("quintuple_academy_WS_T1_S01_granular_assets.zip")
