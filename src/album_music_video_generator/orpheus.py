from __future__ import annotations

import subprocess
from pathlib import Path


ORPHEUS_URL = "https://github.com/OrfiTeam/OrpheusDL.git"
KKBOX_URL = "https://github.com/uhwot/orpheusdl-kkbox.git"


def run_orpheus(orpheus_dir: Path, args: list[str]) -> None:
    if not (orpheus_dir / "orpheus.py").exists():
        raise FileNotFoundError(f"orpheus.py not found in {orpheus_dir}")
    subprocess.run(["python3", "orpheus.py", *args], cwd=orpheus_dir, check=True)


def print_setup_commands(target_dir: Path) -> None:
    print(
        "\n".join(
            [
                f"git clone {ORPHEUS_URL} {target_dir}",
                f"git clone {KKBOX_URL} {target_dir / 'modules' / 'kkbox'}",
                f"cd {target_dir}",
                "python3 -m pip install -r requirements.txt",
                "python3 orpheus.py settings refresh",
            ]
        )
    )
