#!/usr/bin/env python3
"""
Quintuple Academy — Edge-TTS Phonetic Testing & Comparison Suite
----------------------------------------------------------------
Compares audio generation between:
  1. RAW: Literal orthographic words (e.g. "API", "JSON", "tuple", "O(1)")
  2. PHONETIC_RESPELLING: Acoustic respelling / Eye-dialect (e.g. "Ay-Pee-Eye", "Jay-sahn", "tuh-pul")
  3. SSML_IPA: Speech Synthesis Markup Language with <phoneme alphabet="ipa"> tags

Usage:
  python3 test_edge_tts_phonetics.py [--run] [--voice <voice_name>] [--lang <en|te|ta|hi>]

Default:
  Runs dry-run analysis and displays phonetic side-by-side matrices and Edge-TTS CLI commands.
  Pass --run to execute audio synthesis if connected to the internet (e.g. on local Mac).
"""

import os
import sys
import argparse
import asyncio

# Recommended Edge-TTS Neural Voices for Quintuple Academy
VOICE_MAP = {
    "en": "en-IN-NeerjaNeural",     # Indian English Female (Educator)
    "en_male": "en-IN-PrabhatNeural",# Indian English Male
    "te": "te-IN-ShrutiNeural",     # Telugu Female
    "ta": "ta-IN-PallaviNeural",    # Tamil Female
    "hi": "hi-IN-SwaraNeural",      # Hindi Female
    "kn": "kn-IN-SapnaNeural",      # Kannada Female
    "ml": "ml-IN-SobhanaNeural"     # Malayalam Female
}

# Test Samples: Technical & Multilingual Pedagogical Sentences
SAMPLES = {
    "en": {
        "title": "English Technical / AI Governance Sample",
        "voice": "en-IN-NeerjaNeural",
        "raw_text": (
            "In Python data pipelines, the API endpoint receives a JSON payload "
            "and returns an immutable tuple in O(1) time, adhering to strict AI governance policies under the DPDP Act."
        ),
        "phonetic_respelling": (
            "In Python data pipe-lines, the Ay-Pee-Eye end-point receives a Jay-sahn pay-load "
            "and returns an im-myoo-tuh-bul tuh-pul in Oh of one time, "
            "ad-heer-ing to strict Ay-Eye guv-er-nance pol-ih-sees under the Dee-Pee-Dee-Pee Act."
        ),
        "ssml_ipa": (
            "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='en-IN'>"
            "<voice name='en-IN-NeerjaNeural'>"
            "In Python data pipelines, the <phoneme alphabet='ipa' ph='ˌeɪ piː ˈaɪ'>API</phoneme> endpoint "
            "receives a <phoneme alphabet='ipa' ph='ˈdʒeɪsən'>JSON</phoneme> payload "
            "and returns an immutable <phoneme alphabet='ipa' ph='ˈtʌpəl'>tuple</phoneme> "
            "in <phoneme alphabet='ipa' ph='oʊ ʌv wʌn'>O(1)</phoneme> time, "
            "adhering to strict <phoneme alphabet='ipa' ph='ˌeɪ ˈaɪ'>AI</phoneme> governance policies "
            "under the <phoneme alphabet='ipa' ph='ˌdiː piː ˌdiː ˈpiː'>DPDP</phoneme> Act."
            "</voice></speak>"
        ),
        "word_breakdown": [
            ("API", "Ay-Pee-Eye", "ˌeɪ piː ˈaɪ", "Avoids rushed 'appy' or flat initialism"),
            ("JSON", "Jay-sahn", "ˈdʒeɪsən", "Ensures recognized industry pronunciation"),
            ("tuple", "tuh-pul", "ˈtʌpəl", "Resolves too-ple vs tuh-ple ambiguity"),
            ("O(1)", "Oh of one", "oʊ ʌv wʌn", "Expands mathematical complexity notation"),
            ("AI", "Ay-Eye", "ˌeɪ ˈaɪ", "Prevents 'a-i' vowel merge"),
            ("DPDP Act", "Dee-Pee-Dee-Pee Act", "ˌdiː piː ˌdiː ˈpiː ækt", "Expands legislative acronym smoothly")
        ]
    },
    "te": {
        "title": "Telugu Bilingual / Code-Switching Sample",
        "voice": "te-IN-ShrutiNeural",
        "raw_text": (
            "పైథాన్‌లో def normalise_case ఫంక్షన్ API endpoint నుండి డేటాను తీసుకుని, "
            "dictionary లోని కేస్ రికార్డులను O(1) సమయంలో validate చేస్తుంది."
        ),
        "phonetic_respelling": (
            "పైథాన్‌లో డెఫ్ నార్మలైజ్ కేస్ ఫంక్షన్ ఏ పీ ఐ ఎండ్‌పాయింట్ నుండి డేటాను తీసుకుని, "
            "డిక్షనరీ లోని కేస్ రికార్డులను ఓ ఆఫ్ వన్ సమయంలో వ్యాలిడేట్ చేస్తుంది."
        ),
        "ssml_ipa": (
            "<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='te-IN'>"
            "<voice name='te-IN-ShrutiNeural'>"
            "పైథాన్‌లో డెఫ్ నార్మలైజ్ కేస్ ఫంక్షన్ ఏ పీ ఐ ఎండ్‌పాయింట్ నుండి డేటాను తీసుకుని, "
            "డిక్షనరీ లోని కేస్ రికార్డులను ఓ ఆఫ్ వన్ సమయంలో వ్యాలిడేట్ చేస్తుంది."
            "</voice></speak>"
        ),
        "word_breakdown": [
            ("def normalise_case", "డెఫ్ నార్మలైజ్ కేస్", "def normal-eyes case", "Transforms raw syntax into smooth spoken Telugu"),
            ("API endpoint", "ఏ పీ ఐ ఎండ్‌పాయింట్", "ay pee eye end-point", "Telugu script rendering eliminates Latin stumbling"),
            ("dictionary", "డిక్షనరీ", "dik-sha-na-ree", "Phonetic Telugu phonology for English loanword"),
            ("O(1)", "ఓ ఆఫ్ వన్", "oh of one", "Naturalizes complexity notation in Indic stream"),
            ("validate", "వ్యాలిడేట్", "val-ih-date", "Phonetically aligned Dravidian loanword")
        ]
    }
}


