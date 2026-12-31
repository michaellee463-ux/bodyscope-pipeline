"""Check the finished BodyScope file, long-form or Short (the size and length come from the episode).  python3 pipeline/web3d/qc.py <episode_dir>"""
import json
import subprocess
import sys
from pathlib import Path


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout.strip()


def main(ep):
    ep = Path(ep)
    v = ep / "video.mp4"
    spec = json.loads((ep / "spec.json").read_text())
    tl = json.loads((ep / "build" / "timeline.json").read_text())
    j = json.loads(sh("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(v)))
    vs = [s for s in j["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in j["streams"] if s["codec_type"] == "audio"][0]
    dur = float(j["format"]["duration"])
    frames = int(sh("ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                    "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(v)).strip(","))
    size_mb = round(int(j["format"]["size"]) / 1e6, 1)
    lufs = tp = None
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-filter_complex",
                        "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    for ln in r.splitlines():
        s = ln.strip()
        if s.startswith("I:") and "LUFS" in s:
            lufs = float(s.split()[1])
        if s.startswith("Peak:") and "dBFS" in s:
            tp = float(s.split()[1])
    r2 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(v), "-vf",
                         "blackdetect=d=0.4:pix_th=0.06", "-f", "null", "-"], capture_output=True, text=True).stderr
    nblack = r2.count("black_start")
    W, H, short = tl.get("w", 1920), tl.get("h", 1080), tl.get("kind") == "short"
    lo, hi = (61, 75) if short else (180, 360)
    checks = {
        f"h264 {W}x{H} 30 fps yuv420p": vs["codec_name"] == "h264" and vs["width"] == W and vs["height"] == H
        and vs["pix_fmt"] == "yuv420p" and vs["r_frame_rate"] == "30/1",
        "aac 48 kHz": a["codec_name"] == "aac" and int(a["sample_rate"]) == 48000,
        "every frame": frames == round(tl["total"] * 30),
        f"{lo} to {hi} seconds": lo <= dur <= hi,
        "picture and sound end together": abs(float(vs.get("duration", dur)) - float(a.get("duration", dur))) < 0.2,
        "under 100 MB": size_mb < 100,
        "loudness -16 +-1": lufs is not None and abs(lufs + 16) <= 1,
        "true peak under -1": tp is not None and tp <= -1,
        "no black": nblack == 0,
    }
    out = {"ok": all(checks.values()), "checks": checks, "duration": round(dur, 2), "frames": frames,
           "size_mb": size_mb, "lufs": lufs, "true_peak": tp, "slug": spec["slug"]}
    (ep / "build" / "video_qc.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
    sys.exit(0 if out["ok"] else 1)


if __name__ == "__main__":
    main(sys.argv[1])
