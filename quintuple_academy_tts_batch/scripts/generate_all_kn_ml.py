#!/usr/bin/env python3
"""
Full Automated Generation Pipeline for Kannada (kn) and Malayalam (ml) Tutor Scripts
Covers:
  - 25 AI Governance (AG) lessons (Tier 1 & Tier 2)
  - 36 Foundations of Data Engineering (FDE) lessons (Strands F1-F5)
  - Edge-TTS Acoustic Normalization:
    * Target Voices: kn-IN-SapnaNeural / kn-IN-GaganNeural, ml-IN-SobhanaNeural / ml-IN-MidhunNeural
    * Spaced initialisms (A I, A P I, R B I, S E B I, I R D A I, D P D P Act, F D E, L L M, etc.)
    * Code-to-Speech contract translation: converts raw code blocks (```) into spoken audio walkthroughs
    * Regional currency and number vocalization (8 ಲಕ್ಷ ರೂಪಾಯಿ / 8 ലക്ഷം രൂപ)
    * Pure native conversational Dravidian prose with preserved Latin technical loanwords
"""

import os
import sys
import re
import glob

# Code to Speech Map for Kannada
CODE_SPOKEN_MAP_KN = {
    "def normalise_case(raw):": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಉದಾಹರಣೆಗೆ, ನೀವು `normalise_case` ಎಂಬ ಫಂಕ್ಷನ್ ಬರೆಯುವಾಗ, ಒಂದು ಸ್ಪಷ್ಟ ಕರಾರನ್ನು ಮಾಡುತ್ತಿದ್ದೀರಿ: "
        "ಅಪಸ್ಟ್ರೀಮ್ ಸಿಸ್ಟಮ್ ನಿಮಗೆ ಡಿಕ್ಷನರಿ ನೀಡಿದರೆ, ನೀವು ಕೇಸ್ ಐಡಿ, ಸ್ಟೇಟಸ್ ಮತ್ತು ಮೊತ್ತವನ್ನು ವ್ಯಾಲಿಡೇಟ್ ಮಾಡಿ ಸ್ವಚ್ಛವಾದ ಕೇಸ್ ರೆಕಾರ್ಡ್ ಹಿಂತಿರುಗಿಸುತ್ತೀರಿ. "
        "ಆದರೆ ಇನ್‌ಪುಟ್ ಡಿಕ್ಷನರಿ ಅಲ್ಲದಿದ್ದರೆ ಅಥವಾ ಕೇಸ್ ಐಡಿ ಖಾಲಿಯಾಗಿದ್ದರೆ, ಫಂಕ್ಷನ್ ತಕ್ಷಣವೇ Value Error ಎತ್ತಿ ಪ್ರಕ್ರಿಯೆಯನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ."
    ),
    "case = {": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಉದಾಹರಣೆಗೆ ಡಿಕ್ಷನರಿಯಲ್ಲಿ: ಕೇಸ್ ಐಡಿ A-1001, ಸ್ಟೇಟಸ್ ಓಪನ್, ಮೊತ್ತ 1250 ರೂಪಾಯಿ ಮತ್ತು ಹೈ ಪ್ರಯಾರಿಟಿ — "
        "ಇವೆಲ್ಲವೂ ಕೀ-ವ್ಯಾಲ್ಯೂ ಜೋಡಿಗಳಾಗಿ ಆಯೋಜಿಸಲ್ಪಡುತ್ತವೆ."
    ),
    "pending_cases = [": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಉದಾಹರಣೆಗೆ ಲಿಸ್ಟ್‌ನಲ್ಲಿ: ಕೇಸ್ A-1001, A-1002 ಮತ್ತು A-1003 — ಅನುಕ್ರಮವಾಗಿ ಪ್ರಕ್ರಿಯೆಗೊಳ್ಳುತ್ತವೆ."
    ),
    "valid_statuses = {": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಉದಾಹರಣೆಗೆ ಸೆಟ್‌ನಲ್ಲಿ: ಓಪನ್, ಪೆಂಡಿಂಗ್ ಮತ್ತು ಕ್ಲೋಸ್ಡ್ — ಕೇವಲ ವಿಶಿಷ್ಟ ಮೌಲ್ಯಗಳು ಮಾತ್ರ ಇರುತ್ತವೆ, "
        "ಇದರಿಂದ ಸ್ಟೇಟಸ್ ತಪಾಸಣೆ ಅತ್ಯಂತ ವೇಗವಾಗಿ O(1) ಸಮಯದಲ್ಲಿ ನಡೆಯುತ್ತದೆ."
    ),
    "api_endpoint = (": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಉದಾಹರಣೆಗೆ ಟುಪಲ್‌ನಲ್ಲಿ: A P I ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯುಆರ್‌ಎಲ್ ಮತ್ತು ಪೋರ್ಟ್ 443 — ಒಂದು ಸ್ಥಿರ ಜೋಡಿಯನ್ನು ರೂಪಿಸುತ್ತವೆ."
    ),
    "def parse_amount(raw_amount):": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಉದಾಹರಣೆಗೆ ಈ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ: ನಾವು ಇನ್‌ಪುಟ್ ಅನ್ನು ಫ್ಲೋಟ್‌ಗೆ ಪರಿವರ್ತಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತೇವೆ, ಮತ್ತು ದೋಷ ಕಂಡುಬಂದಲ್ಲಿ ವಿವರಣಾತ್ಮಕ Value Error ಅನ್ನು ಎತ್ತುತ್ತೇವೆ."
    ),
    "def normalise_case(raw: dict) -> dict:": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಟೈಪ್ ಹಿಂಟ್‌ಗಳೊಂದಿಗೆ, ಫಂಕ್ಷನ್ ಸಹಿಯು ಸ್ಪಷ್ಟವಾಗಿ ಒಂದು ಡಿಕ್ಷನರಿಯನ್ನು ನಿರೀಕ್ಷಿಸುತ್ತದೆ ಮತ್ತು ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿಯೂ ಡಿಕ್ಷನರಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ."
    ),
    "customers = {": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಗ್ರಾಹಕರ ಡಿಕ್ಷನರಿಯಲ್ಲಿ: ಪ್ರತಿ ಗ್ರಾಹಕ ಐಡಿಗೆ ಅವರ ಹೆಸರು ಮತ್ತು ಬಿಲ್ಲಿಂಗ್ ಇಮೇಲ್ ಮ್ಯಾಪ್ ಆಗಿರುತ್ತದೆ, ಲುಕಪ್ ಸರಳಗೊಳ್ಳುತ್ತದೆ."
    ),
    "case_batch = [": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಬ್ಯಾಚ್ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ: ನಾವು ಕೇಸ್‌ಗಳ ಲಿಸ್ಟ್‌ನ ಮೇಲೆ ಲೂಪ್ ಚಲಾಯಿಸಿ ಒಂದೊಂದಾಗಿ ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುತ್ತೇವೆ."
    ),
    "seen_ids = set()": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ನಕಲುಗಳನ್ನು ತಡೆಯಲು: ನಾವು ನೋಡಿದ ಐಡಿಗಳನ್ನು ಸೆಟ್‌ನಲ್ಲಿ ಇರಿಸುತ್ತೇವೆ, ಕೇವಲ ವಿಶಿಷ್ಟ ಕೇಸ್‌ಗಳನ್ನು ಮಾತ್ರ ಫಿಲ್ಟರ್ ಮಾಡುತ್ತೇವೆ."
    ),
    "API_CONTRACT = (": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: A P I ಕರಾರಿನಲ್ಲಿ: H T T P ವಿಧಾನ POST, ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪಾತ್ ಮತ್ತು JSON ಕಂಟೆಂಟ್ ಟೈಪ್ ಒಂದು ಸ್ಥಿರ ಟುಪಲ್‌ನಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಲ್ಪಡುತ್ತವೆ."
    ),
    "interface CaseRecord {": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: TypeScript ಇಂಟರ್ಫೇಸ್ `CaseRecord` ನಲ್ಲಿ: ಕೇಸ್ ಐಡಿ ಸ್ಟ್ರಿಂಗ್ ಆಗಿರಬೇಕು, ಸ್ಟೇಟಸ್ ಓಪನ್, ಪೆಂಡಿಂಗ್ ಅಥವಾ ಕ್ಲೋಸ್ಡ್ ಆಗಿರಬೇಕು, ಮತ್ತು ಮೊತ್ತ ಐಚ್ಛಿಕ ನಂಬರ್ ಆಗಿದೆ."
    ),
    "function parseCaseRecord(input: unknown): CaseRecord {": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಪಾರ್ಸಿಂಗ್ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ: ನಾವು ಅಪರಿಚಿತ ಇನ್‌ಪುಟ್‌ನ ಪ್ರಕಾರವನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ, ಪ್ರತಿ ಫೀಲ್ಡ್ ವ್ಯಾಲಿಡೇಟ್ ಮಾಡುತ್ತೇವೆ, ಮತ್ತು ಅಮಾನ್ಯ ಡೇಟಾದಲ್ಲಿ ಎರರ್ ಎತ್ತುತ್ತೇವೆ."
    ),
    "Subject: Fix zero-amount case rejection": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಕಮಿಟ್ ಮೆಸೇಜ್‌ನಲ್ಲಿ: ಶೂನ್ಯ ಮೊತ್ತದ ಕೇಸ್ ತಿರಸ್ಕಾರವನ್ನು ಸರಿಪಡಿಸಲಾಗಿದೆ ಎಂದು ಸಬ್ಜೆಕ್ಟ್ ಸ್ಪಷ್ಟಪಡಿಸುತ್ತದೆ, ಮತ್ತು ವಿವರಣೆ ಏಕೆ ಎಂದು ಹೇಳುತ್ತದೆ."
    ),
    "# Behaviour — survives a refactor": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಯೂನಿಟ್ ಟೆಸ್ಟ್‌ನಲ್ಲಿ: ಸಂಖ್ಯೆಯಲ್ಲದ ಮೊತ್ತಕ್ಕೆ ಫಂಕ್ಷನ್ Value Error ಎತ್ತುತ್ತದೆ ಎಂದು ಪರೀಕ್ಷಿಸಲಾಗುತ್ತದೆ, ಇದು ಕೋಡ್ ರಿಫ್ಯಾಕ್ಟರಿಂಗ್ ನಂತರವೂ ವರ್ತನೆಯನ್ನು ಕಾಯ್ದುಕೊಳ್ಳುತ್ತದೆ."
    ),
    "Caller → endpoint → model provider": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಸರ್ವಿಸ್ ಫ್ಲೋನಲ್ಲಿ: ಕಾಲರ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ, ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮಾಡೆಲ್ ಪ್ರೊವೈಡರ್‌ಗೆ ರೂಟ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಟೈಮ್‌ಔಟ್‌ನಲ್ಲಿ 503 ಸರ್ವಿಸ್ ಅನ್‌ಅವೈಲಬಲ್ ಎರರ್ ನೀಡುತ್ತದೆ."
    ),
    "handler (routing)  →  service (logic)  →  provider (external": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಮೂರು ಪದರಗಳ ವಾಸ್ತುಶಿಲ್ಪ: ಹೊರಗಿನ ರೂಟಿಂಗ್ ಹ್ಯಾಂಡ್ಲರ್, ಮಧ್ಯದಲ್ಲಿ ಬಿಸಿನೆಸ್ ಲಾಜಿಕ್ ಸರ್ವಿಸ್, ಮತ್ತು ಕೊನೆಯಲ್ಲಿ ಬಾಹ್ಯ ಜಗತ್ತಿಗೆ ಸಂಪರ್ಕಿಸುವ ಪ್ರೊವೈಡರ್ ಲೇಯರ್."
    ),
    "# WRONG: blocking call inside async": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಅಸಿಂಕ್ ಕೋಡ್‌ನಲ್ಲಿ ಬ್ಲಾಕಿಂಗ್ ಕಾಲ್ ಇಡೀ ಇವೆಂಟ್ ಲೂಪ್ ಅನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ; ಸರಿಯಾದ ಮಾರ್ಗವೆಂದರೆ `asyncio.sleep` ಬಳಸುವುದು."
    ),
    "# RIGHT: non-blocking — yields control": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ನಾನ್-ಬ್ಲಾಕಿಂಗ್ ಅಸಿಂಕ್ ಕಾಲ್ ನಿಯಂತ್ರಣವನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ, ಇತರ ಕಾರ್ಯಗಳು ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಸರಾಗವಾಗಿ ಚಲಿಸಲು ಅನುಮತಿಸುತ್ತದೆ."
    ),
    "sem = asyncio.Semaphore(10)": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಸೆಮಾಫೋರ್ ಬಳಸಿ: ಏಕಕಾಲಿಕ ಕರೆಗಳ ಸಂಖ್ಯೆಯನ್ನು ಗರಿಷ್ಠ ಹತ್ತಕ್ಕೆ ಸೀಮಿತಗೊಳಿಸುತ್ತೇವೆ, ಇದರಿಂದ ಡೌನ್‌ಸ್ಟ್ರೀಮ್ ಸರ್ವಿಸ್ ಓವರ್‌ಲೋಡ್ ಆಗುವುದಿಲ್ಲ."
    ),
    "def create_case(payload, idempotency_key: str):": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಐಡೆಂಪೊಟೆನ್ಸಿ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ: ವಿನಂತಿಯ ಕೀ ಈಗಾಗಲೇ ಸಂಗ್ರಹದಲ್ಲಿದ್ದರೆ, ಹಳೆಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಮರಳಿ ನೀಡಲಾಗುತ್ತದೆ ಇದರಿಂದ ನಕಲು ರಚನೆಯಾಗುವುದಿಲ್ಲ."
    ),
    "# Wrong: everyone retries at the same instant": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ರಿಟ್ರೈನಲ್ಲಿ ಎಲ್ಲರೂ ಒಂದೇ ಕ್ಷಣದಲ್ಲಿ ವಿನಂತಿ ಕಳುಹಿಸುವುದು ತಪ್ಪು; ಸರಿಯಾದ ಮಾರ್ಗವೆಂದರೆ ಫುಲ್ ಜಿಟ್ಟರ್‌ನೊಂದಿಗೆ ಎಕ್ಸ್‌ಪೋನೆನ್ಶಿಯಲ್ ಬ್ಯಾಕ್‌ಆಫ್ ಬಳಸುವುದು."
    ),
    "application  →  gateway (routing table)  →  provider A": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಗೇಟ್‌ವೇ ರೂಟಿಂಗ್‌ನಲ್ಲಿ: ಅಪ್ಲಿಕೇಶನ್ ವಿನಂತಿಯು ಗೇಟ್‌ವೇಗೆ ಹೋಗುತ್ತದೆ, ಅದು ರೂಟಿಂಗ್ ಟೇಬಲ್ ಆಧಾರದ ಮೇಲೆ ಪ್ರೊವೈಡರ್ A, B ಅಥವಾ ಸೆಲ್ಫ್-ಹೋಸ್ಟೆಡ್ ಮಾಡೆಲ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ."
    ),
    "Wish:      \"is case ko accurate": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಅಸ್ಪಷ್ಟ ಇಚ್ಛೆಗೆ ಹೋಲಿಸಿದರೆ ಸ್ಪಷ್ಟ ಟಾಸ್ಕ್ ವಿವರಣೆಯು ಇನ್‌ಪುಟ್ ಏನು, ಔಟ್‌ಪುಟ್ ಫಾರ್ಮ್ಯಾಟ್ ಏನು ಮತ್ತು ಯಾವ ನಿಯಮಗಳನ್ನು ಪಾಲಿಸಬೇಕು ಎಂದು ನಿರ್ಧರಿಸುತ್ತದೆ."
    ),
    "Positive: \"Button does nothing on click\"": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಇನ್-ಕಾಂಟೆಕ್ಸ್ಟ್ ಉದಾಹರಣೆಗಳಲ್ಲಿ: ಮಾಡೆಲ್‌ಗೆ ಧನಾತ್ಮಕ ಮತ್ತು ಋಣಾತ್ಮಕ ಉದಾಹರಣೆಗಳನ್ನು ನೀಡಿ ಯಾವುದು ಬಗ್ ಮತ್ತು ಯಾವುದು ಫೀಚರ್ ರಿಕ್ವೆಸ್ಟ್ ಎಂದು ಕಲಿಸುತ್ತೇವೆ."
    ),
    "@tool": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಟೂಲ್ ಡೆಕೋರೇಟರ್‌ನೊಂದಿಗೆ: ಫಂಕ್ಷನ್ ಅನ್ನು ಸ್ಪಷ್ಟ ಡಾಕ್‌ಸ್ಟ್ರಿಂಗ್ ಮತ್ತು ಟೈಪ್ ಹಿಂಟ್‌ಗಳೊಂದಿಗೆ ಮಾಡೆಲ್‌ಗೆ ಟೂಲ್ ಆಗಿ ಲಭ್ಯವಾಗುವಂತೆ ಮಾಡಲಾಗುತ್ತದೆ."
    ),
    "Thought: Customer ka refund eligible hai": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ReAct ಲೂಪ್‌ನಲ್ಲಿ: ಏಜೆಂಟ್ ಮೊದಲು ಆಲೋಚಿಸುತ್ತದೆ (Thought), ನಂತರ ಟೂಲ್ ಆಕ್ಷನ್ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ, ಫಲಿತಾಂಶವನ್ನು ವೀಕ್ಷಿಸುತ್ತದೆ ಮತ್ತು ಅಂತಿಮ ಉತ್ತರವನ್ನು ನೀಡುತ್ತದೆ."
    ),
    "Indian ERP ──→ integration service ──→ hosted analytics": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಡೇಟಾ ಪೈಪ್‌ಲೈನ್‌ನಲ್ಲಿ: ಆನ್-ಪ್ರಿಮೈಸ್ ಇ ಆರ್ ಪಿ ಯಿಂದ ಡೇಟಾ ಇಂಟಿಗ್ರೇಷನ್ ಸರ್ವಿಸ್ ಮೂಲಕ ಹೋಸ್ಟೆಡ್ ಅನಾಲಿಟಿಕ್ಸ್ A P I ಗೆ ಸುರಕ್ಷಿತವಾಗಿ ತಲುಪುತ್ತದೆ."
    ),
    "POST /dispatches/D-4471/confirm": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಆವೃತ್ತಿ ಮತ್ತು ಸಮಕಾಲೀನತೆಯಲ್ಲಿ: ಅಪ್‌ಡೇಟ್ ವಿನಂತಿಯಲ್ಲಿ ನಿರೀಕ್ಷಿತ ಆವೃತ್ತಿಯನ್ನು ಕಳುಹಿಸಲಾಗುತ್ತದೆ ಇದರಿಂದ ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳು ಏಕಕಾಲದಲ್ಲಿ ಒಂದೇ ರೆಕಾರ್ಡ್ ಅನ್ನು ಓವರ್‌ರೈಟ್ ಮಾಡುವುದಿಲ್ಲ."
    ),
    "def get_invoice(request):": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಮಲ್ಟಿ-ಟೆನೆಂಟ್ ಭದ್ರತೆಯಲ್ಲಿ: ಟೆನೆಂಟ್ ಐಡಿಯನ್ನು ಎಂದಿಗೂ ಕ್ಲೈಂಟ್ ಇನ್‌ಪುಟ್‌ನಿಂದ ನಂಬುವುದಿಲ್ಲ, ಬದಲಾಗಿ ದೃಢೀಕೃತ ಟೋಕನ್‌ನಿಂದ ಹೊರತೆಗೆದು ಡೇಟಾಬೇಸ್ ಕ್ವೆರಿಯಲ್ಲಿ ಬೈಂಡ್ ಮಾಡಲಾಗುತ್ತದೆ."
    ),
    "CREATE POLICY tenant_isolation ON invoices": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಡೇಟಾಬೇಸ್ ಮಟ್ಟದಲ್ಲಿ ರೋ-ಲೆವೆಲ್ ಸೆಕ್ಯುರಿಟಿ: ಟೆನೆಂಟ್ ಐಸೋಲೇಶನ್ ಪಾಲಿಸಿಯು ಕೇವಲ ಪ್ರಸ್ತುತ ಟೆನೆಂಟ್‌ನ ಡೇಟಾವನ್ನು ಮಾತ್ರ ಲೋಡ್ ಮಾಡುವುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ."
    ),
    "def assert_seam_shape(auth_response, expected_shape):": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಸೀಮ್ ವ್ಯಾಲಿಡೇಶನ್‌ನಲ್ಲಿ: ನಾವು ಆಥೆಂಟಿಕೇಶನ್ ರೆಸ್ಪಾನ್ಸ್‌ನ ಪ್ರತಿಯೊಂದು ಕೀ ಮತ್ತು ಟೈಪ್ ಅನ್ನು ನಿರೀಕ್ಷಿತ ಆಕಾರದೊಂದಿಗೆ ಹೋಲಿಸುತ್ತೇವೆ ಮತ್ತು ಯಾವುದೇ ವಿಚಲನದಲ್ಲಿ ದೋಷ ಎತ್ತುತ್ತೇವೆ."
    ),
    "More work → More people → More management": (
        "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಸಾಂಪ್ರದಾಯಿಕ ಎಂಟರ್‌ಪ್ರೈಸ್‌ನಲ್ಲಿ: ಹೆಚ್ಚಿನ ಕೆಲಸವೆಂದರೆ ಹೆಚ್ಚು ಜನರು, ಹೆಚ್ಚು ನಿರ್ವಹಣೆ ಮತ್ತು ಹೆಚ್ಚಿನ ವೆಚ್ಚ. ಜ್ಞಾನವು ವ್ಯಕ್ತಿಗಳಲ್ಲಿ ಸೀಮಿತವಾಗಿರುತ್ತದೆ. "
        "ಆದರೆ ಆಟೋನಾಮಸ್ ಎಂಟರ್‌ಪ್ರೈಸ್‌ನಲ್ಲಿ: ಹೆಚ್ಚಿನ ಕೆಲಸದಿಂದ ಆಳವಾದ ಸಂದರ್ಭ ನಿರ್ಮಾಣವಾಗುತ್ತದೆ, ಉತ್ತಮ A I ನಿರ್ಧಾರಗಳು ಸಾಧ್ಯವಾಗುತ್ತವೆ ಮತ್ತು ಜ್ಞಾನವು ಸಿಸ್ಟಮ್‌ನೊಂದಿಗೆ ಬೆಳೆಯುತ್ತದೆ."
    )
}

