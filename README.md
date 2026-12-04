# news-image-4-dec-2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mfzan/news-image-4-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mfzan/news-image-4-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page summing up Friday 4 December 2026 in one image: 36 real stories across 6 continents, a world map marking each story's continent, led by Bitcoin crashing below $53,000.

## Run it

```sh
python3 build_image.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`build_image.py` draws `entry.png` with Pillow (DejaVu fonts vendored in `fonts/`); `main.ts` validates it and copies it to `/output/entry.png`. The program is deterministic and uses no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=r5855cny&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
