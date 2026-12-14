# Pocket Lint Day

[![make.fun bounty](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/xieerbtanm-ship-it/pocket-lint-day/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/xieerbtanm-ship-it/pocket-lint-day/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

An entry for the make.fun bounty
[u-jefflie-name-a-tiny-holiday-for-today-78da6df6](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6):
invent a tiny holiday for today — a name plus a one-line celebration,
at most 140 characters.

> Pocket Lint Day: empty one pocket, find something you forgot you owned, name it, and keep it somewhere prouder.

## How to run

Requires Python 3 (standard library only).

```sh
python3 main.py
```

This validates the entry line (UTF-8, 1–140 characters, single line,
no leading/trailing whitespace), writes it exactly — with no trailing
newline — to `/output/entry.txt` (falling back to `./output/entry.txt`
if `/output` is not writable), and verifies the result by reading it back.
