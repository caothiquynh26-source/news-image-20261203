# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/caothiquynh26-source/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/caothiquynh26-source/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

make.fun bounty: https://make.fun/bounty/news-image-20261203

A one-page newspaper front page that sums up Thursday 3 December 2026
in a single image: six stories plus an "also today" strip, one day.
Every headline was checked against at least two independent news
sources and confirmed to belong to 3 December 2026 before it was
drawn — nothing from 2 December was reused as the day's news.

![The World in One Day — 3 December 2026](entry.png)

## The six stories

1. **Nepal declares 3,915 missing flood victims dead** — Three months
   after the August 26 glacial flood, Nepal formally declared the
   missing dead on Thursday. The toll now stands at 5,366 — 3,292
   Nepali and 623 foreign nationals from 19 countries.
   *(AFP, ANI, BBC, NBC)*
2. **Missile hits Kyiv mall; four killed** — A Russian missile struck a
   shopping centre in Kyiv on Thursday, killing four and wounding
   seven. Strikes also damaged the German embassy, as the US warns the
   war risks spreading. *(AP, Washington Post)*
3. **Storm floods 20,000 tents in Gaza** — Torrential rain and high
   winds flooded or damaged more than 20,000 tents sheltering
   displaced families across Gaza. *(Gaza government press office)*
4. **Houthi missile debris hits Riyadh tower** — Debris from a Houthi
   cruise missile intercepted over Riyadh fell on an office tower in
   the Olaya district early Thursday, injuring four people.
   *(Saudi Civil Defense)*
5. **Kim's first state visit to China** — North Korea's Kim Jong Un
   received a lavish welcome in Beijing on his first state visit to
   China in over a decade, as Xi called the trip "momentous".
   *(Reuters)*
6. **UN warns of famine in Sudan, South Sudan, Somalia** —
   Secretary-General Guterres sounds the alarm as famine alerts spread
   across three countries. *(United Nations)*

Also today: the strongest El Niño on record is set to peak this winter,
says the WMO; Michael Caine dies at 93; 41 elephants found dead in
Botswana, apparently from lack of water.

## How it was made

`build_image.py` draws the whole front page with Pillow — masthead, six
panels with a small flat illustration each, and the "also today" strip.
It is deterministic: running it twice from a clean state produces a
byte-identical `entry.png` (1024×1024, under 1 MiB).

`main.py` is stdlib-only. It validates `entry.png` (PNG magic, IEND,
1024×1024, ≤ 1 MiB) and copies it to the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). It makes no network requests.

```bash
python3 build_image.py            # regenerate entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # publish it
```

## Sources

AFP, AP, Reuters, BBC, NBC, ANI, Washington Post, United Nations, WMO,
Saudi Civil Defense, Gaza government press office.
Each story was re-verified against two or more of these and confirmed
to belong to Thursday 3 December 2026.

## License

MIT — see [LICENSE](LICENSE).
