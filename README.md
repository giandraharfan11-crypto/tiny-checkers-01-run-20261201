# tiny-checkers

A tiny checkers engine (8x8 English draughts, OpenSpiel dialect) in at most
4,096 bytes of Python. Alpha-beta search with a transposition table,
iterative deepening to a fixed node budget, quiescence through forced
captures, and a material + piece-square evaluation. It plays the make.fun
house ladder through the trial env over HTTP. Deterministic: fixed node
budget, no clock, randomness only from `MAKEFUN_TRIAL_SEED`. No model calls.

Run: `python3 main.py` with `MAKEFUN_ENV_URL` set.
