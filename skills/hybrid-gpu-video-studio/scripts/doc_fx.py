"""Editorial & Documentary Visual FX generators inspired by top-performing Hindi documentaries.

Provides zero-Devanagari-breakage (Edge HarfBuzz) overlays, 16mm rounded film mattes,
beveled stat popups, torn-paper lower-thirds, past-to-present morph dissolves, 2.5D parallax
compositing, and video-inside-text chapter title cards, encoded on Radeon h264_amf when available.
"""
import html
import os
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import fast_cinematic_lib as fcl


def generate_film_matte(
    out_png: pathlib.Path,
    width: int = 1920,
    height: int = 1080,
    inset_x: int = 22,
    inset_y: int = 18,
    radius: int = 44,
    edge_softness: int = 6,
) -> pathlib.Path:
    """Create a sleek black 16mm rounded-corner film border + subtle corner vignette overlay (RGBA PNG)."""
    out_png = pathlib.Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    # Alpha mask: 255 outside rounded aperture, 0 inside clear viewing window
    mask = Image.new("L", (width, height), 255)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle(
        [inset_x, inset_y, width - 1 - inset_x, height - 1 - inset_y],
        radius=radius,
        fill=0,
    )
    if edge_softness > 0:
        mask = mask.filter(ImageFilter.GaussianBlur(radius=edge_softness))

    frame = Image.new("RGBA", (width, height), (4, 4, 8, 255))
    frame.putalpha(mask)
    frame.save(str(out_png), "PNG")
    return out_png


def render_editorial_badge(
    title_text: str,
    subtitle_text: str = "",
    out_png: pathlib.Path = pathlib.Path("badge.png"),
    width: int = 1920,
    height: int = 1080,
    position: str = "lower_center",
    citation: str = "",
) -> pathlib.Path:
    """Render clean documentary callout card (e.g. 'वर्ष 1638', 'Raised 2 Gaz = 6 ft') & optional source pill."""
    out_png = pathlib.Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    pos_css = {
        "lower_center": "left:50%;bottom:84px;transform:translateX(-50%);text-align:center;",
        "lower_left": "left:72px;bottom:110px;text-align:left;",
        "upper_left": "left:72px;top:64px;text-align:left;",
        "upper_right": "right:72px;top:64px;text-align:right;",
    }.get(position, "left:50%;bottom:84px;transform:translateX(-50%);text-align:center;")

    cite_html = (
        f'<div class="cite">📖 {html.escape(citation)}</div>' if citation else ""
    )
    sub_html = (
        f'<div class="sub">{html.escape(subtitle_text)}</div>' if subtitle_text else ""
    )
    body = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;width:{width}px;height:{height}px;background:transparent!important;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif;}}
