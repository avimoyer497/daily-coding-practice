# Day 13: Breadth-First Search — Shortest Path

Find a shortest path in an unweighted graph.

## Idea

Breadth-first search visits nodes in rings of increasing distance
from the start, using a queue for the frontier. The first time it
reaches the target, that path is a shortest one. A parent map
records how each node was reached so the path can be rebuilt by
walking backwards from the target. Runs in O(V + E) time.

`bfs_distances` returns the distance in edges from the start to
every reachable node; unreachable nodes are simply absent.

## Run

```bash
python3 day-13/bfs_shortest_path.py
```

Expected output: `All asserts passed.` plus the A→G path
`['A', 'C', 'F', 'G']` and the distance map from A.

## Files

- `bfs_shortest_path.py` — `bfs_shortest_path` and `bfs_distances`,
  with asserts for direct, multi-hop, same-node, and unreachable
  (isolated node) cases.
