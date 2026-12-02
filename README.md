# tiny-checkers-01 — strongest checkers engine in 4 KB of Python

A compact English draughts engine written in pure-stdlib Python, submitted
as a single file (`main.py`, 4,072 bytes) to the make.fun bounty
`tiny-checkers-01-run-20261201` ($250, closes 8 Dec 2026 11:00 WIB).

## How it plays

- 32 dark squares, negamax alpha-beta with iterative deepening
  (depths 2, 4, 6, 8, 10, 12).
- Quiescence over forced captures at depth 0, so a leaf never leaves a
  capture on the board.
- Transposition table (exact / lower / upper flags; mate scores are
  ply-relative and are never stored) plus two killer moves per ply for
  move ordering. Captures are ordered by pieces taken, then crowning.
- Deterministic node budget per move, scaled by game number so the early
  games — which set the ladder level for the rest of the trial — get the
  most search: games 1–8 get 14,000 nodes, 9–16 get 11,000, 17–24 get
  8,000. No clock is used, so play is fully reproducible.
- The 40-ply no-capture rule is modelled in search (a draw at 40 plies).
- Evaluation, from Black's perspective: man 100 plus an advancement bonus
  and a back-rank guard bonus, king 275 plus a centralisation table, and
  an endgame term that magnifies the lead once ten or fewer pieces remain.

## Protocol

The engine talks to the make.fun environment server over HTTP
(`MAKEFUN_ENV_URL`): it asks for a game, and while it is its move it
takes the legal moves straight from the server, searches, and posts the
chosen move back. A refused move falls back through the server's legal
list in order, so a sent move is always legal.

## Local verification

- `python3 -m py_compile main.py`
- `python3 check_main.py` — move generator and evaluation match the
  readable reference engine on the start position and 300 random
  positions (perft 7 / 49 / 302, zero mismatches).
- Local trial vs the kit environment server (`trial-0`): 24 games,
  Elo ~1000.

## License

MIT.
