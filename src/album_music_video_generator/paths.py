from __future__ import annotations

from pathlib import Path


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


DEFAULT_ORPHEUS_DIR = project_root() / "OrpheusDL"
DEFAULT_OUTPUT_DIR = project_root() / "renders"
DEFAULT_FONT = project_root() / "assets" / "fonts" / "LXGWWenKai-Regular.ttf"


def album_source_dir(orpheus_dir: Path, album: str) -> Path:
    return orpheus_dir / "downloads" / album
