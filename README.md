# Best Excuse Wins

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Tiiashtf/makefun-u-cukimbekk-best-excuse-wins-ff0b70e9/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Tiiashtf/makefun-u-cukimbekk-best-excuse-wins-ff0b70e9/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python 3](https://img.shields.io/badge/python-3-blue)

Entry for the make.fun bounty **Best Excuse Wins**
(`u-cukimbekk-best-excuse-wins-ff0b70e9`): a program that writes one
single-sentence excuse for missing a deadline to `/output/entry.txt`
(1–140 characters).

`main.py` stores twelve candidate excuses as setup/turn pairs and scores
each assembled sentence against the published judge brief, in order:
staying on the missed-deadline subject, a specific sayable voice (with the
speaker as the culprit scoring above blaming a machine), surprise over
stock phrases, landing on first reading, and tightness. The highest-scoring
line is written to `/output/entry.txt`.

Run it with:

```sh
python3 main.py
```

It prints the ranked candidates and writes the winning line.
