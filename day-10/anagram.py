"""Day 10: Anagram Check.

Two strings are anagrams when they contain exactly the same letters
the same number of times, ignoring case and non-letters — so
"listen" and "silent" are anagrams, as are "Dormitory" and
"dirty room".

is_anagram counts letters with collections.Counter, which runs in
O(n) time. group_anagrams buckets words by their sorted letters,
so words sharing a bucket are anagrams of each other.

Run: python3 day-10/anagram.py
"""

from collections import Counter


def _letters(text: str) -> Counter:
    """Lowercase letters only, counted."""
    return Counter(ch for ch in text.lower() if ch.isalpha())


def is_anagram(a: str, b: str) -> bool:
    """Return True when a and b are anagrams (case- and space-insensitive)."""
    return _letters(a) == _letters(b)


def group_anagrams(words: list[str]) -> dict[str, list[str]]:
    """Group words by anagram class, keyed by their sorted letters."""
    groups: dict[str, list[str]] = {}
    for word in words:
        key = "".join(sorted(_letters(word).elements()))
        groups.setdefault(key, []).append(word)
    return groups


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert is_anagram("Astronomer", "Moon starer")
    assert is_anagram("", "")
    assert not is_anagram("hello", "world")
    assert not is_anagram("apple", "papelx")
    assert is_anagram("anagram", "nagaram!")

    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = group_anagrams(words)
    buckets = sorted(sorted(bucket) for bucket in groups.values())
    assert buckets == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]], buckets

    print("All asserts passed.")
    print(f"is_anagram('listen', 'silent') = {is_anagram('listen', 'silent')}")
    print(f"group_anagrams({words}) = {groups}")
