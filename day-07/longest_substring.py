"""Day 7: Longest substring without repeating characters — sliding window.

Given a string, find the length of the longest substring with no
repeated character. A sliding window with a dict of last-seen positions
moves the left edge past any repeat in O(n) time.
Run: python3 day-07/longest_substring.py
"""


def length_of_longest_substring(s: str) -> int:
    """Return the length of the longest repeat-free substring of s."""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert length_of_longest_substring("") == 0
    assert length_of_longest_substring("a") == 1
    assert length_of_longest_substring("abcabcbb") == 3  # "abc"
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3  # "wke"
    assert length_of_longest_substring("dvdf") == 3  # "vdf"
    assert length_of_longest_substring("abba") == 2  # "ab" or "ba"
    assert length_of_longest_substring("abcdef") == 6
    assert length_of_longest_substring("aab") == 2
    assert length_of_longest_substring("tmmzuxt") == 5  # "mzuxt"
    print('length_of_longest_substring("abcabcbb"):', length_of_longest_substring("abcabcbb"))
    print('length_of_longest_substring("pwwkew"):', length_of_longest_substring("pwwkew"))
    print("All asserts passed.")
