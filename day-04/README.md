# Day 4: Two Sum

Find two numbers in a list that add up to a target in O(n) time: scan the
list once, remembering each number seen so far in a hash map, and check
whether the complement (`target - number`) is already there.

## Run

```bash
python3 day-04/two_sum.py
```

## How it works

- `two_sum(numbers, target)`: walks the list once. For each value it looks
  up `target - value` in `seen`; on a hit it returns the stored index and
  the current index, otherwise it stores the value's index and moves on.
  Returns `None` when no pair adds up to the target.
- The hash map makes each lookup O(1), so the whole search is O(n) time
  and O(n) space — unlike the O(n²) version that checks every pair.

## Self-test

The script asserts that in `[2, 7, 11, 15]` the targets 9, 18 and 26 give
`(0, 1)`, `(1, 2)` and `(2, 3)`, that 10 has no pair, that empty and
single-element lists return `None`, that `[3, 3]` with target 6 gives
`(0, 1)`, and that negative numbers, zeros and duplicate values are handled,
before printing the examples.
