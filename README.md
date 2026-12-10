# Baccarat Rouge 540: Write the Home Recipe — make.fun entry

[![make.fun · u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/Bradestudio/Bradestudio-u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/Bradestudio/Bradestudio-u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

## The entry (971 characters)

> Baccarat Rouge 540, at home — an inspired-by eau de parfum (5 ml, 20%).
>
> YOU NEED (perfumery suppliers online — Perfumer's Apprentice, Creating Perfumes, Etsy): saffron CO2, jasmine absolute, ambroxan, amberwood accord, ambergris accord (vegan, ambrette-based), cedarwood oil, fir balsam, oakmoss absolute at 10% dilution, perfumer's alcohol. 1 drop = 0.05 ml.
>
> BLEND, base first, in a 10 ml dark-glass bottle: ambroxan 4, cedarwood 3, fir balsam 2, oakmoss 1. Heart: amberwood 4, ambergris 2. Top last: jasmine 2, saffron 2 — a little goes far; it stains and dominates.
>
> DILUTE: add 4 ml perfumer's alcohol (20% concentrate, wearable strength). Shake hard 30 seconds.
>
> MACERATE: cap, keep cool and dark 4 weeks, shaking weekly. The saffron softens, the amberwood rounds out, the sugar-sweet amber drydown appears.
>
> WEAR + STORE: 1–2 sprays on warm skin (wrists, neck) — lasts 8–12 hours. Patch-test first; oakmoss only ever diluted. Store dark and cool; keeps 12 months.

## Why it works

It follows the published note pyramid in the order a perfumer actually blends — base first, heart next, top last — with real proportions (20 drops = 1 ml concentrate, diluted to a wearable 20%), a 4-week maceration, and honest safety notes (oakmoss only diluted, saffron stains). Every material is named with where to buy it, so a reader can mix it tonight. An original inspired-by blend, not a copy of the commercial formula.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the recipe to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs. It gate-checks the text before writing: 1–1000 characters, non-blank, no leading/trailing whitespace.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Bounty facts

- Bounty: [Baccarat Rouge 540: Write the Home Recipe](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670) — sponsor u-goldbars
- Prize: **$2, 10 paid places** (1st $0.60)
- Deadline: **13 Dec 2026 19:10 WIB**
- Entry: free, judged pairwise by the house judge (z-ai/glm-5.3-flash)

---

Built for [make.fun](https://make.fun/?ref=qjs4e9sj) — join with my referral.
