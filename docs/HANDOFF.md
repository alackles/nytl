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

**Backend steps:**
1. **Done 2026-12-17.** `scripts/core.py` (fetch, `claude -p`, writer, checker), `scripts/build.py` (dates → `history/MM-DD.json`, tracked), `scripts/render.py` (`history/` → `out/nytl.json` in the TV's shape; `out/` is ignored). Fixes from trial 1: the writer names each headline's own article (used for the checker's source and the answer link); events linking to an article already used on another date are dropped before writing (verified: building 12-26 first drops 05-23's Tu-144 crash and nothing else); the checker gets STYLE.md and corrects leaks as well as falsehoods. Built so far: 05-23, 11-17, 12-26 (34 headlines, ~38s a date). `scripts/trial.py` is left as it was, the record of how trial 1 was made.
2. **History pace (Acacia, 2026-12-17):** not all at once. 12-18 to 12-22 built that night (plus the trial dates 05-23, 11-17, 12-26). From then on, each day's 5 AM run builds the earliest unbuilt date after today, keeping a ~5-day buffer.
3. **Next: the twice-daily run** (proposed, waiting on Acacia's go-ahead). Today's news at **5 AM and 1 PM**: ~5 news headlines each time mixed among the ~10 history ones; the 1 PM set **replaces** the morning's, and the 1 PM writer sees the morning's so a story that moved on can come back as its update. Sources and register in DECISIONS.md. **The TV side needs a change** (home-screen is step by step): `web/ui.js`'s `loadTape()` only fetches `nytl.json` when the date key changes, and the app reloads on a new push only when it comes to the front, so a 1 PM push wouldn't show while the screensaver runs. Pushing the data means a `deploy.sh --web-only` (or a lighter push of just nytl.json) twice a day from the timer, plus an ADB-LOG.md convention for routine pushes.

**Checker, as of 12-18 to 12-22:** the stricter name rule works (Paine, Ibsen, Goetz's "subway vigilante" nickname all became roles), but it can overcorrect: Paine's "These are the times that try men's souls" became the flat "Revolution's best-known pamphleteer publishes a new pamphlet". It also missed Beethoven. Worth Acacia's eye.

## Open questions

- How many headlines a day, and how far the tape scrolls before repeating.
- Where answers can be looked up ("we can look it up if we need to know"): the data keeps the year and the Wikipedia link. Maybe a page on the hub.
