"""Day 11: Merge Sort.

Sort a list by divide and conquer: split the list in half, sort each
half recursively, then merge the two sorted halves by repeatedly
taking the smaller front element. Runs in O(n log n) time, O(n)
extra space, and the merge is stable (equal elements keep their
original order).

Run: python3 day-11/merge_sort.py
"""


def merge(left: list[int], right: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values; the input is not modified."""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    return merge(merge_sort(values[:mid]), merge_sort(values[mid:]))


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([2, 1]) == [1, 2]
    assert merge_sort([5, 2, 9, 1, 7, 3]) == [1, 2, 3, 5, 7, 9]
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]
    assert merge_sort([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3]
    assert merge_sort([-2, 0, -5, 3, -1]) == [-5, -2, -1, 0, 3]
    assert merge([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge([], [1]) == [1]
    assert merge([1], []) == [1]
    data = [8, 3, 6, 3, 9, 1]
    assert merge_sort(data) == sorted(data)
    assert data == [8, 3, 6, 3, 9, 1]  # input untouched
    print("All asserts passed.")
    print(f"merge_sort([5, 2, 9, 1, 7, 3]) = {merge_sort([5, 2, 9, 1, 7, 3])}")
