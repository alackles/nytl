# Handoff: nytl

*For the next Claude session. Last updated 2026-12-17.*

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

## Next: the backend (start here in a fresh session)

The visuals are done and **live on the TV** (2026-12-17) with a demo date. What's missing is the data.

**The contract with the TV** (Windowsill, `~/apps/tv/home-screen/`):
- The page reads `web/nytl.json`: `{"MM-DD": ["headline", ...], ...}`. Plain strings in sentence case (the tape upper-cases and strips accents itself; it can print A–Z, 0–9 and `.,'"-:;!?&/()$%+#`). No years: the TV never shows the answer (Acacia). Keys starting with `_` are ignored, so `_about` is fine.
- `web/config.json` has `"nytl": { "file": "nytl.json", "date": "12-26" }`. **Remove `"date"`** once real data exists, and the tape follows today (it checks for a new day with the clock and swaps at midnight). A date with no headlines leaves the wall bare.
- Getting it there: `~/apps/tv/home-screen/deploy.sh --web-only` pushes all of `web/` (the app reloads the page next time it comes to the front). For a daily or one-off data push from nytl, copying into `tv/home-screen/web/nytl.json` and running that is simplest. Every push to the TV gets a line in `tv/home-screen/docs/ADB-LOG.md`. **Don't edit the `tv` repo without saying so**: home-screen is a step-by-step project (its DECISIONS.md).
- About 10 headlines a date makes a loop of a few minutes at 6 letters a second.

**Backend steps (proposed, not yet approved):**
1. Fix trial 1's known issues: pick the event's best-matching article, not the first; give the writer the other dates' already-used subjects so it doesn't repeat (the Soviet supersonic airliner showed up twice); make the checker stricter about leaks.
2. Build all 366 dates once (history repeats every year), store them in the repo, render `nytl.json`.
3. Later: today's news mixed in (Wikipedia Current Events, Wisconsin Public Radio, recent deaths; the register Acacia described in DECISIONS.md), on a daily timer like `town`.

## Open questions

- How many headlines a day, and how far the tape scrolls before repeating.
- Where answers can be looked up ("we can look it up if we need to know"): the data keeps the year and the Wikipedia link. Maybe a page on the hub.
