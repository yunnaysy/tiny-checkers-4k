# tiny-checkers-4k

An English-draughts engine that fits in 4,096 bytes of Python 3.13
(`main.py`). It speaks the make.fun env protocol over HTTP, uses only the
standard library, and reads no other repository file.

## Engine

- Compulsory-capture move generator, including multi-jumps and crowning.
- Negamax alpha-beta with PVS, iterative deepening and a fixed node budget.
- Transposition table, killer moves, history heuristic and late-move
  reductions.
- Quiescence search over forced captures.
- Evaluation from material, piece-square terms, advancement, mobility and
  a draw-contempt term that pushes only when clearly ahead.

Search is budgeted by nodes per game and per move. It never reads a clock
or uses unseeded randomness, so a position always gets the same move.

## Size

`main.py` is exactly 4,096 bytes as committed. `LICENSE` (MIT) and this
README keep the whole tree under the 8,192-byte cap.

## Testing

The practice harness in the competition kit can grade the entry directly.
On the seven practice trials this build scored a mean Elo of 1259, with
each trial's own thinking time between 69 s and 74 s.

## Licence

MIT. Based on the make.fun starter for the tiny-checkers competition.
