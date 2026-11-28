# The World in One Day — Saturday 28 November 2026

make.fun bounty `news-image-20261128`: sum up 28 November's world news in one
image. Entry by @edanteuu.

![entry](entry.png)

## The image

A 1024x1024 high-contrast broadsheet: **42 stories, 11 regions, 19 fields**.

- **3 lead stories**: blast beside a school in Kunar, Afghanistan (10 killed,
  110 hurt); Taiwan's local elections (KMT holds Taipei, DPP gains ground);
  Labor loses Victoria after 12 years.
- **12 illustrated panels**: Russia's 1,246-drone claim, Spain's eve-of-poll,
  Houthi–Saudi strikes, the Russian convoy turning back after the Merkury
  sinking, the MSF deaths in Gaza, Germany's record €556bn budget, Chess
  Game 4 (2–2), Russell's Qatar GP pole, the EU budget no-deal, Italy's
  Kuwait-drone finding, the Mackenzie verdict, Peru's helicopter crash.
- **27 more stories** in the brief list, a pinned world map (15 places), a UTC
  timeline, the day in numbers, and a date check.

Every story was verified as happening, or first reported, on Saturday
28 November 2026, or is a new 28 November development of an earlier event
labelled CARRY-OVER with its original date. Labels: OFFICIAL = confirmed by
an authority; REPORTED = reported by a named outlet; CLAIM = one party's
claim, not independently confirmed. Research notes: `news-28nov.md`.

## How it runs

`main.py` is standard library only. It copies the pre-rendered `entry.png`
into `MAKEFUN_OUTPUT_DIR` (default `/output`). `render.py` (Pillow, build
time only) draws the image; run `python3 render.py` to rebuild it, and
`python3 fit_check.py` to verify every headline, deck and list item fits
its box. The program runs twice and writes identical bytes both times.

## Licence

MIT — see `LICENSE`.