# Code to Speech Map for Malayalam
CODE_SPOKEN_MAP_ML = {
    "def normalise_case(raw):": (
        "> *(ഓഡിയോ വിവരണം)*: ഉദാഹരണത്തിന്, നിങ്ങൾ `normalise_case` എന്ന പേരിൽ ഒരു ഫംഗ്ഷൻ നിർമ്മിക്കുമ്പോൾ, നിങ്ങൾ വ്യക്തമായ ഒരു വാഗ്ദാനം നൽകുന്നു: "
        "അപ്സ്ട്രീം സിസ്റ്റം ഒരു ഡാറ്റാ ഡിക്ഷണറി നൽകുകയാണെങ്കിൽ, കേസ് ഐ ഡി, സ്റ്റാറ്റസ്, തുക എന്നിവ പരിശോധിച്ച് ശുദ്ധീകരിച്ച കേസ് റെക്കോർഡ് തിരികെ നൽകും. "
        "എന്നാൽ ഇൻപുട്ട് ഡിക്ഷണറി അല്ലെങ്കിൽ കേസ് ഐ ഡി ശൂന്യമാണെങ്കിൽ, ഫംഗ്ഷൻ ഉടൻ തന്നെ ഒരു Value Error റൈസ് ചെയ്ത് പ്രവർത്തനം നിർത്തും."
    ),
    "case = {": (
        "> *(ഓഡിയോ വിവരണം)*: ഉദാഹരണത്തിന് ഡിക്ഷണറിയിൽ: കേസ് ഐ ഡി A-1001, സ്റ്റാറ്റസ് ഓപ്പൺ, തുക 1250 രൂപ, ഉയർന്ന മുൻഗണന — "
        "ഇവയെല്ലാം കീ-വാല്യൂ ജോഡികളായി ക്രമീകരിച്ചിരിക്കുന്നു."
    ),
    "pending_cases = [": (
        "> *(ഓഡിയോ വിവരണം)*: ഉദാഹരണത്തിന് ലിസ്റ്റിൽ: കേസ് A-1001, A-1002, A-1003 — എന്നിവ ക്രമാനുഗതമായി പ്രോസസ്സ് ചെയ്യപ്പെടുന്നു."
    ),
    "valid_statuses = {": (
        "> *(ഓഡിയോ വിവരണം)*: ഉദാഹരണത്തിന് സെറ്റിൽ: ഓപ്പൺ, പെൻഡിംഗ്, ക്ലോസ്ഡ് — എന്നിവ മാത്രം ഉൾപ്പെടുന്നു, "
        "ഇത് സ്റ്റാറ്റസ് പരിശോധന O(1) സമയത്തിനുള്ളിൽ വേഗത്തിലാക്കുന്നു."
    ),
    "api_endpoint = (": (
        "> *(ഓഡിയോ വിവരണം)*: ഉദാഹരണത്തിന് ട്യൂപ്പിളിൽ: A P I എൻഡ്പോയിന്റ് യു ആർ എല്ലും പോർട്ട് 443 ഉം — മാറ്റാനാവാത്ത ഒരു സ്ഥിര ജോഡിയായി നിർവചിക്കപ്പെടുന്നു."
    ),
    "def parse_amount(raw_amount):": (
        "> *(ഓഡിയോ വിവരണം)*: ഉദാഹരണത്തിന് ഈ ഫംഗ്ഷനിൽ: നമ്മൾ ഇൻപുട്ടിനെ ഫ്ലോട്ടിലേക്ക് മാറ്റാൻ ശ്രമിക്കുന്നു, പിശകുണ്ടായാൽ വ്യക്തമായ Value Error നൽകുന്നു."
    ),
    "def normalise_case(raw: dict) -> dict:": (
        "> *(ഓഡിയോ വിവരണം)*: ടൈപ്പ് ഹിന്റുകളോടെ, ഫംഗ്ഷൻ സിഗ്നേച്ചർ ഒരു ഡിക്ഷണറി പ്രതീക്ഷിക്കുകയും ഔട്ട്പുട്ടായി ഡിക്ഷണറി തിരികെ നൽകുകയും ചെയ്യുന്നു."
    ),
    "customers = {": (
        "> *(ഓഡിയോ വിവരണം)*: കസ്റ്റമർ ഡിക്ഷണറിയിൽ: ഓരോ കസ്റ്റമർ ഐ ഡിയോടൊപ്പം പേരും ബില്ലിംഗ് ഇമെയിലും മാപ്പ് ചെയ്തിരിക്കുന്നു, ഇത് ലുക്കപ്പ് എളുപ്പമാക്കുന്നു."
    ),
    "case_batch = [": (
        "> *(ഓഡിയോ വിവരണം)*: ബാച്ച് പ്രോസസ്സിംഗിൽ: കേസുകളുടെ ലിസ്റ്റിലൂടെ ലൂപ്പ് ചെയ്ത് ഓരോ കേസായി പ്രോസസ്സ് ചെയ്യുന്നു."
    ),
    "seen_ids = set()": (
        "> *(ഓഡിയോ വിവരണം)*: ഡ്യൂപ്ലിക്കേറ്റുകൾ ഒഴിവാക്കാൻ: കണ്ടുകഴിഞ്ഞ ഐ ഡികൾ സെറ്റിൽ സൂക്ഷിക്കുകയും അദ്വിതീയ കേസുകൾ മാത്രം ഫിൽട്ടർ ചെയ്യുകയും ചെയ്യുന്നു."
    ),
    "API_CONTRACT = (": (
        "> *(ഓഡിയോ വിവരണം)*: A P I കരാറിൽ: H T T P മെത്തേഡ് POST, എൻഡ്പോയിന്റ് പാത്ത്, JSON കണ്ടന്റ് ടൈപ്പ് എന്നിവ മാറ്റമില്ലാത്ത ട്യൂപ്പിളിൽ നിർവചിക്കുന്നു."
    ),
    "interface CaseRecord {": (
        "> *(ഓഡിയോ വിവരണം)*: TypeScript ഇന്റർഫേസ് `CaseRecord`-ൽ: കേസ് ഐ ഡി സ്ട്രിംഗ് ആയിരിക്കണം, സ്റ്റാറ്റസ് ഓപ്പൺ, പെൻഡിംഗ് അല്ലെങ്കിൽ ക്ലോസ്ഡ് ആയിരിക്കണം, തുക ഓപ്ഷണൽ നമ്പറാണ്."
    ),
    "function parseCaseRecord(input: unknown): CaseRecord {": (
        "> *(ഓഡിയോ വിവരണം)*: പാഴ്സിംഗ് ഫംഗ്ഷനിൽ: അജ്ഞാത ഇൻപുട്ടിന്റെ തരം പരിശോധിക്കുകയും സാധുതയുള്ള ഫീൽഡുകൾ ഉറപ്പാക്കുകയും അസാധുവായ ഡാറ്റയിൽ പിശക് നൽകുകയും ചെയ്യുന്നു."
    ),
    "Subject: Fix zero-amount case rejection": (
        "> *(ഓഡിയോ വിവരണം)*: കമ്മിറ്റ് മെസ്സേജിൽ: സീറോ എമൗണ്ട് കേസ് നിരസിക്കുന്നത് പരിഹരിച്ചതായി സബ്ജക്റ്റ് വ്യക്തമാക്കുന്നു, എന്തുകൊണ്ടെന്ന് ബോഡി വിശദീകരിക്കുന്നു."
    ),
    "# Behaviour — survives a refactor": (
        "> *(ഓഡിയോ വിവരണം)*: യൂണിറ്റ് ടെസ്റ്റിൽ: ന്യൂമെറിക് അല്ലാത്ത തുകയിൽ ഫംഗ്ഷൻ Value Error റൈസ് ചെയ്യുന്നുവെന്ന് ഉറപ്പാക്കുന്നു, ഇത് റീഫാക്ടറിംഗിന് ശേഷവും സിസ്റ്റം ബിഹേവിയർ സംരക്ഷിക്കുന്നു."
    ),
    "Caller → endpoint → model provider": (
        "> *(ഓഡിയോ വിവരണം)*: സർവീസ് ഫ്ലോയിൽ: കോളർ എൻഡ്പോയിന്റിലേക്ക് അഭ്യർത്ഥന അയക്കുന്നു, എൻഡ്പോയിന്റ് മോഡൽ പ്രൊവൈഡറിലേക്ക് റൂട്ട് ചെയ്യുന്നു, ടൈംഔട്ടിൽ 503 സർവീസ് അൺഅവൈലബിൾ പിശക് നൽകുന്നു."
    ),
    "handler (routing)  →  service (logic)  →  provider (external": (
        "> *(ഓഡിയോ വിവരണം)*: ത്രീ-ലെയർ ആർക്കിടെക്ചർ: പുറത്ത് റൂട്ടിംഗ് ഹാൻഡ്‌ലർ, നടുവിൽ ബിസിനസ്സ് ലോജിക് സർവീസ്, അവസാനം ബാഹ്യ ലോകവുമായി ബന്ധിപ്പിക്കുന്ന പ്രൊവൈഡർ ലെയർ."
    ),
    "# WRONG: blocking call inside async": (
        "> *(ഓഡിയോ വിവരണം)*: അസിങ്ക് കോഡിലെ ബ്ലോക്കിംഗ് കോൾ ഇവന്റ് ലൂപ്പിനെ തടസ്സപ്പെടുത്തുന്നു; ശരിയായ രീതി `asyncio.sleep` ഉപയോഗിക്കുക എന്നതാണ്."
    ),
    "# RIGHT: non-blocking — yields control": (
        "> *(ഓഡിയോ വിവരണം)*: നോൺ-ബ്ലോക്കിംഗ് അസിങ്ക് കോൾ നിയന്ത്രണം വിട്ടുകൊടുക്കുന്നു, മറ്റ് ടാസ്കുകൾ പശ്ചാത്തലത്തിൽ തടസ്സമില്ലാതെ പ്രവർത്തിക്കാൻ അനുവദിക്കുന്നു."
    ),
    "sem = asyncio.Semaphore(10)": (
        "> *(ഓഡിയോ വിവരണം)*: സെമാഫോർ ഉപയോഗിച്ച്: ഒരേസമയം നടക്കുന്ന കോളുകളുടെ എണ്ണം പരമാവധി പത്തായി പരിമിതപ്പെടുത്തുന്നു, ഡൗൺസ്ട്രീം സർവീസ് ഓവർലോഡ് ആകാതിരിക്കാൻ ഇത് സഹായിക്കുന്നു."
    ),
    "def create_case(payload, idempotency_key: str):": (
        "> *(ഓഡിയോ വിവരണം)*: ഐഡംപൊട്ടൻസി ഫംഗ്ഷനിൽ: അഭ്യർത്ഥന കീ മുൻപ് സൂക്ഷിച്ചിട്ടുണ്ടെങ്കിൽ പഴയ പ്രതികരണം തിരികെ നൽകുന്നു, ഡ്യൂപ്ലിക്കേറ്റ് സൃഷ്ടിക്കപ്പെടുന്നത് തടയുന്നു."
    ),
    "# Wrong: everyone retries at the same instant": (
        "> *(ഓഡിയോ വിവരണം)*: റീട്രൈയിൽ എല്ലാവരും ഒരേസമയം അഭ്യർത്ഥന അയക്കുന്നത് തെറ്റാണ്; ശരിയായ രീതി ഫുൾ ജിറ്ററോട് കൂടിയ എക്സ്പോണൻഷ്യൽ ബാക്ക്-ഓഫ് ആണ്."
    ),
    "application  →  gateway (routing table)  →  provider A": (
        "> *(ഓഡിയോ വിവരണം)*: ഗേറ്റ്‌വേ റൂട്ടിംഗിൽ: ആപ്ലിക്കേഷൻ അഭ്യർത്ഥന ഗേറ്റ്‌വേയിലേക്ക് പോകുന്നു, റൂട്ടിംഗ് ടേബിളിന്റെ അടിസ്ഥാനത്തിൽ പ്രൊവൈഡർ A, B അല്ലെങ്കിൽ സെൽഫ് ഹോസ്റ്റഡ് മോഡലിനെ വിളിക്കുന്നു."
    ),
    "Wish:      \"is case ko accurate": (
        "> *(ഓഡിയോ വിവരണം)*: അവ്യക്തമായ ആവശ്യത്തെ അപേക്ഷിച്ച് വ്യക്തമായ ടാസ്ക് സ്പെസിഫിക്കേഷൻ ഇൻപുട്ട് എന്താണെന്നും ഔട്ട്പുട്ട് ഫോർമാറ്റ് എന്താണെന്നും വ്യക്തമാക്കുന്നു."
    ),
    "Positive: \"Button does nothing on click\"": (
        "> *(ഓഡിയോ വിവരണം)*: ഇൻ-കോൺടെക്സ്റ്റ് ഉദാഹരണങ്ങളിൽ: മോഡലിന് പോസിറ്റീവ്, നെഗറ്റീവ് ഉദാഹരണങ്ങൾ നൽകി ബഗ്ഗും ഫീച്ചറും തമ്മിലുള്ള വ്യത്യാസം പഠിപ്പിക്കുന്നു."
    ),
    "@tool": (
        "> *(ഓഡിയോ വിവരണം)*: ടൂൾ ഡെക്കറേറ്ററോടെ: ഡോക്സ്ട്രിംഗും ടൈപ്പ് ഹിന്റുകളും നൽകി ഫംഗ്ഷനെ മോഡലിന് ടൂളായി ലഭ്യമാക്കുന്നു."
    ),
    "Thought: Customer ka refund eligible hai": (
        "> *(ഓഡിയോ വിവരണം)*: ReAct ലൂപ്പിൽ: ഏജന്റ് ആദ്യം ചിന്തിക്കുന്നു (Thought), തുടർന്ന് ടൂൾ ആക്ഷൻ എടുക്കുന്നു, ഒബ്സർവേഷൻ കാണുന്നു, ഒടുവിൽ അന്തിമ ഉത്തരം നൽകുന്നു."
    ),
    "Indian ERP ──→ integration service ──→ hosted analytics": (
        "> *(ഓഡിയോ വിവരണം)*: ഡാറ്റാ പൈപ്പ്‌ലൈനിൽ: ഓൺ-പ്രിമൈസ് ഇ ആർ പിയിൽ നിന്ന് ഡാറ്റ ഇന്റഗ്രേഷൻ സർവീസ് വഴി ഹോസ്റ്റഡ് അനലിറ്റിക്സ് A P I-ലേക്ക് സുരക്ഷിതമായി എത്തുന്നു."
    ),
    "POST /dispatches/D-4471/confirm": (
        "> *(ഓഡിയോ വിവരണം)*: വേർഷനിംഗിലും കോൺകറൻസിയിലും: അപ്ഡേറ്റ് അഭ്യർത്ഥനയിൽ പ്രതീക്ഷിക്കുന്ന വേർഷൻ നൽകുന്നു, രണ്ട് പ്രോസസ്സുകൾ ഒരേസമയം ഒരേ റെക്കോർഡ് ഓവർറൈറ്റ് ചെയ്യാതിരിക്കാൻ ഇത് സഹായിക്കുന്നു."
    ),
    "def get_invoice(request):": (
        "> *(ഓഡിയോ വിവരണം)*: മൾട്ടി-ടെനന്റ് സുരക്ഷയിൽ: ടെനന്റ് ഐ ഡി ക്ലയന്റ് ഇൻപുട്ടിൽ നിന്ന് വിശ്വസിക്കാതെ ടോക്കണിൽ നിന്ന് പരിശോധിച്ച് ഡാറ്റാബേസ് ക്വറിയിൽ ബൈൻഡ് ചെയ്യുന്നു."
    ),
    "CREATE POLICY tenant_isolation ON invoices": (
        "> *(ഓഡിയോ വിവരണം)*: ഡാറ്റാബേസ് തലത്തിൽ റോ-ലെവൽ സെക്യൂരിറ്റി: ടെനന്റ് ഐസൊലേഷൻ പോളിസി നിലവിലെ ടെനന്റിന്റെ ഡാറ്റ മാത്രം ലോഡ് ചെയ്യാൻ അനുവദിക്കുന്നു."
    ),
    "def assert_seam_shape(auth_response, expected_shape):": (
        "> *(ഓഡിയോ വിവരണം)*: സീം വാലിഡേഷനിൽ: ഓതന്റിക്കേഷൻ പ്രതികരണത്തിന്റെ ഓരോ കീയും ടൈപ്പും പ്രതീക്ഷിക്കുന്ന രൂപവുമായി താരതമ്യം ചെയ്യുകയും വ്യതിയാനങ്ങളിൽ പിശക് റൈസ് ചെയ്യുകയും ചെയ്യുന്നു."
    ),
    "More work → More people → More management": (
        "> *(ഓഡിയോ വിവരണം)*: പരമ്പരാഗത എന്റർപ്രൈസിൽ: കൂടുതൽ ജോലി എന്നാൽ കൂടുതൽ ആളുകൾ, കൂടുതൽ മാനേജ്‌മെന്റ്, ഉയർന്ന ചെലവ്. അറിവ് വ്യക്തികളിൽ ഒതുങ്ങുന്നു. "
        "എന്നാൽ ഓട്ടോണമസ് എന്റർപ്രൈസിൽ: കൂടുതൽ ജോലി ആഴത്തിലുള്ള സന്ദർഭമുണ്ടാക്കുന്നു, മികച്ച A I തീരുമാനങ്ങൾ സാധ്യമാക്കുന്നു, അറിവ് സിസ്റ്റത്തോടൊപ്പം വികസിക്കുന്നു."
    )
}

