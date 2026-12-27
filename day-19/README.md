# Day 19: Dijkstra's Algorithm — Weighted Shortest Path

Find the cheapest route from a start node to every other node
in a graph whose edges have non-negative weights.

## Idea

BFS (Day 13) assumes every edge costs the same, so it can pick
a route with fewer hops but a higher total cost. Dijkstra
instead always expands the unvisited node with the smallest
known distance, using a min-heap. Once a node is popped with
its final distance, no shorter route can appear later: every
other candidate starts from a node at least as far away and
only adds non-negative weight. Stale heap entries (a node
pushed again with a better distance) are skipped on pop.
Running time is O((V + E) log V); unreachable nodes keep
distance `math.inf`.

## Run

```bash
python3 day-19/dijkstra.py
```

Expected output: `All asserts passed.` plus the distances
from node A in the example graph.

## Files

- `dijkstra.py` — `dijkstra` with asserts for the classic
  fewer-hops-but-pricier trap, an unreachable node, an empty
  graph, a zero-weight edge, and a cheaper route found later
  replacing the first one.
