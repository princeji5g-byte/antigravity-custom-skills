---
name: hybrid-gpu-video-studio
description: >-
  Unified hardware-tuned video creation studio for this Windows laptop (Mid-range 6C/12T laptop CPU, 6C/12T, 7.68 GB RAM, AMD Radeon integrated GPU with h264_amf).
  Produces YPP-safe V3 Human Documentary Shorts (45-55s), 16:9 Long-Form Documentaries (6-12 min, 4-5 chapters) + linked 2-3 Shorts, and documentary motion graphics (animated maps, highlighted documents, labeled schematics) with verified Wikimedia/CC0 video B-roll, humanized Hindi narration, and strict 20:00 IST YouTube scheduling.
  Use whenever asked to create any Short, Reel, Big Video, Documentary, Hook Short, or automated YouTube video pipeline cleanly and at maximum hardware speed.
---

# Hybrid GPU Video Studio (<YOUR_CHANNEL_NAME> — YPP Action Plan Compliant)

Unified laptop-tuned router and execution kit enforcing 100% of the **Channel Modification & Monetization Action Plan** (YPP 2026–2027 compliance) across voiceover realism, visual pacing, location accuracy, licensing, and `20:00 IST` automated publishing.

## Hardware Profile & Pre-Flight Check

Always verify available free RAM and GPU encoder readiness before launching parallel workers:

```bash
python ~/.gemini/config/skills\hybrid-gpu-video-studio\scripts\gpu_probe.py
```

- **Laptop Spec:** Mid-range 6C/12T laptop CPU (`6` cores / `12` logical processors), **`7.68 GB` RAM (~`1.8–2.5 GB` free)**, **AMD Radeon integrated GPU (`h264_amf`, High Profile)**.
- **Memory Guard:** Cap heavy concurrent FFmpeg/Chromium/Skia workers at **`2`** during normal V3 renders (`max 4` lightweight workers) and avoid `-rc-lookahead` above `10` on CPU `x264`.
- **GPU Offload:** Always encode via **`h264_amf`** (`-usage transcoding -quality quality -rc cqp -qp_i 17 -qp_p 17 -profile:v high -pix_fmt yuv420p`) when supported.

## Core Pipeline Selection

| Request Type | Engine / Tool | Typical Speed | Output |
|---|---|---|---|
| **Hindi / English Short (`style="human"` default)** (`45–55s` strict `<=58s`, `2–3s` visual cuts: real `.webm`/`.mp4` video B-roll + verified archival photos + `doc_graphics` maps/documents/schematics) | `<ENGINE_DIR>\build_short_from_spec.py` (routes to `build_human_short.py`) | **~2–3 min** | `1080×1920`, `30 fps`, GPU `h264_amf`, `Noto Sans Devanagari` calm captions (yellow/red accent words), `-24 dB` BGM + CC0 foley, zero static outro |
| **Long-Form Documentary (`6–12 min`, `4–5` chapters) + `2–3` Linked Shorts** (`clean_human=True` default) | `<ENGINE_DIR>\build_big_video_from_spec.py` + `doc_graphics.py` | **~5–15 min** | `1920×1080` (`4–5s` max visual hold, chapters + timestamps + per-item CC credits in `metadata.txt`) + `2–3` vertical Shorts linked via Related Video |
| **Legacy Skia Map / Board Shoot** (only if board/map camera explicitly requested) | Bundled [engines/cinematic](./engines/cinematic/scripts/engine.py) + [fast_cinematic_lib.py](./scripts/fast_cinematic_lib.py) | **~3–15 min** | Continuous Skia camera + GPU caption mux |
| **Talking-Head Effects** (only if creator talking-head footage provided) | Bundled [engines/effects/scripts/fx.py](./engines/effects/scripts/fx.py) | **~1–3 min** | Original voice preserved + caption burn |

## Mandatory Channel Modification & Monetization Action Plan Rules

1. **Curiosity Gap Hook (0–3s) & Pacing (Zero Mass-Produced Slideshow Footprint):**
   - **Instant Curiosity Hook (`0–3s`) & Ad-Suitability Guard (`0–7s`):** Open immediately (`0–3s`) with an intriguing question, contrast, or mystery (never greetings or dates). Avoid advertiser-sensitive trigger words (`"अश्लील"`, `"सेक्स"`, graphic violence) in the opening **`0–7s`** so automated bots never trigger **Limited Ads (Yellow Icon)**; frame tactfully (`"विवादित"`, `"गलत समझी गई"`, `"गोपनीय"`). `voice_director.py` lints this automatically.
   - **Strict Visual Cut Cadence:** Change visuals every **`2–3s` in Shorts** and never hold a static image longer than **`4–5s` in Long-Form documentaries** without a cutaway, animated map, highlighted news/audit document (`doc_graphics.py`), timeline/labeled `"ILLUSTRATION / SCHEMATIC"`, or real video B-roll.
   - **No Static Outros on Shorts:** Never add a `10-second` static "watch full video / like / subscribe" card. End cleanly right after the final punchline with at most a **`<= 2s` spoken pointer to the Related Video link**.
   - **Do NOT add presenter/talking-head cutaways or overlays** unless explicitly requested in the current conversation.
   - **Banned AI Visual Tics:** Never use corner brackets (`film_frame`), heavy dark vignettes, floating sparkle/dust particles (`gold_dust`), thick `4.5–5.5` outlines, `\fscx`/`\fscy` CapCut pop-bounce captions, or glowing gold-bordered boxes.

