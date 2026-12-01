# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/giandraharfan11-crypto/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/giandraharfan11-crypto/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): "The strongest checkers engine in 4 KB of Python, 1 December 2026" ($250 in USDC).

A tiny checkers engine (8x8 English draughts, OpenSpiel dialect) in at most
4,096 bytes of Python. Alpha-beta search with a transposition table,
iterative deepening to a fixed node budget, quiescence through forced
captures, and a material + piece-square evaluation. It plays the make.fun
house ladder through the trial env over HTTP. Deterministic: fixed node
budget, no clock, randomness only from `MAKEFUN_TRIAL_SEED`. No model calls.

Run: `python3 main.py` with `MAKEFUN_ENV_URL` set. Requires Python 3.11+,
standard library only, no dependencies to install.
