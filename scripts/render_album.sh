#!/usr/bin/env bash
set -euo pipefail

ALBUM="${1:?Usage: scripts/render_album.sh ALBUM_NAME}"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

PYTHONPATH="$PROJECT_DIR/src" python3 -m album_music_video_generator render "$ALBUM"
