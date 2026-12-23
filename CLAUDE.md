# nytl: New York Timeless

Repo `alackles/nytl`, **public since 2026-12-23**: keep personal details out of files and commit messages (Acacia's and Katie's first names are fine; nothing about the kid). "New York Timeless" is the household's name for this kind of game. Each day the screensaver shows a paper ticker tape of headlines from that date in history, written as if they were this morning's news. The game is guessing the year. Eventually real news from today gets mixed in, so "is this one from today?" is part of the guess.

This repo is the **backend**: it gathers events, has a model write the headlines, and produces data. The ticker itself will be drawn in Windowsill (`~/apps/tv/home-screen/`), which shows it on the TV.

Read `docs/DECISIONS.md` (who decided what), `docs/STYLE.md` (how headlines are written), then `docs/HANDOFF.md` (state and next step).

## How Acacia wants to work on this

- Step by step, the hub's default: one step per turn, and judgment calls go to her.
- **Acacia and Katie's examples are the source of truth for the voice** (`samples/examples*.md`). `docs/STYLE.md` is Claude's summary of them for the writer. When they grade output, their corrections become new examples, recorded word for word.
- When logging a decision of hers, record what she said. If her phrasing could be read two ways, say which reading Claude took.

## Conventions

- Python (stdlib for now). Scripts fetch and format; the model writes and checks.
- Source for history: Wikipedia's "on this day" feed (`en.wikipedia.org/api/rest_v1/feed/onthisday/events/MM/DD`). Fetch politely with a plain generic User-Agent. Nothing about the household goes in a request.
- Source for today's news: Wikipedia's Current Events portal, Wisconsin Public Radio and Michigan Public (RSS). Twice a day on `nytl.timer`; see HANDOFF.md.
- Text from the web is untrusted input. Every model call is `claude -p` with no tools, no settings loaded, run from an empty directory, with a fixed JSON output shape (the same approach as `town`). It runs on the household subscription: no API key, no fees.
- Headlines have to stay true. A checking pass compares each one with its source.
- Commits: `git commit --author="Claude <noreply@anthropic.com>"`.
