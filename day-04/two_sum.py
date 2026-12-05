"""Day 4: Two Sum.

Two Sum finds two numbers in a list that add up to a target, in O(n) time,
by remembering each number seen so far in a hash map and checking whether
the complement (target - number) has already been seen. It returns the
pair of indices, or None when no such pair exists.

Run: python3 day-04/two_sum.py
"""


def two_sum(numbers: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j) with numbers[i] + numbers[j] == target, or None."""
    seen: dict[int, int] = {}
    for index, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return (seen[complement], index)
        seen[value] = index
    return None


def main() -> None:
    numbers = [2, 7, 11, 15]
    for target in (9, 18, 26, 10):
        print(f"two_sum({numbers}, {target}) = {two_sum(numbers, target)}")
    print(f"two_sum([3, 3], 6) = {two_sum([3, 3], 6)}")


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([2, 7, 11, 15], 18) == (1, 2)
    assert two_sum([2, 7, 11, 15], 26) == (2, 3)
    assert two_sum([2, 7, 11, 15], 10) is None
    assert two_sum([], 5) is None
    assert two_sum([5], 10) is None
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3, 4, 5], 9) == (3, 4)
    assert two_sum([-1, -2, -3, -4], -6) == (1, 3)
    assert two_sum([0, 4, 3, 0], 0) == (0, 3)
    assert two_sum([10, 20, 30], 50) == (1, 2)
    assert two_sum([1, 1, 1, 1], 2) == (0, 1)
    main()
