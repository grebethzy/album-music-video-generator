from __future__ import annotations

import argparse
from pathlib import Path

from .orpheus import print_setup_commands, run_orpheus
from .paths import DEFAULT_FONT, DEFAULT_ORPHEUS_DIR, DEFAULT_OUTPUT_DIR, album_source_dir
from .render import render_album


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="album-video",
        description="Download albums with OrpheusDL and render full-album lyric videos.",
    )
    parser.add_argument(
        "--orpheus-dir",
        type=Path,
        default=DEFAULT_ORPHEUS_DIR,
        help=f"Path to OrpheusDL checkout. Default: {DEFAULT_ORPHEUS_DIR}",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    setup = subparsers.add_parser("setup-commands", help="Print commands to install OrpheusDL and the KKBOX module.")
    setup.add_argument("--target-dir", type=Path, default=DEFAULT_ORPHEUS_DIR)

    download = subparsers.add_parser("download", help="Pass a URL or OrpheusDL arguments to OrpheusDL.")
    download.add_argument("orpheus_args", nargs="+")

    render = subparsers.add_parser("render", help="Render one album from OrpheusDL downloads.")
    render.add_argument("album", help="Album folder name under OrpheusDL/downloads.")
    render.add_argument("--output-dir", type=Path, default=None)
    render.add_argument("--font", type=Path, default=DEFAULT_FONT)
    render.add_argument("--font-name", default="HanziPen SC")
    render.add_argument("--subtitle-fonts-dir", type=Path, default=Path.home() / "Library" / "Fonts")
    render.add_argument("--width", type=int, default=1920)
    render.add_argument("--height", type=int, default=1080)

    render_all = subparsers.add_parser("render-all", help="Render every album folder under OrpheusDL/downloads.")
    render_all.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    render_all.add_argument("--font", type=Path, default=DEFAULT_FONT)
    render_all.add_argument("--font-name", default="HanziPen SC")
    render_all.add_argument("--subtitle-fonts-dir", type=Path, default=Path.home() / "Library" / "Fonts")
    render_all.add_argument("--width", type=int, default=1920)
    render_all.add_argument("--height", type=int, default=1080)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "setup-commands":
        print_setup_commands(args.target_dir)
        return 0

    if args.command == "download":
        run_orpheus(args.orpheus_dir, args.orpheus_args)
        return 0

    if args.command == "render":
        album_dir = album_source_dir(args.orpheus_dir, args.album)
        output_dir = args.output_dir or DEFAULT_OUTPUT_DIR / args.album
        output = render_album(
            album_dir=album_dir,
            output_dir=output_dir,
            font_path=args.font,
            font_name=args.font_name,
            subtitle_fonts_dir=args.subtitle_fonts_dir,
            width=args.width,
            height=args.height,
        )
        print(f"Created {output}")
        return 0

    if args.command == "render-all":
        downloads_dir = args.orpheus_dir / "downloads"
        if not downloads_dir.exists():
            parser.error(f"Downloads directory not found: {downloads_dir}")
        for album_dir in sorted(path for path in downloads_dir.iterdir() if path.is_dir()):
            output = render_album(
                album_dir=album_dir,
                output_dir=args.output_dir / album_dir.name,
                font_path=args.font,
                font_name=args.font_name,
                subtitle_fonts_dir=args.subtitle_fonts_dir,
                width=args.width,
                height=args.height,
            )
            print(f"Created {output}")
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
