"""Render history/*.json into the file the TV reads: {"MM-DD": ["headline", ...], ...}.

    python3 scripts/render.py            # writes out/nytl.json

Plain sentence-case strings, no years (the TV never shows the answer).
The years and links stay in history/ for looking things up.
"""

from __future__ import annotations

import json
from datetime import date

from core import HISTORY, ROOT


def main() -> None:
    tape = {"_about": f"nytl: New York Timeless. Rendered {date.today().isoformat()}. Answers are in the nytl repo's history/."}
    for path in sorted(HISTORY.glob("*.json")):
        tape[path.stem] = [h["headline"] for h in json.loads(path.read_text())["headlines"]]
    out = ROOT / "out" / "nytl.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(tape, ensure_ascii=False, indent=1) + "\n")
    print(f"{out}: {len(tape) - 1} dates")


if __name__ == "__main__":
    main()
