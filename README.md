# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/yicheng3101-hash/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/yicheng3101-hash/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A program for make.fun's `news-image-20261206` bounty ($100): it writes
one image summing up the world's news of Sunday 6 December 2026 to
`/output/entry.png`.

## The image

`entry.png` is a 1024x1024 newspaper front page, "THE SUNDAY WORLD —
SUNDAY, 6 DECEMBER 2026 · LATE EDITION", painted by `draw.py` (Python
3 + Pillow, local only) from facts verified against 6 December 2026
reporting (AP, Reuters, AFP, Al Jazeera, CCTV, CoinDesk, WHO, BBC):

- **Lead:** Nidal Hasan executed by a 14-soldier firing squad at Fort
  Hood, the US military's first since WWII, 17 years after he killed 13
- **Also:** 8 hostages killed at the Reko Diq mine in Pakistan; 26 killed
  in the Jikeng Tunnel fire in Fujian; a Houthi missile at Riyadh shot
  down for a third night; Iran's claims of tankers hitting mines in the
  Strait of Hormuz; MI6's 600,000+ Russian troops killed; Mike Waltz
  named White House press secretary; Bitcoin sinking to $43,168; Gaza
  floods and a fourfold rise in meningitis cases; Chelsea 3–0 Liverpool;
  Japan's $18.8bn-a-year household support plan
- A six-number stats strip, a world map with 11 pins, 18 more stories,
  and a footer naming stories left out because they are not 6 Dec news.
  Unconfirmed claims carry a CLAIM badge.

## How it runs

`main.py` is standard-library only: it copies the repository's
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and exits 0. It runs
twice with byte-identical output, with no network and no third-party
packages.

## Files

- `main.py` — the entry program (stdlib only)
- `entry.png` — the image it writes (1024x1024, under 1 MiB)
- `draw.py` — the script that painted `entry.png` (local build only)

MIT licensed.
