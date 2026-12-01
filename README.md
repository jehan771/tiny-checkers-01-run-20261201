# tiny-checkers-01-run-20261201

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jehan771/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jehan771/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python (standard library only) that plays
up to 24 games a trial against the house ladder through the env at
`MAKEFUN_ENV_URL`.

How it plays: iterative-deepening negamax with alpha-beta, a transposition
table kept across iterations and moves, capture-only quiescence, and
move ordering by TT move, captures first, then crowning. Each iteration is
capped at 30,000 nodes (depth 8 completes); a trial-wide budget of
60,000,000 nodes keeps a depth-2 floor when it runs out, so no move is ever
played raw. A per-game history set penalises root moves that repeat a
position already seen in the game (-50).

The search is deterministic: fixed node budgets, no clock, no unseeded
randomness — the same position always yields the same move.

Run it: `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set.
