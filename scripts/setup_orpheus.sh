#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${1:-$PROJECT_DIR/OrpheusDL}"

if [ -e "$TARGET_DIR" ]; then
  echo "Target already exists: $TARGET_DIR"
  echo "Remove it or pass a different target path."
  exit 1
fi

git clone https://github.com/OrfiTeam/OrpheusDL.git "$TARGET_DIR"
git clone https://github.com/uhwot/orpheusdl-kkbox.git "$TARGET_DIR/modules/kkbox"

cd "$TARGET_DIR"
python3 -m pip install -r requirements.txt
python3 orpheus.py settings refresh

echo
echo "Edit config/settings.json with your module settings."
