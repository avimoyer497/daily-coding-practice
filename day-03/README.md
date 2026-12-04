# Day 3: Binary Search

Find a target value in a sorted list in O(log n) time by repeatedly halving
the search interval: compare the target with the middle element, then keep
only the half that can still contain it.

## Run

```bash
python3 day-03/binary_search.py
```

## How it works

- `binary_search(sorted_list, target)`: iterative version. Moves `low` and
  `high` bounds until the target is found or the interval is empty, then
  returns the index or `-1`.
- `binary_search_recursive(sorted_list, target, low, high)`: the same search
  written recursively, with the same return convention.

## Self-test

The script asserts that `7` is at index 3, `1` at index 0 and `15` at index 7
of `[1, 3, 5, 7, 9, 11, 13, 15]`, that `4` and `16` are absent (`-1`), that
searching an empty list returns `-1`, that a single-element list works, and
that the recursive version agrees on `9` (index 4) and `2` (absent), before
printing the examples.
