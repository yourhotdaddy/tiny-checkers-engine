# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yourhotdaddy/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yourhotdaddy/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python (standard library only). It plays English draughts exactly as the contest env rules it — forward-only captures for men, crowning ends the move, draw at 40 plies without a capture — with a negamax alpha-beta search: iterative deepening under a fixed node budget — 3,200 nodes, rising to 9,500 in king endgames (never a clock, so replays play the same moves), a transposition table, capture quiescence, and a piece-square evaluation with advancement and centre terms, kings valued and centralised more strongly in v2. `main.py` is the whole engine: it talks to the env at `MAKEFUN_ENV_URL` over HTTP and plays every game of the gauntlet.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rizky-toengkagie&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
