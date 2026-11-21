#!/usr/bin/env python3
"""
Generate Common Reusable Audio Cues in Telugu (te) using Edge-TTS
Voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
Output Target: quintuple_academy_tts_batch/audio/approved/common/te/{slug}.mp3

Covers all 12 common cues across Quintuple Academy:
  - 3 Greetings (Morning, Afternoon, Evening)
  - 3 Closings (Standard, Next Lesson, Assessment)
  - 2 Activity Cues (Start, Complete)
  - 3 Branching Cues (Analogy, ELI5, Examples)
  - 1 Review Notes Cue
"""

import os
import sys
import asyncio
import json
import hashlib

VOICE = "te-IN-ShrutiNeural"
RATE = "+0%"
VOLUME = "+0%"

COMMON_CUES_TE = [
    {
        "slug": "greeting-morning",
        "category": "greeting",
        "segment": "greeting:morning",
        "label": "Greeting (Morning)",
        "text": "శుభోదయం, నేటి పాఠానికి మీకు స్వాగతం. ప్రారంభిద్దాం."
    },
    {
        "slug": "greeting-afternoon",
        "category": "greeting",
        "segment": "greeting:afternoon",
        "label": "Greeting (Afternoon)",
        "text": "శుభ మధ్యాహ్నం, నేటి పాఠానికి మీకు స్వాగతం. ప్రారంభిద్దాం."
    },
    {
        "slug": "greeting-evening",
        "category": "greeting",
        "segment": "greeting:evening",
        "label": "Greeting (Evening)",
        "text": "శుభ సాయంత్రం, నేటి పాఠానికి మీకు స్వాగతం. ప్రారంభిద్దాం."
    },
    {
        "slug": "closing-standard",
        "category": "closing",
        "segment": "closing:standard",
        "label": "Closing (Standard)",
        "text": "దీనితో ఈ సెషన్ ముగుస్తుంది. ముఖ్యమైన అంశాలను సమీక్షించడానికి కొన్ని నిమిషాలు కేటాయించండి, సిద్ధమైనప్పుడు తదుపరి భాగానికి కొనసాగండి."
    },
    {
        "slug": "closing-next-lesson",
        "category": "closing",
        "segment": "closing:next_lesson",
        "label": "Closing (Next Lesson)",
        "text": "అద్భుతమైన పురోగతి! మీరు తదుపరి పాఠానికి సిద్ధంగా ఉన్నారు. మీ డ్యాష్‌బోర్డ్ లేదా తదుపరి మాడ్యూల్‌కు వెళ్లండి."
    },
    {
        "slug": "closing-assessment",
        "category": "closing",
        "segment": "closing:assessment",
        "label": "Closing (Assessment)",
        "text": "మీరు ఈ మాడ్యూల్ బోధనను పూర్తి చేశారు. మీ ఆచరణాత్మక అవగాహనను అంచనా వేయడానికి దయచేసి ఇంటిగ్రేషన్ అసెస్‌మెంట్‌కు కొనసాగండి."
    },
    {
        "slug": "cue-activity-start",
        "category": "activity_cue",
        "segment": "cue:activity_start",
        "label": "Activity Start Cue",
        "text": "ఇప్పుడు, ఆచరణాత్మక అభ్యాసం కోసం కొద్దిగా విరామం తీసుకుందాం. మీ వ్యాయామ పత్రాన్ని తెరిచి మీ స్క్రీన్‌పై ఉన్న సూచనలను అనుసరించండి."
    },
    {
        "slug": "cue-activity-complete",
        "category": "activity_cue",
        "segment": "cue:activity_complete",
        "label": "Activity Complete Cue",
        "text": "ఈ అభ్యాసాన్ని విజయవంతంగా పూర్తి చేసినందుకు అభినందనలు. ఇప్పుడు పాఠానికి తిరిగి వచ్చి ఈ భావనలు ఎలా సంబంధం కలిగి ఉన్నాయో చూద్దాం."
    },
    {
        "slug": "cue-analogy",
        "category": "branching_cue",
        "segment": "cue:analogy",
        "label": "Branching Cue (Analogy)",
        "text": "ఈ భావనను వాస్తవ ప్రపంచ ఉదాహరణ ద్వారా పరిశీలిద్దాం."
    },
    {
        "slug": "cue-eli5",
        "category": "branching_cue",
        "segment": "cue:eli5",
        "label": "Branching Cue (ELI5)",
        "text": "దీనిని అర్థం చేసుకోవడానికి అత్యంత సరళమైన వివరణ ఇక్కడ ఉంది."
    },
    {
        "slug": "cue-examples",
        "category": "branching_cue",
        "segment": "cue:examples",
        "label": "Branching Cue (Examples)",
        "text": "ఇది వర్తించే మూడు నిర్దిష్ట పరిశ్రమ ఉదాహరణలను చూద్దాం."
    },
    {
        "slug": "cue-review-notes",
        "category": "review_cue",
        "segment": "cue:review_notes",
        "label": "Review Notes Cue",
        "text": "ముందుకు సాగే ముందు, మీ ముఖ్యమైన అంశాలను రాసుకోవడానికి కొద్ది సమయం కేటాయించండి."
    }
]

async def synthesize_cue(cue, out_dir):
    slug = cue["slug"]
    text = cue["text"]
    mp3_path = os.path.join(out_dir, f"{slug}.mp3")

    print(f"Generating [{cue['category']}] {slug}...")
    try:
        import edge_tts
        communicate = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
        await communicate.save(mp3_path)
        print(f"  -> Generated: {mp3_path}")
        return True
    except Exception as e:
        print(f"  -> Edge-TTS API call skipped or offline ({e}).")
        print(f"     Text ready for execution: \"{text}\"")
        return False

async def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
    out_dir = os.path.join(repo_root, "quintuple_academy_tts_batch/audio/approved/common/te")
    os.makedirs(out_dir, exist_ok=True)

    print("=== Quintuple Academy: Telugu Common Cues Generator ===")
    print(f"Recommended Voice: {VOICE}")
    print(f"Target Directory:  {out_dir}")
    print(f"Total Cues:        {len(COMMON_CUES_TE)}\n")

    results = []
    for cue in COMMON_CUES_TE:
        success = await synthesize_cue(cue, out_dir)
        results.append({
            "lesson_id": "COMMON",
            "language": "te",
            "segment": cue["segment"],
            "category": cue["category"],
            "slug": cue["slug"],
            "label": cue["label"],
            "speaker": "Shruti",
            "voice": VOICE,
            "text": cue["text"],
            "audio_key": f"common/te/{cue['slug']}.mp3"
        })

    # Save cues metadata ledger
    manifest_out = os.path.join(out_dir, "manifest.json")
    with open(manifest_out, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\nSaved Telugu common cues manifest: {manifest_out}")

if __name__ == "__main__":
    asyncio.run(main())
