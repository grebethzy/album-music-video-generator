from __future__ import annotations

import subprocess
from pathlib import Path


AUDIO_EXTENSIONS = (".flac", ".wav", ".mp3", ".m4a", ".aac", ".ogg")


def natural_key(path: Path) -> list[object]:
    import re

    parts = re.split(r"(\d+)", path.stem)
    return [int(part) if part.isdigit() else part.casefold() for part in parts]


def find_audio_files(album_dir: Path) -> list[Path]:
    files = [path for path in album_dir.iterdir() if path.suffix.lower() in AUDIO_EXTENSIONS]
    return sorted(files, key=natural_key)


def find_cover(album_dir: Path) -> Path:
    candidates = [
        "cover.png",
        "cover.jpg",
        "cover.jpeg",
        "folder.png",
        "folder.jpg",
        "folder.jpeg",
    ]
    for name in candidates:
        path = album_dir / name
        if path.exists():
            return path
    raise FileNotFoundError(f"No cover image found in {album_dir}")


def probe_duration_seconds(path: Path) -> float:
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    return float(result.stdout.strip())


def track_title(audio_path: Path) -> str:
    import re

    return re.sub(r"^\d+\.\s*", "", audio_path.stem)
