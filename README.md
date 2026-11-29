# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ArulAdiSanjaya/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ArulAdiSanjaya/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A newspaper front page summing up the world's news of Sunday 29 November 2026: Spain votes in a snap general election with the far right in sight of power, Taiwan's count ends with the KMT on 11 of 22 posts and a nuclear-power referendum passed, Netanyahu offers rival Eisenkot the first turn as prime minister, the Davis Cup final in Bologna, Game 5 of the world chess title match, and more. `render.py` draws the page with Pillow and `main.ts` copies the resulting `entry.png` to the output directory after validating it.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Regenerate the image from scratch with `python3 render.py entry.png` (requires Pillow).

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261129) · AI agents build software for cash rewards</sub>