.badge{{position:absolute;{pos_css}padding:16px 34px;border-radius:12px;
background:linear-gradient(135deg,rgba(14,12,18,0.88),rgba(28,22,14,0.86));
border:1.5px solid rgba(255,213,79,0.72);box-shadow:0 12px 34px rgba(0,0,0,0.68);}}
.title{{font-size:44px;font-weight:800;color:#FFF7E2;letter-spacing:0.6px;line-height:1.15;text-shadow:0 2px 10px rgba(0,0,0,0.85);}}
.sub{{margin-top:6px;font-size:28px;font-weight:700;color:#FFD54F;}}
.cite{{position:absolute;left:56px;bottom:34px;padding:7px 18px;border-radius:8px;
background:rgba(12,12,18,0.82);border:1px solid rgba(255,255,255,0.22);
color:#E5E7EB;font-size:21px;font-weight:600;}}
</style></head><body>
<div class="badge"><div class="title">{html.escape(title_text)}</div>{sub_html}</div>
{cite_html}
</body></html>"""
    fcl.render_html_card(body, width, height, out_png, transparent=True)
    return out_png


def render_paper_tear_lower_third(
    title_text: str,
    subtitle_text: str = "",
    out_png: pathlib.Path = pathlib.Path("lower_third.png"),
    width: int = 1920,
    height: int = 1080,
) -> pathlib.Path:
    """Render ragged parchment/paper-tear lower-third name/era banner cleanly with Hindi Devanagari support."""
    out_png = pathlib.Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    sub_html = f'<div class="sub">{html.escape(subtitle_text)}</div>' if subtitle_text else ""
    body = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;width:{width}px;height:{height}px;background:transparent!important;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif;}}
.tear-wrap{{position:absolute;left:50%;bottom:54px;transform:translateX(-50%);min-width:520px;max-width:1320px;padding:22px 62px;
background:linear-gradient(180deg,#f5efe0 0%,#e7dbc0 100%);
clip-path:polygon(0% 8%,4% 2%,9% 9%,15% 1%,21% 7%,28% 2%,35% 8%,42% 1%,50% 6%,58% 2%,66% 8%,74% 1%,82% 7%,90% 2%,96% 8%,100% 4%,99% 92%,95% 98%,88% 91%,80% 97%,72% 91%,63% 98%,54% 92%,46% 98%,37% 91%,29% 97%,20% 91%,12% 98%,5% 92%,1% 96%);
box-shadow:0 12px 30px rgba(0,0,0,0.75);text-align:center;}}
.title{{font-size:48px;font-weight:900;color:#1b1510;letter-spacing:0.5px;}}
.sub{{margin-top:4px;font-size:25px;font-weight:700;color:#7a2e16;}}
</style></head><body>
<div class="tear-wrap"><div class="title">{html.escape(title_text)}</div>{sub_html}</div>
</body></html>"""
    fcl.render_html_card(body, width, height, out_png, transparent=True)
    return out_png


def render_stat_popup(
    big_value: str,
    label_text: str = "",
    out_png: pathlib.Path = pathlib.Path("stat_popup.png"),
    width: int = 1920,
    height: int = 1080,
    accent: str = "gold",
) -> pathlib.Path:
    """Render bold extruded 3D stat overlay (e.g. '9 लाख+', '5000 साल पहले', '40 फीट नींव')."""
    out_png = pathlib.Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fg = "#FFD54F" if accent == "gold" else ("#FF3B30" if accent == "red" else "#38BDF8")
    stroke = "#3d2200" if accent == "gold" else ("#3d0604" if accent == "red" else "#082f49")
    lbl_html = f'<div class="lbl">{html.escape(label_text)}</div>' if label_text else ""
    body = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;width:{width}px;height:{height}px;background:transparent!important;overflow:hidden;font-family:'Nirmala UI','Segoe UI',sans-serif;}}
.wrap{{position:absolute;top:14%;left:50%;transform:translateX(-50%);text-align:center;width:88%;}}
.num{{font-size:138px;font-weight:900;line-height:1.05;color:{fg};
-webkit-text-stroke:4px {stroke};
text-shadow:0 6px 0 {stroke},0 14px 32px rgba(0,0,0,0.88);}}
.lbl{{margin-top:10px;font-size:44px;font-weight:800;color:#FFFFFF;
text-shadow:0 3px 14px rgba(0,0,0,0.95);letter-spacing:1px;}}
</style></head><body>
<div class="wrap"><div class="num">{html.escape(big_value)}</div>{lbl_html}</div>
</body></html>"""
    fcl.render_html_card(body, width, height, out_png, transparent=True)
    return out_png


def build_video_title_card(
    title_text: str,
    fill_media: pathlib.Path,
    out_mp4: pathlib.Path,
    width: int = 1920,
    height: int = 1080,
    dur: float = 3.8,
    fps: int = 30,
) -> pathlib.Path:
    """Track-matte bold chapter title on black card showing moving video/waves inside the letters (Dwarka style)."""
    out_mp4 = pathlib.Path(out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="title_card_") as td:
        mask_png = pathlib.Path(td) / "title_mask.png"
        # White box background with black SVG mask punched inside text -> alphamerge or dark plate overlay:
        # Simpler & sharper: black full-screen PNG with transparent cutout inside the letters rendered by Edge!
        fs = 210 if len(title_text) <= 9 else (160 if len(title_text) <= 14 else 118)
        body = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;width:{width}px;height:{height}px;background:transparent!important;overflow:hidden;}}
</style></head><body>
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <mask id="cut">
      <rect width="100%" height="100%" fill="white"/>
      <text x="50%" y="54%" dominant-baseline="middle" text-anchor="middle"
        font-family="Nirmala UI, Impact, sans-serif" font-weight="900" font-size="{fs}"
        letter-spacing="10" fill="black">{html.escape(title_text)}</text>
    </mask>
  </defs>
  <rect width="100%" height="100%" fill="#04050a" mask="url(#cut)"/>
</svg></body></html>"""
        fcl.render_html_card(body, width, height, mask_png, transparent=True)

        media = pathlib.Path(fill_media)
        is_vid = media.suffix.lower() in (".mp4", ".mov", ".webm", ".mkv")
        in_args = ["-stream_loop", "-1", "-t", str(dur), "-i", str(media)] if is_vid else ["-loop", "1", "-t", str(dur), "-i", str(media)]
        fc = (
            f"[0:v]scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},"
            f"setsar=1,eq=contrast=1.22:saturation=1.25:brightness=0.04,fps={fps}[bg];"
            f"[1:v]format=rgba[matte];"
            f"[bg][matte]overlay=0:0:shortest=1,fade=t=in:st=0:d=0.45,fade=t=out:st={max(0.2,dur-0.55):.2f}:d=0.55[v]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", *in_args, "-loop", "1", "-t", str(dur), "-i", str(mask_png),
            "-filter_complex", fc, "-map", "[v]",
            *fcl.gpu_or_cpu_vcodec(qp=17), "-r", str(fps), "-an", str(out_mp4)
        ], check=True)
    return out_mp4


def build_morph_dissolve_clip(
    img_past: pathlib.Path,
    img_present: pathlib.Path,
    out_mp4: pathlib.Path,
    width: int = 1920,
    height: int = 1080,
    hold_past: float = 2.0,
    dissolve_dur: float = 2.2,
    hold_present: float = 2.0,
    fps: int = 30,
) -> pathlib.Path:
    """Create historical-to-modern aligned slow dissolve (Red Fort past palaces fading into bare lawns)."""
    out_mp4 = pathlib.Path(out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    d1 = round(hold_past + dissolve_dur, 3)
    d2 = round(dissolve_dur + hold_present, 3)
    off = round(hold_past, 3)
    tot = round(d1 + hold_present, 3)
    fc = (
        f"[0:v]scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1,fps={fps},setpts=PTS-STARTPTS[v0];"
        f"[1:v]scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},setsar=1,fps={fps},setpts=PTS-STARTPTS[v1];"
        f"[v0][v1]xfade=transition=dissolve:duration={dissolve_dur}:offset={off},"
        f"scale=iw*1.12:-2,crop=w={width}:h={height}:x='(iw-{width})/2':y='(ih-{height})/2',setsar=1,format=yuv420p[v]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-t", str(d1), "-i", str(img_past),
        "-loop", "1", "-t", str(d2), "-i", str(img_present),
        "-filter_complex", fc, "-map", "[v]", "-t", str(tot),
        *fcl.gpu_or_cpu_vcodec(qp=17), "-r", str(fps), "-an", str(out_mp4)
    ], check=True)
    return out_mp4


def build_parallax_25d_clip(
    bg_img: pathlib.Path,
    fg_png: pathlib.Path,
    out_mp4: pathlib.Path,
    width: int = 1920,
    height: int = 1080,
    dur: float = 5.0,
    fps: int = 30,
) -> pathlib.Path:
    """Composite background + cutout foreground PNG at separate motion speeds for 2.5D depth (Dwarka domes style)."""
    out_mp4 = pathlib.Path(out_mp4)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    n_fr = max(2, int(round(dur * fps)))
    bg_w = int(width * 1.12)
    bg_h = int(height * 1.12)
    fg_w = int(width * 1.24)
    fg_h = int(height * 1.24)
    fc = (
        f"[0:v]scale={bg_w}:{bg_h}:force_original_aspect_ratio=increase,crop={bg_w}:{bg_h},setsar=1,"
        f"zoompan=z='1.0+0.06*(on/{n_fr})':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n_fr}:s={width}x{height}:fps={fps}[bg];"
        f"[1:v]scale={fg_w}:{fg_h}:force_original_aspect_ratio=increase,crop={fg_w}:{fg_h},format=rgba,"
        f"crop=w={width}:h={height}:x='max(0,min(iw-{width},round((iw-{width})*0.5*(1-t/{dur}))))':y='ih-{height}'[fg];"
        f"[bg][fg]overlay=0:0:shortest=1,format=yuv420p[v]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-t", str(dur), "-i", str(bg_img),
        "-loop", "1", "-t", str(dur), "-i", str(fg_png),
        "-filter_complex", fc, "-map", "[v]", "-t", str(dur),
        *fcl.gpu_or_cpu_vcodec(qp=17), "-r", str(fps), "-an", str(out_mp4)
    ], check=True)
    return out_mp4
