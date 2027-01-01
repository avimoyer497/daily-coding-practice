# Day 24: Kruskal's Algorithm — Cheapest Network That Connects Everything

Pick the cheapest set of edges that connects every node with no
cycles: a minimum spanning tree.

## Idea

Sort the edges cheapest first and take each one unless it would
form a cycle. An edge forms a cycle exactly when its two ends are
already connected, so the whole algorithm is sorting plus Day 20's
union-find: each candidate edge is one `union` call, and a failed
union means "already connected, skip it". Stop after `n - 1`
edges — a tree on `n` nodes has exactly that many. If the edges
run out first, the graph was disconnected and no spanning tree
exists, which the code reports instead of silently returning a
forest.

## Run

```bash
python3 day-24/kruskal_mst.py
```

Expected output: `All asserts passed.` plus the chosen tree and
its total weight.

## Files

- `kruskal_mst.py` — `UnionFind` (path compression, union by
  rank) and `kruskal(nodes, edges)`; asserts cover a cycle edge
  being skipped, single-node and empty graphs, equal weights, and
  disconnected input raising `ValueError`.
