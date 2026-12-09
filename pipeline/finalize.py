"""Check the finished MP4.  python pipeline/finalize.py <episode_dir>
Writes build/video_qc.json; exits non-zero if any check fails (do not post).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()


def main(ep):
    ep = Path(ep)
    out = ep / "video.mp4"
    info = subprocess.run([FF, "-hide_banner", "-i", str(out)], capture_output=True, text=True).stderr
    v = re.search(r"Video: (\w+).*?, (\d+)x(\d+).*?, ([\d.]+) fps", info)
    a = re.search(r"Audio: (\w+)", info)
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
    dur = int(d.group(1)) * 3600 + int(d.group(2)) * 60 + float(d.group(3)) if d else 0.0
    size_mb = out.stat().st_size / 1e6
    long_form = json.loads((ep / "spec.json").read_text()).get("format") == "long"
    checks = {
        "h264": bool(v and v.group(1) == "h264"),
        "30fps": bool(v and abs(float(v.group(4)) - 30) < 0.01),
        "aac": bool(a and a.group(1) == "aac"),
        "under_100mb": size_mb < 100,
    }
    if long_form:   # Wednesday long-form: 16:9, 3-6 minutes
        checks["1920x1080"] = bool(v and (v.group(2), v.group(3)) == ("1920", "1080"))
        checks["duration_180_360"] = 180 <= dur <= 360
    else:
        checks["1080x1920"] = bool(v and (v.group(2), v.group(3)) == ("1080", "1920"))
        checks["duration_61_75"] = 61 <= dur <= 75
    res = {"ok": all(checks.values()), "checks": checks, "duration": round(dur, 2), "size_mb": round(size_mb, 1)}
    (ep / "build" / "video_qc.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
    if not res["ok"]:
        raise SystemExit("VIDEO QC FAILED - do not post")


if __name__ == "__main__":
    main(sys.argv[1])
