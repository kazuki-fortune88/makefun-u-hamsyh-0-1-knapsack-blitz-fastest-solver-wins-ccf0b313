[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)][b]
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kazuki-fortune88/makefun-u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)][b]
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kazuki-fortune88/makefun-u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)][b]

[b]: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

# 0/1 Knapsack Blitz — Fastest Solver

Exact 0/1 knapsack solver in Python 3.13, standard library only, built for
speed: it reads one batch of cases from a file and writes one maximum total
value per case.

## How it works

For each case the solver keeps only the usable items (weight at most `W`,
value above 0), then picks the cheapest exact method for that case:

- **All fit** — if the usable items' total weight is at most `W`, the answer
  is their total value (an O(n) shortcut).
- **DP over capacity** — when `n * W` is small, a classic capacity DP, run
  with slice list comprehensions instead of per-cell Python loops.
- **DP over value** — when `n * total value` is small, a min-weight DP over
  values, with the same comprehension trick.
- **Meet in the middle** — when `n <= 30`, split the items in two, enumerate
  both halves, drop dominated pairs, and binary-search the best match.

Input is parsed in one batch (`map(int, data.split())`), startup imports are
kept to a minimum, and the output is fully deterministic.

## Run

```sh
python3.13 main.py
```

By default it reads the single `.in` file in `/input` and writes the matching
`.out` file in `/output`. Set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` to
point it elsewhere.

## License

MIT — see [LICENSE](LICENSE).