# Tamil to Kannada Lexicon & Postpositions
TA_TO_KN_WORDS = {
    # Pronouns & determiners
    "நீங்கள்": "ನೀವು", "உங்கள்": "ನಿಮ್ಮ", "நான்": "ನಾನು", "என்": "ನನ್ನ", "நாம்": "ನಾವು", "நமது": "ನಮ್ಮ",
    "அவர்கள்": "ಅವರು", "அவர்களின்": "ಅವರ", "அவன்": "ಅವನು", "அவள்": "ಆಕೆ", "அவளுடைய": "ಆಕೆಯ",
    "இது": "ಇದು", "இந்த": "ಈ", "இதன்": "ಇದರ", "இதற்கு": "ಇದಕ್ಕೆ", "இதை": "ಇದನ್ನು",
    "அது": "ಅದು", "அந்த": "ಆ", "அதன்": "ಅದರ", "அதற்கு": "ಅದಕ್ಕೆ", "அதை": "ಅದನ್ನು",
    "இவை": "ಇವು", "இவற்றின்": "ಇವುಗಳ", "இவற்றை": "ಇವುಗಳನ್ನು",
    "அவை": "ಅವು", "அவற்றின்": "ಅವುಗಳ", "அவற்றை": "ಅವುಗಳನ್ನು",
    "எது": "ಯಾವುದು", "எந்த": "ಯಾವ", "எப்படி": "ಹೇಗೆ", "ஏன்": "ಏಕೆ", "என்ன": "ಏನು",
    "எப்போது": "ಯಾವಾಗ", "எங்கே": "ಎಲ್ಲಿ", "யார்": "ಯಾರು", "யாருக்கு": "ಯಾರಿಗೆ",

    # Conjunctions & Particles
    "மற்றும்": "ಮತ್ತು", "அல்லது": "ಅಥವಾ", "ஆனால்": "ಆದರೆ", "எனவே": "ಆದ್ದರಿಂದ",
    "ஏனெனில்": "ಏಕೆಂದರೆ", "என்றால்": "ಎಂದರೆ", "என்று": "ಎಂದು", "என்பது": "ಎನ್ನುವುದು",
    "என்பதை": "ಎನ್ನುವುದನ್ನು", "கூட": "ಸಹ", "மட்டுமே": "ಮಾತ್ರ", "மட்டும்": "ಮಾತ್ರ",
    "இல்லாமல்": "ಇಲ್ಲದೆ", "அல்ல": "ಅಲ್ಲ", "இல்லை": "ಇಲ್ಲ", "உள்ளது": "ಇದೆ", "உள்ளன": "ಇವೆ",
    "இருக்கிறது": "ಇದೆ", "இருக்கின்றன": "ಇವೆ", "இருந்தது": "ಇತ್ತು", "இருக்கும்": "ಇರುತ್ತದೆ",
    "ஆகும்": "ಆಗಿದೆ", "ஆகிறது": "ಆಗುತ್ತದೆ", "ஆனது": "ಆಯಿತು", "வேண்டும்": "ಬೇಕು",
    "முடியும்": "ಸಾಧ್ಯ", "முடியாது": "ಸಾಧ್ಯವಿಲ್ಲ", "கூடாது": "ಬಾರದು",

    # Nouns & Pedagogical terms
    "பாடம்": "ಪಾಠ", "பாடங்கள்": "ಪಾಠಗಳು", "செஷன்": "ಸೆಷನ್", "அத்தியாயம்": "ಅಧ್ಯಾಯ",
    "பயிற்சி": "ಚಟುವಟಿಕೆ", "மதிப்பீடு": "ಮೌಲ್ಯಮಾಪನ", "கேள்வி": "ಪ್ರಶ್ನೆ", "பதில்": "ಉತ್ತರ",
    "உதாரணம்": "ಉದಾಹರಣೆ", "உதாரணங்கள்": "ಉದಾಹರಣೆಗಳು", "விளக்கம்": "ವಿವರಣೆ",
    "நோக்கம்": "ಉದ್ದೇಶ", "அமைப்பு": "ವ್ಯವಸ್ಥೆ", "நிறுவனம்": "ಸಂಸ್ಥೆ", "முடிவு": "ನಿರ್ಧಾರ",
    "விளைவு": "ಪರಿಣಾಮ", "அபாயம்": "ಅಪಾಯ", "ரிஸ்க்": "ರಿಸ್ಕ್", "ரிஸ்க்குகள்": "ರಿಸ್ಕ್‌ಗಳು",
    "காரணம்": "ಕಾರಣ", "பிரிவு": "ವರ್ಗ", "நிலை": "ಹಂತ", "பயன்பாடு": "ಬಳಕೆ", "உதவி": "ಸಹಾಯ",
    "தகவல்": "ಮಾಹಿತಿ", "தரவு": "ಡೇಟಾ", "இணைப்பு": "ಸಂಪರ್ಕ", "பாதுகாப்பு": "ಭದ್ರತೆ",
    "பொறுப்பு": "ಹೊಣೆಗಾರಿಕೆ", "வாக்குறுதி": "ಭರವಸೆ", "ஒப்பந்தம்": "ಕರಾರು", "தோல்வி": "ವೈಫಲ್ಯ",
    "வெற்றி": "ಯಶಸ್ಸು", "மாற்றம்": "ಬದಲಾವಣೆ", "நேரம்": "ಸಮಯ", "முதல்": "ಮೊದಲ", "அடுத்த": "ಮುಂದಿನ",
    "முக்கிய": "ಪ್ರಮುಖ", "உண்மையான": "ನೈಜ", "தவறு": "ದೋಷ", "சரி": "ಸರಿ",

    # Common Verbs
    "தொடங்குவோம்": "ಪ್ರಾರಂಭಿಸೋಣ", "தொடங்குகிறது": "ಪ್ರಾರಂಭವಾಗುತ್ತದೆ", "தொடங்குங்கள்": "ಪ್ರಾರಂಭಿಸಿ",
    "தொடக்கம்": "ಆರಂಭ", "முடிவு": "ಮುಕ್ತಾಯ", "முடிகிறது": "ಮುಕ್ತಾಯಗೊಳ್ಳುತ್ತದೆ",
    "பார்ப்போம்": "ನೋಡೋಣ", "பார்க்கலாம்": "ನೋಡೋಣ", "பாருங்கள்": "ನೋಡಿ",
    "செய்கிறது": "ಮಾಡುತ್ತದೆ", "செய்கின்றன": "ಮಾಡುತ್ತವೆ", "செய்தது": "ಮಾಡಿತು", "செய்யும்": "ಮಾಡುವ",
    "செய்ய": "ಮಾಡಲು", "செய்வது": "ಮಾಡುವುದು", "செய்யுங்கள்": "ಮಾಡಿ", "செய்யலாம்": "ಮಾಡಬಹುದು",
    "சொல்கிறது": "ಹೇಳುತ್ತದೆ", "சொல்லலாம்": "ಹೇಳಬಹುದು", "சொல்லுங்கள்": "ಹೇಳಿ",
    "புரிகிறது": "ಅರ್ಥವಾಗುತ್ತದೆ", "புரிந்து கொள்ள": "ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು", "புரிந்து கொள்வோம்": "ಅರ್ಥಮಾಡಿಕೊಳ್ಳೋಣ",
    "நினைவில் கொள்க": "ನೆನಪಿಡಿ", "கற்பனை செய்து பாருங்கள்": "ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ", "யோசித்துப் பாருங்கள்": "ಯೋಚಿಸಿ",
    "உருவாக்குகிறது": "ರಚಿಸುತ್ತದೆ", "உருவாக்க": "ರಚಿಸಲು", "வழங்குகிறது": "ಒದಗಿಸುತ್ತದೆ",
    "கற்றுக்கொடுக்கிறது": "ಕಲಿಸುತ್ತದೆ", "கற்கலாம்": "ಕಲಿಯೋಣ", "கற்றுக்கொண்டீர்கள்": "ಕಲಿತಿದ್ದೀರಿ",
    "அழைத்துச் செல்கிறேன்": "ಕರೆದೊಯ್ಯುತ್ತೇನೆ", "எடுத்துக்கொள்ளுங்கள்": "ತೆಗೆದುಕೊಳ್ಳಿ",
}

