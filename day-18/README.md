# Day 18: Coin Change — Dynamic Programming

Find the fewest coins that sum to a target amount, reusing each
denomination any number of times.

## Idea

Greedy fails here: with coins [1, 3, 4] and amount 6, taking the
biggest coin first gives 4 + 1 + 1 (3 coins), but 3 + 3 needs
only 2. Instead build up from small amounts: `dp[a]` is the
fewest coins for amount `a`, and every coin `c` offers the
candidate `dp[a - c] + 1`. Filling the table costs
O(amount × len(coins)) time and O(amount) space; amounts that
stay unreachable return -1.

## Run

```bash
python3 day-18/coin_change.py
```

Expected output: `All asserts passed.` plus the answer for
coins [1, 2, 5] and amount 11.

## Files

- `coin_change.py` — `coin_change` with asserts for the classic
  case, the greedy counterexample, an impossible amount,
  amount 0, no coins, a negative amount, and a long run of
  1-value coins.
