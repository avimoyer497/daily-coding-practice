"""Day 17: K Largest Elements — Min-Heap.

Find the k largest values in a list without sorting all of it.
Keep a min-heap of the best k values seen so far: its smallest
element is the current k-th largest, so any new value bigger
than that replaces it. That is O(n log k) time and O(k) space,
which beats a full O(n log n) sort when k is much smaller than n.

Run: python3 day-17/k_largest.py
"""

import heapq


def k_largest(values, k):
    """Return the k largest values in descending order.

    Returns an empty list when k <= 0, and every value sorted
    descending when k is at least len(values).
    """
    if k <= 0:
        return []
    heap = []
    for value in values:
        if len(heap) < k:
            heapq.heappush(heap, value)
        elif value > heap[0]:
            heapq.heapreplace(heap, value)
    return sorted(heap, reverse=True)


if __name__ == "__main__":
    nums = [3, 1, 5, 12, 2, 11, 7]
    assert k_largest(nums, 3) == [12, 11, 7]
    assert k_largest(nums, 1) == [12]
    assert k_largest(nums, len(nums)) == sorted(nums, reverse=True)
    assert k_largest(nums, 100) == sorted(nums, reverse=True)
    assert k_largest(nums, 0) == []
    assert k_largest([], 3) == []
    # Duplicates count as separate elements.
    assert k_largest([5, 5, 5, 1], 2) == [5, 5]
    # Negative values work too.
    assert k_largest([-10, -3, -7], 2) == [-3, -7]
    print("All asserts passed.")
    print(f"nums = {nums}")
    print(f"3 largest = {k_largest(nums, 3)}")