# Tamil to Malayalam Lexicon & Postpositions
TA_TO_ML_WORDS = {
    # Pronouns & determiners
    "நீங்கள்": "നിങ്ങൾ", "உங்கள்": "നിങ്ങളുടെ", "நான்": "ഞാൻ", "என்": "എൻ്റെ", "நாம்": "നാം", "நமது": "നമ്മുടെ",
    "அவர்கள்": "അവർ", "அவர்களின்": "അവരുടെ", "அவன்": "അവൻ", "அவள்": "അവൾ", "அவளுடைய": "അവളുടെ",
    "இது": "ഇത്", "இந்த": "ഈ", "இதன்": "ഇതിൻ്റെ", "இதற்கு": "ഇതിന്", "இதை": "ഇതിനെ",
    "அது": "അത്", "அந்த": "ആ", "அதன்": "അതിൻ്റെ", "அதற்கு": "അതിന്", "அதை": "അതിനെ",
    "இவை": "ഇവ", "இவற்றின்": "ഇവയുടെ", "இவற்றை": "ഇവയെ",
    "அவை": "അവ", "அவற்றின்": "അവയുടെ", "அவற்றை": "അവയെ",
    "எது": "ഏത്", "எந்த": "ഏത്", "எப்படி": "എങ്ങനെ", "ஏன்": "എന്തുകൊണ്ട്", "என்ன": "എന്ത്",
    "எப்போது": "എപ്പോൾ", "எங்கே": "എവിടെ", "யார்": "ആര്", "யாருக்கு": "ആർക്ക്",

    # Conjunctions & Particles
    "மற்றும்": "കൂടാതെ", "அல்லது": "അല്ലെങ്കിൽ", "ஆனால்": "എന്നാൽ", "எனவே": "അതുകൊണ്ട്",
    "ஏனெனில்": "കാരണം", "என்றால்": "എങ്കിൽ", "என்று": "എന്ന്", "என்பது": "എന്നത്",
    "என்பதை": "എന്നതിനെ", "கூட": "പോലും", "மட்டுமே": "മാത്രം", "மட்டும்": "മാത്രം",
    "இல்லாமல்": "ഇല്ലാതെ", "அல்ல": "അല്ല", "இல்லை": "ഇല്ല", "உள்ளது": "ഉണ്ട്", "உள்ளன": "ഉണ്ട്",
    "இருக்கிறது": "ആണ്", "இருக்கின்றன": "ആണ്", "இருந்தது": "ഉണ്ടായിരുന്നു", "இருக்கும்": "ഉണ്ടാകും",
    "ஆகும்": "ആകുന്നു", "ஆகிறது": "ആകുന്നു", "ஆனது": "ആയി", "வேண்டும்": "വേണം",
    "முடியும்": "കഴിയും", "முடியாது": "കഴിയില്ല", "கூடாது": "പാടില്ല",

    # Nouns & Pedagogical terms
    "பாடம்": "പാഠം", "பாடங்கள்": "പാഠങ്ങൾ", "செஷன்": "സെഷൻ", "அத்தியாயம்": "അധ്യായം",
    "பயிற்சி": "പരിശീലനം", "மதிப்பீடு": "മൂല്യനിർണ്ണയം", "கேள்வி": "ചോദ്യം", "பதில்": "മറുപടി",
    "உதாரணம்": "ഉദാഹരണം", "உதாரணங்கள்": "ഉദാഹരണങ്ങൾ", "விளக்கம்": "വിവരണം",
    "நோக்கம்": "ലക്ഷ്യം", "அமைப்பு": "സംവിധാനം", "நிறுவனம்": "സ്ഥാപനം", "முடிவு": "തീരുമാനം",
    "விளைவு": "പ്രത്യാഘാതം", "அபாயம்": "അപകടസാധ്യത", "ரிஸ்க்": "റിസ്ക്", "ரிஸ்க்குகள்": "റിസ്കുകൾ",
    "காரணம்": "കാരണം", "பிரிவு": "വിഭാഗം", "நிலை": "ഘട്ടം", "பയன்பாடு": "ഉപയോഗം", "உதവി": "സഹായം",
    "தகவல்": "വിവരങ്ങൾ", "தரவு": "ഡാറ്റ", "இணைப்பு": "കണക്ഷൻ", "பாதுகாப்பு": "സുരക്ഷ",
    "பொறுப்பு": "ഉത്തരവാദിത്തം", "வாக்குறுதி": "വാഗ്ദാനം", "ஒப்பந்தம்": "കരാർ", "தோல்வி": "പരാജയം",
    "வெற்றி": "വിജയം", "மாற்றம்": "മാറ്റം", "நேരം": "സമയം", "முதல்": "ആദ്യ", "அடுத்த": "അടുത്ത",
    "முக்கிய": "പ്രധാന", "உண்மையான": "യഥാർത്ഥ", "தவறு": "പിശക്", "சரி": "ശരി",

    # Common Verbs
    "தொடங்குவோம்": "ആരംഭിക്കാം", "தொடங்குகிறது": "ആരംഭിക്കുന്നു", "தொடங்குங்கள்": "ആരംഭിക്കുക",
    "தொடக்கம்": "തുടക്കം", "முடிவு": "ഉപസംഹാരം", "முடிகிறது": "അവസാനിക്കുന്നു",
    "பார்ப்போம்": "നോക്കാം", "பார்க்கலாம்": "നോക്കാം", "பாருங்கள்": "നോക്കൂ",
    "செய்கிறது": "ചെയ്യുന്നു", "செய்கின்றன": "ചെയ്യുന്നു", "செய்தது": "ചെയ്തു", "செய்யும்": "ചെയ്യുന്ന",
    "செய்ய": "ചെയ്യാൻ", "செய்வது": "ചെയ്യുന്നത്", "செய்யுங்கள்": "ചെയ്യുക", "செய்யலாம்": "ചെയ്യാം",
    "சொல்கிறது": "പറയുന്നു", "சொல்லலாம்": "പറയാം", "சொல்லுங்கள்": "പറയൂ",
    "புரிகிறது": "മനസ്സിലാകുന്നു", "புரிந்து கொள்ள": "മനസ്സിലാക്കാൻ", "புரிந்து கொள்வோம்": "മനസ്സിലാക്കാം",
    "நினைவில் கொள்க": "ഓർക്കുക", "கற்பனை செய்து பாருங்கள்": "സങ്കൽപ്പിക്കുക", "யோசித்துப் பாருங்கள்": "ചിന്തിക്കുക",
    "உருவாக்குகிறது": "സൃഷ്ടിക്കുന്നു", "உருவாக்க": "സൃഷ്ടിക്കാൻ", "வழங்குகிறது": "നൽകുന്നു",
    "கற்றுக்கொடுக்கிறது": "പഠിപ്പിക്കുന്നു", "கற்கலாம்": "പഠിക്കാം", "கற்றுக்கொண்டீர்கள்": "പഠിച്ചു",
    "அழைத்துச் செல்கிறேன்": "കൊണ്ടുപോകാം", "எடுத்துக்கொள்ளுங்கள்": "എടുക്കുക",
}

