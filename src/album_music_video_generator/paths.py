from __future__ import annotations

from pathlib import Path


DEFAULT_ORPHEUS_DIR = Path.home() / "Downloads" / "music" / "OrpheusDL"
DEFAULT_OUTPUT_DIR = Path.home() / "Downloads" / "tools" / "album-music-video-generator" / "renders"
DEFAULT_FONT = Path.home() / "Downloads" / "music" / "fonts" / "LXGWWenKai-Regular.ttf"


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def album_source_dir(orpheus_dir: Path, album: str) -> Path:
    return orpheus_dir / "downloads" / album
