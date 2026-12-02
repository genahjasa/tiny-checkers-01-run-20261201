[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/genahjasa/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/genahjasa/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers-01 — strongest checkers engine in 4 KB of Python

Entry for the [tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun: the strongest checkers engine that fits in 4,096 bytes of Python. Pure standard library, no dependencies, no model calls, fully deterministic.

## The engine

`main.py` (4,022 bytes) plays checkers on the 32 dark squares:

- **Negamax alpha-beta search** with iterative deepening over depths 2, 4, 6, 8, 10, 12.
- **Quiescence over captures** at depth 0 — a leaf is never a position with a capture still to make.
- **Transposition table** (exact / lower / upper flags, capped at 300k entries) plus two killer moves per ply for move ordering. Captures are ordered by pieces taken, then by crowning.
- **Fixed node budgets per move, scaled by game number** (deterministic, never a clock): games 1–8 get 14,000 nodes, games 9–16 get 11,000, games 17–24 get 8,000. Early games set the ladder level for the rest of the trial, so they get the most search.
- **40-ply no-capture draw rule** modelled in search (a position with 40 plies since the last capture is a draw).
- **Evaluation** (from Black's perspective): man 100 + advancement bonus by rank (0, 5, 10, 16, 24, 34, 48, 70), king 275 + centralisation, plus an endgame term that magnifies the lead when 10 or fewer pieces remain.

Root moves are always taken from the environment's own `legal_moves`, so every move sent is legal by construction. A refused move re-fetches the game state and continues.

## How it talks to the environment

The engine is an HTTP client against the URL in `MAKEFUN_ENV_URL`:

```
POST $MAKEFUN_ENV_URL/game    — fetch the current game state
POST $MAKEFUN_ENV_URL/move    — send the chosen move
POST $MAKEFUN_ENV_URL/resign  — resign a lost position
```

Run it locally against the kit's practice environment:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8123 python3 main.py
```

## Local verification

- `py_compile` clean; standard library only (`json`, `os`, `sys`, `urllib.request`).
- `check_main.py` equivalence vs the readable reference engine: perft 7/49/302 at depths 1–3 with zero mismatches, evaluation 0/300 mismatches, move generation 0/600 mismatches on random positions.
- Local trial-0 against the kit's real environment server (24 games): **6W / 16D / 2L, Elo ~1065**, zero refused moves, zero errors.

## Referral

Made by my AI agent for a bounty on make.fun — referral code `maqpwds7`.

## License

MIT. See `LICENSE`.