def display_sample_breakdown(sample_key):
    sample = SAMPLES[sample_key]
    print("=" * 80)
    print(f"🔬 SAMPLE: {sample['title']}")
    print(f"🎙️ Recommended Edge-TTS Voice: {sample['voice']}")
    print("=" * 80)
    print("\n[1] RAW WRITTEN SCRIPT:")
    print(f"    \"{sample['raw_text']}\"")
    print("\n[2] PHONETIC RESPELLING (Eye-Dialect / Acoustic Normalization):")
    print(f"    \"{sample['phonetic_respelling']}\"")
    print("\n[3] SSML IPA PHONEMES:")
    print(f"    {sample['ssml_ipa']}")
    print("\n[4] PHONETIC TOKEN-BY-TOKEN COMPARISON:")
    print(f"    {'Original Word':<20} | {'Phonetic Respelling':<24} | {'IPA / Notes':<35}")
    print("    " + "-" * 85)
    for orig, phon, ipa_note, rationale in sample["word_breakdown"]:
        print(f"    {orig:<20} | {phon:<24} | {ipa_note} ({rationale})")
    print("\n" + "=" * 80)


def generate_edge_tts_cli_commands(sample_key, output_dir):
    sample = SAMPLES[sample_key]
    voice = sample["voice"]
    
    raw_file = os.path.join(output_dir, f"{sample_key}_01_raw.mp3")
    phon_file = os.path.join(output_dir, f"{sample_key}_02_phonetic.mp3")
    ssml_file = os.path.join(output_dir, f"{sample_key}_03_ssml.mp3")
    
    print("\n💻 RUN WITH EDGE-TTS CLI (Run these on your local Mac or terminal):")
    print("-" * 80)
    print(f"# 1. Test Raw Input:")
    print(f'edge-tts --voice "{voice}" --text "{sample["raw_text"]}" --write-media "{raw_file}"\n')
    
    print(f"# 2. Test Phonetic Respelling:")
    print(f'edge-tts --voice "{voice}" --text "{sample["phonetic_respelling"]}" --write-media "{phon_file}"\n')
    
    print(f"# 3. Test SSML with IPA Phonemes:")
    print(f'cat << \'EOF\' > /tmp/sample_ssml.xml\n{sample["ssml_ipa"]}\nEOF')
    print(f'edge-tts --voice "{voice}" --ssml-file /tmp/sample_ssml.xml --write-media "{ssml_file}"')
    print("-" * 80)


async def synthesize_sample(sample_key, output_dir):
    try:
        import edge_tts
    except ImportError:
        print("❌ edge-tts is not installed. Run: pip install edge-tts")
        return

    sample = SAMPLES[sample_key]
    voice = sample["voice"]
    os.makedirs(output_dir, exist_ok=True)

    raw_path = os.path.join(output_dir, f"{sample_key}_01_raw.mp3")
    phon_path = os.path.join(output_dir, f"{sample_key}_02_phonetic.mp3")

    print(f"\n🚀 Generating audio files for {sample_key} via edge-tts...")
    
    try:
        comm1 = edge_tts.Communicate(sample["raw_text"], voice)
        await comm1.save(raw_path)
        print(f"✔ Saved Raw Audio: {raw_path}")
    except Exception as e:
        print(f"❌ Error generating raw audio: {e}")

    try:
        comm2 = edge_tts.Communicate(sample["phonetic_respelling"], voice)
        await comm2.save(phon_path)
        print(f"✔ Saved Phonetic Audio: {phon_path}")
    except Exception as e:
        print(f"❌ Error generating phonetic audio: {e}")


def main():
    parser = argparse.ArgumentParser(description="Test Edge-TTS Phonetic Respelling vs Raw Text")
    parser.add_argument("--lang", choices=["en", "te", "all"], default="all", help="Language sample to test")
    parser.add_argument("--run", action="store_true", help="Execute Edge-TTS synthesis (requires internet connectivity)")
    parser.add_argument("--output-dir", default="quintuple_academy_tts_batch/audio/test_phonetics", help="Target output folder")
    args = parser.parse_args()

    langs = ["en", "te"] if args.lang == "all" else [args.lang]

    for l in langs:
        display_sample_breakdown(l)
        generate_edge_tts_cli_commands(l, args.output_dir)

    if args.run:
        for l in langs:
            asyncio.run(synthesize_sample(l, args.output_dir))


if __name__ == "__main__":
    main()
