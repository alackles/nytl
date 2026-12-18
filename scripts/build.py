"""Build the history headlines for some dates and save them in history/MM-DD.json.

    python3 scripts/build.py 05-23 12-26     # these dates
    python3 scripts/build.py --month 01      # every date in January
    python3 scripts/build.py --all           # every date of the year
    add --force to rebuild dates that already have a file

Dates are built one after another. Before each, events whose linked articles
include a subject already used on another date are dropped, so the same story
(the Soviet supersonic airliner's first flight and its crash) doesn't show up twice.
A date that fails is reported and skipped; the rest carry on.
"""

from __future__ import annotations

import calendar
import json
import sys
import time
from datetime import date

from core import HISTORY, MODEL, check, fetch, page, write


def used_subjects(skip: str) -> set[str]:
    """Main articles of headlines already built for every date except `skip`."""
    used = set()
    for path in HISTORY.glob("*.json"):
        if path.stem != skip:
            used.update(h["article"] for h in json.loads(path.read_text())["headlines"] if h["article"])
    return used


def build(mmdd: str) -> dict:
    events = fetch(mmdd)
    used = used_subjects(mmdd)
    fresh = [e for e in events if not any(p["title"] in used for p in e["pages"])]
    written = write(mmdd, fresh)
    checks = check(fresh, written)
    by_id = {e["id"]: e for e in fresh}
    headlines = []
    for h in written:
        e, c = by_id[h["event"]], checks.get(h["event"])
        article = page(e, h["article"])
        changed = bool(c) and (not c["true"] or c["leaks"]) and c["corrected"].strip() != h["headline"].strip()
        headlines.append({
            "headline": c["corrected"] if changed else h["headline"],
            "year": e["year"],
            "event": e["text"],
            "article": article["title"],
            "url": article["url"],
            "difficulty": h["difficulty"],
            "note": h["note"],
            "check": "not checked" if not c else (f"corrected from \"{h['headline']}\": {c['problem']}" if changed else "ok"),
        })
    return {"date": mmdd, "built": date.today().isoformat(), "model": MODEL,
            "events": len(events), "dropped_as_repeats": len(events) - len(fresh), "headlines": headlines}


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
