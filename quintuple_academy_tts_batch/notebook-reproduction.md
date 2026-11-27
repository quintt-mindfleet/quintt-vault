# Quintuple Academy — Kaggle Batch Voiceover Generation: Reproduction Runbook

**Document Version:** v1.0  
**Authority:** Founder-owned Kaggle batch-audio generation lane  
**Controlling Documents:**  
- `07_Operations/Project-Tracking/Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0.md`  
- `03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P007-Indic-Speak-Voice-TTS-v1.0.md`
- `03_Verticals/02_Academy/Archive/Legacy-Reference/03_ADR/Academy-Platform-ADR-P010-Lesson-Voiceover-Model-v1.0.md`

---

## 1. Operating Environment & Quotas

- **Platform:** Kaggle Notebooks (Free Tier quota: ~30 GPU hours/week, 12-hour maximum continuous runtime).
- **Accelerator:** GPU T4 (15.0 GB GDDR6 VRAM).
- **Internet:** **ON** (Required for Hugging Face model weights and PyPI package installation).
- **Estimated Batch Runtime:**
  - Launch Canon (Option 1: 100 English assets): ~2.5 to 3.5 GPU hours on T4.
  - Launch Canon + Tamil Tier 1 (Option 2: 140 assets): ~3.5 to 4.5 GPU hours on T4.

---

## 2. One-Time Setup in Kaggle

1. **Create/Upload Notebook:**
   - In Kaggle, click **New Notebook**.
   - Select **File → Import Notebook** and upload `quintuple_academy_tts_batch/notebooks/quintuple-academy-batch-tts.ipynb`.
2. **Configure Hardware:**
   - In the right-hand panel, set **Accelerator** to `GPU T4`.
   - Set **Internet** to `On`.
3. **Configure Hugging Face Access Secret:**
   - In the right-hand panel, go to **Add-ons → Secrets**.
   - Add a new secret with Label: `HF_TOKEN`.
   - Set the Value to your Hugging Face **Read-access token** (from `https://huggingface.co/settings/tokens`).
   - *Security rule:* The token is loaded into runtime memory via `UserSecretsClient()` and is never printed, logged, or saved into notebook cells.
4. **Accept Model License Gate on Hugging Face:**
   - Log into Hugging Face in your browser.
   - Navigate to `https://huggingface.co/ai4bharat/indic-parler-tts` (or `https://huggingface.co/bodhan-ai/indic-speak`).
   - Review and accept the Apache 2.0 research/commercial terms to gain gated download authorization.

---

## 3. Cell-by-Cell Execution Protocol

### Cell 1: Environment & GPU Verification
Verifies PyTorch version, CUDA liveness, GPU device name (`Tesla T4`), total available VRAM (>= 14.0 GB), and outbound internet connectivity to `huggingface.co`.
- *Expected Output:* `CUDA available: True | GPU Device: Tesla T4 | Internet Access: OK`.

### Cell 2: Pinned Dependency Installation
Installs pinned, conflict-free packages:
```bash
pip install -q "transformers>=4.46.0" "soundfile>=0.12.1" "mutagen>=1.47.0" "huggingface_hub>=0.25.0" "git+https://github.com/huggingface/parler-tts.git" snac scipy numpy
```
- *Expected Output:* `Dependencies installed successfully.`

### Cell 3: Authentication from Kaggle Secrets
Authenticates with Hugging Face Hub using the environmental secret.
- *Expected Output:* `Hugging Face authentication OK (token kept secret).`

### Cell 4: Model Initialization
Loads `ai4bharat/indic-parler-tts` into GPU memory (`cuda:0`).
- *Verdict Check:*
  - `OK`: Weights downloaded and loaded in ~60–120s; sampling rate confirmed at 24,000 Hz.
  - `GATED_DENIED`: Model gate not yet accepted on Hugging Face. Complete the gate form at `huggingface.co/ai4bharat/indic-parler-tts`.
  - `ERROR`: Network or CUDA memory error.

### Cell 5: Technical Preview Audition (Phase B)
Synthesizes candidate audio previews:
- English: `Kavya` (warm classroom educator) vs `Aman` (clear tutorial narrator) using `WS-T1-S01` opening paragraph.
- Tamil: `Anitha` (warm native teacher) vs `Jaya` (encouraging one-on-one tutor) vs `Arun` (formal lecturer).
Renders interactive audio widgets (`IPython.display.Audio`) for in-browser playback and verification.

### Cell 6: Checkpointed Batch Engine (Phase C)
Executes batch generation from `approved-batch-manifest.jsonl`:
- Checks `generation-ledger.jsonl` first. If an `audio_key` is marked `COMPLETED`, it skips generation.
- Generates 24 kHz neural acoustic waveform.
- Applies 250ms lead silence and 350ms trail silence.
- Normalizes peak amplitude to -1.5 dBFS.
- Writes Lossless WAV master (`PCM_16`, 24kHz Mono).
- Writes Delivery Derivative MP3 (128 kbps, 24kHz Mono).
- Appends completed record with SHA-256 hash to `generation-ledger.jsonl`.

### Cell 7: Automated Quality Control Suite (Phase D)
Inspects all generated MP3 derivatives in `/kaggle/working/output/`:
- Validates readability, non-zero duration, exact 24,000 Hz sampling rate, and 1-channel mono.
- Asserts zero QC failures.

---

## 4. Checkpointing & Session Interruption Recovery

If Kaggle terminates or hits the 12-hour execution limit:
1. Re-open the notebook and start the session.
2. Run Cells 1–4 to re-initialize dependencies and model weights.
3. Run Cell 6: The engine loads existing entries from `generation-ledger.jsonl` and resumes at the first unrendered item.
4. Previously verified audio files are untouched; no duplicate compute or overwriting occurs.

---

## 5. Output Packaging and Download

Upon completion of Cell 7, all assets and ledgers reside in `/kaggle/working/quintuple_academy_tts_batch/`.
To package for download:
```bash
cd /kaggle/working
tar -czvf quintuple_academy_tts_batch_completed.tar.gz quintuple_academy_tts_batch/
```
Download the resulting archive from the Kaggle **Output** sidebar.
