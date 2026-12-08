# Knapsack Blitz

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-purple.svg)](https://make.fun)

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
