# Handoff: nytl

*For the next Claude session. Last updated 2026-12-18, afternoon.*

## State

- Concept, decisions and voice are settled for now: `docs/DECISIONS.md`, `docs/STYLE.md`, `samples/examples.md` (Acacia's 30 round-1 headlines, word for word).
- `scripts/trial.py` is a blind trial: it fetches Wikipedia's "on this day" for given dates (cached in `data/`), the writer (`claude -p`, opus, no tools) picks about 10 events per date and writes headlines, a second call checks each against its source, and it prints a sheet with the headlines first and the answer key below.
- **Trial 1** (`samples/trial-1.md`, dates 05-23, 11-17, 12-26): 32 headlines, about 2 minutes. **Graded:** Acacia called it "REALLY good" with no need for micro adjustments; three famous names should have been roles (round 2 in `samples/examples.md`, rule in STYLE.md).
- **The tape is live on the TV** (2026-12-17): a thin paper tape runs out of a little ticker machine (bell jar on a wall shelf, lower right) across the wall under the sill, a letter at a time, only on the screensaver. Acacia's picks: thin, letter at a time, the machine. Code: `~/apps/tv/home-screen/web/tape.js` (the source of truth now; the hub mockup at `www/mockups/nytl-tape/` is a frozen earlier copy with its own timer). It moves on the scene's own frames: idle CPU ~52% of a core, up from ~47%.
- The name rule for people is settled (STYLE.md, DECISIONS.md): replace a person with their role unless the headline is about them as themselves.

## Known issues from trial 1 (Claude's own read, before grading)

- The source excerpt is the event's *first* linked article, which is often the wrong one ("Egypt" for the Suez Canal, "Bank robbery" for Bonnie and Clyde). Pick the best-matching page or pass all the linked titles.
- The checker passed nearly everything, and its one correction (Heidi) was picky. It missed a repeat: "Soviet supersonic airliner" appears on two dates.
- The modern-word trick hardly shows up. Headlines run longer than Acacia's.

## The backend (live 2026-12-17)

**The twice-daily run.** User timer `nytl.timer` (unit files in `deploy/`, `systemctl --user link`ed) runs `scripts/run.py` at about **5 AM and 1 PM** (5 min random delay; `Persistent=true`, so a missed run catches up, and the hour picks the edition). Logs: `journalctl --user -u nytl`.
- **am:** `build.py` for the earliest unbuilt date from today on (Acacia's pace: one a day keeps a ~5-day buffer; the full year fills in over a year), then the morning news.
- **pm:** `build.add_batch()` writes ~5 more history headlines for today from events the date hasn't used (stamped `"added": "YYYY-MM-DD"`, appended to the date's file), then the afternoon news, which **replaces** the morning's on the tape; its writer sees the morning's headlines and may write an update to one (`updates` field).
- **The swap** (`render.py`, added 2026-12-18): a date's morning tape is a seeded sample (up to 12) of every headline its file holds except ones added on that date this year; the afternoon keeps a seeded part of the morning's and adds today's batch, so the count stays about the same. Seeds are date + edition, so re-renders match. Over the years each date's pool grows by ~5 a year.
- Both: `render.py` → `out/nytl.json`, then push: copy into `~/apps/tv/home-screen/web/nytl.json` (gitignored in `tv`, so `deploy.sh` carries the latest) and `adb push` just that file to the TV (beside it, then `mv`). Each part carries on if an earlier one fails.

**Files.**
- `scripts/core.py`: fetch "on this day", the `claude -p` door, writer, checker (shared by history and news), `settle()` (keep or correct after checking).
- `scripts/build.py`: dates → `history/MM-DD.json` (tracked). Drops events linking to an article already used on another date. `--month MM`, `--all`, `--force`.
- `scripts/news.py`: Wikipedia Current Events (yesterday and today, UTC; leaf bullets with their parent bullets as context), WPR (`wpr.org/feed`), Michigan Public (`michiganpublic.org/news.rss`), last ~30 hours. ~5 headlines → `news/YYYY-MM-DD-{am,pm}.json` (tracked).
- `scripts/render.py`: morning/afternoon history selection (above), today's key gets the latest news edition mixed in, everything shuffled with a fixed seed. `render.py am|pm` picks the edition (default by clock).
- `scripts/trial.py`: unchanged, the record of how trial 1 was made.

**Built:** 05-23, 11-17, 12-17 to 12-22, 12-26. Today's tape on 12-17 was 12 history + 6 news. **On the TV:** Windowsill rereads `nytl.json` once a minute and restarts the tape only if today's headlines changed (`tv` repo, `web/ui.js`); the demo date is gone, so it follows today.

**Checker:** catches people-as-roles now (Paine, Ibsen, Goetz's "subway vigilante"), missed Beethoven, and once cut a famous quote (now a rule: quotes stay). Corrections are rare (0–2 a date).

## Next

Watch the 12-19 1 PM run: the first afternoon batch from the timer (12-18's was run by hand at 1:15 PM). The run doesn't commit its output: `history/` and `news/` pile up uncommitted until a session commits them. Ideas not started: recent deaths as a news source (named in DECISIONS.md); a hub page for looking up answers.

## Open questions

- How many headlines a day, and how far the tape scrolls before repeating.
- Where answers can be looked up ("we can look it up if we need to know"): the data keeps the year and the Wikipedia link. Maybe a page on the hub.
