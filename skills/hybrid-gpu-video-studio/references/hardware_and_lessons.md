# Laptop Hardware Profile, Bottlenecks Fixed & V3 Render Standards

Everything below was benchmarked and verified on this exact Windows machine during live video production runs.

## 1. Verified Hardware Limits

- **CPU:** Mid-range 6C/12T laptop CPU with Radeon Graphics (`6` physical cores, `12` logical processors)
- **Memory:** `7.68 GB` total (`~1.8–2.5 GB` available free RAM under normal OS load)
- **GPU:** AMD Radeon integrated graphics (`h264_amf` encoder verified supporting concurrent `High` profile `1080p` streams)
- **Python Environment:** `python` (`skia-python 144.1`, `scipy 1.18.1`, `numpy`, `pillow`, `edge-tts`, `onnxruntime`, `opencv-python`)
- **Graphics / Font Stack:** `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` (headless HTML graphics via `doc_graphics.py`) + **`Noto Sans Devanagari`** (`<ENGINE_DIR>\fonts`, `Nirmala UI` legacy fallback only) + FFmpeg `9.0.1` (`libass` + `HarfBuzz-ng`)

## 2. Measured Performance Fixes & V3 Safeguards

| Bottleneck Discovered | Original Behavior | Fixed V3 Behavior | Measured Result |
|---|---|---|---|
| Simultaneous heavy FFmpeg/Chromium renders on `7.68 GB` RAM | Windows pagefile swap crawl (`0.1 fps`) | Cap `build_human_short.py` / `build_big_video_from_spec.py` parallel workers at **`2`**; never launch two Shorts/Big renders simultaneously | Smooth `~1.5–2.5 min` Short builds |
| `doc_fx` / FFmpeg `blend=all_mode=screen` on YUV shifts orange flame to magenta | Neon pink/magenta fire tint | Wrap screen blends explicitly in planar **`format=gbrp`** (`editor_fx.py`) then convert back to `yuv420p` | Authentic amber-orange flame edges |
| Wikimedia & Bing IPv6 DNS hangs (`60–120s` stalls, HTTP `429` silent retry loops) | Hangs & failed downloads | Force IPv4 (`socket.AF_INET`), persistent `requests.Session`, `1280px` thumbnails (`iiurlwidth=1280`), transcoded `videoinfo` `.webm` derivatives (`fetch_wikimedia_art.py`) | Reliable `200 OK` downloads |
| PowerShell `Set-Content -Encoding UTF8` writes `\ufeff` BOM before `file '...'` | FFmpeg `concat` fatal error | Always write concat manifests via Python (`encoding="utf-8"`, forward slashes `/`) | 100% reliable lossless merge |
| Legacy `cinematic-film` live GeoMap redraw + `band_noise()` FFT | `10s–20s/frame` + `4 min` SFX loop | `fast_cinematic_lib.py` map bitmap lock (`0.8s/frame`) + `scipy` IIR SFX (`< 2s`), or prefer `build_human_short.py` + `doc_graphics.py` (`~2 min` total) | Fast CPU+GPU turnaround |
| Legacy YouTube thumbnail `thumbnail.png` `> 2 MB` | API `400/413` thumbnail rejection | Always export crisp JPEG `thumbnail.jpg` (`quality=92`, `< 1.3 MB`) alongside `thumbnail.png` (`upload_to_youtube.py` prefers `.jpg`) | 100% reliable custom thumbnails |

## 3. Hindi / Devanagari Typography Rules

1. **Standard Caption Font (`Noto Sans Devanagari`) & Mobile Safe Zone:** Burn all Short and Documentary subtitles via FFmpeg `libass` pointing `fontsdir=E:/YouTube_Shorts_Daily/_engine/fonts` with calm editorial styling (`Outline=2.0`, `Shadow=2.6`, **`MarginV=440` for `9:16` Shorts** above the bottom `20–25%` YouTube Shorts UI chrome, `MarginV=58` for `16:9` Longs, yellow `#FFD84F` & red `#FF4A4A` accent highlights, zero `\fscx`/`\fscy` bounce animations).
2. **Dark Evidence Cards & Combined Thumbnails (`doc_graphics.py`, `thumbnail_designer.py`):** Render document clippings on a dark `#14161A` editorial canvas for crisp white/yellow caption legibility, zoom wide manuscripts cleanly (`archival_slab`) without black letterbox bars, and compose `< 2 MB` multi-image `thumbnail.jpg` assets via `thumbnail_designer.py`.
3. **Zero Unsolicited Presenter Overlays:** Do not insert presenter/talking-head cutaways unless explicitly requested by the user.

## 4. Legacy `8 → 4 → 2 → 1` Tree Render Playbook (Only When Using Skia `cinematic-film`)

- Divide frames `N = round(duration * 24)` into 8 parts `p00..p07`, run max 4 workers in Wave 1 -> lossless FFmpeg tree merge `p00+p01 -> q00`, `p02+p03 -> q01`, `q00+q01 -> h00`, then Wave 2 (`p04..p07`) -> `h00+h01 -> clean_merged.mp4`, followed by `libass` caption burn on `h264_amf` GPU.
