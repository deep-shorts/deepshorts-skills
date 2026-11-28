"""Write one version everywhere the plugin names it: `python3 tools/stamp.py 2.0.37`.

Claude Code's manifests carry none, so every commit on `main` is an update there.
"""

import json
import re
import sys
from pathlib import Path

ENTRY = "skills/deepshorts/SKILL.md"
VERSION = "skills/deepshorts/VERSION"
VERSIONED = ("plugin.json", ".codex-plugin/plugin.json")
LINE = re.compile(r"^Version (\d+\.\d+\.\d+)\.", re.M)


def stamp(root: Path, version: str) -> None:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise SystemExit(f"{version} isn't a version like 2.0.37")
    entry = root / ENTRY
    text, count = LINE.subn(f"Version {version}.", entry.read_text())
    if count != 1:
        raise SystemExit(f"{ENTRY} has {count} lines starting 'Version x.y.z.', not one")
    entry.write_text(text)
    (root / VERSION).write_text(version + "\n")
    for path in VERSIONED:
        file = root / path
        data = json.loads(file.read_text())
        data["version"] = version
        file.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: stamp.py <version>")
    stamp(Path(__file__).resolve().parents[1], sys.argv[1])
