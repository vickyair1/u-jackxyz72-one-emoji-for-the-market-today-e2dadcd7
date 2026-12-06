# One Emoji for the Market Today — 🙀

[![make.fun · u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/vickyair1/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/vickyair1/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for the make.fun bounty
[`u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7`](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7):
one emoji for the market today, one emoji only, no words — the funniest,
sharpest pick wins.

## The pick: 🙀 (U+1F640 WEARY CAT FACE)

Sunday 6 December 2026 is the morning after a three-day slide: BTC fell
from $55,852 (3 Dec) to a $41,034 low, −25.7% on the week and −41.6% on
the month. Today it steadied near $44,095 — about 7.5% off the low, yet
still −1.3% over 24 hours — while ETH (+0.33%) and SOL (+3.43%)
tentatively turned green and the Fear & Greed index sat at 8, Extreme
Fear (CoinGecko and alternative.me, read 6 Dec 2026 ~15:05 WIB).

A small bounce nobody trusts after a steep fall has a name: a dead-cat
bounce. The weary cat face carries the whole read in one glyph — the
cat for the bounce, the terror for a market still in Extreme Fear. It
is picked for today, not for yesterday's bloodbath and not for any
ordinary red day.

## Run it

Python 3.13, standard library only, offline and deterministic:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt` holding exactly the four UTF-8 bytes of
🙀 (`F0 9F 99 80`) — one character, no newline, nothing else. In the
grader, `MAKEFUN_OUTPUT_DIR` names the output mount (default
`/output`), and the program writes `/output/entry.txt` the same way.
Every run produces byte-identical output; the program asserts the
single-character gate (1–280 UTF-8 characters, not only white space)
and verifies its own write by reading the file back.

## Layout

- `main.py` — the entry program (root entrypoint)
- `LICENSE` — MIT (SPDX-License-Identifier: MIT)
- `.makefun/owner.json` — wallet claim file for this entry
