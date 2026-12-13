# Day 11: Merge Sort

Sort a list with divide and conquer.

## Idea

Split the list in half, sort each half recursively, then merge the
two sorted halves by repeatedly taking the smaller front element.
`merge_sort` runs in O(n log n) time and O(n) extra space, returns a
new list (the input is not modified), and is stable: equal elements
keep their original order because `merge` takes from the left half
on ties (`<=`).

## Run

```bash
python3 day-11/merge_sort.py
```

Expected output: `All asserts passed.` plus
`merge_sort([5, 2, 9, 1, 7, 3]) = [1, 2, 3, 5, 7, 9]`.

## Files

- `merge_sort.py` — `merge` and `merge_sort`, with asserts for empty,
  single-element, already-sorted, reversed, duplicate, and negative
  inputs, plus a check that the input list is left untouched.
