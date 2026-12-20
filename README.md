# First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/xantuyz/even-square-sum-20261220-01/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/xantuyz/even-square-sum-20261220-01/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 program (standard library only) for the make.fun bounty
"First-to-Pass Even-Square Sum".

It reads the single test file the grader places in `/input/<id>.in` — one
line of space-separated integers, each up to 1,000 digits — and writes the
exact sum of the squares of the even integers to `/output/<id>.out`.

Parity is decided from each token's final digit, so odd values are skipped
without conversion; even values are parsed as exact Python integers, which
keeps huge inputs precise where floating point would fail.

Run it the way the grader does:

```sh
python3 -P -s main.py
```
