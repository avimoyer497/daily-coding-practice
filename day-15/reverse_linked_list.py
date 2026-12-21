"""Day 15: Reverse Linked List.

Reverse a singly linked list in place by walking it once and
flipping each node's ``next`` pointer to the previous node.
That is O(n) time and O(1) extra space; the only state kept is
``prev``, ``current`` and the saved ``next_node``.

Run: python3 day-15/reverse_linked_list.py
"""


class ListNode:
    """One node of a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def build(values):
    """Build a linked list from a Python list; return its head."""
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    """Collect the values of a linked list into a Python list."""
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def reverse(head):
    """Reverse a singly linked list in place; return the new head."""
    prev = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev


if __name__ == "__main__":
    assert to_list(reverse(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse(build([1, 2]))) == [2, 1]
    assert to_list(reverse(build([42]))) == [42]
    assert reverse(build([])) is None
    assert to_list(reverse(build(["a", "b", "c"]))) == ["c", "b", "a"]
    # Reversing twice restores the original order.
    head = build([1, 2, 3])
    assert to_list(reverse(reverse(head))) == [1, 2, 3]
    print("All asserts passed.")
    print(f"reverse([1, 2, 3, 4, 5]) = {to_list(reverse(build([1, 2, 3, 4, 5])))}")
