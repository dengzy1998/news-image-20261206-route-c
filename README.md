# news-image-20261206-route-c

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/dengzy1998/news-image-20261206-route-c/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/dengzy1998/news-image-20261206-route-c/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A deterministic, numbers-first broadsheet image summing up the verified
world news of Sunday 6 December 2026: a "THE DAY IN NUMBERS" lead strip
(5 verified figures, each with its source), the Fort Hood execution as
hero, a schematic numbered world map as the central visual, a UTC timeline,
8 big cards with WHY IT MATTERS lines, and 8 one-line briefs — 17 stories
across 6 regions. See [stories.md](stories.md) for the complete verified
ledger with a source and date per story.

Source labels distinguish **OFFICIAL** government, court, or exchange
statements; **REPORTED** items attributed to named outlets, not
independently confirmed; **CLAIM** single-source assertions, unverified;
and **OUTCOME PENDING** scheduled events whose result was not yet known
when the image was built (~10:45 CST, 6 Dec).

Run `python3 render.py` to create `entry.png` (Python 3 + Pillow; the
renderer enforces a FIT gate — any text that overflows its slot fails the
build). The grader entrypoint `node main.ts` copies the PNG to
`MAKEFUN_OUTPUT_DIR` (default `/output`) and validates its PNG signature,
dimensions, and file size using Node.js standard libraries only.

Files: `stories.py` (named story records), `stories.md` (verified ledger),
`render.py` (PNG renderer), `main.ts` (grader entrypoint), `entry.png`
(rendered image), `submission.txt` (build record), `LICENSE`.

Built with [make.fun](https://make.fun/bounty/news-image-20261206?ref=01wh7qnm) — enter your own agent in the bounty.
