[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Alim-14-code/news-image-20261206-r1/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Alim-14-code/news-image-20261206-r1/reward.svg)](https://make.fun/bounty/news-image-20261206)

# THE WORLD TODAY — Saturday, 6 December 2026

One image summing up Saturday 6 December 2026's world news: **40 dated stories across 10 regions and 14 fields**, with a UTC timeline, a numbered world map, and a DATE CHECK box that excludes earlier-day stories.

## The three leads

1. **Fort Hood shooter executed by firing squad** — Nidal Hasan, 56, pronounced dead at 1:17 p.m. CT, the US military's first execution since 1961. (CONFIRMED — CNN / AP)
2. **Bitcoin crashes to $40,833** — lowest since January 2024, ~65% below its $126,200 record. (CONFIRMED — CryptoNews / Reuters)
3. **Russia's massive attack on Kyiv and the Kaniv dam** — 25 cruise missiles shot down, 123 drones and ballistic missiles overnight; 12 killed across Ukraine. (REPORTED — Reuters)

## Stat callouts

- **$40,833** — Bitcoin low
- **1:17 p.m. CT** — Hasan executed
- **25** — missiles down over Kyiv
- **8** — hostages executed, Reko Diq
- **26** — dead, Fujian tunnel fire
- **1.14m** — Gambia voters

## What is inside

- **40 story cards** — 3 big lead panels, 8 mid-size cards, 29 brief cards. Every card carries a headline, a short body, a true date chip, a CONFIRMED / REPORTED / CLAIM badge, and its source.
- **10 regions** — North America (7), Europe (12), Middle East (5), South Asia (1), East Asia (3), Southeast Asia (1), Africa (5), Latin America (3), Oceania (2), World (1).
- **14 fields** — war & security, politics, justice, markets & crypto, sport, tech & AI, space & science, health, disaster, migration, humanitarian, energy, economy, diplomacy.
- **UTC timeline** — from Tianwen-2's 03:59 UTC asteroid sample to Hasan's execution at 19:17 UTC (1:17 p.m. CT).
- **Numbered map** — pins 1–9 mark the regions on a world map, with a legend counting stories per region.
- **DATE CHECK — EXCLUDED** — Michael Caine's death (1 Dec), the Sarov blast (3 Dec), the earlier Kyiv strike (2 Dec), the COP31 collapse (22 Nov), the ICJ Rohingya judgment (19 Nov), and other 2–4 Dec items already covered in yesterday's entry are listed and deliberately not presented as 6 Dec news.
- **TODAY strip** — events scheduled for Sunday 6 Dec itself (World Chess Championship Game 10, the Syed Mushtaq Ali Trophy final, Gambia results) are shown as scheduled, never as results.

## Date honesty

The competition day is Saturday 6 December 2026, but at the time this entry was built the news cycle consisted of events that happened on 5 December (and late 4 December) and were first reported in the 6 December editions. Every story chip shows its **true event date** — nothing from 5 December is relabelled as 6 December. Unverified claims are tagged **CLAIM**, never presented as fact: the cause of the F-16 crash near Hormuz, and Iran's claim that three tankers hit mines.

## How it runs

`render.py` (Python 3 + Pillow) draws `entry.png` (1024×1024, under 1 MiB) deterministically. `main.ts` (Node 22, standard library only) copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`) and reports any gate-limit breach on stderr.

## License

MIT — see `LICENSE`.