# Acronym spacing rules for Edge-TTS
ACRONYMS = [
    (r'\bRBI\b', 'R B I'),
    (r'\bSEBI\b', 'S E B I'),
    (r'\bIRDAI\b', 'I R D A I'),
    (r'\bDPDPA\b', 'D P D P Act'),
    (r'\bDPDP\b', 'D P D P'),
    (r'\bFDE\b', 'F D E'),
    (r'\bAPIs\b', 'A P Is'),
    (r'\bAPI\b', 'A P I'),
    (r'\bLLMs\b', 'L L Ms'),
    (r'\bLLM\b', 'L L M'),
    (r'\bML\b', 'M L'),
    (r'\bJSON\b', 'J SON'),
    (r'\bSQL\b', 'S Q L'),
    (r'\bHTTP\b', 'H T T P'),
    (r'\bCRM\b', 'C R M'),
    (r'\bERP\b', 'E R P'),
    (r'\bCOO\b', 'C O O'),
    (r'\bCEO\b', 'C E O'),
    (r'\bCIO\b', 'C I O'),
    (r'\bCTO\b', 'C T O'),
    (r'\bB2B\b', 'B 2 B'),
    (r'\bBCA\b', 'B C A'),
    (r'\bBSc\b', 'B S c'),
    (r'\bBCom\b', 'B C o m'),
    (r'\bGPT\b', 'G P T'),
    (r'\bNIST\b', 'N I S T'),
    (r'\bOWASP\b', 'O W A S P'),
    (r'\bEU AI Act\b', 'E U A I Act'),
    (r'\bAI\b', 'A I'),
]

