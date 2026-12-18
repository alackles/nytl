# Decisions

*Append-only. Who decided what, and why. "Claude's reading" marks a place where Acacia's words could be taken more than one way and Claude said which way it took them.*

| Date | Who | Decision | Why / notes |
| --- | --- | --- | --- |
| 2026-12-17 | Katie (via Acacia) | A news ticker in the blank space at the bottom of Windowsill's screensaver, where the app frames usually hang. Headlines are "on this date" events phrased so the year isn't obvious: "written as if it's news for the year of the event". Guessing the year is the game. | Katie's feature request. Acacia's example: not "President Jackson makes the Louisiana Purchase" but "the president purchases 530 million acres of French land". |
| 2026-12-17 | Acacia | A new project like `town`: for each date going back in time, a model sorts through events and rewrites them creatively. | — |
| 2026-12-17 | Katie | Telegraph tape. It should "look like the AP". Acacia clarified: "Mostly paper tape across the wall but yes all caps." | Claude's reading: a paper tape strip drawn on the clay wall, text in all caps, no AP-style datelines or BULLETIN tags. |
| 2026-12-17 | Acacia | Name: `nytl`, for "New York Timeless", "our sort of general joke for this kind of game". | — |
| 2026-12-17 | Acacia | She writes example headlines rather than a guide: "the examples will show more than the guide." Round 1 is in `samples/examples.md`: 30 headlines from 95 candidates on 10 random dates. | Claude's reading of the pattern is `docs/STYLE.md`. |
| 2026-12-17 | Acacia | "Some of them can be this precise, if they're big enough, like the Gettysburg address too; these are like, staples of history fun facts." | Easy staples are part of the mix on purpose. |
| 2026-12-17 | Acacia | The modern-word trick (old events in words that sound current) is in: "for sure, but it should read like it could be this morning's news now _and_ when it happened (this one less critical), so it doesn't just become modern day buzzwords." | — |
| 2026-12-17 | Acacia | Eventually mix in real news stories of the day, written the same way. | — |
| 2026-12-17 | Acacia | For today's news: "Nothing is off limits but should skew towards the kind of thing Wikipedia pulls as current events; think CSPAN, TMZ, and our local Wisconsin radio, not CNN, Fox News, or x.com." | Claude's reading, read back to her and not corrected: a register, not a list of sources. Procedural what-happened news, celebrity and pop culture, and Wisconsin-local stories; no opinion, outrage, or online discourse. Likely sources: Wikipedia's Current Events portal, Wisconsin Public Radio's feeds, recent deaths. |
| 2026-12-17 | Acacia | No answer on the TV. "We can look it up if we need to know." | The data keeps the year and the Wikipedia link for each headline. |
| 2026-12-17 | Claude | Source for history: Wikipedia's "on this day" feed. | A real JSON feed: 40–70 events per date, each with its year and linked articles. |
| 2026-12-17 | Claude proposed | The history set is built once per date (dates repeat every year) and refreshed only for variety. Today's news, later, is made daily on a timer like `town`. | Not explicitly approved yet; Acacia didn't object. |
| 2026-12-17 | Claude, Acacia approved | A checking pass compares each headline with its source and fixes anything shortening made false. | Round 1's "last Sumatran rhino dies" was the last one in Malaysia, not the species. Acacia approved a blind trial with this pass. |
| 2026-12-17 | Acacia | Make `nytl` a private repo (`alackles/nytl`); run a blind trial of the writer on 3 fresh dates. | — |
