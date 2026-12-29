# Day 21: Topological Sort — Ordering with Dependencies

Order tasks so every dependency comes before the thing that
needs it, or report that no such order exists.

## Idea

Days 13, 19 and 20 treated graphs as undirected: distance and
connectivity. Dependencies are directed — build A before B,
take the prerequisite before the course. Kahn's algorithm
repeatedly removes a node with indegree zero (nothing left to
wait for) and appends it to the order, decrementing its
neighbours. If nodes remain but none has indegree zero, they
form a cycle and no valid ordering exists, so the function
returns `None` rather than a partial order. Ties break in
first-seen order, keeping the result deterministic.

## Run

```bash
python3 day-21/topological_sort.py
```

Expected output: `All asserts passed.` plus a valid course
ordering.

## Files

- `topological_sort.py` — `topological_sort` via Kahn's
  algorithm; asserts cover course prerequisites, a diamond
  dependency, a three-node cycle and a self-loop both returning
  `None`, and the empty and no-edge cases.