2. **Realistic Voiceover Strategy & Audio Hygiene (`voice_director.py`):**
   - **Hardware-Matched TTS / RVC Ladder:** On this `7.68 GB` CPU laptop, pair prosody-tuned Indian Neural TTS (`hi-IN-MadhurNeural`, `hi-IN-SwaraNeural`, `en-IN-PrabhatNeural`, lightweight equivalent of `eliudmakd782/vocal-craft-studio`) with strict `+0Hz` pitch, beat role contrast (`hook`, `narrator`, `doubt`, `whisper`, `climax`, `cta`), `0.2–0.4s` room-tone + real human breath-in transitions (`sfx_manager.py`: `breath_in_soft/quick/deep.wav`), and `WARM_STUDIO_EQ` (`-46 dB` room air). (`Atm4x/tts-with-rvc` / `Retrieval-based-Voice-Conversion-WebUI` apply if moving to an NVIDIA VRAM GPU; transition to real smartphone mic recording whenever possible.)
   - **Fix Every Pronunciation Glitch Before Export:** Spell mispronounced names/brand terms phonetically in Devanagari (`"द रियल ट्रुथ"`, never `"दरियल ट्रुथ"`) and maintain `<ENGINE_DIR>\hindi_lexicon.tsv`. Keep spoken numbers spelled cleanly in Hindi words inside `"tts"`, while keeping crisp digits (`64`, `24`, `90%`) in on-screen captions and graphics.
   - **Pre-Flight Audio Lint (`0` errors, `0` warnings):** Always run:
     ```bash
     python <ENGINE_DIR>\voice_director.py <spec_path>
     ```
   - **Sound Design (`-22 dB to -26 dB` Copyright-Free BGM + Subtle SFX):** Strictly exclude copyrighted commercial songs (`hindi_songs/`). Mix procedural/royalty-free documentary Raga scores (`bgm_generator.py`) at **`-24 dB` (`volume=0.072–0.08`)** with subtle cut-synced SFX (`whoosh`, `paper_flip`, `page_slide`, `shutter`, `fire_whoosh`, `danger_boom`) ducked cleanly (`sidechaincompress`, master `-14 to -15 LUFS`, peak `-1.2 dB`).

3. **Typography, Evidence Graphics & Location Verification:**
   - **Consistent Clean Identity & Mobile-Safe Subtitles (`MarginV >= 440`):** Render all Hindi captions via **FFmpeg `libass` with static `Noto Sans Devanagari` (`fontsdir=<ENGINE_DIR>\fonts`, `Outline=2.0`, `Shadow=2.6`, `MarginV=440` on `9:16` Shorts so captions sit cleanly ABOVE the bottom `20–25%` YouTube Shorts mobile UI chrome, `4–5` word calm phrases highlighting `1–2` power words in `#FFD84F` yellow or `#FF4A4A` red)**. Render document cards (`doc_graphics.py`) on a **dark editorial slate background (`#14161A`)** so white/yellow subtitles keep sharp contrast, and pan horizontal manuscripts (`archival_slab`) zoomed over a blurred darkened backdrop (zero empty black bars).
   - **High-CTR Combined Custom Thumbnails (`thumbnail_designer.py`):** Always compose `thumbnail.png` + `< 2 MB` `thumbnail.jpg` combining **`2–3` verified original scene images**, an angled evidence cutout + red focus ring / yellow pointer arrow, topic badge, and dual-color highlighted `Noto Sans Devanagari` curiosity headline.
   - **Verify Every Location & Label Unphotographed Scenes:** Match every monument/photo strictly to the exact place in the script (never show Lepakshi/Hampi for Kerala/Khajuraho). If authentic photos do not exist, label the custom schematic explicitly as **`"ILLUSTRATION / SCHEMATIC"`**.
   - **Stage Real Video + Archival Media:** Fetch transcoded Wikimedia `.webm` B-roll and `1280px` photos over IPv4 via `<ENGINE_DIR>\fetch_wikimedia_art.py --media-type video|image` and inspect key frames via `read_file` before staging.

