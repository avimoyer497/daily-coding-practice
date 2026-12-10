"""Day 9: Climbing Stairs.

You climb a staircase of n steps. Each move you may climb 1 or 2 steps.
How many distinct ways are there to reach the top?

This is the Fibonacci recurrence: ways(n) = ways(n-1) + ways(n-2),
with ways(0) = 1 (standing at the bottom counts as one empty way)
and ways(1) = 1. Solved iteratively in O(n) time, O(1) space.

Run: python3 day-09/climbing_stairs.py
"""


def climb_stairs(n: int) -> int:
    """Return the number of distinct ways to climb n steps (1 or 2 at a time)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    # a = ways(i-2), b = ways(i-1); start at i = 0 with ways(0) = 1.
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def climb_stairs_recursive(n: int, _memo: dict | None = None) -> int:
    """Same answer via memoised recursion, for comparison."""
    if n < 0:
        raise ValueError("n must be non-negative")
    memo = {} if _memo is None else _memo
    if n <= 1:
        return 1
    if n not in memo:
        memo[n] = climb_stairs_recursive(n - 1, memo) + climb_stairs_recursive(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    # ways(0..10) = 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
    expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    for n, want in enumerate(expected):
        assert climb_stairs(n) == want, (n, climb_stairs(n), want)
        assert climb_stairs_recursive(n) == want, (n, climb_stairs_recursive(n), want)
    assert climb_stairs(20) == 10946
    assert climb_stairs(30) == 1346269
    try:
        climb_stairs(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    print("All asserts passed.")
    print(f"climb_stairs(10) = {climb_stairs(10)}")
    print(f"climb_stairs(20) = {climb_stairs(20)}")
