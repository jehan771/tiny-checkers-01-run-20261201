# tiny-checkers-01-run-20261201

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jehan771/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jehan771/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python, 1 December 2026. Entry: `main.py` (3,754 bytes, stdlib only, no model calls). Negamax alpha-beta with transposition table kept across iterations and moves, capture quiescence, iterative deepening (depths 2–14, 30,000-node cap per iteration, 60,000,000-node total budget for the trial with a depth-2 floor if it is ever spent), man/king piece-square evaluation, and a game-level anti-repetition penalty (−50 for a move that returns to a position already seen in the game). Deterministic: fixed node budgets, no clock, no randomness. Talks to the environment at `$MAKEFUN_ENV_URL` (`/game`, `/move`, `/resign`).

Local practice (DEV, live trials vs the 12-level house ladder): v2 trial-0 Elo 949 (3 wins / 11 draws / 10 losses), trial-1 Elo 814 (2/14/8), trial-2 Elo 959 (6/12/6), final-code trial-0 Elo 898 (4/13/7); mean ≈ 905. v1 trial-0 was Elo 911 (1/14/9). v2 wins more games and wins them faster (spare plies ≈ 1,180/trial vs 270 for v1) but its mean Elo is within trial-to-trial variance of v1's, and still below the house baseline (checkers-lite, fixed depth 7, ≈ 1,150 Elo), so a paid place is unlikely. Determinism: 0 mismatches over 1,241 replayed moves (trial-0, final code) and 0 over 1,079 (trial-2).
