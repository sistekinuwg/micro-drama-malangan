# KLONO EP01 — Gemini API production integration
**Date:** 27 December 2026 | **State:** implemented + offline validated, live API untested.
13 dialogue rows / 12 scenes / 120 seconds; canon remains unchanged. Gemini 3.8 Flash TTS with v1beta Interactions API and style metadata. Proposed preset casting: Ibu Sulafat, Pengawas Alnilam, Sistem Schedar, Mentor Gacrux. These are not the original private Sound voice profiles. Audition and approve before batch.
- Four eligible lines can use the new adapter; nine held due to prior Sound policy block remain silent/unrendered. The adapter will not send those lines to Google.
- Source transcript from canon, expressive directions separate as speech metadata; distinct preset per eligible character.
- Live calls explicit, sequential, journaled with no automatic retry. WAV/MP3 conversion, exact-length master, slot overrun guard and listening-review gate.
- [Integration README](gemini_api/README.md), [adapter](gemini_api/produce.py), [voice registry](gemini_api/voice_registry.json), [offline tests](gemini_api/test_produce.py).
- Offline tests 3/3 passed (13-line manifest and request gate; mocked WAV response; exact 120-second assembly). Universe validator PASS. No Gemini audio generated, no API key used, no cost incurred by these tests.
- Provider docs: https://ai.google.dev/gemini-api/docs/speech-generation (checked 27 December 2026).
