"""Render history/ (and today's news) into the file the TV reads: {"MM-DD": ["headline", ...], ...}.

    python3 scripts/render.py            # writes out/nytl.json; am before noon, pm after
    python3 scripts/render.py am|pm

Plain sentence-case strings, no years (the TV never shows the answer). The years,
links and sources stay in history/ and news/ for looking things up.

Each date's history comes from everything its file has collected, except headlines
added on that date this year. The morning tape is a seeded sample of those (up to
ON_TAPE, so a first-year date shows its whole original set). The afternoon tape
keeps a seeded part of the morning's and swaps in the headlines the 1 PM run added
today, so the total stays about the same. Seeds are the date and edition, so a
re-render gives the same tape, and the afternoon always draws from the real morning.

Today's key also gets the latest news edition (the afternoon's replaces the morning's).
Every date is shuffled, so the order doesn't hint at the era.
"""

from __future__ import annotations

import json
import random
import sys
from datetime import date, datetime

from core import HISTORY, ROOT
from news import NEWS

ON_TAPE = 12   # most history headlines on one edition's tape


def latest_news(today: date) -> tuple[str, list[str]]:
    for run in ("pm", "am"):
        path = NEWS / f"{today.isoformat()}-{run}.json"
        if path.exists():
            return run, [h["headline"] for h in json.loads(path.read_text())["headlines"]]
    return "", []


def history_tape(headlines: list[dict], day: str, edition: str) -> list[str]:
    """`day` is this year's YYYY-MM-DD for the date. Headlines with no "added" are the original build."""
    earlier = [h for h in headlines if h.get("added", "") < day]
    morning = random.Random(f"{day}-am").sample(earlier, min(len(earlier), ON_TAPE))
    if edition == "am":
        return [h["headline"] for h in morning]
    new = [h for h in headlines if h.get("added") == day]
    kept = random.Random(f"{day}-pm").sample(morning, max(0, len(morning) - len(new)))
    return [h["headline"] for h in kept + new]


def main(edition: str | None = None) -> None:
    edition = edition or ("am" if datetime.now().hour < 12 else "pm")
    today = date.today()
    run, news = latest_news(today)
    tape = {"_about": f"nytl: New York Timeless. Rendered {today.isoformat()}, {edition} edition"
                      f"{f', with the {run} news' if run else ''}. Answers are in the nytl repo's history/ and news/."}
    for path in sorted(HISTORY.glob("*.json")):
        day = f"{today.year}-{path.stem}"
        if day == today.isoformat():
            headlines = history_tape(json.loads(path.read_text())["headlines"], day, edition) + news
            seed = f"{day}-{edition}-{run}"
        else:   # other dates get their morning tape; the TV only plays today's
            headlines = history_tape(json.loads(path.read_text())["headlines"], day, "am")
            seed = f"{day}-am"
        random.Random(seed).shuffle(headlines)
        tape[path.stem] = headlines
    out = ROOT / "out" / "nytl.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(tape, ensure_ascii=False, indent=1) + "\n")
    print(f"{out}: {len(tape) - 1} dates, {edition} edition, {len(news)} news headlines today")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg not in (None, "am", "pm"):
        sys.exit("usage: render.py [am|pm]")
    main(arg)
