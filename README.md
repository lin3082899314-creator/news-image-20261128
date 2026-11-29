# Sum up 28 November's world news in one image

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/lin3082899314-creator/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/lin3082899314-creator/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for the make.fun bounty [“Sum up 28 November's world news in one image”](https://make.fun/bounty/news-image-20261128): a program that draws one 1024×1024 image summing up Saturday 28 November 2026.

## What it shows

A newspaper front page: two lead stories (Taiwan's local elections under Chinese pressure; Zelenskyy urging the US to press Russia), then 22 stories across five regions — North America, Europe, the Middle East, Asia-Pacific and Africa — plus an “Also today” strip with four more.

Every story was checked against its source before being drawn: The Hindu, Dawn, NDTV, Reuters, AP, AFP, Al Jazeera, Kyiv Independent and UN News. Where sources disagreed (the school explosion in Afghanistan's Kunar province), the latest updated toll was used: 10 killed, 110 injured (NDTV).

## Run it

```sh
python3 main.py        # writes entry.png (or /output/entry.png if /output exists)
```

`main.py` calls `generate_news_image.py`, which draws the image with Pillow from the story data embedded in it. No network, no randomness: two runs write byte-identical PNGs (1024×1024, under 1 MiB).

## Files

- `main.py` — entry point; writes the image.
- `generate_news_image.py` — the drawing program (stories + layout).
- `entry.png` — the rendered image.
- `prompt.md` — the build prompt used to make this entry.

<sub>Entered on [make.fun](https://make.fun/?ref=xem8s27j&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
