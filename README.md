# The World Today — Wednesday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kui123456789/makefun-news-image-03/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kui123456789/makefun-news-image-03/reward.svg)](https://make.fun/c/news-image-20261203)

One image summing up the world's news of Wednesday 3 December 2026, drawn
from scratch with Pillow (`draw.py`) and shipped as `entry.png`. `main.py`
(Python 3.13 standard library only) copies the pre-rendered image to
`/output/entry.png`.

## The six stories

All six were first reported on 2 December 2026 (Reuters, BBC, AP, NPR).

1. **Kim Jong Un visits China** — Xi welcomes the North Korean leader in
   Beijing; Kim tours Tianjin, pledging closer ties. (Reuters, 2 Dec)
2. **Boat disaster off Mauritania** — A migrant boat from Senegal sinks;
   hundreds are feared dead in the Atlantic. (BBC, 2 Dec)
3. **Kyiv hit in daylight strikes** — Russian missiles kill at least eight
   and damage Germany's embassy in the capital. (BBC, 2 Dec)
4. **Epstein files bill passes** — The US Senate votes unanimously; the bill
   now goes to President Trump to sign. (AP, 2 Dec)
5. **Shadow-fleet tanker boarded** — An EU naval force stops a suspected
   Russian sanctions-busting tanker in the Arabian Sea. (BBC, 2 Dec)
6. **Gun-ban case at top court** — The US Supreme Court hears a challenge to
   state bans on assault-style rifles. (BBC, 2 Dec)

## Run it

```sh
python3 draw.py            # re-render entry.png (needs Pillow, local only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
