# Voice Direction & Humanized Hindi Narration Guide (PDF Action Plan)

Synthesized from the **Channel Modification & Monetization Action Plan** plus `<ENGINE_DIR>\voice_director.py`, tuned for realistic Hindi storytelling on this Windows laptop while transitioning toward real human mic narration.

## 1. Realistic Voiceover Strategy & GitHub Workflow Ladder

Flat continuous TTS over static images is the #1 trigger for YouTube's *Inauthentic Content* rejection. Match the voice pipeline to available hardware:

| Workflow / Repository | Target Specs | Application for *<YOUR_CHANNEL_NAME>* |
|---|---|---|
| **`eliudmakd782/vocal-craft-studio` / Prosody-Engine `voice_director.py` (Current Laptop Default)** | CPU-only / `4–8 GB` RAM (6C/12T laptop CPU, `7.68 GB` RAM) | Hindi & English prosody control (sentence rate/volume contrast, commas, `0.2–0.4s` breath/room-tone pauses) eliminating the flat newsreader tone without VRAM requirements. |
| **`Atm4x/tts-with-rvc`** | Mid-Range (`8–16 GB` RAM + NVIDIA GPU `4–6 GB` VRAM) | Synthesize accurate Devanagari matras first via `hi-IN-MadhurNeural` or `hi-IN-SwaraNeural`, then pass WAV through a trained Hindi `.pth` RVC model for breathiness and vocal texture. |
| **`RVC-Project/Retrieval-based-Voice-Conversion-WebUI`** | Mid-to-High (`16 GB` RAM + `6+ GB` VRAM) | Core RVC WebUI for loading community Hindi `.pth` models with pitch + index ratio control. |
| **Long-Term Gold Standard (Human Mic Voice)** | Quiet room + smartphone mic | Transition to recording your own real voice as soon as feasible — the strongest permanent protection against YPP monetization reviews. |

## 2. Mandatory Audio Polish Rules (Every Short & Long Documentary)

1. **Fix Every Pronunciation Glitch Before Export:**
   - Always listen to or spot-check generated audio. Spell channel names, Sanskrit words, and acronyms phonetically in Devanagari inside `"tts"` and `<ENGINE_DIR>\hindi_lexicon.tsv` (e.g., `"<YOUR_CHANNEL_NAME>"` -> **`"द रियल ट्रुथ"`**, never slurred as `"दरियल ट्रुथ"`; `ASI` -> `"ए एस आई"`; `BCE` -> `"ईसा पूर्व"`).
   - Keep visual numerals clean on-screen (`64`, `24`, `90%`) in captions and `doc_graphics` cards, while spelling multi-digit numbers in Hindi words inside `"tts"` (`"चौंसठ"`, `"चौबीस"`, `"नब्बे"`).
2. **Write for the Ear, With Breaths (`0.2–0.4s`) & Ad-Suitability Safe First 7s:**
   - Never open with greetings (`"नमस्कार दोस्तों"`) or textbook dates (`"2011 में जब..."`). Open at `0–3s` with an immediate curiosity gap, paradox, or contrast question, avoiding yellow-icon trigger words (`"अश्लील"`, `"सेक्स"`) in the opening `0–7s` (`lint_spec()` flags these automatically).
   - Use **`tts_mode="beats"`** (`build_human_short.py` / `build_big_video_from_spec.py`) with `0.14–0.45s` **`build_room_silence()`** + authentic CC0/PD breath-in stems (`breath_in_soft.wav`, `breath_in_quick.wav`, `breath_in_deep.wav` from `sfx_manager.py`) spliced naturally before contrast/hook transitions.
   - Keep pitch strictly at **`+0Hz`** so Edge voices never exhibit metallic formant warble. Vary energy via `rate` and `volume` only.
3. **Warm Studio Mic EQ & Room Floor (`WARM_STUDIO_EQ`):**
   - Process every voice track cleanly through `voice_director.WARM_STUDIO_EQ` (`highpass=75`, `145Hz +3.6dB` warm body, `1250Hz -3.0dB` boxy cut, `4600Hz -4.2dB` de-ess, `lowpass=9600`, light `1.8:1` compression, subtle `12ms` booth warmth `aecho=0.90:0.88:12:0.06`) + **`-46 dB` low-passed pink room air** (`ROOM_AIR_FILTER`).
4. **Copyright-Free Sound Design (`-22 dB to -26 dB` BGM + Subtle SFX):**
   - Exclude commercial copyrighted songs (`hindi_songs/`). Mix procedural Raga/ambient documentary BGM (`bgm_generator.py`) at **`-24 dB` (`volume=0.072–0.08`)** under narration with `-3.5 dB` vocal pocket EQ + `sidechaincompress` ducking.
   - Accentuate scene cuts and document/map reveals with subtle CC0/synthesized foley (`sfx_manager.py`: `whoosh`, `paper_flip`, `page_slide`, `shutter`, `fire_whoosh`, `danger_boom`).
   - Normalize final mix to **`-14 to -15 LUFS`** mean (`-15` to `-18 dB` metered mean volume) and **`-1.2 to -1.5 dB` True Peak**.

## 3. Contrast Beat Presets (`voice_director.PROSODY_PRESETS`)

| Beat Role | Rate | Volume | Purpose |
|---|---|---|---|
| `hook` / `urgent` | `+3%` to `+5%` | `+4%` to `+5%` | `0–3s` immediate curiosity gap or startling contrast |
| `narrator` / `setup` | `+0%` to `+1%` | `+0%` | Grounded storytelling backbone |
| `doubt` / `thoughtful` | `-4%` | `-2%` | Framing the conflict or misconception |
| `whisper` / `intimate` | `-7%` | `-10%` | Tense reveal / quiet aside — always follow with `reveal` or `climax` contrast |
| `guru` | `-5%` | `+0%` | Philosophical or historical gravitas |
| `climax` / `reveal` | `+2%` to `+3%` | `+6%` | Major factual payoff after tension |
| `cta` | `-2%` to `-3%` | `+0%` | **Shorts:** strict `<= 2s` pointer to Related Video / next 8 PM episode (NO Subscribe card). **Long:** concise Conclusion chapter closing. |

- Inline cue tags (`[whispers]`, `[excited]`, `[sighs]`, `[short pause]`, `[long pause]`) are mapped safely and stripped by `voice_director.resolve_beat_delivery()` so brackets are never spoken aloud.

## 4. Pre-Flight Linter (`voice_director.py`)

Run before audio rendering on every Short and Long Documentary spec and verify `0` errors / `0` warnings:

```bash
python <ENGINE_DIR>\voice_director.py <spec_path>
```
