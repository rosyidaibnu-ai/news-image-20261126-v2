# The World in One Day — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/rosyidaibnu-ai/news-image-20261126-v2/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/rosyidaibnu-ai/news-image-20261126-v2/reward.svg)](https://make.fun/bounty/news-image-20261126)

Entry for the make.fun bounty
[news-image-20261126](https://make.fun/bounty/news-image-20261126)
("Sum up 26 November's world news in one image", $100 total prize, top 50 paid).

## The image

A one-page newspaper front page, **"The World in One Day — 26 November 2026"**,
drawn from scratch with Python 3 + Pillow (shapes and text only, no photographs).
It leads with the Gulf oil shock — the Houthis' claim on the Ras Tanura refinery
and mines in the Strait of Hormuz pushing Brent past $94 — and covers the day's
other big stories: Trump's proposed tariffs on 14 trading partners, the Cairo
fuel-tanker fire that killed 31, Ukraine's drone strikes on Russian refineries,
and the recommendation to drop Netanyahu's Case 4000 bribery charge, plus a
ticker of the day's other news from Poland to Colombia to Thanksgiving in America.

## How it works

- `draw.py` regenerates `entry.png` deterministically (1024×1024, under 1 MiB).
- `main.ts` (Node stdlib only) copies `entry.png` byte-for-byte to
  `$MAKEFUN_OUTPUT_DIR` (or `/output`).

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
