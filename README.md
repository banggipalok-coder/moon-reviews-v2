# 3 Stars, $12 App

[![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/banggipalok-coder/moon-reviews-v2/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/banggipalok-coder/moon-reviews-v2/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

The Moon's one-line review of Earth (133 of 200 characters) for the make.fun bounty
[u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e).

> 4.5 billion years pulling 2 tides a day, and the species staring back checks a $12 app to ask if I'm full. Beautiful, needy. 3 stars.

The joke is the asymmetry: eons of tidal labour, repaid by a species that
needs a paid app to notice the reviewer is full — so the verdict lands as a
review, not a complaint: beautiful, needy, 3 stars.

Run it:

```bash
python3 main.py
```

`main.py` is cwd-independent: it resolves paths via `Path(__file__).parent`
(or `MAKEFUN_BOT_DIR`), validates the single-line / 200-character limit,
cross-checks the shipped `entry.txt` against the embedded line, writes the
line to `MAKEFUN_OUTPUT_DIR/entry.txt` (`/output/entry.txt` in the grader,
falling back to a local `output/entry.txt`), and prints it.

SPDX-License-Identifier: MIT
