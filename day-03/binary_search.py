"""Day 3: Binary search.

Binary search finds a target in a sorted list in O(log n) time by
repeatedly halving the search interval. This module offers both an
iterative and a recursive version, returning the index of the target
or -1 when it is absent.

Run: python3 day-03/binary_search.py
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """Return the index of `target` in `sorted_list`, or -1 if absent."""
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(
    sorted_list: list[int], target: int, low: int = 0, high: int | None = None
) -> int:
    """Recursive binary search; returns the index of `target` or -1."""
    if high is None:
        high = len(sorted_list) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if sorted_list[mid] == target:
        return mid
    if sorted_list[mid] < target:
        return binary_search_recursive(sorted_list, target, mid + 1, high)
    return binary_search_recursive(sorted_list, target, low, mid - 1)


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11, 13, 15]
    for target in (7, 1, 15, 4, 16):
        print(f"search {target} in {numbers}: {binary_search(numbers, target)}")
    print(f"recursive search 9: {binary_search_recursive(numbers, 9)}")
    print(f"recursive search 2: {binary_search_recursive(numbers, 2)}")


if __name__ == "__main__":
    sample = [1, 3, 5, 7, 9, 11, 13, 15]
    assert binary_search(sample, 7) == 3
    assert binary_search(sample, 1) == 0
    assert binary_search(sample, 15) == 7
    assert binary_search(sample, 4) == -1
    assert binary_search(sample, 16) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    assert binary_search_recursive(sample, 9) == 4
    assert binary_search_recursive(sample, 2) == -1
    assert binary_search_recursive([], 5) == -1
    assert binary_search_recursive([42], 42) == 0
    main()
