# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yunnaysy/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yunnaysy/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

An English-draughts engine for the make.fun tiny-checkers competition.
`main.py` is a makefun-compress pack of a readable Python 3.13 source; it
uses only the standard library and reads no other repository file.

## Engine

- Compulsory-capture move generator, including multi-jumps and crowning.
- Negamax alpha-beta with PVS, iterative deepening and a fixed node budget.
- Transposition table, killer moves, history heuristic and late-move
  reductions.
- Quiescence search over forced captures.
- Evaluation from material, piece-square terms, advancement, mobility and
  a draw-contempt term that pushes only when clearly ahead.

Search is budgeted by nodes. It never reads a clock or uses unseeded
randomness, so a position always gets the same move.

## Size

The packed `main.py` is 3,287 bytes as committed. `LICENSE` (MIT) and this
README keep the whole tree well under the 8,192-byte cap.

## Testing

Using the competition kit's practice harness, the packed build scored a
mean Elo of 1,244 over seven trials; each trial's own thinking time was
between 115 s and 122 s, all under the 130 s target.

## Licence

MIT. Based on the make.fun starter for the tiny-checkers competition.
