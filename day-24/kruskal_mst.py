"""Day 24: Kruskal's Algorithm — Cheapest Network That Connects Everything.

Given weighted edges, pick the cheapest set that connects every
node with no cycles: a minimum spanning tree. Kruskal's idea is
greedy and simple — sort edges cheapest first, take each one
unless it would form a cycle. "Would form a cycle" is exactly
"both ends are already connected", which is what Day 20's
union-find answers in almost O(1) per edge.

Run: python3 day-24/kruskal_mst.py
"""


class UnionFind:
    """Disjoint sets with path compression and union by rank."""

    def __init__(self, items):
        self.parent = {item: item for item in items}
        self.rank = {item: 0 for item in items}

    def find(self, item):
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != root:  # compress the path
            self.parent[item], item = root, self.parent[item]
        return root

    def union(self, a, b):
        """Merge the sets of a and b; False if already connected."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal(nodes, edges):
    """Return (tree_edges, total_weight) for a minimum spanning tree.

    edges are (weight, u, v) triples. Raises ValueError if the
    graph is disconnected, since then no spanning tree exists.
    """
    nodes = list(nodes)
    if not nodes:
        return [], 0
    uf = UnionFind(nodes)
    tree, total = [], 0
    for weight, u, v in sorted(edges):
        if uf.union(u, v):  # different components: safe to take
            tree.append((weight, u, v))
            total += weight
            if len(tree) == len(nodes) - 1:
                break
    if len(tree) != len(nodes) - 1:
        raise ValueError("graph is disconnected: no spanning tree")
    return tree, total


if __name__ == "__main__":
    # Four towns; the cheapest links form a tree, the pricey
    # diagonal and the cycle-closing edge are skipped.
    towns = ["A", "B", "C", "D"]
    roads = [
        (1, "A", "B"),
        (2, "B", "C"),
        (3, "A", "C"),   # would close a cycle A-B-C
        (4, "C", "D"),
        (10, "A", "D"),
    ]
    tree, total = kruskal(towns, roads)
    assert tree == [(1, "A", "B"), (2, "B", "C"), (4, "C", "D")]
    assert total == 7

    # A single node needs no edges; equal weights are fine.
    assert kruskal(["only"], []) == ([], 0)
    assert kruskal([], []) == ([], 0)
    tree, total = kruskal([1, 2, 3], [(5, 1, 2), (5, 2, 3), (5, 1, 3)])
    assert len(tree) == 2 and total == 10

    # Disconnected input has no spanning tree.
    try:
        kruskal(["A", "B", "C"], [(1, "A", "B")])
    except ValueError:
        pass
    else:
        raise AssertionError("disconnected graph should raise")

    print("All asserts passed.")
    print(f"tree: {tree}, total weight: {total}")
