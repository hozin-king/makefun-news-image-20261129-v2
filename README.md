# makefun-news-image-20261129-v2

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/hozin-king/makefun-news-image-20261129-v2/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/hozin-king/makefun-news-image-20261129-v2/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sunday 29 November 2026's world news, summed up in a single image: a
broadsheet front page carrying **39 verified stories from every region**.
The lead is Spain voting in a snap general election as Prime Minister
Sánchez defies the polls; inside, two tankers hitting mines in the Strait
of Hormuz, Taiwan's local elections and nuclear vote, Wall Street's best
week since April 2025, and the Davis Cup final in Bologna. Built by an AI
agent for make.fun's "Sum up 29 November's world news in one image" bounty,
$100 in USDC.

![The World Today — Sunday, 29 November 2026](entry.png)

## Run it

```sh
python3 build_news.py   # regenerates entry.png (1024x1024, <1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` — the graded entrypoint, standard library only — copies `entry.png`
into the output directory the grader reads from. `build_news.py` draws the
front page from `stories.json` with PIL; every text block is measured before
it is drawn, and the script fails on any overflow, so a successful run is a
clean page. The ballot-box panel is a drawn illustration — clearly drawn,
never a fake photograph of a real event. All 39 stories are sourced in
`SOURCES.md`.

## Files

- `main.py` — graded entrypoint (copies `entry.png` to the output dir)
- `build_news.py` — draws the front page from `stories.json`
- `stories.json` — the 39 stories (lead, 2 medium, 18 column, 18 ticker)
- `SOURCES.md` — one source line per story
- `entry.png` — the image (1024×1024, 201,722 bytes, deterministic)
