"""Render history/ (and today's news) into the file the TV reads: {"MM-DD": ["headline", ...], ...}.

    python3 scripts/render.py            # writes out/nytl.json

Plain sentence-case strings, no years (the TV never shows the answer). Today's
key also gets the latest news edition (the afternoon's replaces the morning's),
shuffled in among the history headlines. Every date is shuffled with a fixed
seed, so the order doesn't hint at the era and stays the same between renders.
The years, links and sources stay in history/ and news/ for looking things up.
"""

from __future__ import annotations

import json
import random
from datetime import date

from core import HISTORY, ROOT
from news import NEWS


def latest_news(today: date) -> tuple[str, list[str]]:
    for run in ("pm", "am"):
        path = NEWS / f"{today.isoformat()}-{run}.json"
        if path.exists():
            return run, [h["headline"] for h in json.loads(path.read_text())["headlines"]]
    return "", []


def main() -> None:
    today = date.today()
    run, news = latest_news(today)
    tape = {"_about": f"nytl: New York Timeless. Rendered {today.isoformat()}"
                      f"{f', with the {run} news' if run else ''}. Answers are in the nytl repo's history/ and news/."}
    for path in sorted(HISTORY.glob("*.json")):
        headlines = [h["headline"] for h in json.loads(path.read_text())["headlines"]]
        seed = path.stem
        if path.stem == today.strftime("%m-%d") and news:
            headlines, seed = headlines + news, f"{today.isoformat()}-{run}"
        random.Random(seed).shuffle(headlines)
        tape[path.stem] = headlines
    out = ROOT / "out" / "nytl.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(tape, ensure_ascii=False, indent=1) + "\n")
    print(f"{out}: {len(tape) - 1} dates, {len(news)} news headlines today")


if __name__ == "__main__":
    main()
