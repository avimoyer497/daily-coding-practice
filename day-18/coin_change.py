"""Day 18: Coin Change — Dynamic Programming.

Find the fewest coins that sum to a target amount, given coin
denominations that can be reused any number of times. Greedy
(take the biggest coin first) fails on sets like [1, 3, 4] for
amount 6, so build up from small amounts instead: dp[a] is the
fewest coins for amount a, and each coin c gives a candidate
dp[a - c] + 1. That is O(amount * len(coins)) time and
O(amount) space.

Run: python3 day-18/coin_change.py
"""


def coin_change(coins, amount):
    """Return the fewest coins summing to amount, or -1 if impossible.

    Amount 0 needs no coins. Negative amounts are impossible.
    """
    if amount < 0:
        return -1
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for sub_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= sub_amount:
                dp[sub_amount] = min(dp[sub_amount], dp[sub_amount - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert coin_change([1, 3, 4], 6) == 2  # 3 + 3 beats greedy 4 + 1 + 1
    assert coin_change([2], 3) == -1  # odd amount, only even coins
    assert coin_change([1, 2, 5], 0) == 0
    assert coin_change([], 5) == -1
    assert coin_change([5, 10], -5) == -1
    assert coin_change([1], 100) == 100
    print("All asserts passed.")
    print(f"coins [1, 2, 5], amount 11 -> {coin_change([1, 2, 5], 11)} coins")
