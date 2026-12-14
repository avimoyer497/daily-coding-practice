"""Day 12: Maximum Subarray (Kadane's Algorithm).

Find the contiguous subarray with the largest sum. Kadane's
algorithm scans once, keeping the best sum of a subarray ending at
the current position: either extend the previous subarray or start
fresh at the current value, whichever is larger. O(n) time, O(1)
extra space.

Run: python3 day-12/max_subarray.py
"""


def max_subarray(values: list[int]) -> int:
    """Return the largest sum of any contiguous subarray."""
    if not values:
        raise ValueError("values must not be empty")
    best_ending_here = values[0]
    best_so_far = values[0]
    for value in values[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_so_far = max(best_so_far, best_ending_here)
    return best_so_far


def max_subarray_range(values: list[int]) -> tuple[int, int, int]:
    """Return (best_sum, start, end) with end exclusive."""
    if not values:
        raise ValueError("values must not be empty")
    best_ending_here = values[0]
    best_so_far = values[0]
    current_start = 0
    best_start = 0
    best_end = 1
    for index, value in enumerate(values[1:], start=1):
        if value > best_ending_here + value:
            best_ending_here = value
            current_start = index
        else:
            best_ending_here += value
        if best_ending_here > best_so_far:
            best_so_far = best_ending_here
            best_start = current_start
            best_end = index + 1
    return best_so_far, best_start, best_end


if __name__ == "__main__":
    assert max_subarray([1]) == 1
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-1, -2, -3]) == -1
    assert max_subarray([1, 2, 3, 4]) == 10
    assert max_subarray([-5, -1]) == -1
    assert max_subarray([2, -1, 2]) == 3
    assert max_subarray_range([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == (6, 3, 7)
    assert max_subarray_range([5, 4, -1, 7, 8]) == (23, 0, 5)
    assert max_subarray_range([-1, -2, -3]) == (-1, 0, 1)
    try:
        max_subarray([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty input should raise ValueError")
    print("All asserts passed.")
    print(f"max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) = "
          f"{max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])}")
