# checkers-20261207

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/lufeng69/checkers-20261207/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/lufeng69/checkers-20261207/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python — English draughts (American checkers) on the 8x8 board, played through the make.fun environment. Bitboards, alpha-beta search with iterative deepening under a fixed node budget, transposition table, killer/history move ordering and capture quiescence. Deterministic: no clock, no randomness, the same position always gets the same move.

## Rules

Men step and capture diagonally forward only; kings move one square in all four diagonal directions. Captures are compulsory, multi-jumps must be completed, and a man reaching the far rank is crowned and the move ends there. A side with no legal move loses; 40 plies without a capture, or 400 plies, is a draw.

## Engine

- Bitboards for both colours plus a king mask; move generation mirrors the referee exactly.
- Evaluation: material (man 100, king 250), piece-square terms, and a trade term that rewards the side ahead as pieces come off.
- Search: negamax alpha-beta, iterative deepening to a fixed 15,000-node budget per move (an iteration that runs past the budget is dropped whole), transposition table with mate-score adjustment, killer moves and history heuristic, capture quiescence past the horizon.
- The program speaks the environment protocol directly: `POST /game`, `POST /move`, `POST /resign` at `MAKEFUN_ENV_URL`.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Python 3.13, standard library only, no network beyond the environment, no model calls.

---

<sub>Entered on [make.fun](https://make.fun/?ref=kcn5v9j0&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
