"""Day 8: Merge two sorted linked lists — dummy node + two pointers.

Given the heads of two sorted linked lists, merge them into one sorted
list by splicing the existing nodes together (no new value nodes).
A dummy head removes the special case of picking the first node, and
the merged list reuses the input nodes, so it runs in O(n + m) time
with O(1) extra space.
Run: python3 day-08/merge_sorted_lists.py
"""


class ListNode:
    """A singly linked list node."""

    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        return f"ListNode({self.val})"


def merge_two_lists(
    list1: "ListNode | None", list2: "ListNode | None"
) -> "ListNode | None":
    """Return the head of the merged sorted list, reusing the input nodes."""
    dummy = ListNode()
    tail = dummy
    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
    tail.next = list1 if list1 is not None else list2
    return dummy.next


def from_list(values: list[int]) -> "ListNode | None":
    """Build a linked list from a Python list (None for empty)."""
    head: ListNode | None = None
    tail: ListNode | None = None
    for value in values:
        node = ListNode(value)
        if head is None:
            head = node
        else:
            assert tail is not None
            tail.next = node
        tail = node
    return head


def to_list(head: "ListNode | None") -> list[int]:
    """Collect a linked list back into a Python list."""
    values: list[int] = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    assert to_list(merge_two_lists(from_list([1, 2, 4]), from_list([1, 3, 4]))) == [
        1, 1, 2, 3, 4, 4,
    ]
    assert to_list(merge_two_lists(from_list([]), from_list([]))) == []
    assert to_list(merge_two_lists(from_list([]), from_list([0]))) == [0]
    assert to_list(merge_two_lists(from_list([5]), from_list([1, 2, 3]))) == [
        1, 2, 3, 5,
    ]
    assert to_list(merge_two_lists(from_list([-3, 0, 2]), from_list([-2, 1]))) == [
        -3, -2, 0, 1, 2,
    ]
    assert to_list(merge_two_lists(from_list([1, 1, 1]), from_list([1, 1]))) == [
        1, 1, 1, 1, 1,
    ]
    assert to_list(merge_two_lists(from_list([2]), from_list([1]))) == [1, 2]
    assert to_list(merge_two_lists(from_list([1, 2, 3]), from_list([]))) == [1, 2, 3]
    # Merging reuses nodes: the result shares nodes with the inputs.
    a = from_list([1, 3])
    b = from_list([2, 4])
    merged = merge_two_lists(a, b)
    assert merged is a  # first node taken from list1
    assert merged.next is b  # second node taken from list2
    print("merge_two_lists([1, 2, 4], [1, 3, 4]):",
          to_list(merge_two_lists(from_list([1, 2, 4]), from_list([1, 3, 4]))))
    print("merge_two_lists([], [0]):",
          to_list(merge_two_lists(from_list([]), from_list([0]))))
    print("All asserts passed.")
