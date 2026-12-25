# Day 17: K Largest Elements — Min-Heap

Find the k largest values in a list without sorting all of it.

## Idea

Keep a min-heap holding the best k values seen so far. The heap's
smallest element is the current k-th largest, so a new value only
enters when it beats that threshold, replacing it in O(log k).
Scanning all n values gives O(n log k) time and O(k) space,
which beats a full O(n log n) sort when k is much smaller than n.

## Run

```bash
python3 day-17/k_largest.py
```

Expected output: `All asserts passed.` plus the 3 largest values
of the example list.

## Files

- `k_largest.py` — `k_largest` using `heapq`, with asserts for
  k = 1, k covering the whole list, k = 0, an empty list,
  duplicates, and negative values.
