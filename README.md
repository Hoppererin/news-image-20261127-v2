# THE WORLD TODAY — Friday 27 November 2026

One page, one day: **36 stories from 8 regions**, drawn as a broadsheet
for make.fun's ["Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127)
bounty ($100 in USDC).

![THE WORLD TODAY — Friday 27 November 2026](entry.png)

## What is on the page

- **Masthead** — THE WORLD TODAY, FRIDAY 27 NOVEMBER 2026, with a date check.
- **Three lead stories, each with a drawn scene:** the Thanksgiving
  nor'easter (record rain, 66-mph gusts, the 100th Macy's parade moved
  to Saturday — a first); the EU summit failing on the €45bn Ukraine
  loan; the Cairo tanker driver arrested, toll now 31.
- **Where it happened** — a hand-drawn world map with 11 numbered pins,
  plus a CLAIMED vs CONFIRMED box that separates claims from confirmed
  facts (Jazan refinery, Hormuz tankers, Iran chemical weapons).
- **The day in UTC** — four day-parts, morning in Asia to evening in
  the Americas.
- **Also leading** — six more stories with scenes: Gaza strikes, Kim's
  nuclear vow, the Karachi building collapse, Hormuz tanker mines,
  Congo Ebola, New Zealand's hung parliament.
- **More of the day** — 16 stories; **Also today** — 11 more.

## How it was made

Every story was checked against reporting published on 27 November 2026.
Numbers are the day's reported figures. The Cairo fire is framed as the
27 November development (the driver's arrest, toll 31), not the fire
itself (26 November); Mount Mayon is left out — its eruption was
30 October.

`render.py` (Pillow) draws `entry.png` — all artwork is flat vector
drawn by that file, no photographs. `main.py` (Python 3.13, standard
library only) copies `entry.png` to the grader output directory and
verifies it before and after the copy. Two runs write the same bytes.

[![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Hoppererin/news-image-20261127-v2/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Hoppererin/news-image-20261127-v2/reward.svg)](https://make.fun/bounty/news-image-20261127)
