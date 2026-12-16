"""Day 14: Word Frequency.

Count how often each word appears in a text, ignoring case and
punctuation, and report the most common words. Counting is a single
pass with a dict (O(n)); ranking sorts the distinct words by count,
breaking ties alphabetically so the output is deterministic.

Run: python3 day-14/word_frequency.py
"""

import re
from collections import Counter

WORD_RE = re.compile(r"[a-z']+")


def word_frequencies(text: str) -> Counter:
    """Return a Counter of lowercase words in text."""
    return Counter(WORD_RE.findall(text.lower()))


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most common (word, count) pairs.

    Ties are broken alphabetically.
    """
    frequencies = word_frequencies(text)
    ranked = sorted(frequencies.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]


if __name__ == "__main__":
    text = "the quick brown fox jumps over the lazy dog. The dog was not amused!"
    frequencies = word_frequencies(text)
    assert frequencies["the"] == 3
    assert frequencies["dog"] == 2
    assert frequencies["fox"] == 1
    assert "was" in frequencies and frequencies["was"] == 1
    assert most_common(text, 2) == [("the", 3), ("dog", 2)]
    assert most_common("b b a a c", 3) == [("a", 2), ("b", 2), ("c", 1)]
    assert word_frequencies("") == Counter()
    assert most_common("", 3) == []
    assert word_frequencies("Hello, HELLO hello!") == Counter({"hello": 3})
    assert word_frequencies("don't stop, don't stop!")["don't"] == 2
    print("All asserts passed.")
    print(f"most_common(text, 3) = {most_common(text, 3)}")
