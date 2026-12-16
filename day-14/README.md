# Day 14: Word Frequency

Count word occurrences in a text and rank the most common words.

## Idea

Lowercase the text, extract words with a regex (letters and internal
apostrophes, so `don't` stays one word), and count them in one pass
with `collections.Counter` — O(n) for the counting. Ranking sorts
distinct words by count descending, breaking ties alphabetically so
the output is deterministic.

## Run

```bash
python3 day-14/word_frequency.py
```

Expected output: `All asserts passed.` plus
`most_common(text, 3) = [('the', 3), ('dog', 2), ('amused', 1)]`.

## Files

- `word_frequency.py` — `word_frequencies` and `most_common`, with
  asserts for case-insensitivity, punctuation, tie-breaking, empty
  input, and apostrophes.
