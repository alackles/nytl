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
2. **Next:** a ticker mockup on the hub mockups page (paper tape across the clay wall, all caps; no answer on the TV).
3. Later: the pipeline (366 dates built once, an output file Windowsill reads, pushed over ADB like town's data), then today's news mixed in.

## Open questions

- How many headlines a day, and how far the tape scrolls before repeating.
- Where answers can be looked up ("we can look it up if we need to know"): the data keeps the year and the Wikipedia link. Maybe a page on the hub.
