# Day 9: Climbing Stairs

Count the distinct ways to climb a staircase of `n` steps when each move
climbs 1 or 2 steps.

## Idea

`ways(n) = ways(n-1) + ways(n-2)`, with `ways(0) = 1` and `ways(1) = 1` —
the Fibonacci recurrence. The iterative solution runs in O(n) time and
O(1) space; a memoised recursive version is included for comparison.

## Run

```bash
python3 day-09/climbing_stairs.py
```

Expected output: `All asserts passed.` plus `climb_stairs(10) = 89`
and `climb_stairs(20) = 10946`.

## Files

- `climbing_stairs.py` — `climb_stairs` (iterative) and
  `climb_stairs_recursive` (memoised), with asserts for n = 0..10, 20, 30
  and a negative-input check.
