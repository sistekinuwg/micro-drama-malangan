# Klono EP01 — Gemini API audio integration
Status: adapter implemented, offline tests passed; no live API request or Gemini audio generated. 13 canon dialogue slots; four eligible Gemini jobs; nine held due to a preceding Sound policy block. This integration must not bypass that block through another voice or provider.

## Requirements
- Python 3.10+; FFmpeg with libmp3lame.
- Google AI Studio API key (local shell environment; not in files, chat, GitHub).
- Gemini API model `gemini-3.8-flash-tts`, Interactions API `v1beta`.
- SDK dependency in requirements.txt. See [official TTS guide](https://ai.google.dev/gemini-api/docs/speech-generation) and [Speech Playground](https://aistudio.google.com/generate-speech).

## Run
From this directory:
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python produce.py plan
python -m unittest -v test_produce
```
Plan has 13 rows from the immutable canon source and checks against previous voiceover manifest; no API calls.

Set GEMINI_API_KEY in your local environment with your own key (avoid exposing the key in command history, source or logs). Use an intentional one-line test (may incur charges):
```bash
python produce.py render --line KLONO-01-S02-L01 --execute
```
After auditioning eligible voices, the eligible batch is:
```bash
python produce.py render --execute
```
Calls sequentially, with persistent journal before submission; previously submitted/uncertain jobs are not automatically resubmitted. Never reroute blocked requests. Outputs reside in ignored `output/`: source WAV, converted 48 kHz mono PCM16 WAV, 192 kbps MP3, duration/hash journal. Verify exact text, language, emotion, and voice continuity by listening. Existing Sound audio stays untouched.

## 120-second master
Copy approved.example.json to a local file (e.g. output/approved.json) and only include lines whose audio you have actually reviewed. Use `{"source":"gemini"}` for eligible rendered Gemini clips. User-owned or user-supplied authorized recordings can be included with `{"source":"user_recording","attestation":"user_supplied_authorized_recording","wav":"/absolute/path/to/recording.wav"}`; this is a manual provenance declaration, not a provision to use alternative TTS for held lines. All imported WAV files must already be 48 kHz mono PCM16. 
```bash
python produce.py assemble --approved output/approved.json
```
Master places reviewed clips at the canonical offsets; it excludes a clip that overruns its slot or overlaps, rather than truncating words. Missing/held slots stay silent; WAV exact 120s, MP3 may include encoder padding. JSON report tracks all 13 statuses. No output is automatically designated final.

## Google AI Studio (optional manual audition)
Use Speech Playground to audition the proposed prebuilt voice on the eligible four lines only. Exact dialogue goes in transcript; turn-level acting directions in style, not spoken transcript. No manual job for held roles. This workflow does not claim voices match private Sound identities.

## Sources of truth
- Canon: ../gemini_tts_lines.json (unchanged).
- Previous output: ../voiceover/KLONO_EP01_TIMELINE_120s.json.
- Casting: voice_registry.json (provisional, not yet auditioned).
- Offline tests use synthetic silence and mocked response; no account key, billing, or live endpoint tested.
