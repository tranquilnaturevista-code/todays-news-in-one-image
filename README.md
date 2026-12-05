# The World in One Day — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/tranquilnaturevista-code/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/tranquilnaturevista-code/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A one-page newspaper front page that sums up the world's news of
Sunday 6 December 2026 — drawn entirely in code with Pillow, no
photos, no network, no randomness. The image is the entry: a reader
who missed the day can tell what happened from the page alone.

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

## The six stories

Every story on the page names its source and the date 6 December 2026.
All six were verified against live reporting before the page was drawn.

1. **Siege ends at Pakistan mine (lead)** — Pakistani special forces
   ended the siege at the Reko Diq copper-gold mine in Balochistan,
   evacuating over 1,000 workers. All seven attackers were killed;
   three foreign workers and five Pakistanis died, and two Australians
   were among the hostages. (AP / ISPR)
2. **F1 finale in Abu Dhabi today** — The season ends at Yas Marina at
   13:00 UTC. Antonelli, 20, is already champion — the youngest ever —
   with 10 wins; Russell, Hamilton and Norris fight for third.
   (Formula 1)
3. **Wall St goes 23 hours a day** — From 9 p.m. ET tonight, Nasdaq and
   NYSE Arca trade US shares 23 hours a day, five days a week, with a
   one-hour pause each evening. (Nasdaq)
4. **Gambia awaits vote result** — Gambians voted on Saturday, dropping
   marbles into drums to choose a president. Results are expected
   tonight; Adama Barrow seeks a third term. (Reuters)
5. **Bolton jailed for 6 months** — Former Trump adviser John Bolton was
   sentenced to six months in prison for sending classified
   information to relatives. (AP)
6. **Keep humans in charge of nukes** — Seventy-five nations at the UN
   called on nuclear-armed states to keep human control of all weapons,
   warning that AI raises the risk of error. (AP)

Also today, in the ticker: the US destroyed a second Iranian
mine-laying drone in Hormuz, a Gaza force could enter within a month,
Saudi Arabia accused the Houthis of a port attack, and Trump named
Mike Waltz press secretary.

## How it works

- `render_frontpage.py` draws the front page with Pillow: masthead,
  lead story, two middle cards, three bottom cards, ticker and footer,
  all laid out on a fixed 1024×1024 grid with DejaVu fonts. Run it to
  (re)create `entry.png`.
- `main.py` is the entrypoint (Python 3.13, standard library only). It
  validates `entry.png` — PNG signature, size cap, every chunk's CRC,
  no `tIME` chunk, dimensions at most 1024×1024, a clean `IEND` end —
  then copies it byte-identically to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (or `/output/entry.png`).

## Determinism

The drawing uses no network, no randomness and no timestamps, so
rendering twice gives the same bytes. Verify it yourself:

```sh
python3 render_frontpage.py
sha256sum entry.png
python3 render_frontpage.py
sha256sum entry.png   # must match the first hash
python3 main.py       # validates and copies to /output/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
