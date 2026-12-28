#!/usr/bin/env python3
"""Select local video frames to inspect for public location clues. Print their times as JSON."""
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def inspect(path, interval, sensitivity):
    exe = shutil.which("ffmpeg")
    if not exe:
        raise ValueError("FFmpeg is needed for automatic frame selection.")
    path = Path(path).resolve()
    if not path.is_file() or path.suffix.lower() not in {".mp4", ".webm", ".mkv", ".mov", ".m4v"}:
        raise ValueError("Supply one regular local MP4, MOV, M4V, MKV or WebM video.")
    # Pass a single local file. Disable network protocols, playlists and nested manifests.
    vf = f"scale=160:-2:flags=fast_bilinear,select='gte(scene,0)',metadata=mode=print:key=lavfi.scene_score"
    cmd = [exe, "-hide_banner", "-nostdin", "-nostats", "-v", "info", "-xerror",
           "-filter_threads", "1", "-protocol_whitelist", "file",
           "-format_whitelist", "mov,matroska,webm", "-threads", "2", "-i", str(path),
           "-map", "0:v:0", "-an", "-sn", "-dn", "-vf", vf, "-fps_mode", "passthrough",
           "-f", "null", "-"]
    with tempfile.TemporaryFile() as log:
        result = subprocess.run(cmd, stdin=subprocess.DEVNULL, stderr=log,
                                stdout=subprocess.DEVNULL, timeout=240)
        if result.returncode:
            raise ValueError("Video decode failed. Check the container, stream and FFmpeg build.")
        log.seek(0)
        times, scores = [], []
        for line in log:
            m = re.search(rb'frame:\s*\d+.*?pts_time:\s*([-+0-9.eE]+)', line)
            if m:
                times.append(float(m[1]))
            m = re.search(rb'lavfi\.scene_score=([-+0-9.eE]+)', line)
            if m:
                scores.append(float(m[1]))
    if len(times) < 2 or len(times) != len(scores) or any(b < a for a, b in zip(times,times[1:])):
        raise ValueError("Insufficient usable timestamps or scores. Inspect with a local player.")
    times = [t-times[0] for t in times]
    marks = {0, len(times)-1}
    changes = []
    target = 0.0
    for n,(time,score) in enumerate(zip(times,scores)):
        if time >= target:
            marks.add(n)
            target = (math.floor(time/interval)+1)*interval
        if score >= sensitivity:
            # Include both sides, with a small margin to catch inserted overlays.
            marks.update((max(n-1,0),n,min(n+2,len(times)-1)))
            changes.append({"frame":n,"at_s":round(time,5),"score":score})
    return {"frames":len(times), "last_frame_s":round(times[-1],5),
            "largest_step_s":round(max(t-s for s,t in zip(times,times[1:])),5),
            "interval_s":interval, "threshold":sensitivity,
            "review_times_s":[round(times[n],5) for n in sorted(marks)],
            "possible_changes":changes,
            "limit":"Open the source at these relative times to inspect visible location clues."}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--interval", type=float, default=.5, help="Seconds between regular samples")
    parser.add_argument("--threshold", type=float, default=.20, help="FFmpeg scene score to flag")
    args=parser.parse_args()
    if not (.01 <= args.interval <= 60 and 0 < args.threshold <= 1):
        parser.error("Use an interval from 0.01 to 60 and a threshold above zero and at most 1.")
    try:
        print(json.dumps(inspect(args.file,args.interval,args.threshold),indent=2,allow_nan=False))
    except (OSError,ValueError,subprocess.TimeoutExpired) as exc:
        print(str(exc) if isinstance(exc,ValueError) else "Video check failed or timed out.",file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
