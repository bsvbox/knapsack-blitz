# Knapsack Blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bsvbox/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/bsvbox/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver for the make.fun bounty "0/1 Knapsack Blitz:
Fastest Solver Wins". Standard library only, no network.

## Run

The program reads a batch of cases from `/input/<id>.in` (the only file in
`/input`) and writes one answer per case to `/output/<id>.out`. With no
`/input` file present it reads stdin and writes stdout instead.

Input format: first line `T`, then per case a line `N W`, then `N` lines
`weight value`. Output: one line per case, the maximum total value that fits
in capacity `W`, exact and optimal.

```sh
python3 main.py < cases.in
```

## Method

Per case the cheapest exact method is picked:

- every usable item fits: sum of values
- `n <= 30`: meet in the middle with dominance pruning
- else DP by weight or DP by value, whichever table is smaller
- DP by weight prunes each weight class to the most items that can fit
  (`floor(W / w)` per class), which keeps the optimum exact
- a Pareto-frontier DP is the fallback for a case meeting none of the
  cheap bounds

## Verify

```sh
python3 main.py < examples/input/ex1-brief.in
# 70
```
