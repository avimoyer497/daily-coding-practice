"""Day 21: Topological Sort — Ordering with Dependencies.

Days 13, 19 and 20 treated graphs as undirected: distance and
connectivity. Dependencies are directed — build A before B, take
the prerequisite before the course — and the question becomes an
ordering that respects every arrow. Kahn's algorithm repeatedly
removes a node with no incoming edges (nothing left to wait for)
and appends it to the order. If nodes remain but none has indegree
zero, they form a cycle and no valid ordering exists, so the
function returns None instead of a partial order.

Run: python3 day-21/topological_sort.py
"""

from collections import deque


def topological_sort(nodes, edges):
    """Order `nodes` so every edge u -> v puts u before v.

    Returns the ordering as a list, or None if the edges contain
    a cycle. Nodes mentioned only in `edges` are included too.
    Ties break in the order nodes were first seen, so the result
    is deterministic.
    """
    adjacency = {}
    indegree = {}

    def add(node):
        if node not in adjacency:
            adjacency[node] = []
            indegree[node] = 0

    for node in nodes:
        add(node)
    for u, v in edges:
        add(u)
        add(v)
        adjacency[u].append(v)
        indegree[v] += 1

    ready = deque(node for node in adjacency if indegree[node] == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for nxt in adjacency[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)

    if len(order) != len(adjacency):
        return None  # leftover nodes are stuck in a cycle
    return order


if __name__ == "__main__":
    # Course prerequisites: maths and programming before algorithms,
    # algorithms before the capstone.
    order = topological_sort(
        ["maths", "programming", "algorithms", "capstone"],
        [("maths", "algorithms"), ("programming", "algorithms"),
         ("algorithms", "capstone")],
    )
    assert order.index("maths") < order.index("algorithms")
    assert order.index("programming") < order.index("algorithms")
    assert order.index("algorithms") < order.index("capstone")
    # A diamond: A first, D last, B and C in between either way.
    diamond = topological_sort([], [(1, 2), (1, 3), (2, 4), (3, 4)])
    assert diamond[0] == 1 and diamond[-1] == 4
    assert set(diamond[1:3]) == {2, 3}
    # A cycle has no valid ordering.
    assert topological_sort([], [("a", "b"), ("b", "c"), ("c", "a")]) is None
    # A self-loop is a cycle too.
    assert topological_sort([], [("x", "x")]) is None
    # Edge cases: nothing to order, and isolated nodes keep input order.
    assert topological_sort([], []) == []
    assert topological_sort(["a", "b", "c"], []) == ["a", "b", "c"]
    print("All asserts passed.")
    print(f"order: {order}")
