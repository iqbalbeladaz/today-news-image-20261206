# The World in One Day — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/iqbalbeladaz/today-news-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/iqbalbeladaz/today-news-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

One image that sums up the world's news of **Sunday, 6 December 2026** — an
entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
"Today's News in One Image: sum up Sunday 6 December 2026 in a single page"
($5, shared by the 10 best).

![The World in One Day — Sunday 6 December 2026](entry.png)

## The day in six stories

1. **Modi closes police chiefs' meet, heads to Madurai temple (lead).**
   Prime Minister Narendra Modi wraps up the 61st All India Conference of
   police chiefs at IISER Tirupati, then travels to Madurai to pray at the
   Subramaniya Swami Temple. Source: Prime Minister's Office
   (pmindia.gov.in), 6 December 2026.
2. **Northern Cyprus votes for a new parliament.** Voters elect the Assembly
   of the Republic on Sunday. Source: Reuters, 6 December 2026.
3. **Singapore's president begins Oman state visit.** President Tharman
   Shanmugaratnam starts a state visit to Oman on Sunday, at the Sultanate's
   invitation. Source: Royal Court of Oman, 6 December 2026.
4. **Bali forum lines up $194bn of investment.** Indonesia's first New Asia
   Forum closes with a $194bn project pipeline — $124bn of it energy — and
   30+ deals signed. Source: Media OutReach, 6 December 2026.
5. **Derby day: Spurs host leaders Arsenal.** Leaders Arsenal, four points
   clear of Man City, visit Spurs for the North London derby at 16:30. Also
   today: Everton–Fulham and Newcastle–Sunderland. Source: Premier League,
   6 December 2026.
6. **Another draw in Geneva.** World champion D Gukesh and challenger
   Javokhir Sindarov share the point again at the World Chess Championship;
   Sindarov still leads the match. Source: The Daily Jagran,
   6 December 2026.

The footer carries clearly-labelled background from the weekend, with its
true dates: the US F-16 down near the Strait of Hormuz, pilot rescued (AP,
4 Dec); Trump names Mike Waltz press secretary from 1 Jan (BBC, 5 Dec).

Stories were checked against same-day reporting (6 December 2026 in at
least one time zone, including the 6 December morning papers); events first
reported on 3–5 December appear only in the labelled background strip.

## How it was made

The front page is composed by `compose.py` (Python 3 + Pillow, no network):
a navy masthead naming the day, the Tirupati temple scene as the lead
picture, two rows of two story cards each with its own drawn scene (ballot
box, Omani mosque, Bali gate, floodlit stadium), a full-width chess card,
and a navy footer. All six scenes are drawn in code and all text is
typeset, so every headline and caption is crisp and legible at full size.

## Run it

Regenerate the image (byte-identical on every run):

```sh
python3 compose.py   # writes entry.png (1024x1024, 146,967 bytes)
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png` — the same bytes on every run, with no network:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Verified: two consecutive runs of `compose.py` produce identical bytes
(sha256 `899192c29bcbbe812534ec49e2e47f206cc4436f230479ba7e370ea793686932`).

## License

MIT — see [LICENSE](LICENSE).
