from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def require_ffmpeg() -> None:
    missing = [name for name in ("ffmpeg", "ffprobe") if not shutil.which(name)]
    if missing:
        raise RuntimeError(f"Missing required command(s): {', '.join(missing)}")


def run_ffmpeg(args: list[str]) -> None:
    subprocess.run(["ffmpeg", "-nostdin", "-y", *args], check=True)


def concat_videos(video_files: list[Path], list_path: Path, output_path: Path) -> None:
    list_path.write_text(
        "".join(f"file '{path.resolve().as_posix()}'\n" for path in video_files),
        encoding="utf-8",
    )
    run_ffmpeg(
        [
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_path),
            "-fflags",
            "+genpts",
            "-vsync",
            "vfr",
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            "-b:a",
            "320k",
            "-pix_fmt",
            "yuv420p",
            str(output_path),
        ]
    )
