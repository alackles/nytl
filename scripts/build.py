"""Build the history headlines for some dates and save them in history/MM-DD.json.

    python3 scripts/build.py 05-23 12-26     # these dates
    python3 scripts/build.py --month 01      # every date in January
    python3 scripts/build.py --all           # every date of the year
    add --force to rebuild dates that already have a file

Dates are built one after another. Before each, events whose linked articles
include a subject already used on another date are dropped, so the same story
(the Soviet supersonic airliner's first flight and its crash) doesn't show up twice.
A date that fails is reported and skipped; the rest carry on.

The 1 PM run also calls add_batch() for today's date: a few more headlines from
events the date hasn't used, appended to its file (see render.py for the swap).
"""

from __future__ import annotations

import calendar
import json
import sys
import time
from datetime import date

from core import HISTORY, MODEL, PER_DATE, check, fetch, page, settle, write

AFTERNOON = 5   # history headlines the 1 PM run writes and swaps in


def used_subjects(skip: str | None) -> set[str]:
    """Main articles of headlines already built for every date except `skip`."""
    used = set()
    for path in HISTORY.glob("*.json"):
        if path.stem != skip:
            used.update(h["article"] for h in json.loads(path.read_text())["headlines"] if h["article"])
    return used


def headlines_for(mmdd: str, events: list[dict], count: int) -> list[dict]:
    """Write about `count` headlines from these events, check them, and keep or correct each."""
    written = write(mmdd, events, count)
    by_id = {e["id"]: e for e in events}
    checks = check([{"event": h["event"], "headline": h["headline"], "source": by_id[h["event"]]["text"],
                     "article": page(by_id[h["event"]], h["article"])["extract"]} for h in written])
    headlines = []
    for h in written:
        e = by_id[h["event"]]
        article = page(e, h["article"])
        final, note = settle(h["headline"], checks.get(h["event"]))
        headlines.append({
            "headline": final,
            "year": e["year"],
            "event": e["text"],
            "article": article["title"],
            "url": article["url"],
            "difficulty": h["difficulty"],
            "note": h["note"],
            "check": note,
        })
    return headlines


def build(mmdd: str) -> dict:
    events = fetch(mmdd)
    used = used_subjects(mmdd)
    fresh = [e for e in events if not any(p["title"] in used for p in e["pages"])]
    return {"date": mmdd, "built": date.today().isoformat(), "model": MODEL,
            "events": len(events), "dropped_as_repeats": len(events) - len(fresh),
            "headlines": headlines_for(mmdd, fresh, PER_DATE)}


def add_batch(mmdd: str, count: int = AFTERNOON) -> None:
    """The 1 PM run: write `count` more headlines for this date from events it hasn't used yet,
    stamped "added": today, and append them to its file. The afternoon tape swaps them in
    (render.py), and in later years they join the date's pool. Runs once a day per date."""
    out = HISTORY / f"{mmdd}.json"
    data = json.loads(out.read_text())
    today = date.today().isoformat()
    if any(h.get("added") == today for h in data["headlines"]):
        print(f"{mmdd}: afternoon batch already added today", file=sys.stderr)
        return
    started = time.monotonic()
    shown = {h["event"] for h in data["headlines"]}
    used = used_subjects(None)   # every date's subjects, this one's included
    fresh = [e for e in fetch(mmdd) if e["text"] not in shown and not any(p["title"] in used for p in e["pages"])]
    new = headlines_for(mmdd, fresh, count)
    for h in new:
        h["added"] = today
    data["headlines"] += new
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    fixed = sum(h["check"] != "ok" for h in new)
    print(f"{mmdd}: afternoon batch, {len(new)} headlines from {len(fresh)} unused events, {fixed} corrected, "
          f"{time.monotonic() - started:.0f}s", file=sys.stderr)


def all_dates(month: str | None = None) -> list[str]:
    months = [int(month)] if month else range(1, 13)
    return [f"{m:02d}-{d:02d}" for m in months for d in range(1, calendar.monthrange(2024, m)[1] + 1)]


def main(args: list[str]) -> None:
    force = "--force" in args
    args = [a for a in args if a != "--force"]
    if args[:1] == ["--all"]:
        dates = all_dates()
    elif args[:1] == ["--month"]:
        dates = all_dates(args[1])
    else:
        dates = args
    HISTORY.mkdir(exist_ok=True)
    failed = []
    for mmdd in dates:
        out = HISTORY / f"{mmdd}.json"
        if out.exists() and not force:
            continue
        started = time.monotonic()
        try:
            result = build(mmdd)
        except Exception as error:  # one bad date shouldn't stop a long run
            print(f"{mmdd}: FAILED: {error}", file=sys.stderr)
            failed.append(mmdd)
            continue
        out.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n")
        fixed = sum(h["check"] != "ok" for h in result["headlines"])
        print(f"{mmdd}: {len(result['headlines'])} headlines, {fixed} corrected, "
              f"{result['dropped_as_repeats']} events dropped as repeats, {time.monotonic() - started:.0f}s", file=sys.stderr)
    if failed:
        print(f"failed: {' '.join(failed)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
