# Day 7: Longest Substring Without Repeating Characters — Sliding Window

## What it does

- `length_of_longest_substring(s)` returns the length of the longest substring of `s` with no repeated character.
- It uses a sliding window: a dict records each character's last-seen index, and when a repeat appears inside the current window the left edge jumps just past the previous occurrence. Each character is visited once, so it runs in O(n) time.

## How to run

```bash
python3 day-07/longest_substring.py
```

Expected output:

```
length_of_longest_substring("abcabcbb"): 3
length_of_longest_substring("pwwkew"): 3
All asserts passed.
```

## Notes

- `"abba"` is 2, not 3: after the second `b`, the window restarts at the second `b`, and the final `a` repeats the first `a` — the `last_seen[ch] >= left` check is what keeps the window honest.
- `"dvdf"` is 3 (`"vdf"`): the repeat `d` moves the left edge past the first `d`, but the `v` stays in the window.
- The empty string is 0.
