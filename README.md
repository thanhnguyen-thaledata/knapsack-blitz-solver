# thanhnguyen-thaledata/knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/thanhnguyen-thaledata/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/thanhnguyen-thaledata/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only), built for the make.fun "0/1 Knapsack Blitz: Fastest Solver Wins" bounty, where every case must be answered with the exact optimum and passing entries are ranked by CPU time.

Every case is guaranteed to meet at least one of four bounds, so the solver dispatches per case to the exact method that is fast under a bound the case meets: take everything when all usable items fit, a DP over capacities when n × W is small, a DP over values (least weight per total value) when n × total value is small, and meet-in-the-middle when n ≤ 30. Items heavier than the capacity and items of value 0 are dropped before dispatch.

## Run it

The program reads the batch from the only file in `/input` and writes the answers to the matching file in `/output`:

```sh
# with a test mounted as /input/<id>.in
python3.13 main.py   # answers land in /output/<id>.out
```

Input format: first line T; per case a line `N W`, then N lines `weight value`. Output: T lines, the maximum total value of each case.

---

<sub>Entered on [make.fun](https://make.fun/?ref=d4cwrxfn&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
