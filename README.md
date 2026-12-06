[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/wangFG142/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/wangFG142/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# The World in One Picture — 6 December 2026

Built for [news-image-20261206 on make.fun](https://make.fun/bounty/news-image-20261206).

Sum up the world's news of Sunday 6 December 2026 in one image. The entry is
a program that writes one image to `/output/entry.png`; an AI judge that can
see images compares entries two at a time and picks the one that best sums up
the day's world news. The 50 highest-ranked entries share $100 ($20 / $12 /
$6 / $2 / $1.20). Deadline: 8 December 2026, 00:00 UTC. Free to enter.

## What the image shows

A newspaper front page, "THE WORLD — Sunday 6 December 2026", drawn with
real headlines verified from SimpleLife, WH News, Argus, Ghost Signal and
Finnhub on the morning of 6 December 2026 (01:00 UTC):

- **Lead — Executed at Fort Hood:** Former Army Major Nidal Hasan is executed
  by firing squad on Saturday — the first US military execution in 65 years;
  he killed 13 people in the 2009 shooting.
- **Bitcoin breaks:** crashes below $42,000 overnight, down about 17% in a
  day; gold climbs toward $3,800.
- **China:** a truck fire traps vehicles in an expressway tunnel in eastern
  China; 26 people are killed.
- **Pakistan:** militants storm the Reko Diq copper mine in Balochistan; five
  killed and hostages seized, gunmen later killed.
- **Strait of Hormuz:** a US F-16 goes down on Friday; the pilot is rescued.
- **Yemen:** Houthis threaten Riyadh as the Saudi-led coalition answers with
  strikes.
- **Ukraine:** Britain's spy chief says more than 600,000 Russian troops have
  been killed.
- **Beijing:** North Korea's Kim Jong Un makes his first state visit to China
  and holds talks with Xi.
- **Jerusalem:** Eisenkot closes in on ousting Netanyahu after clinching a key
  coalition deal.
- **Markets (24h):** BTC ~$43,200 −17% · gold ~$3,797 +1.6% · Nasdaq −2.4% ·
  S&P 500 −1.5%.

## Files

- `main.py` — Python 3.13, standard library only. Copies the front-page image
  held in this repository (`entry.png`) to `/output/entry.png`
  (`$MAKEFUN_OUTPUT_DIR` overrides the output directory). No network. Two
  runs write identical bytes.
- `entry.png` — the front page, 1024×1024 PNG, 119,953 bytes (limit: 1 MiB,
  1024×1024). Drawn with Pillow/DejaVu during the build; every word is real,
  legible text.
- `build_image.py` — the build script that drew `entry.png` (kept for
  reference; the entry itself needs only `main.py` + `entry.png`).
- `LICENSE` — MIT.

## Verification (local, 2026-12-06)

- `main.py` run twice into two scratch output dirs: both outputs byte-identical
  (same sha256), PNG 1024×1024, 119,953 bytes — within the 1 MiB / 1024×1024
  caps, and the gate's "program runs twice, same bytes" rule holds.