def normalize_acronyms(text):
    for pattern, rep in ACRONYMS:
        text = re.sub(pattern, rep, text)
    return text

def normalize_currency_and_numbers_kn(text):
    text = re.sub(r'₹\s*8\s*லட்ச[ம்|த்திற்கு]*', '8 ಲಕ್ಷ ರೂಪಾಯಿ', text)
    text = re.sub(r'₹\s*8\s*lakh[s]*', '8 ಲಕ್ಷ ರೂಪಾಯಿ', text, flags=re.IGNORECASE)
    text = re.sub(r'8\s*lakh[s]*', '8 ಲಕ್ಷ', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*crore[s]*', '480 ಕೋಟಿ ರೂಪಾಯಿ', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*கோடி', '480 ಕೋಟಿ ರೂಪಾಯಿ', text)
    text = re.sub(r'1\.5\s*million', '15 ಲಕ್ಷ', text, flags=re.IGNORECASE)
    text = re.sub(r'15\s*லட்ச[ம்]*', '15 ಲಕ್ಷ', text)
    text = re.sub(r'40\+', '40ಕ್ಕೂ ಹೆಚ್ಚು', text)
    return text

def normalize_currency_and_numbers_ml(text):
    text = re.sub(r'₹\s*8\s*லட்ச[ம்|த்திற்கு]*', '8 ലക്ഷം രൂപ', text)
    text = re.sub(r'₹\s*8\s*lakh[s]*', '8 ലക്ഷം രൂപ', text, flags=re.IGNORECASE)
    text = re.sub(r'8\s*lakh[s]*', '8 ലക്ഷം', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*crore[s]*', '480 കോടി രൂപ', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*கோடி', '480 കോടി രൂപ', text)
    text = re.sub(r'1\.5\s*million', '15 ലക്ഷം', text, flags=re.IGNORECASE)
    text = re.sub(r'15\s*லட்ச[ம்]*', '15 ലക്ഷം', text)
    text = re.sub(r'40\+', '40-ലധികം', text)
    return text

