"""Session-proven fast helpers: Skia cache lock, scipy IIR SFX, GPU h264_amf encode, Edge HarfBuzz cards, non-BOM tree concat."""
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import numpy as np

ENGINE_SCRIPTS = str(pathlib.Path(__file__).resolve().parent.parent / "engines" / "cinematic" / "scripts")
MSEDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SR = 48000


def apply_fast_patches(max_map_px: int = 6144):
    """Patch cinematic-film engine in-process: keep GeoMap raster-cached across zooms, scale wide Board tiles, force k=1."""
    if ENGINE_SCRIPTS not in sys.path:
        sys.path.insert(0, ENGINE_SCRIPTS)
    import skia
    import engine

    def fast_cached_draw(self, c, res, rect, draw_fn):
        key = id(self)
        if key not in res.cache:
            cs = min(0.20, max_map_px / max(rect.width(), rect.height()))
            w, h = int(rect.width() * cs) + 2, int(rect.height() * cs) + 2
            surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
            with surf as cc:
                cc.clear(skia.Color(0, 0, 0, 0))
                cc.scale(cs, cs)
                cc.translate(-rect.left(), -rect.top())
                draw_fn(cc, res)
            res.cache[key] = surf.makeImageSnapshot().withDefaultMipmaps()
        c.drawImageRect(res.cache[key], rect, engine.SAMPLING, skia.Paint(AntiAlias=True))

    def fast_board_draw(self, c, res, t):
        tile = self.tile if res.screen_scale >= 0.12 else max(self.tile, int(self.tile * 3.0))
        engine.tile_image(c, res.image(self.texture, 1024), res.view, tile, clip=False)

    def fast_frame(self, n):
        img = self.draw_world(n / self.film.fps).astype(np.float32)
        return self.post(img, n)

    engine.Cached.cached_draw = fast_cached_draw
    engine.Board.draw = fast_board_draw
    engine.Renderer.frame = fast_frame


def has_amf() -> bool:
    r = subprocess.run([
        "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=640x360:d=0.1",
        "-pix_fmt", "yuv420p", "-c:v", "h264_amf", "-usage", "transcoding", "-quality", "quality", "-f", "null", "-"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0


def gpu_or_cpu_vcodec(qp: int = 17, prefer_gpu: bool = True) -> list[str]:
    if prefer_gpu and has_amf():
        return [
            "-c:v", "h264_amf", "-usage", "transcoding", "-quality", "quality",
            "-rc", "cqp", "-qp_i", str(qp), "-qp_p", str(qp), "-profile:v", "high", "-pix_fmt", "yuv420p"
        ]
    return ["-c:v", "libx264", "-preset", "fast", "-crf", str(qp), "-profile:v", "high", "-pix_fmt", "yuv420p"]


def _iir_band(n: int, lo: float, hi: float, amp, seed: int, order: int = 2) -> np.ndarray:
    from scipy.signal import butter, sosfilt
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    nyq = SR * 0.5
    lo_n = max(20.0 / nyq, min(0.95, float(lo) / nyq))
    hi_n = max(lo_n + 0.01, min(0.98, float(hi) / nyq))
    sos = butter(order, [lo_n, hi_n], btype="bandpass", output="sos")
    y = sosfilt(sos, x)
    pk = float(np.max(np.abs(y)))
    return (y / pk if pk > 0 else y) * amp


def synth_sfx_fast(cues_list: list[dict], duration: float, out_wav: pathlib.Path, room_tone: bool = True):
    """Synthesize all cue sounds + subtle room tone in <2s using vectorized scipy IIR filters."""
    n_tot = int(duration * SR)
    buf = np.zeros((2, n_tot), dtype=np.float32)

    def add(sig, at: float, gain: float = 1.0, pan: float = 0.0):
        s = int(max(0.0, at) * SR)
        if s >= n_tot or len(sig) == 0:
            return
        sig = sig[:n_tot - s].astype(np.float32)
        fade_n = min(int(0.015 * SR), len(sig) // 2)
        if fade_n > 0:
            sig[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
            sig[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
        e = s + len(sig)
        buf[0, s:e] += sig * gain * math.sqrt((1.0 - pan) / 2.0) * math.sqrt(2.0)
        buf[1, s:e] += sig * gain * math.sqrt((1.0 + pan) / 2.0) * math.sqrt(2.0)

    if room_tone:
        add(_iir_band(n_tot, 80, 420, 0.05, seed=77), 0.0, gain=0.6)

    for i, c in enumerate(cues_list):
        kind = c["type"]
        at = float(c["t"])
        gain = float(c.get("gain", 1.0))
        dur = float(c.get("dur", 1.0))
        seed = 100 + i
        pan = ((i * 37) % 11 - 5) / 20.0
        if kind == "whoosh":
            nn = int(0.50 * SR); t = np.linspace(0.0, 1.0, nn)
            sig = _iir_band(nn, 350, 2600, (np.sin(np.pi * t) ** 1.4), seed) * 0.75
        elif kind == "pop":
            nn = int(0.16 * SR); t = np.arange(nn) / SR
            sig = np.sin(2 * np.pi * (240 - 90 * t / 0.16) * t) * np.exp(-t / 0.03) * 0.8 + _iir_band(nn, 1200, 4500, np.exp(-t / 0.01), seed) * 0.25
        elif kind == "stamp":
            nn = int(0.38 * SR); t = np.arange(nn) / SR
            sig = np.sin(2 * np.pi * (115 - 55 * t / 0.38) * t) * np.exp(-t / 0.065) * 0.9 + _iir_band(nn, 400, 3200, np.exp(-t / 0.02), seed) * 0.7
        elif kind == "boom":
            nn = int(2.2 * SR); t = np.arange(nn) / SR
            sig = np.sin(2 * np.pi * (68 - 36 * (t / 2.2) ** 0.5) * t) * np.exp(-t / 0.75) + _iir_band(nn, 120, 1600, np.exp(-t / 0.12), seed) * 0.35
        elif kind == "impact":
            nn = int(1.0 * SR); t = np.arange(nn) / SR
            sig = np.sin(2 * np.pi * (86 - 42 * (t / 1.0) ** 0.6) * t) * np.exp(-t / 0.32) * 0.9
        elif kind == "riser":
            nn = int(dur * SR); t = np.arange(nn) / SR
            env = (t / max(0.1, dur)) ** 2.2
            sig = _iir_band(nn, 300, 4000, env, seed) * 0.6 + np.sin(2 * np.pi * np.cumsum(70 + 180 * (t / dur)) / SR) * env * 0.45
        else:
            nn = int(min(max(dur, 0.25), 1.4) * SR); t = np.arange(nn) / SR
            sig = _iir_band(nn, 900, 4800, np.exp(-t / 0.16), seed) * 0.55
        add(sig, at, gain, pan)

    pk = float(np.max(np.abs(buf)))
    if pk > 0:
        buf *= (10 ** (-1.0 / 20.0)) / pk
    pcm = (buf.T.reshape(-1) * 32767.0).astype(np.int16)
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "pipe:0",
        "-c:a", "pcm_s24le", str(out_wav)
    ], input=pcm.tobytes(), check=True)


def render_html_card(html_body: str, width: int, height: int, out_png: pathlib.Path, transparent: bool = True):
    """Render HarfBuzz-shaped Hindi/Devanagari HTML into crisp PNG with isolated headless Edge profile."""
    prof = pathlib.Path(tempfile.mkdtemp(prefix="edge_card_"))
    html_p = prof / "card.html"
    try:
        html_p.write_text(html_body, encoding="utf-8")
        args = [
            MSEDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={prof}",
            f"--window-size={width},{height}", "--force-device-scale-factor=1",
            f"--screenshot={out_png}", "file:///" + str(html_p).replace("\\", "/")
        ]
        if transparent:
            args.insert(5, "--default-background-color=00000000")
        subprocess.run(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    finally:
        shutil.rmtree(prof, ignore_errors=True)


def concat_lossless(inputs: list[pathlib.Path], out_mp4: pathlib.Path):
    """Concatenate MP4 chunks cleanly without UTF-8 BOM bugs."""
    lst = out_mp4.with_suffix(".concat.txt")
    lst.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in inputs), encoding="utf-8")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
        "-c:v", "copy", str(out_mp4)
    ], check=True)


