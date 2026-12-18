"""The twice-daily run, started by deploy/nytl.timer (5 AM and 1 PM).

    python3 scripts/run.py          # am before noon, pm after
    python3 scripts/run.py am|pm

am: build the next unbuilt history date (keeps a ~5-day buffer), then the morning news.
pm: about 5 more history headlines for today from events it hasn't used (they swap in
    for some of the morning's), then the afternoon news, which replaces the morning's.
Both then render out/nytl.json and push it to the TV. Each part carries on if an
earlier one fails, so a bad news pull still leaves history on the tape.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import build
import news
import render
from core import HISTORY, ROOT

TV_WEB = Path.home() / "apps/tv/home-screen/web"   # Windowsill's page; deploy.sh pushes all of it
TV_DEST = "/sdcard/Android/data/com.alackles.windowsill/files/web"


def next_unbuilt(today: date) -> str | None:
    for n in range(366):
        mmdd = (today + timedelta(days=n)).strftime("%m-%d")
        if not (HISTORY / f"{mmdd}.json").exists():
            return mmdd
    return None


def push() -> None:
    """Copy into Windowsill's web/ (so a later deploy.sh carries the latest), then onto the TV."""
    out = ROOT / "out" / "nytl.json"
    shutil.copyfile(out, TV_WEB / "nytl.json")
    adb = shutil.which("adb") or str(Path.home() / ".local/bin/adb")
    env = dict(os.environ)
    if not env.get("ANDROID_SERIAL"):
        devices = subprocess.run([adb, "devices"], capture_output=True, text=True, timeout=30).stdout
        serials = [l.split()[0] for l in devices.splitlines()[1:] if l.strip().endswith("device")]
        if not serials:
            raise RuntimeError("the TV isn't connected (adb devices lists nothing)")
        env["ANDROID_SERIAL"] = serials[0]
    # Push beside it, then rename, so the page never reads half a file.
    subprocess.run([adb, "push", "-q", str(out), f"{TV_DEST}/nytl.json.new"], check=True, env=env, timeout=60)
    subprocess.run([adb, "shell", f"mv {TV_DEST}/nytl.json.new {TV_DEST}/nytl.json"], check=True, env=env, timeout=60)


def step(name: str, fn, *args) -> bool:
    try:
        fn(*args)
        return True
    except (Exception, SystemExit) as error:   # build.main exits 1 when a date fails
        print(f"run: {name} failed: {error}", file=sys.stderr)
        return False


def main(run: str) -> None:
    ok = True
    if run == "am":
        mmdd = next_unbuilt(date.today())
        if mmdd:
            ok &= step(f"history {mmdd}", build.main, [mmdd])
    else:
        mmdd = date.today().strftime("%m-%d")
        ok &= step(f"history {mmdd} afternoon batch", build.add_batch, mmdd)
    ok &= step(f"news {run}", news.main, run)
    ok &= step("render", render.main, run)
    ok &= step("push to the TV", push)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ("am" if datetime.now().hour < 12 else "pm")
    if arg not in ("am", "pm"):
        sys.exit("usage: run.py [am|pm]")
    main(arg)