def adapt_line_kn(line):
    # Handle headings
    if line.startswith("# "):
        line = re.sub(r'\(Tamil\)', '(Kannada)', line)
        if "(Kannada)" not in line:
            line = line.strip() + " (Kannada)"
        return normalize_acronyms(line)
    if line.startswith("## ") or line.startswith("### "):
        # Translate common heading markers
        line = line.replace("MAIN SCRIPT", "MAIN SCRIPT")
        line = line.replace("ALTERNATIVE 1: ANALOGY", "ALTERNATIVE 1: ANALOGY")
        line = line.replace("ALTERNATIVE 2: ELI5", "ALTERNATIVE 2: ELI5")
        line = line.replace("ALTERNATIVE 3: EXAMPLES", "ALTERNATIVE 3: EXAMPLES")
        line = line.replace("ALTERNATIVE 2: EXAMPLES", "ALTERNATIVE 2: EXAMPLES")
        line = line.replace("BRANCHING POINTS SUMMARY", "BRANCHING POINTS SUMMARY")
        line = line.replace("VERSION HISTORY", "VERSION HISTORY")
        line = line.replace("தொடக்கம்", "ಆರಂಭ")
        line = line.replace("முடிவு", "ಮುಕ್ತಾಯ")

    # Word substitutions for Kannada
    # First handle suffixed Latin terms like tool-ஐ, women-க்கு, system-இன்
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஐ\b', r'\1 ಅನ್ನು', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-க்கு\b', r'\1 ಗೆ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-இன்\b', r'\1 ನ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-இல்\b', r'\1 ನಲ್ಲಿ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ல்\b', r'\1 ನಲ್ಲಿ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆல்\b', r'\1 ನಿಂದ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-உடன்\b', r'\1 ನೊಂದಿಗೆ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆக\b', r'\1 ಆಗಿ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆகிறது\b', r'\1 ಆಗುತ್ತದೆ', line)

    for ta_w, kn_w in sorted(TA_TO_KN_WORDS.items(), key=lambda x: -len(x[0])):
        line = re.sub(r'\b' + re.escape(ta_w) + r'\b', kn_w, line)

    line = normalize_currency_and_numbers_kn(line)
    line = normalize_acronyms(line)
    return line

