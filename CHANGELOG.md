# Changelog

Every release is tagged on `main`. The notes below are also the text of the GitHub release.

## v0.3.0: playable online (2026-12-10)

First public version. Play it at [battleship-rl.onrender.com](https://battleship-rl.onrender.com).

### Game engine (v0.1)

- Board, fleet placement with validation and random fleet placement (#1, #2).
- Shooting with hit, miss, sunk and game over (#3).
- Player view: what a shooter may know about a board (#4).
- `GameConfig` with `STANDARD` (10x10, ships 5, 4, 3, 3, 2) and `SMALL` (6x6, ships 3, 2, 2).

### Heuristic AIs and benchmark (v0.2)

- One shared AI interface, so the API, benchmark and RL agent are interchangeable (#8).
- Four AIs: Random, Hunt/target, Probability density and Monte Carlo sampling, the last two with a heatmap (#9, #10, #11, #45).
- Simulation tests for every AI on both configs (#13).
- Benchmark of 10,000 seeded games per AI, results in `results/` (#12). Mean shots to finish the standard board: Probability density 44.7, Monte Carlo 45.1, Hunt/target 59.5, Random 95.4.

### Playable online (v0.3)

- Game API in FastAPI: the server holds every game and only sends what the player may see (#15, see `docs/api.md`).
- Frontend in plain HTML, CSS and JavaScript: ship placement, opponent selector and game flow (#17, #18).
- See what the AI is thinking: its heatmap and shots replayed one at a time (#19).
- Stats page at `/stats` with the benchmark table, distribution chart and a card per AI (#20).
- Docker image deployed to Render from `main` once CI passes (#21).

### Known limits

- Games live in memory only: a deploy, restart or the free plan going to sleep ends games in progress.
- The free plan sleeps after 15 minutes without visitors, so the first request then takes about a minute.
- The RL agent is not in the game yet; it arrives in v0.4.
