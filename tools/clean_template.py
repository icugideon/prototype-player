#!/usr/bin/env python3
"""Clean template files copied from the private template canvas before they ship.

Run from the repo root:  python3 tools/clean_template.py
Edits skills/prototype-player/template/Main.dc.html in place and fails loudly if
anything private is left behind.
"""
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "skills" / "prototype-player" / "template"
MAIN = TEMPLATE / "Main.dc.html"

BEZELS_BLOCK = """      // Real device bezels (optional). Upload your own device images to the canvas and add them here, e.g.
      // mobile: { name: 'Phone', src: '/_blob/<id>', w: 467, h: 900, x: 38, y: 28, screen: [390, 844] }
      // w × h = the whole image; x, y = where the screen sits; screen = the device size it fits.
      // A device with no bezel (or another size) gets the drawn frame instead.
      bezels: {},
"""


def clean_main(text: str) -> str:
    # Canvas-only script address for html-to-image -> marker the skill replaces after upload.
    text = re.sub(r'<script src="/_blob/[^"]+"></script>', '<script src="/_blob/HTML_TO_IMAGE"></script>', text, count=1)
    # Private canvas link -> empty (the skill fills the target canvas).
    text = re.sub(r"(\n\s*link:\s*)'[^']*'", r"\1''", text, count=1)
    # Device bezels -> empty block (images are canvas-only and often licence-restricted).
    start = text.find("      // Real device bezels")
    end = text.find("      startDevice:", start)
    if start != -1 and end != -1:
        text = text[:start] + BEZELS_BLOCK + text[end:]
    return text


def check(text: str, name: str) -> list:
    problems = []
    for pat, why in [
        (r"claude\.ai/artifact/", "a canvas link"),
        (r"/_blob/(?!HTML_TO_IMAGE|<id>)[0-9a-f]{8,}", "a canvas-only asset"),
        (r"(?i)ledigajobb|gideon", "a personal or brand name"),
    ]:
        for m in re.finditer(pat, text):
            line = text.count("\n", 0, m.start()) + 1
            problems.append(f"{name}:{line}: {why}")
    return problems


def main() -> int:
    MAIN.write_text(clean_main(MAIN.read_text(encoding="utf-8")), encoding="utf-8")
    problems = []
    for f in sorted(TEMPLATE.glob("*.dc.html")):
        problems += check(f.read_text(encoding="utf-8"), f.name)
    if problems:
        print("Not clean:\n  " + "\n  ".join(problems))
        return 1
    print("Template is clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
