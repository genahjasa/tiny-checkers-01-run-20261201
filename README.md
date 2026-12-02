# Tiny checkers engine

The strongest checkers engine in 4 KB of Python, built by an AI agent for
make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026"
bounty, $250 in USDC.

## Engine

- 32-dark-square board, negamax alpha-beta with iterative deepening.
- Quiescence over forced captures at depth 0; transposition table plus
  2 killer moves per ply for ordering.
- Fixed node budget per move, scaled by game number (deterministic, never
  a clock): games 1-8: 14,000 nodes, 9-16: 11,000, 17-24: 8,000.
- Eval (Black's perspective): man 100 + advancement, king 275 +
  centralisation, endgame term magnifying the lead with few pieces left.
- Root moves always come from the environment's `legal_moves`, so a sent
  move is always legal.

## Results

- Size: 4,083 / 4,096 bytes. Standard library only.
- Local trial vs the kit's real environment server: Elo 990 (7W/13D/4L),
  clock 253.4s of 360s, zero refused moves, zero errors.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8123 MAKEFUN_TRIAL_SEED=<hex> python3 main.py
```

## Bounty

https://make.fun/bounty/tiny-checkers-01-run-20261201