4. **Long-Form (`6–12 min`) + `2–3` Shorts Funnel & Monetization Thresholds (2026–2027):**
   - **Long-Form Architecture:** Structure every `6–12 min` documentary into **`4–5` distinct named Chapters** (`Hook & Mystery`, `Historical Background`, `Official Records / Audits`, `Fact vs. Myth Breakdown`, `Conclusion`) with description timestamps (`00:00`), and cut/build **`2–3` focused Shorts** exploring different intriguing angles linked back to the documentary via **Related Video**.
   - **2026–2027 YPP Compliance:** Reviewers audit whole-channel themes, top-viewed, newest, and highest watch-time uploads. Before Feb 1, 2027: `1,000` subs + `4,000` watch hrs (365d) OR `10M` Shorts views (90d). Starting **Feb 1, 2027**: thresholds double (`8,000` watch hrs OR `20M` Shorts views) and Shorts payouts require `10M` rolling 90d Shorts views — making long-form watch-page ads the primary durable foundation.

5. **Exact Attribution, Synthetic Disclosure & 6-Point Pre-Upload Gate:**
   - **No Blanket CC Credits:** Prefer `CC0` / Public Domain; whenever using `CC BY-SA` / `CC BY` assets, record exact per-item `Title | Author | License | URL` in `credits.json` + `credits.md` + YouTube `DESCRIPTION`.
   - **Synthetic Media Disclosure:** Always pass `--synthetic` (`containsSyntheticMedia=true`) if any lifelike AI imagery/video of real people or events is used.
   - **Mandatory Pre-Upload Gate (Verify All 6):**
     1. `0–3s` curiosity hook (no greeting/date opening)
     2. Humanized audio + phonetic pronunciation fixes + `-22 to -26 dB` BGM + SFX (`-15 LUFS`, `-1.2 dB` TP verified by `volumedetect`)
     3. `2–3s` Short cuts / `<= 4–5s` Long holds (no static sparkle slideshow)
     4. Location-verified imagery + `"Illustration / Schematic"` where needed (`ffprobe` + PNG frame QC via `read_file`)
     5. Per-item CC credits + synthetic disclosure check
     6. Clean Short ending (zero 10s static outro; `<=2s` cue + thumbnail `< 2 MB` `thumbnail.jpg`)

6. **Strict `8:00 PM IST` (`20:00 IST`) Daily Uploads & `7:00 PM IST` Sunday Live:**
   - Use `<ENGINE_DIR>\upload_remaining_8pm_queue.py --add` / `--add-pair <DIR1> <DIR2> --pair-mode consecutive --time 20:00` (with phone-verified custom `< 2 MB` `thumbnail.jpg` + pinned comment enabled by default — never `--skip-thumbnail`).
   - Live YouTube channel `publishAt` slots are checked first so new uploads step strictly onto the **next consecutive open day(s) at `20:00 IST`** without overwriting scheduled items. Use `browser` subagent only for YouTube Studio **Related Video** linking.
   - **Weekly Sunday Live Broadcast (`7:00 PM – 8:30 PM IST`) & Mandatory Pre-Stream QC Gate:**
     - `<ENGINE_DIR>\youtube_live_streamer.py` + Windows Scheduled Task `\YT_TheRealTruth_Sunday_7PM_Live` run every **Sunday at `19:00 IST` (`7:00 PM`) for `90 minutes`**.
     - **Always build, edit, and verify the COMPLETE stream BEFORE going Live:** assemble `live_intro_1080p.mp4` (Welcome greeting), `live_master_1080p.mp4` (episodes ending strictly on chapter boundaries), `live_outro_1080p.mp4` (Thank-You + Like/Subscribe + next Sunday 7 PM card), and `live_sunday_complete.mp4` via `--prepare-only --qc-dir ...`; verify `ffprobe` (`1080p` `30fps` `h264/aac`), non-blank slide QC frames (`read_file`), intro/outro loudness, and `< 2 MB` `live_thumb.jpg` (`verify_complete_stream` enforces this automatically inside `--go-live`). Rebuild (`--build-playlist --force --prepare-only`) whenever new Long documentaries finish.
   - **Windows Guards:** Always invoke `yt-dlp` via `python -m yt_dlp`.

## Detailed Reference Guides

- [voice_direction.md](./references/voice_direction.md) — Voice workflow ladder (`vocal-craft-studio` / RVC / Edge prosody), `WARM_STUDIO_EQ`, beat presets, phonetic spelling rules, and `-22 to -26 dB` mix rules.
- [viral_documentary_playbook.md](./references/viral_documentary_playbook.md) — Long-form `6–12 min` 4–5 chapter structure, `2–3` Short funnel, documentary evidence graphics (`doc_graphics.py` / `editor_fx.py`), and B-roll/schematic standards.
- [hardware_and_lessons.md](./references/hardware_and_lessons.md) — Mid-range 6C/12T laptop CPU / `7.68 GB` RAM / `h264_amf` GPU tuning, `Noto Sans Devanagari` `libass` specs, IPv4 Wikimedia fixes, and worker limits.
