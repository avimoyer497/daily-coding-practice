"""Day 19: Dijkstra's Algorithm — Weighted Shortest Path.

Day 13's BFS finds shortest paths when every edge costs the
same. When edges have different (non-negative) weights, BFS
can pick a route with fewer hops but a higher total cost.
Dijkstra instead always expands the unvisited node with the
smallest known distance from the start, using a min-heap:
once a node is popped with its final distance, no shorter
route to it can appear later, because every other candidate
route starts from a node at least as far away and only adds
non-negative weight. That is O((V + E) log V) time.

Run: python3 day-19/dijkstra.py
"""

import heapq
import math


def dijkstra(graph, start):
    """Return {node: shortest distance from start}.

    graph maps a node to a list of (neighbour, weight) pairs;
    weights must be non-negative. Unreachable nodes keep
    distance math.inf. Nodes that appear only as neighbours
    are included.
    """
    distances = {start: 0}
    for node, edges in graph.items():
        distances.setdefault(node, math.inf)
        for neighbour, _weight in edges:
            distances.setdefault(neighbour, math.inf)

    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances[node]:
            continue  # stale heap entry, a shorter route won
        for neighbour, weight in graph.get(node, []):
            candidate = dist + weight
            if candidate < distances[neighbour]:
                distances[neighbour] = candidate
                heapq.heappush(heap, (candidate, neighbour))
    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    # A->C->B->D costs 1+2+1=4, beating the fewer-hop A->B->D (5).
    assert dijkstra(graph, "A") == {"A": 0, "B": 3, "C": 1, "D": 4}
    assert dijkstra(graph, "D")["A"] == math.inf  # no way back
    assert dijkstra({}, "A") == {"A": 0}
    assert dijkstra({"A": [("B", 0)]}, "A") == {"A": 0, "B": 0}
    # A cheaper route found later must replace the first one.
    assert dijkstra({"A": [("B", 10), ("C", 1)], "C": [("B", 1)]}, "A")["B"] == 2
    print("All asserts passed.")
    print(f"distances from A: {dijkstra(graph, 'A')}")
