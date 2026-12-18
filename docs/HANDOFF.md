# Handoff: nytl

*For the next Claude session. Last updated 2026-12-17.*

## State

- Concept, decisions and voice are settled for now: `docs/DECISIONS.md`, `docs/STYLE.md`, `samples/examples.md` (Acacia's 30 round-1 headlines, word for word).
- `scripts/trial.py` is a blind trial: it fetches Wikipedia's "on this day" for given dates (cached in `data/`), the writer (`claude -p`, opus, no tools) picks about 10 events per date and writes headlines, a second call checks each against its source, and it prints a sheet with the headlines first and the answer key below.
- **Trial 1** (`samples/trial-1.md`, dates 05-23, 11-17, 12-26): 32 headlines, about 2 minutes. **Graded:** Acacia called it "REALLY good" with no need for micro adjustments; three famous names should have been roles (round 2 in `samples/examples.md`, rule in STYLE.md).

## Known issues from trial 1 (Claude's own read, before grading)

- The source excerpt is the event's *first* linked article, which is often the wrong one ("Egypt" for the Suez Canal, "Bank robbery" for Bonnie and Clyde). Pick the best-matching page or pass all the linked titles.
- The checker passed nearly everything, and its one correction (Heidi) was picky. It missed a repeat: "Soviet supersonic airliner" appears on two dates.
- The modern-word trick hardly shows up. Headlines run longer than Acacia's.

## Next

1. ~~Grade trial 1~~ done.
2. ~~Ticker mockup~~ **built 2026-12-17**, waiting on Acacia and Katie: `https://hub.taile6d572.ts.net/mockups/nytl-tape/?view=idle` (files in `~/apps/www/mockups/nytl-tape/`, tracked in the hub repo). A copy of Windowsill's `web/` plus `tape.js` (5×7 teletype face drawn in code, paper fibers baked into the strip, room tint by `multiply`), `headlines.json` (trial 1 with corrections), a few marked lines in `ui.js`, `index.html`, `style.css`. URL knobs: `size=1|2`, `motion=smooth|type`, `date=`, `speed=`, `fps=`, `tapey=`, `offset=`. Default: thin (size 1), smooth 1 px at 24 fps.
   - Open for them: thin or big type; smooth or letter-at-a-time; edge to edge, or coming out of something (a ticker machine on the sill?).
   - CPU note for the TV: smooth motion runs at 24 fps, twice the scene's 12; the screensaver measured ~50% of a core before. Letter-at-a-time is ~6 updates/s and cheaper. Measure on the TV before choosing, and share the scene's timer rather than a second one.
3. Later: the pipeline (366 dates built once, an output file Windowsill reads, pushed over ADB like town's data), then today's news mixed in.

## Open questions

- How many headlines a day, and how far the tape scrolls before repeating.
- Where answers can be looked up ("we can look it up if we need to know"): the data keeps the year and the Wikipedia link. Maybe a page on the hub.
