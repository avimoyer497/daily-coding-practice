# Day 12: Maximum Subarray (Kadane's Algorithm)

Find the contiguous subarray with the largest sum.

## Idea

Scan once, keeping the best sum of a subarray ending at the current
position: either extend the previous subarray or start fresh at the
current value, whichever is larger. Track the best seen anywhere.
This is Kadane's algorithm — O(n) time, O(1) extra space. An
all-negative input returns the single largest (least negative)
element, since the subarray must be non-empty.

## Run

```bash
python3 day-12/max_subarray.py
```

Expected output: `All asserts passed.` plus
`max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) = 6`.

## Files

- `max_subarray.py` — `max_subarray` for the sum and
  `max_subarray_range` for the sum with its start/end indices,
  with asserts for the classic example, all-positive, all-negative,
  and empty-input cases.
