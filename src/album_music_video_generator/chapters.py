from __future__ import annotations

from pathlib import Path

from .media import probe_duration_seconds, track_title


def format_timestamp(seconds: int) -> str:
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def build_chapters(audio_files: list[Path]) -> list[str]:
    elapsed = 0
    lines: list[str] = []
    for audio in audio_files:
        lines.append(f"{format_timestamp(elapsed)} {track_title(audio)}")
        elapsed += int(probe_duration_seconds(audio) + 0.5)
    return lines


def write_chapters(audio_files: list[Path], output_path: Path) -> None:
    output_path.write_text("\n".join(build_chapters(audio_files)) + "\n", encoding="utf-8")
