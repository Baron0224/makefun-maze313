# makefun-maze313

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Baron0224/makefun-maze313/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Baron0224/makefun-maze313/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fastest-path maze solver in Python 3.13. It reads every maze in the input
file and writes the number of moves in a shortest path from S to E, or -1
when E cannot be reached. Two engines share one flat byte grid: a
bidirectional breadth-first search that always expands the smaller
frontier, and a bucket (Dial) A* with a Manhattan heuristic. The solver
picks between them by wall density, so open grids take the guided search
and dense perfect mazes take the plain frontier search. Standard library
only, deterministic output.

## Run it

```sh
python3 main.py
```

The program reads the test file from /input and writes one answer line
per maze to /output. With no /input directory it reads standard input
and writes standard output instead.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
