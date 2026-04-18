from __future__ import annotations

from pathlib import Path

from .chapters import write_chapters
from .ffmpeg import concat_videos, require_ffmpeg, run_ffmpeg
from .media import find_audio_files, find_cover, track_title


def escape_drawtext(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace("'", "\\'")
        .replace("%", "\\%")
        .replace("[", "\\[")
        .replace("]", "\\]")
    )


def render_track(
    audio_path: Path,
    cover_path: Path,
    output_path: Path,
    font_path: Path | None,
    font_name: str,
    subtitle_fonts_dir: Path | None,
    width: int,
    height: int,
) -> None:
    srt_path = output_path.with_suffix(".srt")
    lrc_path = audio_path.with_suffix(".lrc")

    filter_bg = (
        f"[0:v]scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},boxblur=40:1[bg];"
        "[0:v]scale=520:520[cover];"
        "[bg][cover]overlay=(W-w)/2:(H-h)/2-120[base]"
    )

    title = escape_drawtext(track_title(audio_path))
    font_clause = f":fontfile='{font_path}'" if font_path and font_path.exists() else ""
    title_filter = (
        f"[base]drawtext=text='{title}'{font_clause}:fontsize=60:"
        "fontcolor=#f2f0e6:x=(w-text_w)/2:y=80"
    )

    filter_complex = f"{filter_bg};{title_filter}"
    if lrc_path.exists() and lrc_path.stat().st_size > 0:
        run_ffmpeg(["-i", str(lrc_path), str(srt_path)])
        fonts_dir_clause = f":fontsdir='{subtitle_fonts_dir}'" if subtitle_fonts_dir else ""
        subtitle_filter = (
            f"subtitles=filename='{srt_path}'{fonts_dir_clause}:"
            "force_style='"
            f"Fontname={font_name},Fontsize=22,PrimaryColour=&HE6F0FF&,"
            "Outline=0,Shadow=0,BorderStyle=1,Alignment=2,MarginV=50,Spacing=0.5'"
        )
        filter_complex = f"{filter_complex},{subtitle_filter}"

    run_ffmpeg(
        [
            "-loop",
            "1",
            "-i",
            str(cover_path),
            "-i",
            str(audio_path),
            "-filter_complex",
            filter_complex,
            "-shortest",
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


def render_album(
    album_dir: Path,
    output_dir: Path,
    font_path: Path | None,
    font_name: str,
    subtitle_fonts_dir: Path | None,
    width: int = 1920,
    height: int = 1080,
) -> Path:
    require_ffmpeg()
    if not album_dir.exists():
        raise FileNotFoundError(f"Album source directory does not exist: {album_dir}")

    audio_files = find_audio_files(album_dir)
    if not audio_files:
        raise FileNotFoundError(f"No audio files found in {album_dir}")

    cover_path = find_cover(album_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    video_dir = output_dir / "videos"
    video_dir.mkdir(parents=True, exist_ok=True)

    rendered_videos: list[Path] = []
    for audio in audio_files:
        track_video = video_dir / f"{audio.stem}.mp4"
        print(f"Rendering {audio.name}")
        render_track(
            audio_path=audio,
            cover_path=cover_path,
            output_path=track_video,
            font_path=font_path,
            font_name=font_name,
            subtitle_fonts_dir=subtitle_fonts_dir,
            width=width,
            height=height,
        )
        rendered_videos.append(track_video)

    concat_videos(rendered_videos, output_dir / "list.txt", output_dir / "album_lyrics_video.mp4")
    write_chapters(audio_files, output_dir / "chapters.txt")
    return output_dir / "album_lyrics_video.mp4"
