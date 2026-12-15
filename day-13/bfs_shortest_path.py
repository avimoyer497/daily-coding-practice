"""Day 13: Breadth-First Search — Shortest Path.

In an unweighted graph, breadth-first search (BFS) visits nodes in
rings of increasing distance from the start, so the first time it
reaches the target it has found a shortest path. A queue holds the
frontier; a parent map records how each node was reached, which
lets us rebuild the path. O(V + E) time.

Run: python3 day-13/bfs_shortest_path.py
"""

from collections import deque


def bfs_shortest_path(
    graph: dict[str, list[str]], start: str, target: str
) -> list[str] | None:
    """Return a shortest path from start to target, or None if unreachable."""
    if start == target:
        return [start]
    parent: dict[str, str | None] = {start: None}
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour not in parent:
                parent[neighbour] = node
                if neighbour == target:
                    path = [target]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])  # type: ignore[arg-type]
                    return path[::-1]
                queue.append(neighbour)
    return None


def bfs_distances(graph: dict[str, list[str]], start: str) -> dict[str, int]:
    """Return the distance (in edges) from start to every reachable node."""
    distances = {start: 0}
    queue: deque[str] = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                queue.append(neighbour)
    return distances


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E", "G"],
        "G": ["F"],
        "H": [],  # isolated node
    }
    assert bfs_shortest_path(graph, "A", "A") == ["A"]
    assert bfs_shortest_path(graph, "A", "B") == ["A", "B"]
    assert bfs_shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert bfs_shortest_path(graph, "A", "G") == ["A", "C", "F", "G"]
    assert bfs_shortest_path(graph, "D", "G") == ["D", "B", "E", "F", "G"]
    assert bfs_shortest_path(graph, "A", "H") is None
    assert bfs_shortest_path(graph, "H", "A") is None
    assert bfs_distances(graph, "A") == {
        "A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 2, "G": 3,
    }
    assert bfs_distances(graph, "H") == {"H": 0}
    print("All asserts passed.")
    print(f"bfs_shortest_path(A, G) = {bfs_shortest_path(graph, 'A', 'G')}")
    print(f"bfs_distances(A) = {bfs_distances(graph, 'A')}")
