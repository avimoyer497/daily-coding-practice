# Day 8: Merge Two Sorted Lists — Linked List

## What it does

- `merge_two_lists(list1, list2)` merges two sorted singly linked lists into one sorted list.
- It splices the existing nodes together instead of creating new ones: a dummy head node removes the special case of choosing the first node, two pointers walk both lists, and the smaller current node is appended each step. The leftover tail of whichever list remains is attached whole at the end. It runs in O(n + m) time with O(1) extra space.
- `from_list` / `to_list` convert between Python lists and linked lists for the tests.

## How to run

```bash
python3 day-08/merge_sorted_lists.py
```

Expected output:

```
merge_two_lists([1, 2, 4], [1, 3, 4]): [1, 1, 2, 3, 4, 4]
merge_two_lists([], [0]): [0]
All asserts passed.
```

## Notes

- Equal values keep list1's node first (`<=`): the merge is stable, so `[1, 1, 1]` merged with `[1, 1]` stays in input order.
- One test checks node reuse directly: the merged list's first node `is` the head of list1 and its second node `is` the head of list2 — no value nodes are copied.
- Empty lists are fine on either side: merging two empty lists returns `None`.
