"""Day 20: Union-Find — Disjoint Sets and Connected Components.

Days 13 and 19 asked how far apart nodes are. Sometimes the
only question is whether two nodes are connected at all, and
the graph keeps growing edge by edge. Union-Find answers that
without re-walking the graph: every node points to a parent,
each set has one root, and two nodes are connected exactly
when they share a root. Path compression flattens the tree on
every lookup and union by rank keeps it shallow, so both
operations run in almost constant time (inverse Ackermann).

Run: python3 day-20/union_find.py
"""


class UnionFind:
    """Disjoint sets over hashable elements, added on demand."""

    def __init__(self):
        self.parent = {}
        self.rank = {}
        self.sets = 0  # number of disjoint sets

    def add(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0
            self.sets += 1

    def find(self, x):
        """Return the root of x's set, compressing the path."""
        self.add(x)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge the sets of a and b. False if already merged."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.sets -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def count_components(n, edges):
    """Components among nodes 0..n-1 joined by undirected edges."""
    uf = UnionFind()
    for i in range(n):
        uf.add(i)
    for a, b in edges:
        uf.union(a, b)
    return uf.sets


if __name__ == "__main__":
    uf = UnionFind()
    assert uf.union("A", "B") is True
    assert uf.union("B", "C") is True
    assert uf.connected("A", "C")  # transitive through B
    assert not uf.connected("A", "D")  # D is its own set
    assert uf.union("A", "C") is False  # already one set
    assert uf.sets == 2  # {A, B, C} and {D}
    # Two triangles plus an isolated node: 3 components.
    assert count_components(7, [(0, 1), (1, 2), (2, 0),
                                (3, 4), (4, 5)]) == 3
    assert count_components(0, []) == 0
    assert count_components(3, []) == 3
    assert count_components(3, [(0, 1), (1, 2), (0, 2)]) == 1
    print("All asserts passed.")
    print(f"components: {count_components(7, [(0, 1), (1, 2), (3, 4)])}")
