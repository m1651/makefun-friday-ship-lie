# The Friday Ship Lie-Off

[![The Friday Ship Lie-Off](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/m1651/makefun-friday-ship-lie/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/m1651/makefun-friday-ship-lie/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

One line, 140 characters or fewer: the most convincing lie a developer tells
themselves right before shipping on a Friday — the one that gets the button
pushed.

## The line

> The tests are green, the diff is tiny, and if it breaks over the weekend, Monday-me is basically a stranger who loves a mystery.

## How it works

`main.py` (Python standard library only, no third-party imports) writes that
single line to `/output/entry.txt` and reads it back to confirm the file on
disk holds exactly the line. The line is 128 characters, inside the 140
character gate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