def resolve_hindi_bgm(mood: str = "aura", song_path: str | None = None) -> str:
    """Resolve custom Hindi song override, folder track in hindi_songs/<mood>/, or Raga WAV fallback."""
    if song_path:
        p = pathlib.Path(song_path)
        if p.is_file() and p.stat().st_size > 20_000:
            return str(p.resolve())
    daily_engine = r"<ENGINE_DIR>"
    if daily_engine not in sys.path:
        sys.path.insert(0, daily_engine)
    import bgm_generator
    paths = bgm_generator.ensure_all_bgm()
    canon = bgm_generator.normalize_mood(mood)
    return paths[canon]


def mux_hindi_mood_audio(
    video_in: pathlib.Path,
    vo_wav: pathlib.Path,
    out_mp4: pathlib.Path,
    mood: str = "aura",
    song_path: str | None = None,
    sfx_wav: pathlib.Path | None = None,
    bgm_gain: float = 0.34,
):
    """Mix narration + Hindi mood BGM (+ optional SFX) with 2.4kHz vocal pocket EQ and sidechain ducking."""
    bgm_file = resolve_hindi_bgm(mood, song_path)
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video_in)
    ]).decode().strip())
    fade_out = max(0.5, round(dur - 2.5, 2))
    inputs = ["-i", str(video_in), "-i", str(vo_wav), "-stream_loop", "-1", "-t", str(dur), "-i", bgm_file]
    bgm_filter = (
        f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo,"
        f"equalizer=f=2400:t=q:w=1.1:g=-3.5,volume={bgm_gain}[bgm];"
    )
    if sfx_wav and pathlib.Path(sfx_wav).is_file():
        inputs.extend(["-i", str(sfx_wav)])
        bed_mix = "[bgm][3:a]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=" + str(fade_out) + ":d=2.5[bed];"
    else:
        bed_mix = "[bgm]afade=t=out:st=" + str(fade_out) + ":d=2.5[bed];"

    fc = (
        "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,"
        "highpass=f=70,equalizer=f=3100:t=q:w=1.2:g=1.8,asplit=2[vo_main][vo_sc];"
        + bgm_filter + bed_mix
        + "[bed][vo_sc]sidechaincompress=threshold=0.018:ratio=4.5:attack=25:release=380[duck];"
        + "[vo_main][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=8,aresample=48000[aout]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc,
        "-map", "0:v:0", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_mp4)
    ], check=True)
