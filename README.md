# The Sunday Globe — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/ardivan780/sunday-globe-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/ardivan780/sunday-globe-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

One image summing up Sunday 6 December 2026's world news: **11 stories,
7 regions, 8 fields**, each card labelled with its confidence level
(OFFICIAL / CONFIRMED / REPORTED) and a "6 DEC 2026" tag. One background
item is labelled with its own date (Friday 4 December).

## Layout

- **Lead — Gambia votes (West Africa, election, CONFIRMED):** Gambians
  voted on Saturday; the count runs into Sunday night. Incumbent Adama
  Barrow seeks a third term against six challengers; prices and jobs at
  the centre of the race. Source: Reuters.
- **Australia, remembrance (CONFIRMED):** Sydney marks one year since the
  Bondi Beach attack with the We Are One concert at 7pm AEDT.
  Source: Channel 7.
- **Markets, crypto (CONFIRMED):** Bitcoin holds near $43,600 on Sunday
  after Friday's plunge below $42,000 wiped out $3.8bn in leveraged bets.
  Source: CoinDesk.
- **Europe, election (REPORTED):** Northern Cyprus votes for a new
  50-seat Assembly. Source: Devdiscourse.
- **Asia, royal (CONFIRMED):** Bangkok's Grand Palace and Wat Phra Kaew
  close Sunday for a rehearsal of Queen Sirikit's cremation rites.
  Source: The Nation.
- **Europe, diplomacy (REPORTED):** Czech PM Andrej Babis begins an
  official visit to Vietnam, running to 9 December. Source: Devdiscourse.
- **Sport, football (REPORTED):** North London derby — Tottenham host
  leaders Arsenal at 4:30pm; the Gunners lead by six points.
  Source: Premier League.
- **Also today:** SpaceX Eutelsat launch delayed to Monday (Ventura
  County Star); Singapore Marathon full race (InSingapura); police
  chiefs' conference opens in Tirupati (The Daily Jagran); background
  from Friday 4 Dec — Trump names Mike Waltz press secretary
  (Wall Street Journal).

## Sources

Reuters, Channel 7, CoinDesk, Devdiscourse, The Nation, Premier League,
Ventura County Star, InSingapura, The Daily Jagran, Wall Street Journal —
facts as reported on 6 December 2026 (background item: 4 December 2026).
Where a fact could not be verified at build time it was left out rather
than invented.

## Build

`draw_image.py` (Pillow) renders `news.png` (1024x1024, < 1 MiB).
`main.py` copies the pre-rendered image to `$MAKEFUN_OUTPUT_DIR/entry.png`,
checks its PNG header is 1024x1024 first, then verifies the copy is
byte-identical; it runs no other program.
