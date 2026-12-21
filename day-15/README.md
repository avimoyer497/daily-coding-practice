# Day 15: Reverse Linked List

Reverse a singly linked list in place.

## Idea

Walk the list once, keeping three references: `prev` (the part
already reversed), `current` (the node being flipped) and
`next_node` (saved before overwriting `current.next`, otherwise
the rest of the list would be lost). Each step points
`current.next` back at `prev` and advances. When `current` falls
off the end, `prev` is the new head. O(n) time, O(1) extra space.

## Run

```bash
python3 day-15/reverse_linked_list.py
```

Expected output: `All asserts passed.` plus
`reverse([1, 2, 3, 4, 5]) = [5, 4, 3, 2, 1]`.

## Files

- `reverse_linked_list.py` — `ListNode`, `build`, `to_list` and
  `reverse`, with asserts for a normal list, two nodes, a single
  node, the empty list, strings, and reversing twice.
