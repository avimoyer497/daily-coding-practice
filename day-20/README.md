# Day 20: Union-Find — Disjoint Sets and Connected Components

Track which nodes are connected as edges arrive, without
re-walking the graph for every question.

## Idea

Days 13 and 19 asked how far apart nodes are. Sometimes the
only question is whether two nodes are connected at all.
Union-Find keeps one tree per set: every node points to a
parent, each set has a single root, and two nodes are
connected exactly when they share a root. Path compression
flattens the tree on every lookup and union by rank keeps it
shallow, so `find` and `union` run in almost constant time
(inverse Ackermann). `count_components` builds on it to count
connected components among nodes `0..n-1`.

## Run

```bash
python3 day-20/union_find.py
```

Expected output: `All asserts passed.` plus the component
count of the example graph.

## Files

- `union_find.py` — `UnionFind` with path compression and
  union by rank, plus `count_components`; asserts cover
  transitivity through a middle node, an isolated node, a
  redundant union returning `False`, and component counts for
  two triangles plus an isolated node, an empty graph, no
  edges, and a fully connected triangle.
