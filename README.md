# news-26-b71-numbers — The World in One Page (Layout V69)

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b71-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b71-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up world news on **Thursday 26 November 2026** — exactly
**50 stories**: 3 heroes + 10 cards + 37 ALSO items.

## Layout V69

Masthead → DATE CHECK (2 lines) → LEFT 30% rail: ALSO as one full-height
vertical column (37 items) → RIGHT 70%: 3 stacked hero bands, cards 2×5,
map strip with 12 pins + PIN INDEX, timeline strip, footer with the tag
legend and sources. No earlier layout used ALSO as a full-height left rail.

## Heroes

1. **Macy's 100th Thanksgiving Parade postponed** — first weather delay
   ever; storm gusts to 60 mph push the NYC spectacle to Sat 28 Nov,
   08:30 ET.
2. **IRGC claims 2 tankers hit by mines** — supertanker carrying 2M
   barrels said ablaze near Khasab; claim unverified.
3. **Markets rebound as tariff salvo lands soft** — STOXX +1.6%,
   MSCI +0.4%; Trump's 14-partner tariffs won't stack on July duties.

Tags: `[C]` CONFIRMED · `[R]` REPORTED · `[CL]` CLAIM / 25 NOV EVENT.
Every 25 Nov event is marked `[CL]` + "25 Nov". The DATE CHECK lists
stories deliberately left out (COP31 fail 22 Nov, Shenzhou-24 25 Nov,
Dow over 50,000 24 Nov, Huawei verdict 24 Nov).

## Map

12 pins at the real lon/lat of their stories (NYC, Khasab, Kyiv, Bogor,
Jerusalem, Pyongyang, London, Moscow, Bangkok, Riyadh, Oslo, Delhi),
each with a label placed clear of every dot (≥9px from dot edge) and a
PIN INDEX naming the story behind each number.

## Files

- `gen.py` — Pillow renderer (build time only). Every string is measured
  with real font metrics; asserts cover story counts (3+10+37),
  duplicate-story scan, tag rules, forbidden phrases, pin/dot/label
  geometry and a red-pixel scan of label boxes.
- `main.py` — stdlib-only entry point. It only copies the committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR`; it never runs `gen.py`.
- `entry.png` — the graded image, 1600×2700.

## Verification

- `entry.png` sha256:
  `300bb091361ba96055b461c6f46d4fc660d4a5cff71b4f2b4248fb0811427f4e`
- `entry.png` size: 406668 bytes
- `python3 gen.py` — all asserts pass, 50 stories (3+10+37).
- Stdlib-venv simulation (venv without Pillow, different cwd, empty
  output dir, read-only repo copy) — `main.py` copies `entry.png`
  and verifies size + PNG magic.

## License

MIT — see `LICENSE`.
