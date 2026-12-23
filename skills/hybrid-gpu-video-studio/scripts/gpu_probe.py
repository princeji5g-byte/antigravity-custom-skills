"""Pre-flight check for 6C/12T laptop CPU + 7.68 GB RAM + AMD Radeon h264_amf GPU video readiness."""
import json
import os
import shutil
import subprocess


def free_ram_gb() -> float:
    try:
        out = subprocess.check_output(
            ["powershell", "-NoProfile", "-Command",
             "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory"],
            text=True
        ).strip()
        return round(int(out) / (1024 * 1024), 2)
    except Exception:
        return 0.0


def has_h264_amf() -> bool:
    r = subprocess.run([
        "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=640x360:d=0.1",
        "-pix_fmt", "yuv420p", "-c:v", "h264_amf", "-usage", "transcoding", "-quality", "quality", "-f", "null", "-"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0


def main():
    ram_free = free_ram_gb()
    cores = os.cpu_count() or 6
    amf = has_h264_amf()
    edge = os.path.exists(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    ff = shutil.which("ffmpeg") is not None
    skia_ok = False
    scipy_ok = False
    try:
        import skia  # noqa: F401
        skia_ok = True
    except ImportError:
        pass
    try:
        import scipy.signal  # noqa: F401
        scipy_ok = True
    except ImportError:
        pass

    safe_skia_workers = 4 if ram_free >= 1.6 else (3 if ram_free >= 1.1 else 2)
    safe_ffmpeg_workers = min(6, cores)

    report = {
        "logical_processors": cores,
        "free_ram_gb": ram_free,
        "h264_amf_gpu": amf,
        "ffmpeg_ready": ff,
        "msedge_ready": edge,
        "skia_ready": skia_ok,
        "scipy_ready": scipy_ok,
        "recommended_skia_workers": safe_skia_workers,
        "recommended_ffmpeg_workers": safe_ffmpeg_workers,
        "preferred_vcodec": "h264_amf" if amf else "libx264",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
