"""What must be true before a commit: `python3 tools/check.py` prints one line per problem."""

import json
import re
import sys
from pathlib import Path

import stamp

MAX_FILE = 256 * 1024
NAME = re.compile(r"^name: *(.+?) *$", re.M)
DESCRIPTION = re.compile(r"^description: *(.+?) *$", re.M)
REFERENCE = re.compile(r"`(references/[\w./-]+\.md)`")
IMAGES = {".png", ".svg"}
NEVER = re.compile(
    r"localhost|127\.0\.0\.1|dev\.deepshorts|amazonaws|\b\d{12}\b|AKIA[0-9A-Z]{16}"
    r"|\bsk-[A-Za-z0-9_-]{20,}|AIza[\w-]{30,}|-----BEGIN"
)


def frontmatter(text: str) -> str:
    return text[4 : text.find("\n---", 4)] if text.startswith("---\n") else ""


def _skill(file: Path, name: str, where: str) -> list[str]:
    head = frontmatter(file.read_text())
    out = []
    found, said = NAME.search(head), DESCRIPTION.search(head)
    if found is None or found[1].strip("\"'") != name:
        out.append(f"{where}: its name isn't {name}")
    if said is None or not 1 <= len(said[1]) <= 1024:
        out.append(f"{where}: description is 1 to 1024 characters")
    return out


def problems(root: Path) -> list[str]:
    out: list[str] = []
    home = root / "skills" / "deepshorts"
    entry = home / "SKILL.md"
    if not entry.is_file():
        return [f"no {stamp.ENTRY}"]
    skills = sorted((root / "skills").rglob("SKILL.md"))
    if skills != [entry]:
        out.append("there is one SKILL.md, the entry's: a guide is a GUIDE.md")
    text = entry.read_text()
    out += _skill(entry, "deepshorts", "SKILL.md")
    for folder in sorted(p for p in home.iterdir() if p.is_dir()):
        guide = folder / "GUIDE.md"
        if not guide.is_file():
            out.append(f"{folder.name}: no GUIDE.md")
            continue
        out += _skill(guide, folder.name, f"{folder.name}/GUIDE.md")
        if f"`{folder.name}`" not in text:
            out.append(f"{folder.name}: SKILL.md doesn't name it")
        for page in sorted(folder.rglob("*.md")):
            for ref in REFERENCE.findall(page.read_text()):
                # a guide may name another guide's reference (the canvas guide's, say)
                if not any(home.glob(f"*/{ref}")):
                    out.append(f"{folder.name}/{page.name}: names {ref}, which isn't there")
    version = (home / "VERSION").read_text().strip()
    said = stamp.LINE.search(text)
    if said is None or said[1] != version:
        out.append(f"SKILL.md's version isn't VERSION's {version}")
    for path in stamp.VERSIONED:
        if json.loads((root / path).read_text()).get("version") != version:
            out.append(f"{path}: version isn't {version}")
    for file in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = file.relative_to(root)
        if rel.parts[0] in (".git", "tools"):
            continue
        if file.suffix in IMAGES:
            continue
        if file.stat().st_size > MAX_FILE:
            out.append(f"{rel}: over 256 KiB")
        try:
            body = file.read_text()
        except UnicodeDecodeError:
            out.append(f"{rel}: not text")
            continue
        hit = NEVER.search(body)
        if hit is not None:
            out.append(f"{rel}: has {hit[0]!r}, which never ships")
    return out


if __name__ == "__main__":
    found = problems(Path(__file__).resolve().parents[1])
    print("\n".join(found) or "ok")
    sys.exit(1 if found else 0)
