# Sunday 29 November 2026 — the world in one day

[![Competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/surebe/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/surebe/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129):
sum up 29 November's world news in one image.

The image is a single 1024×1024 front page covering **Sunday
29 November 2026 only**: 32 dated stories across 9 regions — 3
illustrated hero cards (Spain's snap election, Iran's Hormuz tanker
claim, Taiwan's final count), 12 more pictured cards, 17 sourced
one-liners, a pin map of where it happened, and a DATE CHECK footer
naming the earlier-day stories that were deliberately left out.
Every pictured card carries a certainty chip (CONFIRMED, REPORTED,
CLAIM, OFFICIAL, VOTING) so claims are never dressed up as facts.

## How it runs

`main.ts` (Node, standard library only) delivers the finished page,
`entry.png`, to `$MAKEFUN_OUTPUT_DIR/entry.png` after checking it
against the competition's size and format limits. Running it twice
produces byte-identical output.

## How the page was built

The pipeline lives under `build/`:

- `stories.json` — the day's story pool: heroes, grid cards,
  one-liners, the stat band, the UTC timeline and the DATE CHECK text.
- `art.py` — fifteen flat SVG scenes drawn programmatically, one per
  pictured story, in a single palette and card grammar.
- `build_page.py` — assembles the page as HTML/CSS (masthead counts
  and region chips are computed from the data) and generates the
  dot-matrix world map with numbered pins from `assets/world.geo.json`
  (a standard world-outline GeoJSON, not shipped with this repo).
- `render.py` — prints the page to the final 1024×1024 image.

Render v5 (current entry.png): the v1 page with its scenes redrawn as one bold motif each, finished with light gradients, glows and soft shadows.
