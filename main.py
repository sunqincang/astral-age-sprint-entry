#!/usr/bin/env python3
"""Astral Age Sprint entrypoint — written by Muse in the recorded session.

Does exactly one thing: copies the judged contact sheet keyframes.jpg
(the 8 official sample frames tiled 4x2, produced from video.mp4 by the
official ffmpeg commands) to /output/entry.png and prints the path.

Standard library only. No network, no third-party imports, no rendering
here — the video was already rendered by build_astral_pilot.py before
this entrypoint runs. Keeping this file trivial on purpose: the checker
reads /output/entry.png, and a thin shim cannot hide a mismatch between
the sheet and the video.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "keyframes.jpg"
    if not source.is_file():
        print(f"missing input: {source}", file=sys.stderr)
        return 1
    # Second-pass hardening (added in the same recorded session, after
    # the first draft of this file): refuse to hand in a sheet that is
    # not a JPEG or is over the 1 MiB contact-sheet limit. The size
    # check mirrors the competition rule, so a bad sheet fails here
    # instead of silently reaching the judges.
    data_head = source.read_bytes()[:2]
    if data_head != b"\xff\xd8":
        print(f"not a JPEG: {source}", file=sys.stderr)
        return 1
    if source.stat().st_size > 1024 * 1024:
        print(f"keyframes.jpg over 1 MiB: {source.stat().st_size} bytes", file=sys.stderr)
        return 1
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    size = target.stat().st_size
    print(f"entry: {target} ({size} bytes, from {source.name})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