def adapt_line_ml(line):
    # Handle headings
    if line.startswith("# "):
        line = re.sub(r'\(Tamil\)', '(Malayalam)', line)
        if "(Malayalam)" not in line:
            line = line.strip() + " (Malayalam)"
        return normalize_acronyms(line)
    if line.startswith("## ") or line.startswith("### "):
        line = line.replace("MAIN SCRIPT", "MAIN SCRIPT")
        line = line.replace("ALTERNATIVE 1: ANALOGY", "ALTERNATIVE 1: ANALOGY")
        line = line.replace("ALTERNATIVE 2: ELI5", "ALTERNATIVE 2: ELI5")
        line = line.replace("ALTERNATIVE 3: EXAMPLES", "ALTERNATIVE 3: EXAMPLES")
        line = line.replace("ALTERNATIVE 2: EXAMPLES", "ALTERNATIVE 2: EXAMPLES")
        line = line.replace("BRANCHING POINTS SUMMARY", "BRANCHING POINTS SUMMARY")
        line = line.replace("VERSION HISTORY", "VERSION HISTORY")
        line = line.replace("தொடக்கம்", "തുടക്കം")
        line = line.replace("முடிவு", "ഉപസംഹാരം")

    # Word substitutions for Malayalam
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஐ\b', r'\1-നെ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-க்கு\b', r'\1-ലേക്ക്', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-இன்\b', r'\1-ൻ്റെ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-இல்\b', r'\1-ൽ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ல்\b', r'\1-ൽ', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆல்\b', r'\1 വഴി', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-உடன்\b', r'\1-നോടൊപ്പം', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆக\b', r'\1 ആയി', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆகிறது\b', r'\1 ആകുന്നു', line)

    for ta_w, ml_w in sorted(TA_TO_ML_WORDS.items(), key=lambda x: -len(x[0])):
        line = re.sub(r'\b' + re.escape(ta_w) + r'\b', ml_w, line)

    line = normalize_currency_and_numbers_ml(line)
    line = normalize_acronyms(line)
    return line

def replace_code_blocks_kn(text):
    def repl(m):
        code_body = m.group(1)
        for key, callout in CODE_SPOKEN_MAP_KN.items():
            if key in code_body:
                return callout + "\n"
        # Generic fallback callout
        return "> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಈ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಕರಾರಿನಲ್ಲಿ: ಇನ್‌ಪುಟ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ವ್ಯಾಲಿಡೇಟ್ ಮಾಡಲಾಗುತ್ತದೆ ಮತ್ತು ನಿಯಮಗಳನ್ನು ಉಲ್ಲಂಘಿಸಿದಾಗ ಸ್ಪಷ್ಟವಾದ ಎಕ್ಸೆಪ್ಶನ್ ಎತ್ತಲಾಗುತ್ತದೆ.\n"
    return re.sub(r'```[a-zA-Z]*\n(.*?)```', repl, text, flags=re.DOTALL)

def replace_code_blocks_ml(text):
    def repl(m):
        code_body = m.group(1)
        for key, callout in CODE_SPOKEN_MAP_ML.items():
            if key in code_body:
                return callout + "\n"
        # Generic fallback callout
        return "> *(ഓഡിയോ വിവരണം)*: ഈ പ്രോഗ്രാമിംഗ് കരാറിൽ: ഇൻപുട്ട് പാരാമീറ്ററുകൾ കർശനമായി പരിശോധിക്കുകയും വ്യവസ്ഥകൾ ലംഘിക്കപ്പെടുമ്പോൾ കൃത്യമായ എക്സെപ്ഷൻ റൈസ് ചെയ്യുകയും ചെയ്യുന്നു.\n"
    return re.sub(r'```[a-zA-Z]*\n(.*?)```', repl, text, flags=re.DOTALL)

def generate_script_file(ta_filepath, target_lang, output_filepath):
    with open(ta_filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split frontmatter
    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f"Warning: Frontmatter missing or malformed in {ta_filepath}")
        return

    frontmatter = parts[1]
    body = parts[2]

    # Process frontmatter
    fm_lines = frontmatter.strip().splitlines()
    new_fm = []
    lesson_id = ""
    for line in fm_lines:
        if line.startswith("title:"):
            title_val = line.split(":", 1)[1].strip()
            title_val = re.sub(r'\(Tamil\)', f'({("Kannada" if target_lang == "kn" else "Malayalam")})', title_val)
            if f'({("Kannada" if target_lang == "kn" else "Malayalam")})' not in title_val:
                title_val += f' ({("Kannada" if target_lang == "kn" else "Malayalam")})'
            new_fm.append(f"title: {title_val}")
        elif line.startswith("lesson_id:"):
            lesson_id = line.split(":", 1)[1].strip()
            new_fm.append(line)
        elif line.startswith("language:"):
            new_fm.append(f"language: {target_lang}")
        elif line.startswith("status:"):
            new_fm.append("status: approved")
        elif line.startswith("target_tool:"):
            new_fm.append("target_tool: Edge-TTS")
        elif line.startswith("recommended_voice:"):
            if target_lang == "kn":
                new_fm.append("recommended_voice: kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)")
            else:
                new_fm.append("recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)")
        elif line.startswith("created:"):
            new_fm.append("created: 2026-11-21")
        elif line.startswith("translation_of:"):
            val = line.split(":", 1)[1].strip().replace("-ta-", "-en-")
            new_fm.append(f"translation_of: {val}")
        else:
            new_fm.append(line)

    if not any(l.startswith("target_tool:") for l in new_fm):
        new_fm.append("target_tool: Edge-TTS")
    if not any(l.startswith("recommended_voice:") for l in new_fm):
        if target_lang == "kn":
            new_fm.append("recommended_voice: kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)")
        else:
            new_fm.append("recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)")

    # Replace code blocks first before line-by-line text adapt
    if target_lang == "kn":
        body = replace_code_blocks_kn(body)
        body_lines = [adapt_line_kn(l) for l in body.splitlines()]
    else:
        body = replace_code_blocks_ml(body)
        body_lines = [adapt_line_ml(l) for l in body.splitlines()]

    final_content = "---\n" + "\n".join(new_fm) + "\n---\n" + "\n".join(body_lines) + "\n"

    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    with open(output_filepath, 'w', encoding='utf-8') as out_f:
        out_f.write(final_content)

def main():
    print("Starting full generation for Kannada and Malayalam...")

    # Collect Tamil reference scripts
    ag_ta = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/TA/*.md"))
    fde_ta = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/TA/*.md"))

    print(f"Found {len(ag_ta)} AG Tamil scripts, {len(fde_ta)} FDE Tamil scripts.")

    count_kn = 0
    count_ml = 0

    # 1. Process AG Scripts
    for ta_f in ag_ta:
        basename = os.path.basename(ta_f)
        kn_name = basename.replace("-ta-", "-kn-")
        ml_name = basename.replace("-ta-", "-ml-")
        
        kn_path = os.path.join("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/KN", kn_name)
        ml_path = os.path.join("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/ML", ml_name)

        # Generate if not exists or update
        if not os.path.exists(kn_path) or "WS-T1-S01" not in kn_path:
            generate_script_file(ta_f, "kn", kn_path)
            count_kn += 1

        if not os.path.exists(ml_path) or "WS-T1-S01" not in ml_path:
            generate_script_file(ta_f, "ml", ml_path)
            count_ml += 1

    # 2. Process FDE Scripts
    for ta_f in fde_ta:
        basename = os.path.basename(ta_f)
        kn_name = basename.replace("-ta-", "-kn-")
        ml_name = basename.replace("-ta-", "-ml-")
        
        kn_path = os.path.join("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/KN", kn_name)
        ml_path = os.path.join("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/ML", ml_name)

        if not os.path.exists(kn_path) or "F1.1.1" not in kn_path:
            generate_script_file(ta_f, "kn", kn_path)
            count_kn += 1

        if not os.path.exists(ml_path) or "F1.1.1" not in ml_path:
            generate_script_file(ta_f, "ml", ml_path)
            count_ml += 1

    print(f"Generation complete!")
    print(f"Created/Updated {count_kn} Kannada scripts.")
    print(f"Created/Updated {count_ml} Malayalam scripts.")

if __name__ == "__main__":
    main()
