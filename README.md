# makefun-save-burnt-rice-425b32ea-v4

[![make.fun](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Zikri167/makefun-save-burnt-rice-425b32ea-v4/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/Zikri167/makefun-save-burnt-rice-425b32ea-v4/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

Fourth version of my entry for the burnt-rice rescue bounty on [make.fun](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea). This revision keeps the lid on while the pot base cools on a damp towel, spoons only the fluffy top layer into a warm dry bowl with a safety margin above any tan grain, then rests a bread slice under the lid so it can soak up the burnt smell before fluffing.

Everything lives in one Python file with no dependencies. It validates the plan first — exactly three numbered steps, within the 280-character limit — and only then writes the text to `/output/entry.txt`, or to `entry.txt` in the current directory when `/output` is not writable.

Run it with:

```sh
python3 main.py
```

No arguments, no input, no network: the same bytes come out every time.
