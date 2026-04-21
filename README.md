# Album Music Video Generator

Turn albums downloaded by OrpheusDL into full-album lyric videos with chapters.

This project is a workflow layer. It does not vendor OrpheusDL or the KKBOX module.

## What It Does

- Uses OrpheusDL downloads as the source.
- Renders one MP4 per track using the album cover and audio.
- Converts `.lrc` lyrics to `.srt` when lyrics exist.
- Concatenates track videos into `album_lyrics_video.mp4`.
- Writes `chapters.txt` with YouTube-friendly timestamps.

## Credits

This workflow depends on:

- [OrpheusDL](https://github.com/OrfiTeam/OrpheusDL) as the music archival engine.
- [orpheusdl-kkbox](https://github.com/uhwot/orpheusdl-kkbox) as the KKBOX module.

This repository contains only the rendering and workflow tooling layered on top.

## Requirements

- Python 3.9+
- FFmpeg and FFprobe
- Git
- OrpheusDL
- The OrpheusDL KKBOX module, if you use KKBOX downloads

On macOS:

```bash
brew install ffmpeg
```

## Install

From this repo:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e .
```

Install OrpheusDL and the KKBOX module into this repo:

```bash
scripts/setup_orpheus.sh
```

Or print the local setup commands without running them:

```bash
album-video setup-commands
```

The default local OrpheusDL location is:

```text
./OrpheusDL
```

## OrpheusDL Setup

The setup script runs:

```bash
git clone https://github.com/OrfiTeam/OrpheusDL.git ./OrpheusDL
git clone https://github.com/uhwot/orpheusdl-kkbox.git ./OrpheusDL/modules/kkbox
cd ./OrpheusDL
python3 -m pip install -r requirements.txt
python3 orpheus.py settings refresh
```

Then edit:

```text
./OrpheusDL/config/settings.json
```

Do not commit that file. It can contain private account credentials.

## Usage

Download through OrpheusDL:

```bash
album-video download "https://play.kkbox.com/album/YOUR_ALBUM_ID"
```

Render one album:

```bash
album-video render "Album Folder Name"
```

Render every album under `OrpheusDL/downloads`:

```bash
album-video render-all
```

Use a different OrpheusDL checkout:

```bash
album-video --orpheus-dir /path/to/OrpheusDL render "Album Folder Name"
```

Use a specific font:

```bash
album-video render "Album Folder Name" --font ./assets/fonts/LXGWWenKai-Regular.ttf --font-name "LXGW WenKai"
```

## Output

By default renders are written to:

```text
~/Downloads/tools/album-music-video-generator/renders/<album>/
```

Each album output contains:

```text
album_lyrics_video.mp4
chapters.txt
list.txt
videos/
```

## Publishing Notes

Recommended public repo contents:

- Keep this workflow code.
- Credit upstream OrpheusDL and the KKBOX module.
- Do not commit `OrpheusDL/`.
- Do not commit `config/settings.json`.
- Do not commit downloaded audio, lyrics, videos, or generated renders.

The included `.gitignore` is written for that setup.
