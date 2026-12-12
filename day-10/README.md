# Day 10: Anagram Check

Decide whether two strings are anagrams — same letters, same counts,
ignoring case and anything that is not a letter — and group a list of
words into anagram classes.

## Idea

`is_anagram` counts letters with `collections.Counter` and compares the
two counters, which runs in O(n) time and O(k) space for k distinct
letters. `group_anagrams` buckets each word under its sorted letters,
so words landing in the same bucket are anagrams of each other.

## Run

```bash
python3 day-10/anagram.py
```

Expected output: `All asserts passed.` plus
`is_anagram('listen', 'silent') = True` and the grouped buckets for
`["eat", "tea", "tan", "ate", "nat", "bat"]`.

## Files

- `anagram.py` — `is_anagram` and `group_anagrams`, with asserts for
  classic pairs ("listen"/"silent", "Dormitory"/"dirty room"),
  non-anagrams, empty strings, and a six-word grouping check.
